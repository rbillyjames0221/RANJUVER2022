# RanSource/EditorLevel/PageEditCrow.cpp — part 1

[Back to file index](PageEditCrow.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L5) `EditorLevel.h` — relative-exact: [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L6) `PageEditCrow.h` — relative-exact: [RanSource/EditorLevel/PageEditCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorLevel/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/SheetWithTab.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L9) `EditorLevelView.h` — relative-exact: [RanSource/EditorLevel/EditorLevelView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L10) `GenerateName.h` — relative-exact: [RanSource/EditorLevel/GenerateName.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/GenerateName.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L11) `GLCrowData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L12) `DlgFindCrow.h` — relative-exact: [RanSource/EditorLevel/DlgFindCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindCrow.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L13) `.\pageeditcrow.h` — relative-casefold: [RanSource/EditorLevel/PageEditCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.h)


## Function list
- [L19–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L19-L28) `CPageEditCrow::CPageEditCrow(LOGFONT logfont) : CPropertyPage(CPageEditCrow::IDD) , m_pFont ( NULL ) , m_pGLLand( NULL ) , m_pEdit( NULL )` → [`CPageEditCrow`](../../symbols/fa.md#sym-fa0e3cd4baf072dffef92eaf1c20d9ed21d48878)
- [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L30-L33) `CPageEditCrow::~CPageEditCrow()` → [`~CPageEditCrow`](../../symbols/f0.md#sym-f0ebd5ed9b8e73810403b581bd46c558fd9f27da)
- [L35–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L35-L39) `void CPageEditCrow::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L85–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L85-L116) `BOOL CPageEditCrow::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L118–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L118-L132) `void CPageEditCrow::SetData( GLLandMan* pLand, GLMobSchedule* pEdit )` → [`SetData`](../../symbols/6a.md#sym-6a82d43ca75ef70c93a1820be4b687a728b8bdbd)
- [L134–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L134-L138) `void CPageEditCrow::ResetData()` → [`ResetData`](../../symbols/aa.md#sym-aa02a6dbeca24f6251b5a755fe8fc600b2882643)
- [L140–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L140-L206) `void CPageEditCrow::InitUI( BOOL bENABLE )` → [`InitUI`](../../symbols/c3.md#sym-c36d32e7a45a675fb873985cd74a17395af6c6c1)
- [L208–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L208-L212) `void CPageEditCrow::JumpTo( D3DXVECTOR3 vPos )` → [`JumpTo`](../../symbols/ae.md#sym-ae413c35bdc59364054438a6912ee5b79ef7aee6)
- [L214–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L214-L248) `void CPageEditCrow::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L250–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L250-L356) `BOOL CPageEditCrow::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L358–426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L358-L426) `void CPageEditCrow::ShowActions()` → [`ShowActions`](../../symbols/94.md#sym-94ce52f43b404d2556a9d303f8ae8be4be3ee61a)
- [L428–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L428-L439) `void CPageEditCrow::AdjustAction()` → [`AdjustAction`](../../symbols/66.md#sym-66cd10f2c2a29f21f9efbc843d89bdf4c25b99fa)
- [L441–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L441-L448) `void CPageEditCrow::OnBnClickedButtonSave()` → [`OnBnClickedButtonSave`](../../symbols/db.md#sym-dbae0ed1b541f34592f8728bdb45a565f9018d08)
- [L450–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L450-L454) `void CPageEditCrow::OnBnClickedButtonClose()` → [`OnBnClickedButtonClose`](../../symbols/e5.md#sym-e5e5e5ee131d9b5b8c20c6ddb1f136ef7726fb60)
- [L456–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L456-L471) `void CPageEditCrow::OnBnClickedButtonCheck()` → [`OnBnClickedButtonCheck`](../../symbols/58.md#sym-58d2b0947e49b38404361702d6aa1c0ea450dbaf)
- [L473–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L473-L476) `void CPageEditCrow::OnBnClickedButtonNew()` → [`OnBnClickedButtonNew`](../../symbols/9c.md#sym-9cf0e2e8b3a43931b7f8114f2315c27e21e4e7a4)
- [L478–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L478-L490) `void CPageEditCrow::OnBnClickedButtonCrow()` → [`OnBnClickedButtonCrow`](../../symbols/42.md#sym-424aed23e52443c74d7a0e728a8a400505bac2e0)
- [L492–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L492-L503) `void CPageEditCrow::OnEnChangeEditCrowMid()` → [`OnEnChangeEditCrowMid`](../../symbols/1f.md#sym-1ff82d13f5bb74167056e609d62589d4555f8ca3)
- [L505–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L505-L516) `void CPageEditCrow::OnEnChangeEditCrowSid()` → [`OnEnChangeEditCrowSid`](../../symbols/70.md#sym-703188c090a1761c600090ad4570124d45c5aaf4)
- [L518–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L518-L577) `void CPageEditCrow::OnBnClickedButtonRegnew()` → [`OnBnClickedButtonRegnew`](../../symbols/6a.md#sym-6ac57deb0eaff5113b570d837831dac69c3a2cb5)
- [L579–582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L579-L582) `void CPageEditCrow::OnBnClickedButtonApply()` → [`OnBnClickedButtonApply`](../../symbols/3f.md#sym-3f0412b63937f4d6db536f5a5c9b45b64d9571ed)
- [L584–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L584-L593) `void CPageEditCrow::OnBnClickedButtonBus()` → [`OnBnClickedButtonBus`](../../symbols/a5.md#sym-a50d307e14519573878c0e9f60aa1665b6e9af70)
- [L595–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L595-L617) `void CPageEditCrow::OnBnClickedButtonActionAdd()` → [`OnBnClickedButtonActionAdd`](../../symbols/45.md#sym-4566e8a31f8f71337c0a2d6d5f7c55463f6af448)
- [L619–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L619-L652) `void CPageEditCrow::OnBnClickedButtonActionEdit()` → [`OnBnClickedButtonActionEdit`](../../symbols/87.md#sym-87ae29e707e167603bd51ec70cb175d529ee5bc9)
- [L654–669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L654-L669) `void CPageEditCrow::OnBnClickedButtonActionDel()` → [`OnBnClickedButtonActionDel`](../../symbols/20.md#sym-20a2a049d9ba25b5cbff86b03928df4e3c0b3888)
- [L671–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L671-L685) `void CPageEditCrow::OnNMDblclkList(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkList`](../../symbols/c0.md#sym-c06f502d56e43ad9c1d39ebcd24f465e3e7aa182)
- [L687–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L687-L690) `void CPageEditCrow::OnBnClickedButtonActionClose()` → [`OnBnClickedButtonActionClose`](../../symbols/11.md#sym-112c0457e57e5fc32aba630c14aff69c225e306c)
- [L692–695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L692-L695) `void CPageEditCrow::OnCbnSelchangeComboAction()` → [`OnCbnSelchangeComboAction`](../../symbols/8c.md#sym-8c8cf0c7d3ad65a363a8fbf96dd929d7698f4e95)
- [L697–713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L697-L713) `void CPageEditCrow::OnBnClickedButtonRebuild()` → [`OnBnClickedButtonRebuild`](../../symbols/df.md#sym-df27a7da222e371d0784730f250bba40bb692bc5)
- [L715–721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L715-L721) `void CPageEditCrow::OnBnClickedButtonActionPos()` → [`OnBnClickedButtonActionPos`](../../symbols/a6.md#sym-a6f93df1ecec3a4df2fa07b87a3f263f8df29f1f)
- [L723–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L723-L760) `void CPageEditCrow::OnBnClickedButtonActionSave()` → [`OnBnClickedButtonActionSave`](../../symbols/c2.md#sym-c209b75b161ba7c07e4d03a2ecd54dca3b87728a)
- [L762–770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L762-L770) `void CPageEditCrow::OnEnChangeEditName()` → [`OnEnChangeEditName`](../../symbols/3c.md#sym-3cf68cd52507d9f2f10cf779dcda726d54cdf20f)
- [L772–780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L772-L780) `void CPageEditCrow::OnEnChangeEditCrowName()` → [`OnEnChangeEditCrowName`](../../symbols/9f.md#sym-9ff997cd6bbadfcdfa13c6ec210a488ff73885c3)
- [L782–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L782-L790) `void CPageEditCrow::OnEnChangeEditGentime()` → [`OnEnChangeEditGentime`](../../symbols/34.md#sym-3437a05b0a32ef11f431f5dd880cadf05a96525b)
- [L792–800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L792-L800) `void CPageEditCrow::OnEnChangeEditGenmin()` → [`OnEnChangeEditGenmin`](../../symbols/1e.md#sym-1ecfdccddf3287dafc1bee0d390512ff3f3976a3)
- [L802–810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L802-L810) `void CPageEditCrow::OnEnChangeEditGenhour()` → [`OnEnChangeEditGenhour`](../../symbols/0a.md#sym-0a29be99f17c01b9f88dbf43bf48ec6cde580c0a)
- [L812–815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L812-L815) `void CPageEditCrow::OnBnClickedCheckDayofweek0()` → [`OnBnClickedCheckDayofweek0`](../../symbols/d5.md#sym-d53651f75f1ac205cf51ff7f9cac06f359c6a09e)
- [L817–820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L817-L820) `void CPageEditCrow::OnBnClickedCheckDayofweek1()` → [`OnBnClickedCheckDayofweek1`](../../symbols/16.md#sym-16b613d5666dec7188171d27399cd71a688b203c)
- [L822–825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L822-L825) `void CPageEditCrow::OnBnClickedCheckDayofweek2()` → [`OnBnClickedCheckDayofweek2`](../../symbols/b2.md#sym-b235ac9e8deddbdb7db8c7d690aef574ebcbbcda)
- [L827–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L827-L830) `void CPageEditCrow::OnBnClickedCheckDayofweek3()` → [`OnBnClickedCheckDayofweek3`](../../symbols/a4.md#sym-a4fa30caff1d02978236ab768dd30a13513f58fe)
- [L832–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L832-L835) `void CPageEditCrow::OnBnClickedCheckDayofweek4()` → [`OnBnClickedCheckDayofweek4`](../../symbols/30.md#sym-303de005ff8cb2911550d2ea341045fd9b63916f)
- [L837–840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L837-L840) `void CPageEditCrow::OnBnClickedCheckDayofweek5()` → [`OnBnClickedCheckDayofweek5`](../../symbols/e7.md#sym-e7b92b63da4522c2ea546486f4268851f0192e6e)
- [L842–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L842-L845) `void CPageEditCrow::OnBnClickedCheckDayofweek6()` → [`OnBnClickedCheckDayofweek6`](../../symbols/f8.md#sym-f80235b2b38c290c294d2618825974bcb428bdd3)
- [L847–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L847-L850) `void CPageEditCrow::OnBnClickedCheckGenposRandom()` → [`OnBnClickedCheckGenposRandom`](../../symbols/b5.md#sym-b5964f0c0def38dbf9dd65073d655bbb4bb7a373)
- [L852–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L852-L860) `void CPageEditCrow::OnEnChangeEditGenposNum()` → [`OnEnChangeEditGenposNum`](../../symbols/35.md#sym-35bd36b47a0e3f5392bd1dca5cf11ae75fa149b8)
- [L862–870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L862-L870) `void CPageEditCrow::OnEnChangeEditGenposDistance()` → [`OnEnChangeEditGenposDistance`](../../symbols/ea.md#sym-eaa5186196169745bfc18f29c634ba4022c107ba)
- [L872–875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L872-L875) `void CPageEditCrow::OnBnClickedCheckGroupLeader()` → [`OnBnClickedCheckGroupLeader`](../../symbols/5d.md#sym-5dff24aa151b60f5e82d410f41ce734591f77824)
- [L877–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L877-L885) `void CPageEditCrow::OnEnChangeEditGroupName()` → [`OnEnChangeEditGroupName`](../../symbols/dd.md#sym-ddf1b0a0898bf3653ebbb3db89c0d77ab82a1466)
- [L887–895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L887-L895) `void CPageEditCrow::OnEnChangeEditBus()` → [`OnEnChangeEditBus`](../../symbols/85.md#sym-855ed9d07125be7d646a07fd06bab06e240d4057)
- [L897–905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L897-L905) `void CPageEditCrow::OnEnChangeEditReviveGate()` → [`OnEnChangeEditReviveGate`](../../symbols/ac.md#sym-ace5c6707cd093dd72bbbf10428cfac87b3fbd60)


### CPageEditCrow::CPageEditCrow — [L19–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L19-L28)

`CPageEditCrow::CPageEditCrow(LOGFONT logfont) : CPropertyPage(CPageEditCrow::IDD) , m_pFont ( NULL ) , m_pGLLand( NULL ) , m_pEdit( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L25) **assignment_expression** `m_bDlgInit = FALSE`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L26) **assignment_expression** `m_pFont = new CFont()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L26) **new_expression** `new CFont()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L27) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`


### CPageEditCrow::~CPageEditCrow — [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L30-L33)

`CPageEditCrow::~CPageEditCrow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L32) **call_expression** `SAFE_DELETE ( m_pFont )`


### CPageEditCrow::DoDataExchange — [L35–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L35-L39)

`void CPageEditCrow::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L37) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L38) **call_expression** `DDX_Control(pDX, IDC_LIST, m_List)`


### CPageEditCrow::OnInitDialog — [L85–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L85-L116)

`BOOL CPageEditCrow::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L87) **call_expression** `CPropertyPage::OnInitDialog()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L88) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L89) **assignment_expression** `m_bDlgInit = TRUE`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L95) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L95) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L95) **call_expression** `m_List.GetExtendedStyle()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L95) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L96) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L97) **assignment_expression** `lnWidth = rectCtrl.right - rectCtrl.left`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L97) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L99) **init_declarator** `nColumnCount = 4`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L100) **init_declarator** `* szColumnName1[nColumnCount] = { "<string>", "<string>", "<string>" }`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L101) **init_declarator** `nColumnWidthPercent[nColumnCount] = { 10, 30, 60 }`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L103) **binary_expression** `i < nColumnCount`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L103) **for_statement** `for ( int i = 0; i < nColumnCount; i++ )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L103) **init_declarator** `i = 0`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L103) **update_expression** `i++`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L105) **assignment_expression** `lvColumn.mask = LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L105) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L105) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L105) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L106) **assignment_expression** `lvColumn.fmt = LVCFMT_LEFT`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L107) **assignment_expression** `lvColumn.pszText = szColumnName1[i]`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L108) **assignment_expression** `lvColumn.iSubItem = i`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L109) **assignment_expression** `lvColumn.cx = ( lnWidth*nColumnWidthPercent[i] ) / 100`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L109) **binary_expression** `( lnWidth*nColumnWidthPercent[i] ) / 100`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L109) **binary_expression** `lnWidth*nColumnWidthPercent[i]`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L110) **call_expression** `m_List.InsertColumn (i, &lvColumn )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L113) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_ACTION, COMMENT::MOBACTIONS, EMACTION_SIZE )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L115) **return_statement** `return TRUE;`


### CPageEditCrow::SetData — [L118–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L118-L132)

`void CPageEditCrow::SetData( GLLandMan* pLand, GLMobSchedule* pEdit )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L120) **assignment_expression** `m_pGLLand = pLand`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L121) **assignment_expression** `m_pEdit = pEdit`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L123) **binary_expression** `m_pGLLand && m_pEdit`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L123) **if_statement** `if ( m_pGLLand && m_pEdit )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L125) **call_expression** `InitUI( TRUE )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L126) **call_expression** `DataShow()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L127) **call_expression** `JumpTo( m_pEdit->m_pAffineParts->vTrans )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L128) **if_statement** `if( m_pGLLand )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L129) **call_expression** `InitUI( FALSE )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L130) **call_expression** `CrowNameNew( m_pGLLand )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L130) **call_expression** `CrowNameNew( m_pGLLand ).c_str()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L130) **call_expression** `SetWin_Text( this, IDC_EDIT_NAME, CrowNameNew( m_pGLLand ).c_str() )`


### CPageEditCrow::ResetData — [L134–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L134-L138)

`void CPageEditCrow::ResetData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L136) **assignment_expression** `m_pEdit = NULL`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L137) **assignment_expression** `m_pGLLand = NULL`


### CPageEditCrow::InitUI — [L140–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L140-L206)

`void CPageEditCrow::InitUI( BOOL bENABLE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L142) **call_expression** `SetWin_Enable( this, IDC_BUTTON_REGNEW, !bENABLE )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L142) **unary_expression** `!bENABLE`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L143) **call_expression** `SetWin_Enable( this, IDC_BUTTON_REBUILD, bENABLE )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L144) **call_expression** `SetWin_Enable( this, IDC_BUTTON_APPLY, bENABLE )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L145) **call_expression** `SetWin_Enable( this, IDC_BUTTON_SAVE, bENABLE )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L146) **call_expression** `SetWin_Enable( this, IDC_EDIT_GENTIME, bENABLE )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L147) **call_expression** `SetWin_Enable( this, IDC_EDIT_GENMIN, bENABLE )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L148) **call_expression** `SetWin_Enable( this, IDC_EDIT_GENHOUR, bENABLE )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L149) **call_expression** `SetWin_Enable( this, IDC_CHECK_DAYOFWEEK_0, bENABLE )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L150) **call_expression** `SetWin_Enable( this, IDC_CHECK_DAYOFWEEK_1, bENABLE )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L151) **call_expression** `SetWin_Enable( this, IDC_CHECK_DAYOFWEEK_2, bENABLE )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L152) **call_expression** `SetWin_Enable( this, IDC_CHECK_DAYOFWEEK_3, bENABLE )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L153) **call_expression** `SetWin_Enable( this, IDC_CHECK_DAYOFWEEK_4, bENABLE )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L154) **call_expression** `SetWin_Enable( this, IDC_CHECK_DAYOFWEEK_5, bENABLE )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L155) **call_expression** `SetWin_Enable( this, IDC_CHECK_DAYOFWEEK_6, bENABLE )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L156) **call_expression** `SetWin_Enable( this, IDC_CHECK_GENPOS_RANDOM, bENABLE )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L157) **call_expression** `SetWin_Enable( this, IDC_EDIT_GENPOS_NUM, bENABLE )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L158) **call_expression** `SetWin_Enable( this, IDC_EDIT_GENPOS_DISTANCE, bENABLE )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L159) **call_expression** `SetWin_Enable( this, IDC_CHECK_GROUP_LEADER, bENABLE )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L160) **call_expression** `SetWin_Enable( this, IDC_EDIT_GROUP_NAME, bENABLE )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L161) **call_expression** `SetWin_Enable( this, IDC_BUTTON_BUS, bENABLE )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L162) **call_expression** `SetWin_Enable( this, IDC_EDIT_BUS, bENABLE )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L163) **call_expression** `SetWin_Enable( this, IDC_EDIT_REVIVE_GATE, bENABLE )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L164) **call_expression** `SetWin_Enable( this, IDC_LIST, bENABLE )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L165) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_ADD, bENABLE )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L166) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_EDIT, bENABLE )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L167) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_DEL, bENABLE )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L169) **call_expression** `SetWin_Enable( this, IDC_COMBO_ACTION, bENABLE )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L170) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_X, bENABLE )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L171) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Y, bENABLE )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L172) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Z, bENABLE )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L173) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_TIME, bENABLE )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L174) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_NUM, bENABLE )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L175) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_POS, bENABLE )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L176) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_SAVE, bENABLE )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L177) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_CLOSE, bENABLE )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L180) **call_expression** `SetWin_Text( this, IDC_EDIT_NAME, "<string>" )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L181) **call_expression** `SetWin_Num_int( this, IDC_EDIT_CROW_MID, SNATIVEID::ID_NULL )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L182) **call_expression** `SetWin_Num_int( this, IDC_EDIT_CROW_SID, SNATIVEID::ID_NULL )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L183) **call_expression** `SetWin_Num_float( this, IDC_EDIT_GENTIME, 0.0f )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L184) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GENMIN, 0 )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L185) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GENHOUR, 0 )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L186) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_0, FALSE )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L187) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_1, FALSE )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L188) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_2, FALSE )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L189) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_3, FALSE )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L190) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_4, FALSE )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L191) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_5, FALSE )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L192) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_6, FALSE )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L193) **call_expression** `SetWin_Check( this, IDC_CHECK_GENPOS_RANDOM, FALSE )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L194) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GENPOS_NUM, 0 )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L195) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GENPOS_DISTANCE, 0 )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L196) **call_expression** `SetWin_Check( this, IDC_CHECK_GROUP_LEADER, FALSE )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L197) **call_expression** `SetWin_Text( this, IDC_EDIT_GROUP_NAME, "<string>" )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L198) **call_expression** `SetWin_Text( this, IDC_EDIT_BUS, "<string>" )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L199) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REVIVE_GATE, 0 )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L201) **call_expression** `SetWin_Num_int( this, IDC_EDIT_EX_1, 0 )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L202) **call_expression** `SetWin_Num_int( this, IDC_EDIT_EX_2, 0 )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L203) **call_expression** `SetWin_Num_int( this, IDC_EDIT_EX_3, 0 )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L205) **call_expression** `m_List.DeleteAllItems()`


### CPageEditCrow::JumpTo — [L208–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L208-L212)

`void CPageEditCrow::JumpTo( D3DXVECTOR3 vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L210) **assignment_expression** `vPos.y += 10.0f`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L211) **call_expression** `DxViewPort::GetInstance()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L211) **call_expression** `DxViewPort::GetInstance().CameraJump( vPos )`


### CPageEditCrow::DataShow — [L214–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L214-L248)

`void CPageEditCrow::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L216) **if_statement** `if ( !m_pGLLand )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L216) **return_statement** `return;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L216) **unary_expression** `!m_pGLLand`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L217) **if_statement** `if ( !m_pEdit )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L217) **return_statement** `return;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L217) **unary_expression** `!m_pEdit`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L219) **call_expression** `SetWin_Text( this, IDC_EDIT_NAME, m_pEdit->m_szName )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L220) **call_expression** `SetWin_Num_int( this, IDC_EDIT_CROW_MID, m_pEdit->m_CrowID.wMainID )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L221) **call_expression** `SetWin_Num_int( this, IDC_EDIT_CROW_SID, m_pEdit->m_CrowID.wSubID )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L222) **call_expression** `SetWin_Num_float( this, IDC_EDIT_GENTIME, m_pEdit->m_fReGenTime )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L223) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GENMIN, m_pEdit->m_nRegenMin )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L224) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GENHOUR, m_pEdit->m_nRegenHour )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L225) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_0, m_pEdit->m_bDayOfWeek[0] )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L226) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_1, m_pEdit->m_bDayOfWeek[1] )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L227) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_2, m_pEdit->m_bDayOfWeek[2] )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L228) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_3, m_pEdit->m_bDayOfWeek[3] )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L229) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_4, m_pEdit->m_bDayOfWeek[4] )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L230) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_5, m_pEdit->m_bDayOfWeek[5] )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L231) **call_expression** `SetWin_Check( this, IDC_CHECK_DAYOFWEEK_6, m_pEdit->m_bDayOfWeek[6] )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L232) **call_expression** `SetWin_Check( this, IDC_CHECK_GENPOS_RANDOM, m_pEdit->m_bRendGenPos )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L233) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GENPOS_NUM, m_pEdit->m_wRendGenPosNum )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L234) **call_expression** `SetWin_Num_int( this, IDC_EDIT_GENPOS_DISTANCE, m_pEdit->m_wRendGenPosDist )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L235) **call_expression** `SetWin_Check( this, IDC_CHECK_GROUP_LEADER, m_pEdit->m_bLeaderMonster )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L236) **call_expression** `SetWin_Text( this, IDC_EDIT_GROUP_NAME, m_pEdit->m_strGroupName.c_str() )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L236) **call_expression** `m_pEdit->m_strGroupName.c_str()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L237) **call_expression** `SetWin_Text( this, IDC_EDIT_BUS, m_pEdit->m_strBUSLOCATION.c_str() )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L237) **call_expression** `m_pEdit->m_strBUSLOCATION.c_str()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L238) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REVIVE_GATE, m_pEdit->m_dwPC_REGEN_GATEID )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L240) **call_expression** `SetWin_Num_int( this, IDC_EDIT_EX_1, m_pEdit->m_nExData1 )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L241) **call_expression** `SetWin_Num_int( this, IDC_EDIT_EX_2, m_pEdit->m_nExData2 )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L242) **call_expression** `SetWin_Num_int( this, IDC_EDIT_EX_3, m_pEdit->m_dwExData1 )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L244) **call_expression** `ShowActions()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L246) **call_expression** `CEditorLevelView::GetView()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L246) **call_expression** `CEditorLevelView::GetView()->EditSmatSet( TRUE )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L247) **call_expression** `CEditorLevelView::GetView()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L247) **call_expression** `CEditorLevelView::GetView()->m_DxEditMat.SetAffineMatrix( m_pEdit )`


### CPageEditCrow::DataSave — [L250–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L250-L356)

`BOOL CPageEditCrow::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L252) **if_statement** `if ( !m_pGLLand )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L252) **return_statement** `return FALSE;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L252) **unary_expression** `!m_pGLLand`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L253) **if_statement** `if ( !m_pEdit )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L253) **return_statement** `return FALSE;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L253) **unary_expression** `!m_pEdit`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L255) **call_expression** `GetWin_Text( this, IDC_EDIT_NAME )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L255) **init_declarator** `strNAME = GetWin_Text( this, IDC_EDIT_NAME )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L256) **call_expression** `GetWin_Num_int( this, IDC_EDIT_CROW_MID )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L256) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_CROW_MID )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L257) **call_expression** `GetWin_Num_int( this, IDC_EDIT_CROW_SID )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L257) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_CROW_SID )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L259) **binary_expression** `strNAME.size() <= 0`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L259) **call_expression** `strNAME.size()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L259) **if_statement** `if ( strNAME.size() <= 0 )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L261) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L262) **return_statement** `return FALSE;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L265) **call_expression** `strNAME.c_str()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L265) **call_expression** `strcmp( m_pEdit->m_szName, strNAME.c_str() )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L265) **if_statement** `if ( strcmp( m_pEdit->m_szName, strNAME.c_str() ) )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L267) **call_expression** `CrowNameCheck( m_pGLLand, strNAME.c_str() )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L267) **call_expression** `strNAME.c_str()`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L267) **if_statement** `if ( CrowNameCheck( m_pGLLand, strNAME.c_str() ) )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L269) **call_expression** `CDebugSet::MsgBox( "<string>", strNAME.c_str() )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L269) **call_expression** `strNAME.c_str()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L270) **return_statement** `return FALSE;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L274) **call_expression** `GLCrowDataMan::GetInstance()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L274) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L274) **init_declarator** `pcrow_data = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L275) **if_statement** `if ( !pcrow_data )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L275) **unary_expression** `!pcrow_data`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L277) **call_expression** `CDebugSet::MsgBox( "<string>", wMID, wSID )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L278) **return_statement** `return FALSE;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L281) **call_expression** `StringCchCopy( m_pEdit->m_szName, GLMobSchedule::EM_MAXSZNAME, strNAME.c_str() )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L281) **call_expression** `strNAME.c_str()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L282) **assignment_expression** `m_pEdit->m_CrowID.wMainID = wMID`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L283) **assignment_expression** `m_pEdit->m_CrowID.wSubID = wSID`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L284) **assignment_expression** `m_pEdit->m_fReGenTime = GetWin_Num_float( this, IDC_EDIT_GENTIME )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L284) **call_expression** `GetWin_Num_float( this, IDC_EDIT_GENTIME )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L285) **assignment_expression** `m_pEdit->m_nRegenMin = GetWin_Num_int( this, IDC_EDIT_GENMIN )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L285) **call_expression** `GetWin_Num_int( this, IDC_EDIT_GENMIN )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L286) **assignment_expression** `m_pEdit->m_nRegenHour = GetWin_Num_int( this, IDC_EDIT_GENHOUR )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L286) **call_expression** `GetWin_Num_int( this, IDC_EDIT_GENHOUR )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L287) **assignment_expression** `m_pEdit->m_bDayOfWeek[0] = ( GetWin_Check( this, IDC_CHECK_DAYOFWEEK_0 ) == TRUE )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L287) **binary_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_0 ) == TRUE`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L287) **call_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_0 )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L288) **assignment_expression** `m_pEdit->m_bDayOfWeek[1] = ( GetWin_Check( this, IDC_CHECK_DAYOFWEEK_1 ) == TRUE )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L288) **binary_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_1 ) == TRUE`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L288) **call_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_1 )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L289) **assignment_expression** `m_pEdit->m_bDayOfWeek[2] = ( GetWin_Check( this, IDC_CHECK_DAYOFWEEK_2 ) == TRUE )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L289) **binary_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_2 ) == TRUE`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L289) **call_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_2 )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L290) **assignment_expression** `m_pEdit->m_bDayOfWeek[3] = ( GetWin_Check( this, IDC_CHECK_DAYOFWEEK_3 ) == TRUE )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L290) **binary_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_3 ) == TRUE`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L290) **call_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_3 )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L291) **assignment_expression** `m_pEdit->m_bDayOfWeek[4] = ( GetWin_Check( this, IDC_CHECK_DAYOFWEEK_4 ) == TRUE )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L291) **binary_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_4 ) == TRUE`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L291) **call_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_4 )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L292) **assignment_expression** `m_pEdit->m_bDayOfWeek[5] = ( GetWin_Check( this, IDC_CHECK_DAYOFWEEK_5 ) == TRUE )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L292) **binary_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_5 ) == TRUE`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L292) **call_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_5 )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L293) **assignment_expression** `m_pEdit->m_bDayOfWeek[6] = ( GetWin_Check( this, IDC_CHECK_DAYOFWEEK_6 ) == TRUE )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L293) **binary_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_6 ) == TRUE`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L293) **call_expression** `GetWin_Check( this, IDC_CHECK_DAYOFWEEK_6 )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L294) **assignment_expression** `m_pEdit->m_bRendGenPos = GetWin_Check( this, IDC_CHECK_GENPOS_RANDOM )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L294) **call_expression** `GetWin_Check( this, IDC_CHECK_GENPOS_RANDOM )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L295) **assignment_expression** `m_pEdit->m_wRendGenPosNum = GetWin_Num_int( this, IDC_EDIT_GENPOS_NUM )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L295) **call_expression** `GetWin_Num_int( this, IDC_EDIT_GENPOS_NUM )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L296) **assignment_expression** `m_pEdit->m_wRendGenPosDist = GetWin_Num_int( this, IDC_EDIT_GENPOS_DISTANCE )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L296) **call_expression** `GetWin_Num_int( this, IDC_EDIT_GENPOS_DISTANCE )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L297) **assignment_expression** `m_pEdit->m_bLeaderMonster = GetWin_Check( this, IDC_CHECK_GROUP_LEADER )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L297) **call_expression** `GetWin_Check( this, IDC_CHECK_GROUP_LEADER )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L298) **assignment_expression** `m_pEdit->m_strGroupName = GetWin_Text( this, IDC_EDIT_GROUP_NAME ).GetString()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L298) **call_expression** `GetWin_Text( this, IDC_EDIT_GROUP_NAME )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L298) **call_expression** `GetWin_Text( this, IDC_EDIT_GROUP_NAME ).GetString()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L299) **assignment_expression** `m_pEdit->m_strBUSLOCATION = GetWin_Text( this, IDC_EDIT_BUS ).GetString()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L299) **call_expression** `GetWin_Text( this, IDC_EDIT_BUS )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L299) **call_expression** `GetWin_Text( this, IDC_EDIT_BUS ).GetString()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L300) **assignment_expression** `m_pEdit->m_dwPC_REGEN_GATEID = GetWin_Num_int( this, IDC_EDIT_REVIVE_GATE )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L300) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REVIVE_GATE )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L302) **assignment_expression** `m_pEdit->m_nExData1 = GetWin_Num_int( this, IDC_EDIT_EX_1 )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L302) **call_expression** `GetWin_Num_int( this, IDC_EDIT_EX_1 )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L303) **assignment_expression** `m_pEdit->m_nExData2 = GetWin_Num_int( this, IDC_EDIT_EX_2 )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L303) **call_expression** `GetWin_Num_int( this, IDC_EDIT_EX_2 )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L304) **assignment_expression** `m_pEdit->m_dwExData1 = GetWin_Num_int( this, IDC_EDIT_EX_3 )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L304) **call_expression** `GetWin_Num_int( this, IDC_EDIT_EX_3 )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L306) **if_statement** `if ( m_pEdit->m_bRendGenPos )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L307) **call_expression** `m_pEdit->GenerateRendGenPos( m_pGLLand->GetNavi() )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L307) **call_expression** `m_pGLLand->GetNavi()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L309) **call_expression** `m_pEdit->m_vectorRendGenPos.clear()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L312) **binary_expression** `pcrow_data->m_emCrow == CROW_MOB`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L312) **if_statement** `if ( pcrow_data->m_emCrow == CROW_MOB )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L314) **binary_expression** `m_pEdit->m_fReGenTime < 20.0f`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L314) **if_statement** `if ( m_pEdit->m_fReGenTime < 20.0f )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L316) **assignment_expression** `m_pEdit->m_fReGenTime = 20.0f`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L317) **call_expression** `CDebugSet::MsgBoxAfx( "<string>", m_pEdit->m_fReGenTime )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L322) **binary_expression** `m_pEdit->m_fReGenTime < 4.0f`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L322) **if_statement** `if ( m_pEdit->m_fReGenTime < 4.0f )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L324) **assignment_expression** `m_pEdit->m_fReGenTime = 4.0f`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L325) **call_expression** `CDebugSet::MsgBoxAfx( "<string>", m_pEdit->m_fReGenTime )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L329) **if_statement** `if ( m_pEdit->m_bLeaderMonster )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L331) **binary_expression** `m_pEdit->m_strGroupName.size() <= 0`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L331) **call_expression** `m_pEdit->m_strGroupName.size()`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L331) **if_statement** `if ( m_pEdit->m_strGroupName.size() <= 0 )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L333) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L334) **return_statement** `return FALSE;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L338) **binary_expression** `m_pEdit->m_strGroupName.size() > 0`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L338) **call_expression** `m_pEdit->m_strGroupName.size()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L338) **if_statement** `if ( m_pEdit->m_strGroupName.size() > 0 )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L340) **call_expression** `m_pEdit->m_strGroupName.c_str()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L340) **init_declarator** `strGROUP = m_pEdit->m_strGroupName.c_str()`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L341) **init_declarator** `dwGLOBALID = m_pEdit->m_dwGlobID`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L343) **call_expression** `m_pGLLand->IS_GROUPMEMBER( strGROUP.c_str(), dwGLOBALID )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L343) **call_expression** `strGROUP.c_str()`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L343) **init_declarator** `bMEMBER = m_pGLLand->IS_GROUPMEMBER( strGROUP.c_str(), dwGLOBALID )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L344) **if_statement** `if ( !bMEMBER )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L344) **unary_expression** `!bMEMBER`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L346) **call_expression** `m_pGLLand->ADD_GROUPMEMBER( strGROUP.c_str(), dwGLOBALID )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L346) **call_expression** `strGROUP.c_str()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L348) **if_statement** `if( m_pEdit->m_bLeaderMonster )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L349) **call_expression** `m_pGLLand->ADD_GROUPLEADER( strGROUP.c_str(), dwGLOBALID )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L349) **call_expression** `strGROUP.c_str()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L353) **call_expression** `m_pGLLand->DropOutCrow( m_pEdit->m_dwGlobID )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L355) **return_statement** `return TRUE;`


### CPageEditCrow::ShowActions — [L358–426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L358-L426)

`void CPageEditCrow::ShowActions()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L360) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L360) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L360) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L362) **call_expression** `m_List.DeleteAllItems()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L364) **if_statement** `if ( !m_pGLLand )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L364) **return_statement** `return;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L364) **unary_expression** `!m_pGLLand`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L365) **if_statement** `if ( !m_pEdit )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L365) **return_statement** `return;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L365) **unary_expression** `!m_pEdit`
- [L367–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L367-L371) **init_declarator** `strAct[2] = { "<string>", "<string>", }`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L373) **call_expression** `m_List.SetRedraw( FALSE )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L376) **init_declarator** `* pCur = m_pEdit->m_sMobActList.m_pHead`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L377) **assignment_expression** `pCur = pCur->pNext`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L377) **for_statement** `for ( int i = 0; pCur; pCur = pCur->pNext, ++i )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L377) **init_declarator** `i = 0`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L377) **update_expression** `++i`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L379) **call_expression** `sprintf( szTempChar, "<string>", i )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L380) **call_expression** `m_List.InsertItem( i, szTempChar )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L382) **call_expression** `sprintf( szTempChar, "<string>", strAct[pCur->Data.emAction].c_str() )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L382) **call_expression** `strAct[pCur->Data.emAction].c_str()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L383) **call_expression** `m_List.SetItemText( i, 1, szTempChar )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L385) **binary_expression** `pCur->Data.emAction == EMACTION_MOVE`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L385) **if_statement** `if ( pCur->Data.emAction == EMACTION_MOVE )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L387) **call_expression** `sprintf( szTempChar, "<string>", pCur->Data.vPos.x, pCur->Data.vPos.y, pCur->Data.vPos.z )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L388) **call_expression** `m_List.SetItemText( i, 2, szTempChar )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L390) **binary_expression** `pCur->Data.emAction == EMACTION_ACTSTAY`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L390) **if_statement** `if ( pCur->Data.emAction == EMACTION_ACTSTAY )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L392) **call_expression** `sprintf( szTempChar, "<string>", pCur->Data.fLife )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L393) **call_expression** `m_List.SetItemText( i, 2, szTempChar )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L396) **call_expression** `m_List.SetItemData( i, (DWORD_PTR)pCur )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L396) **cast_expression** `(DWORD_PTR)pCur`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L399) **call_expression** `m_List.SetRedraw( TRUE )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L401) **binary_expression** `m_List.GetItemCount() > 0`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L401) **binary_expression** `nSelect == -1`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L401) **binary_expression** `nSelect == -1 && m_List.GetItemCount() > 0`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L401) **call_expression** `m_List.GetItemCount()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L401) **if_statement** `if ( nSelect == -1 && m_List.GetItemCount() > 0 )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L402) **assignment_expression** `nSelect = 0`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L404) **binary_expression** `nSelect != -1`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L404) **if_statement** `if ( nSelect != -1 )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L406) **call_expression** `m_List.EnsureVisible( nSelect, TRUE )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L407) **call_expression** `m_List.SetItemState( nSelect, LVIS_SELECTED, LVIS_SELECTED )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L410) **call_expression** `SetWin_Enable( this, IDC_COMBO_ACTION, FALSE )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L411) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_X, FALSE )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L412) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Y, FALSE )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L413) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Z, FALSE )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L414) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_TIME, FALSE )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L415) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_NUM, FALSE )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L416) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_POS, FALSE )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L417) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_SAVE, FALSE )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L418) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_CLOSE, FALSE )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L420) **call_expression** `SetWin_Combo_Sel( this, IDC_COMBO_ACTION, 0 )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L421) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_X, 0.0f )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L422) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_Y, 0.0f )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L423) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_Z, 0.0f )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L424) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_TIME, 0.0f )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L425) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ACTION_NUM, -1 )`


### CPageEditCrow::AdjustAction — [L428–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L428-L439)

`void CPageEditCrow::AdjustAction()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L430) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_ACTION )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L430) **call_expression** `static_cast<EMMOBACTIONS>( GetWin_Combo_Sel( this, IDC_COMBO_ACTION ) )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L430) **init_declarator** `emACTION = static_cast<EMMOBACTIONS>( GetWin_Combo_Sel( this, IDC_COMBO_ACTION ) )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L431) **binary_expression** `emACTION == EMACTION_MOVE`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L431) **init_declarator** `bMOVE = ( emACTION == EMACTION_MOVE )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L432) **binary_expression** `emACTION == EMACTION_ACTSTAY`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L432) **init_declarator** `bSTAY = ( emACTION == EMACTION_ACTSTAY )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L434) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_X, bMOVE )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L435) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Y, bMOVE )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L436) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Z, bMOVE )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L437) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_TIME, bSTAY )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L438) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_POS, bMOVE )`


### CPageEditCrow::OnBnClickedButtonSave — [L441–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L441-L448)

`void CPageEditCrow::OnBnClickedButtonSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L443) **call_expression** `DataSave()`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L443) **if_statement** `if ( DataSave() )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L445) **if_statement** `if ( m_pSheetTab )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L446) **call_expression** `m_pSheetTab->PageActive( LEVELEDIT_PAGE_CROWLIST )`


### CPageEditCrow::OnBnClickedButtonClose — [L450–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L450-L454)

`void CPageEditCrow::OnBnClickedButtonClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L452) **if_statement** `if ( m_pSheetTab )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L453) **call_expression** `m_pSheetTab->PageActive( LEVELEDIT_PAGE_CROWLIST )`


### CPageEditCrow::OnBnClickedButtonCheck — [L456–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L456-L471)

`void CPageEditCrow::OnBnClickedButtonCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L458) **if_statement** `if ( !m_pGLLand )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L458) **return_statement** `return;`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L458) **unary_expression** `!m_pGLLand`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L459) **if_statement** `if ( !m_pEdit )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L459) **return_statement** `return;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L459) **unary_expression** `!m_pEdit`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L461) **call_expression** `GetWin_Text( this, IDC_EDIT_NAME )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L461) **init_declarator** `strName = GetWin_Text( this, IDC_EDIT_NAME )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L462) **call_expression** `strName.c_str()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L462) **call_expression** `strcmp( m_pEdit->m_szName, strName.c_str() )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L462) **if_statement** `if ( strcmp( m_pEdit->m_szName, strName.c_str() ) )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L464) **call_expression** `CrowNameCheck( m_pGLLand, strName.c_str() )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L464) **call_expression** `strName.c_str()`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L464) **if_statement** `if ( CrowNameCheck( m_pGLLand, strName.c_str() ) )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L466) **call_expression** `CDebugSet::MsgBox( "<string>", strName.c_str() )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L466) **call_expression** `strName.c_str()`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L468) **call_expression** `CDebugSet::MsgBox( "<string>", strName.c_str() )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L468) **call_expression** `strName.c_str()`


### CPageEditCrow::OnBnClickedButtonNew — [L473–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L473-L476)

`void CPageEditCrow::OnBnClickedButtonNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L475) **call_expression** `CrowNameNew( m_pGLLand )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L475) **call_expression** `CrowNameNew( m_pGLLand ).c_str()`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L475) **call_expression** `SetWin_Text( this, IDC_EDIT_NAME, CrowNameNew( m_pGLLand ).c_str() )`


### CPageEditCrow::OnBnClickedButtonCrow — [L478–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L478-L490)

`void CPageEditCrow::OnBnClickedButtonCrow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L480) **init_declarator** `dlg( this )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L481) **binary_expression** `dlg.DoModal() == IDOK`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L481) **call_expression** `dlg.DoModal()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L481) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L483) **call_expression** `GLCrowDataMan::GetInstance()`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L483) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( dlg.m_sSELECTED )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L483) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData( dlg.m_sSELECTED )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L484) **if_statement** `if ( pCROW )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L486) **call_expression** `SetWin_Num_int( this, IDC_EDIT_CROW_MID, pCROW->m_sBasic.sNativeID.wMainID )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L487) **call_expression** `SetWin_Num_int( this, IDC_EDIT_CROW_SID, pCROW->m_sBasic.sNativeID.wSubID )`


### CPageEditCrow::OnEnChangeEditCrowMid — [L492–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L492-L503)

`void CPageEditCrow::OnEnChangeEditCrowMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L494) **call_expression** `GetWin_Num_int( this, IDC_EDIT_CROW_MID )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L494) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_CROW_MID )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L495) **call_expression** `GetWin_Num_int( this, IDC_EDIT_CROW_SID )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L495) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_CROW_SID )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L497) **init_declarator** `strNAME = "<string>"`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L498) **call_expression** `GLCrowDataMan::GetInstance()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L498) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L498) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L499) **if_statement** `if( pCROW )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L500) **assignment_expression** `strNAME = pCROW->GetName()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L500) **call_expression** `pCROW->GetName()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L502) **call_expression** `SetWin_Text( this, IDC_EDIT_CROW_NAME, strNAME.c_str() )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L502) **call_expression** `strNAME.c_str()`


### CPageEditCrow::OnEnChangeEditCrowSid — [L505–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L505-L516)

`void CPageEditCrow::OnEnChangeEditCrowSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L507) **call_expression** `GetWin_Num_int( this, IDC_EDIT_CROW_MID )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L507) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_CROW_MID )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L508) **call_expression** `GetWin_Num_int( this, IDC_EDIT_CROW_SID )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L508) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_CROW_SID )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L510) **init_declarator** `strNAME = "<string>"`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L511) **call_expression** `GLCrowDataMan::GetInstance()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L511) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L511) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L512) **if_statement** `if( pCROW )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L513) **assignment_expression** `strNAME = pCROW->GetName()`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L513) **call_expression** `pCROW->GetName()`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L515) **call_expression** `SetWin_Text( this, IDC_EDIT_CROW_NAME, strNAME.c_str() )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L515) **call_expression** `strNAME.c_str()`


### CPageEditCrow::OnBnClickedButtonRegnew — [L518–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L518-L577)

`void CPageEditCrow::OnBnClickedButtonRegnew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L520) **if_statement** `if( !m_pGLLand )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L520) **return_statement** `return;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L520) **unary_expression** `!m_pGLLand`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L521) **call_expression** `m_pGLLand->GetMobSchMan()`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L521) **if_statement** `if( !m_pGLLand->GetMobSchMan() )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L521) **return_statement** `return;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L521) **unary_expression** `!m_pGLLand->GetMobSchMan()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L523) **call_expression** `CEditorLevelView::GetView()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L523) **init_declarator** `vPOS = CEditorLevelView::GetView()->m_vPos`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L525) **call_expression** `GetWin_Text( this, IDC_EDIT_NAME )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L525) **init_declarator** `strName = GetWin_Text( this, IDC_EDIT_NAME )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L526) **call_expression** `GetWin_Num_int( this, IDC_EDIT_CROW_MID )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L526) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_CROW_MID )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L527) **call_expression** `GetWin_Num_int( this, IDC_EDIT_CROW_SID )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L527) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_CROW_SID )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L529) **binary_expression** `strName.size() <= 0`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L529) **call_expression** `strName.size()`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L529) **if_statement** `if ( strName.size() <= 0 )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L531) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L532) **return_statement** `return;`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L535) **call_expression** `CrowNameCheck( m_pGLLand, strName.c_str() )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L535) **call_expression** `strName.c_str()`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L535) **init_declarator** `bEXIST = CrowNameCheck( m_pGLLand, strName.c_str() )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L536) **if_statement** `if ( bEXIST )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L538) **call_expression** `CDebugSet::MsgBox( "<string>", strName.c_str() )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L538) **call_expression** `strName.c_str()`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L539) **return_statement** `return;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L542) **call_expression** `GLCrowDataMan::GetInstance()`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L542) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L542) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L543) **if_statement** `if ( !pCROW )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L543) **unary_expression** `!pCROW`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L545) **call_expression** `CDebugSet::MsgBox( "<string>", wMID, wSID )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L546) **return_statement** `return;`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L550) **call_expression** `StringCchCopy( sSched.m_szName, GLMobSchedule::EM_MAXSZNAME, strName.c_str() )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L550) **call_expression** `strName.c_str()`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L551) **assignment_expression** `sSched.m_CrowID = pCROW->sNativeID`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L552) **assignment_expression** `sSched.m_pAffineParts->vTrans = vPOS`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L554) **binary_expression** `pCROW->m_emCrow == CROW_MOB`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L554) **if_statement** `if ( pCROW->m_emCrow == CROW_MOB )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L555) **assignment_expression** `sSched.m_fReGenTime = 20.0f`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L557) **assignment_expression** `sSched.m_fReGenTime = 4.0f`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L560) **call_expression** `m_pGLLand->GetMobSchMan()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L560) **call_expression** `m_pGLLand->GetMobSchMan()->AddMobSch( sSched )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L562) **call_expression** `m_pGLLand->GetMobSchMan()`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L562) **call_expression** `m_pGLLand->GetMobSchMan()->FindMobSch( sSched.m_szName )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L562) **init_declarator** `* pSCHED = m_pGLLand->GetMobSchMan()->FindMobSch( sSched.m_szName )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L563) **if_statement** `if ( pSCHED )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L564) **assignment_expression** `m_pEdit = pSCHED->Data`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L566) **binary_expression** `m_pGLLand && m_pEdit`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L566) **if_statement** `if ( m_pGLLand && m_pEdit )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L568) **call_expression** `InitUI( TRUE )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L569) **call_expression** `DataShow()`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L570) **call_expression** `JumpTo( m_pEdit->m_pAffineParts->vTrans )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L574) **call_expression** `m_pGLLand->GetMobSchMan()`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L574) **call_expression** `m_pGLLand->GetMobSchMan()->DelMobSch( sSched.m_szName )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L575) **call_expression** `CDebugSet::MsgBox( "<string>" )`


### CPageEditCrow::OnBnClickedButtonApply — [L579–582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L579-L582)

`void CPageEditCrow::OnBnClickedButtonApply()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L581) **call_expression** `DataSave()`


### CPageEditCrow::OnBnClickedButtonBus — [L584–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L584-L593)

`void CPageEditCrow::OnBnClickedButtonBus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L586) **init_declarator** `szFilter = "<string>"`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L587) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L587) **init_declarator** `dlg ( TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L588) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L588) **call_expression** `GLOGIC::GetPath ()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L589) **binary_expression** `dlg.DoModal() == IDOK`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L589) **call_expression** `dlg.DoModal()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L589) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L591) **call_expression** `SetWin_Text( this, IDC_EDIT_BUS, dlg.GetFileName() )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L591) **call_expression** `dlg.GetFileName()`


### CPageEditCrow::OnBnClickedButtonActionAdd — [L595–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L595-L617)

`void CPageEditCrow::OnBnClickedButtonActionAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L597) **call_expression** `SetWin_Enable( this, IDC_COMBO_ACTION, TRUE )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L598) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_X, TRUE )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L599) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Y, TRUE )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L600) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Z, TRUE )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L601) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_TIME, TRUE )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L602) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_NUM, TRUE )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L603) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_POS, TRUE )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L604) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_SAVE, TRUE )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L605) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_CLOSE, TRUE )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L607) **call_expression** `CEditorLevelView::GetView()`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L607) **init_declarator** `vPOS = CEditorLevelView::GetView()->m_vPos`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L609) **call_expression** `SetWin_Combo_Sel( this, IDC_COMBO_ACTION, 0 )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L610) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_X, vPOS.x )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L611) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_Y, vPOS.y )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L612) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_Z, vPOS.z )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L613) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_TIME, 4.0f )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L614) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ACTION_NUM, -1 )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L616) **call_expression** `AdjustAction()`


### CPageEditCrow::OnBnClickedButtonActionEdit — [L619–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L619-L652)

`void CPageEditCrow::OnBnClickedButtonActionEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L621) **if_statement** `if( !m_pGLLand )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L621) **return_statement** `return;`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L621) **unary_expression** `!m_pGLLand`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L622) **if_statement** `if( !m_pEdit )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L622) **return_statement** `return;`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L622) **unary_expression** `!m_pEdit`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L624) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L624) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L624) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L625) **binary_expression** `nSelect == -1`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L625) **if_statement** `if( nSelect == -1 )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L625) **return_statement** `return;`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L627) **call_expression** `m_List.GetItemData( nSelect )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L627) **cast_expression** `(SGLNODE<SMOBACTION>*)m_List.GetItemData( nSelect )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L627) **init_declarator** `* pAction = (SGLNODE<SMOBACTION>*)m_List.GetItemData( nSelect )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L628) **if_statement** `if ( pAction )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L630) **call_expression** `SetWin_Enable( this, IDC_COMBO_ACTION, TRUE )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L631) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_X, TRUE )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L632) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Y, TRUE )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L633) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_Z, TRUE )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L634) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_TIME, TRUE )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L635) **call_expression** `SetWin_Enable( this, IDC_EDIT_ACTION_NUM, TRUE )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L636) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_POS, TRUE )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L637) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_SAVE, TRUE )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L638) **call_expression** `SetWin_Enable( this, IDC_BUTTON_ACTION_CLOSE, TRUE )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L640) **call_expression** `COMMENT::MOBACTIONS[pAction->Data.emAction].c_str()`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L640) **call_expression** `SetWin_Combo_Sel( this, IDC_COMBO_ACTION, COMMENT::MOBACTIONS[pAction->Data.emAction].c_str() )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L641) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_X, pAction->Data.vPos.x )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L642) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_Y, pAction->Data.vPos.y )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L643) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_Z, pAction->Data.vPos.z )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L644) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_TIME, pAction->Data.fLife )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L645) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ACTION_NUM, nSelect )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L647) **call_expression** `AdjustAction()`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L649) **binary_expression** `pAction->Data.emAction == EMACTION_MOVE`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L649) **if_statement** `if ( pAction->Data.emAction == EMACTION_MOVE )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L650) **call_expression** `JumpTo( pAction->Data.vPos )`


### CPageEditCrow::OnBnClickedButtonActionDel — [L654–669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L654-L669)

`void CPageEditCrow::OnBnClickedButtonActionDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L656) **if_statement** `if( !m_pGLLand )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L656) **return_statement** `return;`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L656) **unary_expression** `!m_pGLLand`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L657) **if_statement** `if( !m_pEdit )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L657) **return_statement** `return;`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L657) **unary_expression** `!m_pEdit`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L659) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L659) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L659) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L660) **binary_expression** `nSelect == -1`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L660) **if_statement** `if( nSelect == -1 )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L660) **return_statement** `return;`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L662) **call_expression** `m_List.GetItemData( nSelect )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L662) **cast_expression** `(SGLNODE<SMOBACTION>*)m_List.GetItemData( nSelect )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L662) **init_declarator** `* pAction = (SGLNODE<SMOBACTION>*)m_List.GetItemData( nSelect )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L663) **if_statement** `if ( pAction )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L665) **call_expression** `m_pEdit->m_sMobActList.DELNODE( pAction )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L666) **call_expression** `m_pGLLand->DropOutCrow( m_pEdit->m_dwGlobID )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L667) **call_expression** `ShowActions()`


### CPageEditCrow::OnNMDblclkList — [L671–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L671-L685)

`void CPageEditCrow::OnNMDblclkList(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L673) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L673) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L675) **assignment_expression** `*pResult = 0`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L677) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L677) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L677) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L678) **binary_expression** `nSelect == -1`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L678) **if_statement** `if( nSelect == -1 )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L678) **return_statement** `return;`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L680) **call_expression** `m_List.GetItemData( nSelect )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L680) **cast_expression** `(SGLNODE<SMOBACTION>*)m_List.GetItemData( nSelect )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L680) **init_declarator** `* pAction = (SGLNODE<SMOBACTION>*)m_List.GetItemData( nSelect )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L681) **binary_expression** `pAction && pAction->Data.emAction == EMACTION_MOVE`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L681) **binary_expression** `pAction->Data.emAction == EMACTION_MOVE`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L681) **if_statement** `if ( pAction && pAction->Data.emAction == EMACTION_MOVE )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L683) **call_expression** `JumpTo( pAction->Data.vPos )`


### CPageEditCrow::OnBnClickedButtonActionClose — [L687–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L687-L690)

`void CPageEditCrow::OnBnClickedButtonActionClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L689) **call_expression** `ShowActions()`


### CPageEditCrow::OnCbnSelchangeComboAction — [L692–695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L692-L695)

`void CPageEditCrow::OnCbnSelchangeComboAction()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L694) **call_expression** `AdjustAction()`


### CPageEditCrow::OnBnClickedButtonRebuild — [L697–713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L697-L713)

`void CPageEditCrow::OnBnClickedButtonRebuild()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L699) **if_statement** `if( !m_pGLLand )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L699) **return_statement** `return;`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L699) **unary_expression** `!m_pGLLand`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L700) **if_statement** `if( !m_pEdit )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L700) **return_statement** `return;`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L700) **unary_expression** `!m_pEdit`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L702) **call_expression** `CEditorLevelView::GetView()`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L702) **call_expression** `CEditorLevelView::GetView()->EditSmatSet( FALSE )`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L704) **call_expression** `CEditorLevelView::GetView()`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L704) **init_declarator** `vPOS = CEditorLevelView::GetView()->m_vPos`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L705) **binary_expression** `m_pEdit->m_pAffineParts->vTrans - vPOS`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L705) **init_declarator** `vDis = m_pEdit->m_pAffineParts->vTrans - vPOS`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L706) **assignment_expression** `m_pEdit->m_pAffineParts->vTrans = vPOS`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L707) **call_expression** `m_pEdit->ModifierSchList( &vDis, m_pGLLand->GetNavi() )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L707) **call_expression** `m_pGLLand->GetNavi()`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L708) **call_expression** `m_pEdit->GenerateRendGenPos( m_pGLLand->GetNavi() )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L708) **call_expression** `m_pGLLand->GetNavi()`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L709) **call_expression** `ShowActions()`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L711) **call_expression** `CEditorLevelView::GetView()`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L711) **call_expression** `CEditorLevelView::GetView()->EditSmatSet( TRUE )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L712) **call_expression** `CEditorLevelView::GetView()`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L712) **call_expression** `CEditorLevelView::GetView()->m_DxEditMat.SetAffineMatrix( m_pEdit )`


### CPageEditCrow::OnBnClickedButtonActionPos — [L715–721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L715-L721)

`void CPageEditCrow::OnBnClickedButtonActionPos()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L717) **call_expression** `CEditorLevelView::GetView()`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L717) **init_declarator** `vPOS = CEditorLevelView::GetView()->m_vPos`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L718) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_X, vPOS.x )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L719) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_Y, vPOS.y )`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L720) **call_expression** `SetWin_Num_float( this, IDC_EDIT_ACTION_Z, vPOS.z )`


### CPageEditCrow::OnBnClickedButtonActionSave — [L723–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L723-L760)

`void CPageEditCrow::OnBnClickedButtonActionSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L725) **if_statement** `if( !m_pGLLand )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L725) **return_statement** `return;`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L725) **unary_expression** `!m_pGLLand`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L726) **if_statement** `if( !m_pEdit )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L726) **return_statement** `return;`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L726) **unary_expression** `!m_pEdit`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L727) **call_expression** `m_pGLLand->GetMobSchMan()`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L727) **if_statement** `if( !m_pGLLand->GetMobSchMan() )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L727) **return_statement** `return;`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L727) **unary_expression** `!m_pGLLand->GetMobSchMan()`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L730) **assignment_expression** `sMobAction.emAction = static_cast<EMMOBACTIONS>( GetWin_Combo_Sel( this, IDC_COMBO_ACTION ) )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L730) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_ACTION )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L730) **call_expression** `static_cast<EMMOBACTIONS>( GetWin_Combo_Sel( this, IDC_COMBO_ACTION ) )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L732) **binary_expression** `sMobAction.emAction == EMACTION_ACTSTAY`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L732) **if_statement** `if ( sMobAction.emAction == EMACTION_ACTSTAY )`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L734) **assignment_expression** `sMobAction.fLife = GetWin_Num_float( this, IDC_EDIT_ACTION_TIME )`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L734) **call_expression** `GetWin_Num_float( this, IDC_EDIT_ACTION_TIME )`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L736) **binary_expression** `sMobAction.emAction == EMACTION_MOVE`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L736) **if_statement** `if ( sMobAction.emAction == EMACTION_MOVE )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L738) **assignment_expression** `sMobAction.vPos.x = GetWin_Num_float( this, IDC_EDIT_ACTION_X )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L738) **call_expression** `GetWin_Num_float( this, IDC_EDIT_ACTION_X )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L739) **assignment_expression** `sMobAction.vPos.y = GetWin_Num_float( this, IDC_EDIT_ACTION_Y )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L739) **call_expression** `GetWin_Num_float( this, IDC_EDIT_ACTION_Y )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L740) **assignment_expression** `sMobAction.vPos.z = GetWin_Num_float( this, IDC_EDIT_ACTION_Z )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L740) **call_expression** `GetWin_Num_float( this, IDC_EDIT_ACTION_Z )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L743) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ACTION_NUM )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L743) **init_declarator** `nEDIT = GetWin_Num_int( this, IDC_EDIT_ACTION_NUM )`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L744) **binary_expression** `nEDIT == -1`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L744) **if_statement** `if ( nEDIT == -1 )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L746) **call_expression** `m_pEdit->m_sMobActList.ADDTAIL ( sMobAction )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L747) **call_expression** `m_pGLLand->DropOutCrow( m_pEdit->m_dwGlobID )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L749) **call_expression** `m_List.GetItemData( nEDIT )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L749) **cast_expression** `(SGLNODE<SMOBACTION>*)m_List.GetItemData( nEDIT )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L749) **init_declarator** `* pAction = (SGLNODE<SMOBACTION>*)m_List.GetItemData( nEDIT )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L750) **if_statement** `if ( pAction )`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L752) **assignment_expression** `pAction->Data.emAction = sMobAction.emAction`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L753) **assignment_expression** `pAction->Data.fLife = sMobAction.fLife`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L754) **assignment_expression** `pAction->Data.vPos = sMobAction.vPos`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L755) **call_expression** `m_pGLLand->DropOutCrow( m_pEdit->m_dwGlobID )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L759) **call_expression** `ShowActions()`


### CPageEditCrow::OnEnChangeEditName — [L762–770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L762-L770)

`void CPageEditCrow::OnEnChangeEditName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnEnChangeEditCrowName — [L772–780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L772-L780)

`void CPageEditCrow::OnEnChangeEditCrowName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnEnChangeEditGentime — [L782–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L782-L790)

`void CPageEditCrow::OnEnChangeEditGentime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnEnChangeEditGenmin — [L792–800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L792-L800)

`void CPageEditCrow::OnEnChangeEditGenmin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnEnChangeEditGenhour — [L802–810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L802-L810)

`void CPageEditCrow::OnEnChangeEditGenhour()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnBnClickedCheckDayofweek0 — [L812–815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L812-L815)

`void CPageEditCrow::OnBnClickedCheckDayofweek0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnBnClickedCheckDayofweek1 — [L817–820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L817-L820)

`void CPageEditCrow::OnBnClickedCheckDayofweek1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnBnClickedCheckDayofweek2 — [L822–825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L822-L825)

`void CPageEditCrow::OnBnClickedCheckDayofweek2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnBnClickedCheckDayofweek3 — [L827–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L827-L830)

`void CPageEditCrow::OnBnClickedCheckDayofweek3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnBnClickedCheckDayofweek4 — [L832–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L832-L835)

`void CPageEditCrow::OnBnClickedCheckDayofweek4()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnBnClickedCheckDayofweek5 — [L837–840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L837-L840)

`void CPageEditCrow::OnBnClickedCheckDayofweek5()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnBnClickedCheckDayofweek6 — [L842–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L842-L845)

`void CPageEditCrow::OnBnClickedCheckDayofweek6()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnBnClickedCheckGenposRandom — [L847–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L847-L850)

`void CPageEditCrow::OnBnClickedCheckGenposRandom()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnEnChangeEditGenposNum — [L852–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L852-L860)

`void CPageEditCrow::OnEnChangeEditGenposNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnEnChangeEditGenposDistance — [L862–870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L862-L870)

`void CPageEditCrow::OnEnChangeEditGenposDistance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnBnClickedCheckGroupLeader — [L872–875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L872-L875)

`void CPageEditCrow::OnBnClickedCheckGroupLeader()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnEnChangeEditGroupName — [L877–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L877-L885)

`void CPageEditCrow::OnEnChangeEditGroupName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnEnChangeEditBus — [L887–895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L887-L895)

`void CPageEditCrow::OnEnChangeEditBus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CPageEditCrow::OnEnChangeEditReviveGate — [L897–905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L897-L905)

`void CPageEditCrow::OnEnChangeEditReviveGate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L17) **call_expression** `IMPLEMENT_DYNAMIC(CPageEditCrow, CPropertyPage)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L42) **call_expression** `BEGIN_MESSAGE_MAP(CPageEditCrow, CPropertyPage)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SAVE, OnBnClickedButtonSave)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLOSE, OnBnClickedButtonClose)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CHECK, OnBnClickedButtonCheck)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_NEW, OnBnClickedButtonNew)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CROW, OnBnClickedButtonCrow)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L48) **call_expression** `ON_EN_CHANGE(IDC_EDIT_CROW_MID, OnEnChangeEditCrowMid)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L49) **call_expression** `ON_EN_CHANGE(IDC_EDIT_CROW_SID, OnEnChangeEditCrowSid)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L50) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REGNEW, OnBnClickedButtonRegnew)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY, OnBnClickedButtonApply)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L52) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BUS, OnBnClickedButtonBus)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L53) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ACTION_ADD, OnBnClickedButtonActionAdd)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L54) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ACTION_EDIT, OnBnClickedButtonActionEdit)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L55) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ACTION_DEL, OnBnClickedButtonActionDel)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L56) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_LIST, OnNMDblclkList)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L57) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ACTION_CLOSE, OnBnClickedButtonActionClose)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L58) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_ACTION, OnCbnSelchangeComboAction)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REBUILD, OnBnClickedButtonRebuild)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ACTION_POS, OnBnClickedButtonActionPos)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ACTION_SAVE, OnBnClickedButtonActionSave)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L62) **call_expression** `ON_EN_CHANGE(IDC_EDIT_NAME, OnEnChangeEditName)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L63) **call_expression** `ON_EN_CHANGE(IDC_EDIT_CROW_NAME, OnEnChangeEditCrowName)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L64) **call_expression** `ON_EN_CHANGE(IDC_EDIT_GENTIME, OnEnChangeEditGentime)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L65) **call_expression** `ON_EN_CHANGE(IDC_EDIT_GENMIN, OnEnChangeEditGenmin)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L66) **call_expression** `ON_EN_CHANGE(IDC_EDIT_GENHOUR, OnEnChangeEditGenhour)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_CHECK_DAYOFWEEK_0, OnBnClickedCheckDayofweek0)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L68) **call_expression** `ON_BN_CLICKED(IDC_CHECK_DAYOFWEEK_1, OnBnClickedCheckDayofweek1)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L69) **call_expression** `ON_BN_CLICKED(IDC_CHECK_DAYOFWEEK_2, OnBnClickedCheckDayofweek2)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L70) **call_expression** `ON_BN_CLICKED(IDC_CHECK_DAYOFWEEK_3, OnBnClickedCheckDayofweek3)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L71) **call_expression** `ON_BN_CLICKED(IDC_CHECK_DAYOFWEEK_4, OnBnClickedCheckDayofweek4)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L72) **call_expression** `ON_BN_CLICKED(IDC_CHECK_DAYOFWEEK_5, OnBnClickedCheckDayofweek5)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L73) **call_expression** `ON_BN_CLICKED(IDC_CHECK_DAYOFWEEK_6, OnBnClickedCheckDayofweek6)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L74) **call_expression** `ON_BN_CLICKED(IDC_CHECK_GENPOS_RANDOM, OnBnClickedCheckGenposRandom)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L75) **call_expression** `ON_EN_CHANGE(IDC_EDIT_GENPOS_NUM, OnEnChangeEditGenposNum)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L76) **call_expression** `ON_EN_CHANGE(IDC_EDIT_GENPOS_DISTANCE, OnEnChangeEditGenposDistance)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L77) **call_expression** `ON_BN_CLICKED(IDC_CHECK_GROUP_LEADER, OnBnClickedCheckGroupLeader)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L78) **call_expression** `ON_EN_CHANGE(IDC_EDIT_GROUP_NAME, OnEnChangeEditGroupName)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L79) **call_expression** `ON_EN_CHANGE(IDC_EDIT_BUS, OnEnChangeEditBus)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageEditCrow.cpp#L80) **call_expression** `ON_EN_CHANGE(IDC_EDIT_REVIVE_GATE, OnEnChangeEditReviveGate)`
