# RanSource/EditorNpcAction/PageCondition.cpp — part 1

[Back to file index](PageCondition.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L5) `EditorNpcAction.h` — relative-exact: [RanSource/EditorNpcAction/EditorNpcAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L6) `PageCondition.h` — relative-exact: [RanSource/EditorNpcAction/PageCondition.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorNpcAction/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L10) `DlgItem.h` — relative-exact: [RanSource/EditorNpcAction/DlgItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgItem.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L12) `DlgQuest.h` — relative-exact: [RanSource/EditorNpcAction/DlgQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgQuest.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L13) `DlgSkill.h` — relative-exact: [RanSource/EditorNpcAction/DlgSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgSkill.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L14) `DlgSkill2.h` — relative-exact: [RanSource/EditorNpcAction/DlgSkill2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgSkill2.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L15) `DlgInputNum.h` — relative-exact: [RanSource/EditorNpcAction/DlgInputNum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/DlgInputNum.h)


## Function list
- [L21–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L21-L33) `CPageCondition::CPageCondition( LOGFONT logfont ) : CPropertyPage(CPageCondition::IDD) , m_pFont ( NULL ) , m_pOrgCondition(NULL)` → [`CPageCondition`](../../symbols/bb.md#sym-bb843120cbee8a921bb41d94b001352056638f5a)
- [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L35-L38) `CPageCondition::~CPageCondition()` → [`~CPageCondition`](../../symbols/54.md#sym-54b2a84f100bcab61c08d418f9e77b6d183d6e18)
- [L40–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L40-L52) `void CPageCondition::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L98–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L98-L120) `BOOL CPageCondition::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L122–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L122-L126) `void CPageCondition::OnBnClickedButtonCancel()` → [`OnBnClickedButtonCancel`](../../symbols/11.md#sym-111529af2951b1b355646cbddb547c2d9374377d)
- [L128–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L128-L191) `void CPageCondition::OnBnClickedButtonOk()` → [`OnBnClickedButtonOk`](../../symbols/4f.md#sym-4f134e0f9a755aa3d2608415dbc714e0ff0479a9)
- [L193–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L193-L218) `BOOL CPageCondition::SetCondition ( SNpcTalkCondition* pConditon )` → [`SetCondition`](../../symbols/3e.md#sym-3e86ea4d8745cf93f14e3807ac0328e4af9b4fdd)
- [L219–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L219-L243) `void CPageCondition::OnBnClickedButtonItemAdd()` → [`OnBnClickedButtonItemAdd`](../../symbols/27.md#sym-277f1c6c9b07a4bb0180bf0581054387ace2c100)
- [L245–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L245-L261) `void CPageCondition::OnBnClickedButtonItemDel()` → [`OnBnClickedButtonItemDel`](../../symbols/25.md#sym-259918c681951f65e7218cb64477d7a8e45bce3d)
- [L263–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L263-L270) `void CPageCondition::OnBnClickedButtonItemDelall()` → [`OnBnClickedButtonItemDelall`](../../symbols/9e.md#sym-9ef75a238f9b6459d8c3c9cc06e154836799368d)
- [L272–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L272-L294) `void CPageCondition::OnBnClickedButtonItemInsert()` → [`OnBnClickedButtonItemInsert`](../../symbols/5b.md#sym-5bdbb503712749e1684ba97c44c26feaa7105881)
- [L296–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L296-L312) `void CPageCondition::OnBnClickedButtonSkillAdd()` → [`OnBnClickedButtonSkillAdd`](../../symbols/dc.md#sym-dc3d52490634386901671f80650368b42a3b545e)
- [L314–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L314-L330) `void CPageCondition::OnBnClickedButtonSkillDel()` → [`OnBnClickedButtonSkillDel`](../../symbols/ac.md#sym-aca1b08962d200ce37a8fc9ecd5b52ca40dc0b7a)
- [L332–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L332-L339) `void CPageCondition::OnBnClickedButtonSkillDelall()` → [`OnBnClickedButtonSkillDelall`](../../symbols/13.md#sym-1315569dc20562b5c30924d9f2667184f083490e)
- [L341–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L341-L365) `void CPageCondition::OnBnClickedButtonSkillInsert()` → [`OnBnClickedButtonSkillInsert`](../../symbols/8d.md#sym-8dbf9204d0c0b45ddf759b95584d0a486083e4ac)
- [L367–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L367-L380) `void CPageCondition::OnBnClickedButtonDisSkillAdd()` → [`OnBnClickedButtonDisSkillAdd`](../../symbols/eb.md#sym-ebab49427fe7127f5c84a8314dfe6e0987104fc2)
- [L382–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L382-L399) `void CPageCondition::OnBnClickedButtonDisSkillDel()` → [`OnBnClickedButtonDisSkillDel`](../../symbols/cf.md#sym-cf6da6f7f2ef316f378be05bb349b842aeb5d4d3)
- [L401–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L401-L408) `void CPageCondition::OnBnClickedButtonDisSkillDellall()` → [`OnBnClickedButtonDisSkillDellall`](../../symbols/14.md#sym-1495c679c7e25db3794cfecedc768bbb3f34f04b)
- [L410–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L410-L424) `void CPageCondition::OnBnClickedButtonDisSkillInsert()` → [`OnBnClickedButtonDisSkillInsert`](../../symbols/56.md#sym-56a77f87722cd47b0f07abc20e65dbe920db776e)
- [L426–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L426-L439) `void CPageCondition::OnBnClickedButtonComquestAdd()` → [`OnBnClickedButtonComquestAdd`](../../symbols/a1.md#sym-a1cf60c8787388f593e22445b77c84eaec69fac4)
- [L441–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L441-L456) `void CPageCondition::OnBnClickedButtonComquestDel()` → [`OnBnClickedButtonComquestDel`](../../symbols/ae.md#sym-aeb5145d9368a42a9c194e7418feb06ae09d22e5)
- [L458–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L458-L465) `void CPageCondition::OnBnClickedButtonComquestDelall()` → [`OnBnClickedButtonComquestDelall`](../../symbols/38.md#sym-384ed93f6aaa1971b2e3a4a960a686d8494312f4)
- [L467–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L467-L479) `void CPageCondition::OnBnClickedButtonComquestInsert()` → [`OnBnClickedButtonComquestInsert`](../../symbols/e3.md#sym-e395eaca8019109dd514444be4ec429231ac8d9c)
- [L481–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L481-L494) `void CPageCondition::OnBnClickedButtonDisQuestAdd()` → [`OnBnClickedButtonDisQuestAdd`](../../symbols/45.md#sym-4507a4edb17f4543ca7574be5e1139350d839945)
- [L496–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L496-L511) `void CPageCondition::OnBnClickedButtonDisQuestDel()` → [`OnBnClickedButtonDisQuestDel`](../../symbols/81.md#sym-81213390bc690929da7ab03c089f72d1915e86ab)
- [L513–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L513-L520) `void CPageCondition::OnBnClickedButtonDisQuestDelall()` → [`OnBnClickedButtonDisQuestDelall`](../../symbols/4f.md#sym-4f609735afc3a9ff1cd161a924487c7d47dd80f1)
- [L522–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L522-L534) `void CPageCondition::OnBnClickedButtonDisQuestInsert()` → [`OnBnClickedButtonDisQuestInsert`](../../symbols/27.md#sym-271afeb0505a996aa9982f6736e19703a44be8a8)
- [L536–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L536-L550) `void CPageCondition::OnBnClickedButtonQuestAdd()` → [`OnBnClickedButtonQuestAdd`](../../symbols/53.md#sym-53080570175bb4072105b64ce714256ee4e36fe0)
- [L552–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L552-L562) `void CPageCondition::OnBnClickedButtonQuestDel()` → [`OnBnClickedButtonQuestDel`](../../symbols/74.md#sym-74339865a319206058d38768564364a96d43ad24)
- [L564–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L564-L577) `void CPageCondition::OnBnClickedButtonQuestInsert()` → [`OnBnClickedButtonQuestInsert`](../../symbols/ee.md#sym-ee8dbd21e65c5c1087f46cc9392ef1662e6c50e7)
- [L579–585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L579-L585) `void CPageCondition::OnBnClickedButtonQuestStep()` → [`OnBnClickedButtonQuestStep`](../../symbols/e3.md#sym-e317452f24ebd44a25234cd70e15a2baafee5892)
- [L587–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L587-L591) `void CPageCondition::OnCbnSelchangeComboLevelSign()` → [`OnCbnSelchangeComboLevelSign`](../../symbols/8e.md#sym-8e75760f14d3932e262252ba634917db91785bd2)
- [L593–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L593-L597) `void CPageCondition::OnCbnSelchangeComboElementalSign()` → [`OnCbnSelchangeComboElementalSign`](../../symbols/60.md#sym-60f038864f191bbdf0b0f064f95383a1d16a51aa)
- [L599–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L599-L603) `void CPageCondition::OnCbnSelchangeComboBrightpointSign()` → [`OnCbnSelchangeComboBrightpointSign`](../../symbols/92.md#sym-9241cda14ac25c4703126cd1527ffc5ab2e231ee)
- [L605–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L605-L609) `void CPageCondition::OnBnClickedCheckTime()` → [`OnBnClickedCheckTime`](../../symbols/b2.md#sym-b2850512965a671e8f2fbccee84a176e37426e57)
- [L611–632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L611-L632) `void CPageCondition::UpdateClass( BOOL bMALE, BOOL bFEMALE )` → [`UpdateClass`](../../symbols/ef.md#sym-efb72df333d351b3f13cee608d38a6284e6a3dae)
- [L634–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L634-L637) `void CPageCondition::OnBnClickedButtonAllMale()` → [`OnBnClickedButtonAllMale`](../../symbols/1e.md#sym-1ea9e0454c7d8e052dcede33dd1ffe5948fa8d4e)
- [L639–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L639-L642) `void CPageCondition::OnBnClickedButtonAllFemale()` → [`OnBnClickedButtonAllFemale`](../../symbols/1f.md#sym-1f8dd28f68a6abbf584907daf00827e28303d09b)
- [L644–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L644-L647) `void CPageCondition::OnBnClickedButtonAll()` → [`OnBnClickedButtonAll`](../../symbols/e0.md#sym-e080a0ea0285c78cc9bc1722334a19317b6316c9)
- [L649–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L649-L652) `void CPageCondition::OnBnClickedButtonNothing()` → [`OnBnClickedButtonNothing`](../../symbols/ee.md#sym-eef475a1159155b405c1c87ff23849e958c8948b)
- [L654–679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L654-L679) `void CPageCondition::OnBnClickedButtonBuffInsert()` → [`OnBnClickedButtonBuffInsert`](../../symbols/80.md#sym-80ebea9e1b8d3d9a2b1b47c40ea30c857f1e90da)
- [L681–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L681-L698) `void CPageCondition::OnBnClickedButtonBuffAdd()` → [`OnBnClickedButtonBuffAdd`](../../symbols/b1.md#sym-b10afc51503c5e93fdc5d7c234c6ddcb51fe3dea)
- [L700–717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L700-L717) `void CPageCondition::OnBnClickedButtonBuffDel()` → [`OnBnClickedButtonBuffDel`](../../symbols/d2.md#sym-d2f759d8d3578ea767018b35a62be25405a9d9b9)
- [L719–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L719-L726) `void CPageCondition::OnBnClickedButtonBuffDelall()` → [`OnBnClickedButtonBuffDelall`](../../symbols/3a.md#sym-3a35b29297473e0876d586e9df3e0e2634afae3a)


### CPageCondition::CPageCondition — [L21–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L21-L33)

`CPageCondition::CPageCondition( LOGFONT logfont ) : CPropertyPage(CPageCondition::IDD) , m_pFont ( NULL ) , m_pOrgCondition(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L26) **assignment_expression** `m_pFont = new CFont()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L26) **new_expression** `new CFont()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L27) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L29) **binary_expression** `i < MAX_NEEDITEM_COUNT`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L29) **for_statement** `for( int i = 0; i < MAX_NEEDITEM_COUNT; i++ )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L29) **init_declarator** `i = 0`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L29) **update_expression** `i++`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L31) **call_expression** `m_TalkNeedItem[i].Reset()`


### CPageCondition::~CPageCondition — [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L35-L38)

`CPageCondition::~CPageCondition()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L37) **call_expression** `SAFE_DELETE ( m_pFont )`


### CPageCondition::DoDataExchange — [L40–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L40-L52)

`void CPageCondition::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L42) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L44) **call_expression** `DDX_Control(pDX, IDC_LISTCONT_ITEM, m_ListItem )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L45) **call_expression** `DDX_Control(pDX, IDC_LIST_SKILL, m_listSkill )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L46) **call_expression** `DDX_Control(pDX, IDC_LIST_DIS_SKILL, m_listDisSkill )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L47) **call_expression** `DDX_Control(pDX, IDC_LIST_DIS_QUEST, m_listDisQuest )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L48) **call_expression** `DDX_Control(pDX, IDC_LIST_COMQUEST, m_listComQuest )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L49) **call_expression** `DDX_Control(pDX, IDC_LIST_QUEST_STEP, m_listQuestStep )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L50) **call_expression** `DDX_Control(pDX, IDC_LIST_BUFF, m_listBuff )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L51) **call_expression** `DDX_Control(pDX, IDC_COMBO_SCHOOL, m_comboSchool )`


### CPageCondition::OnInitDialog — [L98–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L98-L120)

`BOOL CPageCondition::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L100) **call_expression** `CPropertyPage::OnInitDialog()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L101) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L102) **assignment_expression** `m_bDlgInit = TRUE`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L107) **call_expression** `m_ListItem.GetClientRect ( &rectCtrl )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L108) **assignment_expression** `lnWidth = rectCtrl.right - rectCtrl.left`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L108) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L109) **assignment_expression** `lvColumn.mask = LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L109) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L109) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L109) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L110) **assignment_expression** `lvColumn.fmt = LVCFMT_LEFT`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L111) **assignment_expression** `lvColumn.pszText = "<string>"`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L112) **assignment_expression** `lvColumn.iSubItem = 0`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L113) **assignment_expression** `lvColumn.cx = lnWidth`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L114) **call_expression** `m_ListItem.InsertColumn( 0, &lvColumn )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L116) **call_expression** `DataDefault()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L117) **call_expression** `DataUpdate()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L119) **return_statement** `return TRUE;`


### CPageCondition::OnBnClickedButtonCancel — [L122–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L122-L126)

`void CPageCondition::OnBnClickedButtonCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L124) **if_statement** `if ( m_pSheetTab )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L125) **call_expression** `m_pSheetTab->SetActivePage ( m_CallPage )`


### CPageCondition::OnBnClickedButtonOk — [L128–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L128-L191)

`void CPageCondition::OnBnClickedButtonOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L130) **call_expression** `DataSave()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L132) **if_statement** `if ( m_pOrgCondition )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L134) **assignment_expression** `*m_pOrgCondition = m_DummyCondition`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L135) **call_expression** `m_pOrgCondition->EmptyCondition()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L135) **if_statement** `if( m_pOrgCondition->EmptyCondition() )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L138) **call_expression** `strTemp.Format( "<string>" )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L139) **call_expression** `MessageBox( strTemp, "<string>", MB_OK )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L143) **binary_expression** `m_CallPage==PAGE_TALK`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L143) **if_statement** `if( m_CallPage==PAGE_TALK )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L145) **binary_expression** `m_pSheetTab->m_PageTalk.GetActionNO() == SNpcTalk::EM_ITEM_TRADE`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L145) **binary_expression** `m_pSheetTab->m_PageTalk.GetActionType() == SNpcTalk::EM_BASIC`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L145) **binary_expression** `m_pSheetTab->m_PageTalk.GetActionType() == SNpcTalk::EM_BASIC && m_pSheetTab->m_PageTalk.GetActionNO() == SNpcTalk::EM_ITEM_TRADE`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L145) **call_expression** `m_pSheetTab->m_PageTalk.GetActionNO()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L145) **call_expression** `m_pSheetTab->m_PageTalk.GetActionType()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L145) **if_statement** `if( m_pSheetTab->m_PageTalk.GetActionType() == SNpcTalk::EM_BASIC && m_pSheetTab->m_PageTalk.GetActionNO() == SNpcTalk::EM_ITEM_TRADE )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L147) **call_expression** `m_ListItem.GetItemCount()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L147) **init_declarator** `nItemCount = m_ListItem.GetItemCount()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L148) **init_declarator** `nIndex = 0`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L150) **binary_expression** `i < nItemCount`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L150) **for_statement** `for( int i = 0; i < nItemCount; i++ )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L150) **init_declarator** `i = 0`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L150) **update_expression** `i++`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L152) **call_expression** `m_ListItem.GetCheck(i)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L152) **if_statement** `if( m_ListItem.GetCheck(i) )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L153) **update_expression** `nIndex++`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L156) **binary_expression** `nIndex > MAX_NEEDITEM_COUNT`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L156) **if_statement** `if( nIndex > MAX_NEEDITEM_COUNT )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L158) **call_expression** `MessageBox( "<string>", "<string>", MB_OK )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L159) **return_statement** `return;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L162) **binary_expression** `nIndex == 0`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L162) **if_statement** `if( nIndex == 0 )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L164) **call_expression** `MessageBox( "<string>", "<string>", MB_OK )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L165) **return_statement** `return;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L168) **assignment_expression** `nIndex = 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L170) **binary_expression** `i < MAX_NEEDITEM_COUNT`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L170) **for_statement** `for( int i = 0; i < MAX_NEEDITEM_COUNT; i++ )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L170) **init_declarator** `i = 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L170) **update_expression** `i++`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L173) **call_expression** `snpc_item.Reset()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L174) **call_expression** `m_pSheetTab->m_PageTalk.SetNeedItem( i, snpc_item )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L177) **binary_expression** `i < nItemCount`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L177) **for_statement** `for( int i = 0; i < nItemCount; i++ )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L177) **init_declarator** `i = 0`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L177) **update_expression** `i++`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L179) **call_expression** `m_ListItem.GetCheck(i)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L179) **if_statement** `if( m_ListItem.GetCheck(i) )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L181) **call_expression** `m_pSheetTab->m_PageTalk.SetNeedItem( nIndex, m_DummyCondition.m_vecHaveItem[i] )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L182) **update_expression** `nIndex++`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L188) **call_expression** `m_pSheetTab->SetActivePage ( m_CallPage )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L189) **binary_expression** `m_CallPage==PAGE_ANSWER`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L189) **call_expression** `m_pSheetTab->m_PageAnswer.DataShow()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L189) **if_statement** `if ( m_CallPage==PAGE_ANSWER )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L190) **binary_expression** `m_CallPage==PAGE_TALK`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L190) **call_expression** `m_pSheetTab->m_PageTalk.DataUpdate()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L190) **if_statement** `if ( m_CallPage==PAGE_TALK )`


### CPageCondition::SetCondition — [L193–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L193-L218)

`BOOL CPageCondition::SetCondition ( SNpcTalkCondition* pConditon )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L195) **call_expression** `m_DummyCondition.Reset ()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L197) **assignment_expression** `m_pOrgCondition = pConditon`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L198) **assignment_expression** `m_DummyCondition = (*pConditon)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L200) **binary_expression** `m_CallPage==PAGE_ANSWER`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L200) **if_statement** `if( m_CallPage==PAGE_ANSWER )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L202) **binary_expression** `LVS_EX_GRIDLINES \| LVS_EX_FULLROWSELECT`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L202) **call_expression** `m_ListItem.SetExtendedStyle ( LVS_EX_GRIDLINES \| LVS_EX_FULLROWSELECT )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L204) **binary_expression** `m_pSheetTab->m_PageTalk.GetActionNO() == SNpcTalk::EM_ITEM_TRADE`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L204) **binary_expression** `m_pSheetTab->m_PageTalk.GetActionType() == SNpcTalk::EM_BASIC`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L204) **binary_expression** `m_pSheetTab->m_PageTalk.GetActionType() == SNpcTalk::EM_BASIC && m_pSheetTab->m_PageTalk.GetActionNO() == SNpcTalk::EM_ITEM_TRADE`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L204) **call_expression** `m_pSheetTab->m_PageTalk.GetActionNO()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L204) **call_expression** `m_pSheetTab->m_PageTalk.GetActionType()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L204) **if_statement** `if( m_pSheetTab->m_PageTalk.GetActionType() == SNpcTalk::EM_BASIC && m_pSheetTab->m_PageTalk.GetActionNO() == SNpcTalk::EM_ITEM_TRADE )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L206) **binary_expression** `LVS_EX_CHECKBOXES \| LVS_EX_GRIDLINES`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L206) **binary_expression** `LVS_EX_CHECKBOXES \| LVS_EX_GRIDLINES \| LVS_EX_FULLROWSELECT`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L206) **call_expression** `m_ListItem.SetExtendedStyle ( LVS_EX_CHECKBOXES \| LVS_EX_GRIDLINES \| LVS_EX_FULLROWSELECT )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L208) **binary_expression** `LVS_EX_GRIDLINES \| LVS_EX_FULLROWSELECT`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L208) **call_expression** `m_ListItem.SetExtendedStyle ( LVS_EX_GRIDLINES \| LVS_EX_FULLROWSELECT )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L211) **binary_expression** `i < MAX_NEEDITEM_COUNT`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L211) **for_statement** `for( BYTE i = 0; i < MAX_NEEDITEM_COUNT; i++ )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L211) **init_declarator** `i = 0`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L211) **update_expression** `i++`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L213) **assignment_expression** `m_TalkNeedItem[i] = m_pSheetTab->m_PageTalk.GetNeedItem(i)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L213) **call_expression** `m_pSheetTab->m_PageTalk.GetNeedItem(i)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L217) **return_statement** `return TRUE;`


### CPageCondition::OnBnClickedButtonItemAdd — [L219–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L219-L243)

`void CPageCondition::OnBnClickedButtonItemAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L222) **binary_expression** `dlg.DoModal() == IDOK`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L222) **call_expression** `dlg.DoModal()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L222) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L225) **binary_expression** `dlgNum.DoModal() == IDOK`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L225) **call_expression** `dlgNum.DoModal()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L225) **if_statement** `if ( dlgNum.DoModal() == IDOK )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L228) **assignment_expression** `npc_item.dwItemID = dlg.m_SELECTED.dwID`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L229) **assignment_expression** `npc_item.wItemNum = (WORD)dlgNum.m_nInputNum`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L229) **cast_expression** `(WORD)dlgNum.m_nInputNum`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L231) **init_declarator** `sID = dlg.m_SELECTED`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L232) **call_expression** `GLItemMan::GetInstance()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L232) **call_expression** `GLItemMan::GetInstance().GetItem( sID )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L232) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( sID )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L233) **if_statement** `if ( pITEM )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L235) **binary_expression** `npc_item.wItemNum == 0`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L235) **if_statement** `if ( npc_item.wItemNum == 0 )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L236) **assignment_expression** `npc_item.wItemNum = pITEM->sDrugOp.wPileNum`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L238) **call_expression** `m_DummyCondition.ADDHAVEITEM ( npc_item )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L239) **call_expression** `UpdateItem()`


### CPageCondition::OnBnClickedButtonItemDel — [L245–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L245-L261)

`void CPageCondition::OnBnClickedButtonItemDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L247) **binary_expression** `(int)m_ListItem.GetFirstSelectedItemPosition() - 1`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L247) **call_expression** `m_ListItem.GetFirstSelectedItemPosition()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L247) **cast_expression** `(int)m_ListItem.GetFirstSelectedItemPosition()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L247) **init_declarator** `nIndex = (int)m_ListItem.GetFirstSelectedItemPosition() - 1`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L248) **binary_expression** `nIndex < 0`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L248) **if_statement** `if ( nIndex < 0 )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L248) **return_statement** `return ;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L249) **call_expression** `m_ListItem.GetItemData ( nIndex )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L249) **cast_expression** `(DWORD) m_ListItem.GetItemData ( nIndex )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L249) **init_declarator** `NativeID = (DWORD) m_ListItem.GetItemData ( nIndex )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L251) **assignment_expression** `sID.dwID = NativeID`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L254) **call_expression** `strTemp.Format ( "<string>", sID.wMainID, sID.wSubID )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L256) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L256) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L256) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L256) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L258) **call_expression** `m_DummyCondition.DELHAVEITEM ( NativeID )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L259) **call_expression** `UpdateItem()`


### CPageCondition::OnBnClickedButtonItemDelall — [L263–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L263-L270)

`void CPageCondition::OnBnClickedButtonItemDelall()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L265) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L265) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L265) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L265) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L267) **call_expression** `m_DummyCondition.m_vecHaveItem.clear ()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L268) **call_expression** `UpdateItem()`


### CPageCondition::OnBnClickedButtonItemInsert — [L272–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L272-L294)

`void CPageCondition::OnBnClickedButtonItemInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L274) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEM_MID )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L274) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_ITEM_MID )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L275) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEM_SID )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L275) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_ITEM_SID )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L276) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEM_NUM )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L276) **init_declarator** `wItemNum = GetWin_Num_int( this, IDC_EDIT_ITEM_NUM )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L278) **call_expression** `GLItemMan::GetInstance()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L278) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L278) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L279) **if_statement** `if ( !pITEM )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L279) **unary_expression** `!pITEM`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L281) **call_expression** `MessageBox( "<string>" )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L282) **return_statement** `return;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L286) **assignment_expression** `snpc_item.dwItemID = pITEM->sBasicOp.sNativeID.dwID`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L287) **assignment_expression** `snpc_item.wItemNum = wItemNum`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L289) **binary_expression** `snpc_item.wItemNum == 0`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L289) **if_statement** `if ( snpc_item.wItemNum == 0 )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L290) **assignment_expression** `snpc_item.wItemNum = pITEM->sDrugOp.wPileNum`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L292) **call_expression** `m_DummyCondition.ADDHAVEITEM ( snpc_item )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L293) **call_expression** `UpdateItem()`


### CPageCondition::OnBnClickedButtonSkillAdd — [L296–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L296-L312)

`void CPageCondition::OnBnClickedButtonSkillAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L299) **binary_expression** `dlg.DoModal() == IDOK`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L299) **call_expression** `dlg.DoModal()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L299) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L301) **init_declarator** `sID = dlg.m_SELECTED`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L302) **call_expression** `GLSkillMan::GetInstance()`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L302) **call_expression** `GLSkillMan::GetInstance().GetData( sID )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L302) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sID )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L303) **if_statement** `if ( pSKILL )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L306) **assignment_expression** `sCondition.dwNID = pSKILL->m_sBASIC.sNATIVEID.dwID`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L307) **assignment_expression** `sCondition.wLevel = dlg.m_wSELECTEDLEVEL`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L308) **call_expression** `m_DummyCondition.ADDLEARNSKILL ( sCondition )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L309) **call_expression** `UpdateSkill()`


### CPageCondition::OnBnClickedButtonSkillDel — [L314–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L314-L330)

`void CPageCondition::OnBnClickedButtonSkillDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L316) **call_expression** `m_listSkill.GetCurSel ()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L316) **init_declarator** `nIndex = m_listSkill.GetCurSel ()`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L317) **binary_expression** `nIndex < 0`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L317) **if_statement** `if ( nIndex < 0 )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L317) **return_statement** `return ;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L318) **call_expression** `m_listSkill.GetItemData ( nIndex )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L318) **cast_expression** `(DWORD) m_listSkill.GetItemData ( nIndex )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L318) **init_declarator** `dwNativeID = (DWORD) m_listSkill.GetItemData ( nIndex )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L320) **assignment_expression** `sID.dwID = dwNativeID`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L323) **call_expression** `strTemp.Format ( "<string>", sID.wMainID, sID.wSubID )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L325) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L325) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L325) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L325) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L327) **call_expression** `m_DummyCondition.DELLEARNSKILL ( dwNativeID )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L328) **call_expression** `UpdateSkill()`


### CPageCondition::OnBnClickedButtonSkillDelall — [L332–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L332-L339)

`void CPageCondition::OnBnClickedButtonSkillDelall()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L334) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L334) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L334) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L334) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L336) **call_expression** `m_DummyCondition.m_vecLearnSkill.clear()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L337) **call_expression** `UpdateSkill()`


### CPageCondition::OnBnClickedButtonSkillInsert — [L341–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L341-L365)

`void CPageCondition::OnBnClickedButtonSkillInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L343) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SKILL_MID )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L343) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_SKILL_MID )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L344) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SKILL_SID )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L344) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_SKILL_SID )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L345) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SKILL_LEVEL )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L345) **init_declarator** `wLEVEL = GetWin_Num_int( this, IDC_EDIT_SKILL_LEVEL )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L347) **binary_expression** `wLEVEL < 0`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L347) **binary_expression** `wLEVEL > SKILL::MAX_LEVEL`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L347) **binary_expression** `wLEVEL > SKILL::MAX_LEVEL \|\| wLEVEL < 0`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L347) **if_statement** `if ( wLEVEL > SKILL::MAX_LEVEL \|\| wLEVEL < 0 )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L349) **call_expression** `MessageBox( "<string>" )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L350) **return_statement** `return;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L353) **call_expression** `GLSkillMan::GetInstance()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L353) **call_expression** `GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L353) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L354) **if_statement** `if ( !pSKILL )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L354) **unary_expression** `!pSKILL`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L356) **call_expression** `MessageBox( "<string>" )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L357) **return_statement** `return;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L361) **assignment_expression** `sCondition.dwNID = pSKILL->m_sBASIC.sNATIVEID.dwID`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L362) **assignment_expression** `sCondition.wLevel = wLEVEL`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L363) **call_expression** `m_DummyCondition.ADDLEARNSKILL ( sCondition )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L364) **call_expression** `UpdateSkill()`


### CPageCondition::OnBnClickedButtonDisSkillAdd — [L367–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L367-L380)

`void CPageCondition::OnBnClickedButtonDisSkillAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L370) **binary_expression** `dlg.DoModal() == IDOK`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L370) **call_expression** `dlg.DoModal()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L370) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L372) **init_declarator** `sID = dlg.m_SELECTED`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L373) **call_expression** `GLSkillMan::GetInstance()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L373) **call_expression** `GLSkillMan::GetInstance().GetData( sID )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L373) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sID )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L374) **if_statement** `if ( pSKILL )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L376) **call_expression** `m_DummyCondition.ADDDISSKILL ( pSKILL->m_sBASIC.sNATIVEID.dwID )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L377) **call_expression** `UpdateSkillDis()`


### CPageCondition::OnBnClickedButtonDisSkillDel — [L382–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L382-L399)

`void CPageCondition::OnBnClickedButtonDisSkillDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L384) **call_expression** `m_listDisSkill.GetCurSel ()`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L384) **init_declarator** `nIndex = m_listDisSkill.GetCurSel ()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L385) **binary_expression** `LB_ERR==nIndex`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L385) **if_statement** `if ( LB_ERR==nIndex )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L385) **return_statement** `return;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L387) **call_expression** `m_listDisSkill.GetItemData ( nIndex )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L387) **cast_expression** `(DWORD) m_listDisSkill.GetItemData ( nIndex )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L387) **init_declarator** `dwData = (DWORD) m_listDisSkill.GetItemData ( nIndex )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L389) **assignment_expression** `sID.dwID = dwData`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L392) **call_expression** `strTemp.Format ( "<string>", sID.wMainID, sID.wSubID )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L394) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L394) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L394) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L394) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L396) **call_expression** `m_DummyCondition.DELDISSKILL ( dwData )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L397) **call_expression** `UpdateSkillDis()`


### CPageCondition::OnBnClickedButtonDisSkillDellall — [L401–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L401-L408)

`void CPageCondition::OnBnClickedButtonDisSkillDellall()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L403) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L403) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L403) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L403) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L405) **call_expression** `m_DummyCondition.m_vecDisSkill.clear()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L406) **call_expression** `UpdateSkillDis()`


### CPageCondition::OnBnClickedButtonDisSkillInsert — [L410–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L410-L424)

`void CPageCondition::OnBnClickedButtonDisSkillInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L412) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DIS_SKILL_MID )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L412) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_DIS_SKILL_MID )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L413) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DIS_SKILL_SID )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L413) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_DIS_SKILL_SID )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L415) **call_expression** `GLSkillMan::GetInstance()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L415) **call_expression** `GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L415) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L416) **if_statement** `if ( !pSKILL )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L416) **unary_expression** `!pSKILL`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L418) **call_expression** `MessageBox( "<string>" )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L419) **return_statement** `return;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L422) **call_expression** `m_DummyCondition.ADDDISSKILL ( pSKILL->m_sBASIC.sNATIVEID.dwID )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L423) **call_expression** `UpdateSkillDis()`


### CPageCondition::OnBnClickedButtonComquestAdd — [L426–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L426-L439)

`void CPageCondition::OnBnClickedButtonComquestAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L429) **binary_expression** `dlg.DoModal() == IDOK`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L429) **call_expression** `dlg.DoModal()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L429) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L431) **init_declarator** `dwQUEST = dlg.m_SelectedQuest`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L432) **call_expression** `GLQuestMan::GetInstance()`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L432) **call_expression** `GLQuestMan::GetInstance().Find ( dwQUEST )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L432) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwQUEST )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L433) **if_statement** `if ( pQUEST )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L435) **call_expression** `m_DummyCondition.ADDCOMQUEST ( pQUEST->m_sNID.dwID )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L436) **call_expression** `UpdateQuestCom()`


### CPageCondition::OnBnClickedButtonComquestDel — [L441–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L441-L456)

`void CPageCondition::OnBnClickedButtonComquestDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L443) **call_expression** `m_listComQuest.GetCurSel ()`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L443) **init_declarator** `nIndex = m_listComQuest.GetCurSel ()`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L444) **binary_expression** `LB_ERR==nIndex`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L444) **if_statement** `if ( LB_ERR==nIndex )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L444) **return_statement** `return;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L446) **call_expression** `m_listComQuest.GetItemData ( nIndex )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L446) **cast_expression** `(DWORD) m_listComQuest.GetItemData ( nIndex )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L446) **init_declarator** `dwData = (DWORD) m_listComQuest.GetItemData ( nIndex )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L449) **call_expression** `strTemp.Format ( "<string>", dwData )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L451) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L451) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L451) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L451) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L453) **call_expression** `m_DummyCondition.DELCOMQUEST ( dwData )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L454) **call_expression** `UpdateQuestCom()`


### CPageCondition::OnBnClickedButtonComquestDelall — [L458–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L458-L465)

`void CPageCondition::OnBnClickedButtonComquestDelall()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L460) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L460) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L460) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L460) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L462) **call_expression** `m_DummyCondition.m_vecCompleteQuest.clear()`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L463) **call_expression** `UpdateQuestCom()`


### CPageCondition::OnBnClickedButtonComquestInsert — [L467–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L467-L479)

`void CPageCondition::OnBnClickedButtonComquestInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L469) **call_expression** `GetWin_Num_int( this, IDC_EDIT_COMQUEST_ID )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L469) **init_declarator** `dwID = GetWin_Num_int( this, IDC_EDIT_COMQUEST_ID )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L470) **call_expression** `GLQuestMan::GetInstance()`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L470) **call_expression** `GLQuestMan::GetInstance().Find ( dwID )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L470) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwID )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L471) **if_statement** `if ( !pQUEST )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L471) **unary_expression** `!pQUEST`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L473) **call_expression** `MessageBox( "<string>" )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L474) **return_statement** `return;`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L477) **call_expression** `m_DummyCondition.ADDCOMQUEST ( pQUEST->m_sNID.dwID )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L478) **call_expression** `UpdateQuestCom()`


### CPageCondition::OnBnClickedButtonDisQuestAdd — [L481–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L481-L494)

`void CPageCondition::OnBnClickedButtonDisQuestAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L484) **binary_expression** `dlg.DoModal() == IDOK`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L484) **call_expression** `dlg.DoModal()`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L484) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L486) **init_declarator** `dwQUEST = dlg.m_SelectedQuest`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L487) **call_expression** `GLQuestMan::GetInstance()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L487) **call_expression** `GLQuestMan::GetInstance().Find ( dwQUEST )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L487) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwQUEST )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L488) **if_statement** `if ( pQUEST )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L490) **call_expression** `m_DummyCondition.ADDDISQUEST ( pQUEST->m_sNID.dwID )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L491) **call_expression** `UpdateQuestDis()`


### CPageCondition::OnBnClickedButtonDisQuestDel — [L496–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L496-L511)

`void CPageCondition::OnBnClickedButtonDisQuestDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L498) **call_expression** `m_listDisQuest.GetCurSel ()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L498) **init_declarator** `nIndex = m_listDisQuest.GetCurSel ()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L499) **binary_expression** `LB_ERR==nIndex`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L499) **if_statement** `if ( LB_ERR==nIndex )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L499) **return_statement** `return;`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L501) **call_expression** `m_listDisQuest.GetItemData ( nIndex )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L501) **cast_expression** `(DWORD) m_listDisQuest.GetItemData ( nIndex )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L501) **init_declarator** `dwData = (DWORD) m_listDisQuest.GetItemData ( nIndex )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L504) **call_expression** `strTemp.Format ( "<string>", dwData )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L506) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L506) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L506) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L506) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L508) **call_expression** `m_DummyCondition.DELDISQUEST ( dwData )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L509) **call_expression** `UpdateQuestDis()`


### CPageCondition::OnBnClickedButtonDisQuestDelall — [L513–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L513-L520)

`void CPageCondition::OnBnClickedButtonDisQuestDelall()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L515) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L515) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L515) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L515) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L517) **call_expression** `m_DummyCondition.m_vecDisQuest.clear()`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L518) **call_expression** `UpdateQuestDis()`


### CPageCondition::OnBnClickedButtonDisQuestInsert — [L522–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L522-L534)

`void CPageCondition::OnBnClickedButtonDisQuestInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L524) **call_expression** `GetWin_Num_int( this, IDC_EDIT_DIS_QUEST_ID )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L524) **init_declarator** `dwID = GetWin_Num_int( this, IDC_EDIT_DIS_QUEST_ID )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L525) **call_expression** `GLQuestMan::GetInstance()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L525) **call_expression** `GLQuestMan::GetInstance().Find ( dwID )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L525) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwID )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L526) **if_statement** `if ( !pQUEST )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L526) **unary_expression** `!pQUEST`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L528) **call_expression** `MessageBox( "<string>" )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L529) **return_statement** `return;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L532) **call_expression** `m_DummyCondition.ADDDISQUEST ( pQUEST->m_sNID.dwID )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L533) **call_expression** `UpdateQuestDis()`


### CPageCondition::OnBnClickedButtonQuestAdd — [L536–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L536-L550)

`void CPageCondition::OnBnClickedButtonQuestAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L539) **binary_expression** `dlg.DoModal() == IDOK`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L539) **call_expression** `dlg.DoModal()`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L539) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L541) **init_declarator** `dwQUEST = dlg.m_SelectedQuest`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L542) **call_expression** `GLQuestMan::GetInstance()`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L542) **call_expression** `GLQuestMan::GetInstance().Find ( dwQUEST )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L542) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwQUEST )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L543) **if_statement** `if ( pQUEST )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L545) **assignment_expression** `m_DummyCondition.m_dwQUEST_NID = pQUEST->m_sNID.dwID`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L546) **assignment_expression** `m_DummyCondition.m_dwQUEST_STEP = 0`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L547) **call_expression** `UpdateQuestProg()`


### CPageCondition::OnBnClickedButtonQuestDel — [L552–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L552-L562)

`void CPageCondition::OnBnClickedButtonQuestDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L555) **call_expression** `strTemp.Format ( "<string>", m_DummyCondition.m_dwQUEST_NID )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L557) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L557) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L557) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L557) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L559) **call_expression** `m_DummyCondition.RESET_QUEST ()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L560) **call_expression** `UpdateQuestProg()`


### CPageCondition::OnBnClickedButtonQuestInsert — [L564–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L564-L577)

`void CPageCondition::OnBnClickedButtonQuestInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L566) **call_expression** `GetWin_Num_int( this, IDC_EDIT_QUEST_INSERT_ID )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L566) **init_declarator** `dwID = GetWin_Num_int( this, IDC_EDIT_QUEST_INSERT_ID )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L567) **call_expression** `GLQuestMan::GetInstance()`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L567) **call_expression** `GLQuestMan::GetInstance().Find ( dwID )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L567) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwID )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L568) **if_statement** `if ( !pQUEST )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L568) **unary_expression** `!pQUEST`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L570) **call_expression** `MessageBox( "<string>" )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L571) **return_statement** `return;`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L574) **assignment_expression** `m_DummyCondition.m_dwQUEST_NID = pQUEST->m_sNID.dwID`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L575) **assignment_expression** `m_DummyCondition.m_dwQUEST_STEP = 0`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L576) **call_expression** `UpdateQuestProg()`


### CPageCondition::OnBnClickedButtonQuestStep — [L579–585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L579-L585)

`void CPageCondition::OnBnClickedButtonQuestStep()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L581) **call_expression** `m_listQuestStep.GetCurSel ()`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L581) **init_declarator** `nIndex = m_listQuestStep.GetCurSel ()`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L582) **binary_expression** `LB_ERR==nIndex`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L582) **if_statement** `if ( LB_ERR==nIndex )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L582) **return_statement** `return;`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L583) **assignment_expression** `m_DummyCondition.m_dwQUEST_STEP = nIndex`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L584) **call_expression** `UpdateQuestProg()`


### CPageCondition::OnCbnSelchangeComboLevelSign — [L587–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L587-L591)

`void CPageCondition::OnCbnSelchangeComboLevelSign()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L589) **assignment_expression** `m_DummyCondition.m_signLevel = (EM_CONDITIONSIGN) GetWin_Combo_Sel ( this, IDC_COMBO_LEVEL_SIGN )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L589) **call_expression** `GetWin_Combo_Sel ( this, IDC_COMBO_LEVEL_SIGN )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L589) **cast_expression** `(EM_CONDITIONSIGN) GetWin_Combo_Sel ( this, IDC_COMBO_LEVEL_SIGN )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L590) **call_expression** `SetWin_Enable ( this, IDC_EDIT_LEVEL, m_DummyCondition.IsTERM_LEVEL() )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L590) **call_expression** `m_DummyCondition.IsTERM_LEVEL()`


### CPageCondition::OnCbnSelchangeComboElementalSign — [L593–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L593-L597)

`void CPageCondition::OnCbnSelchangeComboElementalSign()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L595) **assignment_expression** `m_DummyCondition.m_signElemental = (EM_CONDITIONSIGN) GetWin_Combo_Sel ( this, IDC_COMBO_ELEMENTAL_SIGN )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L595) **call_expression** `GetWin_Combo_Sel ( this, IDC_COMBO_ELEMENTAL_SIGN )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L595) **cast_expression** `(EM_CONDITIONSIGN) GetWin_Combo_Sel ( this, IDC_COMBO_ELEMENTAL_SIGN )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L596) **call_expression** `SetWin_Enable ( this, IDC_EDIT_ELEMENTAL, m_DummyCondition.IsTERM_ELEMENTAL() )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L596) **call_expression** `m_DummyCondition.IsTERM_ELEMENTAL()`


### CPageCondition::OnCbnSelchangeComboBrightpointSign — [L599–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L599-L603)

`void CPageCondition::OnCbnSelchangeComboBrightpointSign()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L601) **assignment_expression** `m_DummyCondition.m_signActionPoint = (EM_CONDITIONSIGN) GetWin_Combo_Sel ( this, IDC_COMBO_BRIGHTPOINT_SIGN )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L601) **call_expression** `GetWin_Combo_Sel ( this, IDC_COMBO_BRIGHTPOINT_SIGN )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L601) **cast_expression** `(EM_CONDITIONSIGN) GetWin_Combo_Sel ( this, IDC_COMBO_BRIGHTPOINT_SIGN )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L602) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BRIGHTPOINT, m_DummyCondition.IsTERM_ACTIONP() )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L602) **call_expression** `m_DummyCondition.IsTERM_ACTIONP()`


### CPageCondition::OnBnClickedCheckTime — [L605–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L605-L609)

`void CPageCondition::OnBnClickedCheckTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L607) **assignment_expression** `m_DummyCondition.m_bTime = GetWin_Check ( this, IDC_CHECK_TIME )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L607) **call_expression** `GetWin_Check ( this, IDC_CHECK_TIME )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L608) **call_expression** `UpdateTime()`


### CPageCondition::UpdateClass — [L611–632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L611-L632)

`void CPageCondition::UpdateClass( BOOL bMALE, BOOL bFEMALE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L613) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_BRAWLER_M, bMALE )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L614) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_SWORDSMAN_M, bMALE )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L615) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_ARCHER_M, bMALE )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L616) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_SHAMAN_M, bMALE )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L617) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_EXTREME_M, bMALE )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L619) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_ARCHER_F, bFEMALE )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L620) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_SHAMAN_F, bFEMALE )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L621) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_BRAWLER_F, bFEMALE )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L622) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_SWORDSMAN_F, bFEMALE )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L623) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_EXTREME_F, bFEMALE )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L625) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_GUNNER_M, bMALE )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L626) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_GUNNER_F, bFEMALE )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L628) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_ASSASSIN_M, bMALE )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L629) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_ASSASSIN_F, bFEMALE )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L630) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_TRICKER_M, bMALE )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L631) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_TRICKER_F, bFEMALE )`


### CPageCondition::OnBnClickedButtonAllMale — [L634–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L634-L637)

`void CPageCondition::OnBnClickedButtonAllMale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L636) **call_expression** `UpdateClass( TRUE, FALSE )`


### CPageCondition::OnBnClickedButtonAllFemale — [L639–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L639-L642)

`void CPageCondition::OnBnClickedButtonAllFemale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L641) **call_expression** `UpdateClass( FALSE, TRUE )`


### CPageCondition::OnBnClickedButtonAll — [L644–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L644-L647)

`void CPageCondition::OnBnClickedButtonAll()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L646) **call_expression** `UpdateClass( TRUE, TRUE )`


### CPageCondition::OnBnClickedButtonNothing — [L649–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L649-L652)

`void CPageCondition::OnBnClickedButtonNothing()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L651) **call_expression** `UpdateClass( FALSE, FALSE )`


### CPageCondition::OnBnClickedButtonBuffInsert — [L654–679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L654-L679)

`void CPageCondition::OnBnClickedButtonBuffInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L657) **call_expression** `GetWin_Num_int( this, IDC_EDIT_BUFF_MID )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L657) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_BUFF_MID )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L658) **call_expression** `GetWin_Num_int( this, IDC_EDIT_BUFF_SID )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L658) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_BUFF_SID )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L659) **call_expression** `GetWin_Num_int( this, IDC_EDIT_BUFF_LEVEL )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L659) **init_declarator** `wLEVEL = GetWin_Num_int( this, IDC_EDIT_BUFF_LEVEL )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L661) **binary_expression** `wLEVEL < 0`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L661) **binary_expression** `wLEVEL > SKILL::MAX_LEVEL`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L661) **binary_expression** `wLEVEL > SKILL::MAX_LEVEL \|\| wLEVEL < 0`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L661) **if_statement** `if ( wLEVEL > SKILL::MAX_LEVEL \|\| wLEVEL < 0 )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L663) **call_expression** `MessageBox( "<string>" )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L664) **return_statement** `return;`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L667) **call_expression** `GLSkillMan::GetInstance()`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L667) **call_expression** `GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L667) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L668) **if_statement** `if ( !pSKILL )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L668) **unary_expression** `!pSKILL`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L670) **call_expression** `MessageBox( "<string>" )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L671) **return_statement** `return;`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L675) **assignment_expression** `npc_buff.dwID = pSKILL->m_sBASIC.sNATIVEID.dwID`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L676) **assignment_expression** `npc_buff.wLevel = wLEVEL`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L677) **call_expression** `m_DummyCondition.ADDBUFF ( npc_buff )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L678) **call_expression** `UpdateBuff()`


### CPageCondition::OnBnClickedButtonBuffAdd — [L681–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L681-L698)

`void CPageCondition::OnBnClickedButtonBuffAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L685) **binary_expression** `dlg.DoModal() == IDOK`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L685) **call_expression** `dlg.DoModal()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L685) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L687) **init_declarator** `sID = dlg.m_SELECTED`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L688) **call_expression** `GLSkillMan::GetInstance()`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L688) **call_expression** `GLSkillMan::GetInstance().GetData( sID )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L688) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sID )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L689) **if_statement** `if ( pSKILL )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L692) **assignment_expression** `npc_buff.dwID = pSKILL->m_sBASIC.sNATIVEID.dwID`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L693) **assignment_expression** `npc_buff.wLevel = dlg.m_wSELECTEDLEVEL`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L694) **call_expression** `m_DummyCondition.ADDBUFF ( npc_buff )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L695) **call_expression** `UpdateBuff()`


### CPageCondition::OnBnClickedButtonBuffDel — [L700–717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L700-L717)

`void CPageCondition::OnBnClickedButtonBuffDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L703) **call_expression** `m_listBuff.GetCurSel ()`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L703) **init_declarator** `nIndex = m_listBuff.GetCurSel ()`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L704) **binary_expression** `nIndex < 0`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L704) **if_statement** `if ( nIndex < 0 )`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L704) **return_statement** `return ;`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L705) **call_expression** `m_listBuff.GetItemData ( nIndex )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L705) **cast_expression** `(DWORD) m_listBuff.GetItemData ( nIndex )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L705) **init_declarator** `dwNativeID = (DWORD) m_listBuff.GetItemData ( nIndex )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L707) **assignment_expression** `sID.dwID = dwNativeID`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L710) **call_expression** `strTemp.Format ( "<string>", sID.wMainID, sID.wSubID )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L712) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L712) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L712) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L712) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L714) **call_expression** `m_DummyCondition.DELBUFF ( dwNativeID )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L715) **call_expression** `UpdateBuff()`


### CPageCondition::OnBnClickedButtonBuffDelall — [L719–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L719-L726)

`void CPageCondition::OnBnClickedButtonBuffDelall()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L721) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L721) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L721) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L721) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L723) **call_expression** `m_DummyCondition.m_vecBuff.clear()`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L724) **call_expression** `UpdateBuff()`


## Global, member initializer and inline expression evidence
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L19) **call_expression** `IMPLEMENT_DYNAMIC(CPageCondition, CPropertyPage)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L55) **call_expression** `BEGIN_MESSAGE_MAP(CPageCondition, CPropertyPage)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L56) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CANCEL, OnBnClickedButtonCancel)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L57) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_OK, OnBnClickedButtonOk)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L58) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEM_ADD, OnBnClickedButtonItemAdd)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEM_DEL, OnBnClickedButtonItemDel)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEM_DELALL, OnBnClickedButtonItemDelall)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEM_INSERT, OnBnClickedButtonItemInsert)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L62) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SKILL_ADD, OnBnClickedButtonSkillAdd)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L63) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SKILL_DEL, OnBnClickedButtonSkillDel)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SKILL_DELALL, OnBnClickedButtonSkillDelall)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L65) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SKILL_INSERT, OnBnClickedButtonSkillInsert)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L66) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DIS_SKILL_ADD, OnBnClickedButtonDisSkillAdd)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DIS_SKILL_DEL, OnBnClickedButtonDisSkillDel)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L68) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DIS_SKILL_DELLALL, OnBnClickedButtonDisSkillDellall)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L69) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DIS_SKILL_INSERT, OnBnClickedButtonDisSkillInsert)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L70) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_COMQUEST_ADD, OnBnClickedButtonComquestAdd)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L71) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_COMQUEST_DEL, OnBnClickedButtonComquestDel)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L72) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_COMQUEST_DELALL, OnBnClickedButtonComquestDelall)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L73) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_COMQUEST_INSERT, OnBnClickedButtonComquestInsert)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L74) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DIS_QUEST_ADD, OnBnClickedButtonDisQuestAdd)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L75) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DIS_QUEST_DEL, OnBnClickedButtonDisQuestDel)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L76) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DIS_QUEST_DELALL, OnBnClickedButtonDisQuestDelall)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L77) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DIS_QUEST_INSERT, OnBnClickedButtonDisQuestInsert)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L78) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_ADD, OnBnClickedButtonQuestAdd)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L79) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_DEL, OnBnClickedButtonQuestDel)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L80) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_INSERT, OnBnClickedButtonQuestInsert)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L81) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_QUEST_STEP, OnBnClickedButtonQuestStep)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L82) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_LEVEL_SIGN, OnCbnSelchangeComboLevelSign)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L83) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_ELEMENTAL_SIGN, OnCbnSelchangeComboElementalSign)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L84) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_BRIGHTPOINT_SIGN, OnCbnSelchangeComboBrightpointSign)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L85) **call_expression** `ON_BN_CLICKED(IDC_CHECK_TIME, OnBnClickedCheckTime)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L86) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ALL_MALE, OnBnClickedButtonAllMale)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L87) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ALL_FEMALE, OnBnClickedButtonAllFemale)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L88) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ALL, OnBnClickedButtonAll)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L89) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_NOTHING, OnBnClickedButtonNothing)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L90) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BUFF_INSERT, OnBnClickedButtonBuffInsert)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L91) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BUFF_ADD, OnBnClickedButtonBuffAdd)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L92) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BUFF_DEL, OnBnClickedButtonBuffDel)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L93) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BUFF_DELALL, OnBnClickedButtonBuffDelall)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L94) **call_expression** `END_MESSAGE_MAP()`


## Call-name cross-reference candidates
- [`ADDBUFF`](../../symbols/da.md#sym-dac8841e05db1308d34eb310747cc224952f9374): [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L677), [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L694)
- [`ADDCOMQUEST`](../../symbols/02.md#sym-0287f44d427a22fb7e43f9e711452f921f074231): [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L435), [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L477)
- [`ADDDISQUEST`](../../symbols/e3.md#sym-e345d28b47918a4ca379623d16a216642e24a654): [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L490), [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L532)
- [`ADDDISSKILL`](../../symbols/66.md#sym-661e8c119faa91aa5248652fbb0b9f463e7fe39e): [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L376), [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L422)
- [`ADDHAVEITEM`](../../symbols/86.md#sym-86bac652eae7757c8bc261e380a502d45189c5f9): [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L238), [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L292)
- [`ADDLEARNSKILL`](../../symbols/23.md#sym-2335c184d0cf464851bc9110ad1281898bce8c00): [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L308), [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L363)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L55)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L101)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L27)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L51)
- [`DELBUFF`](../../symbols/d5.md#sym-d5fb9a8b69f9210fb757c330cc954c796f5d57b7): [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L714)
- [`DELCOMQUEST`](../../symbols/2e.md#sym-2ea6bf1f891bee4df6e2722dca5d517c73be99f6): [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L453)
- [`DELDISQUEST`](../../symbols/cd.md#sym-cd8c6a64095201b7b0491bc1c0839efff3687148): [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L508)
- [`DELDISSKILL`](../../symbols/d3.md#sym-d3c6cdea7f434a47256f64a65b6a38c95c4be77b): [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L396)
- [`DELHAVEITEM`](../../symbols/84.md#sym-845af1b28f81e53bde32f30cf464e821bc4fbf44): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L258)
- [`DELLEARNSKILL`](../../symbols/27.md#sym-2783607da50fb0e30f40d7861d77de7d1655db63): [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L327)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L116)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L130)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L189)
- [`DataUpdate`](../../symbols/03.md#sym-0357c1dd231bd98adee579c26b51047a8b745fd7): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L117), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L190)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L42)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L222), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L225), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L299), [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L370), [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L429), [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L484), [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L539), [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L685)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L94)
- [`EmptyCondition`](../../symbols/ee.md#sym-eef7874f66e1568b761a7f98ed9ce8f14795f63f): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L135)
- [`Find`](../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61): [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L432), [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L470), [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L487), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L525), [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L542), [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L567)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L138), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L254), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L323), [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L392), [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L449), [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L504), [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L555), [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L710)
- [`GetActionNO`](../../symbols/75.md#sym-75a901d587c2796ba9c5055a62ab2d2d9af1d159): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L145), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L204)
- [`GetActionType`](../../symbols/c6.md#sym-c6ced0bd6f084b2dd0e7bb44a907c27df68dc592): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L145), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L204)
- [`GetCheck`](../../symbols/75.md#sym-757158b114efe6c4045d9301989f063f1153579e): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L152), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L179)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L107)
- [`GetCurSel`](../../symbols/85.md#sym-850fd480ab244bf2c02a3ab7e15c7d9db61e87d3): [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L316), [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L384), [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L443), [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L498), [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L581), [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L703)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L302), [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L353), [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L373), [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L415), [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L667), [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L688)
- [`GetFirstSelectedItemPosition`](../../symbols/60.md#sym-6048a3e70019ebd063e32148b813151d1eb3a498): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L247)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L232), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L278), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L302), [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L353), [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L373), [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L415), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L432), [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L470), [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L487), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L525), [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L542), [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L567), [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L667), [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L688)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L232), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L278)
- [`GetItemCount`](../../symbols/34.md#sym-3423b97e0dbcc554d5f46b2fb828d3df853701ef): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L147)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L249), [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L318), [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L387), [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L446), [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L501), [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L705)
- [`GetNeedItem`](../../symbols/4c.md#sym-4c3712358c565898826ec4ff3ea480fe4367ae48): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L213)
- [`GetWin_Check`](../../symbols/dc.md#sym-dc16109b2f34ce07d1a29b3f67a5f15bacc6a3ce): [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L607)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L589), [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L595), [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L601)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L274), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L275), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L276), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L343), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L344), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L345), [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L412), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L413), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L469), [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L524), [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L566), [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L657), [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L658), [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L659)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L19)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L114)
- [`IsTERM_ACTIONP`](../../symbols/24.md#sym-24d50019b13a5d110b15bd462d85cb325e82d334): [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L602)
- [`IsTERM_ELEMENTAL`](../../symbols/28.md#sym-2876d1fab3aee5c4146eb5365a6e6fda1495f41e): [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L596)
- [`IsTERM_LEVEL`](../../symbols/ef.md#sym-efb3d8c55fc15a372dac13b5af42e60d5ef5aeb0): [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L590)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L139), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L158), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L164), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L256), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L265), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L281), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L325), [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L334), [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L349), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L356), [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L394), [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L403), [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L418), [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L451), [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L460), [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L473), [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L506), [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L515), [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L528), [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L557), [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L570), [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L663), [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L670), [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L712), [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageCondition.cpp#L721)
