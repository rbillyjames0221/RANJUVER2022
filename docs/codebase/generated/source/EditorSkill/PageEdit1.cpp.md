# RanSource/EditorSkill/PageEdit1.cpp

Source: [RanSource/EditorSkill/PageEdit1.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp)

- Encoding: `utf-8-sig`; lines: 388
- Parsed function definitions: 42; syntax errors: 0
- Project membership: [RanSource/EditorSkill/EditorSkill.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkill.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L5) `EditorSkill.h` — relative-exact: [RanSource/EditorSkill/EditorSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkill.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L6) `PageEdit1.h` — relative-exact: [RanSource/EditorSkill/PageEdit1.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkill/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L10) `GLSkill.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L11) `GLStringTable.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLStringTable.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStringTable.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L12) `DxEffcharData.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L13) `TextureManager.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L14) `DlgSkill.h` — relative-exact: [RanSource/EditorSkill/DlgSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/DlgSkill.h)

## Function list
- [L20–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L20-L34) `CPageEdit1::CPageEdit1(LOGFONT logfont) : CPropertyPage(CPageEdit1::IDD), m_pFont ( NULL ), m_nElement(0), m_nLevel(0), m_nIndexImpact(0), m_nIndexSpec(0)` → [`CPageEdit1`](../../symbols/d9.md#sym-d975dabceb647af912375cba70f415ad1f0c38ee)
- [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L36-L40) `CPageEdit1::~CPageEdit1()` → [`~CPageEdit1`](../../symbols/01.md#sym-0105ae9d83a54792b0ae107ae04bf22e7b5c3766)
- [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L42-L45) `void CPageEdit1::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L83–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L83-L93) `BOOL CPageEdit1::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L95–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L95-L108) `BOOL CPageEdit1::SkillSet ( PGLSKILL pSKILL )` → [`SkillSet`](../../symbols/49.md#sym-49dfae3ed3862906723060cc7aeac98d6c5a1c61)
- [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L110-L113) `void CPageEdit1::SkillClear()` → [`SkillClear`](../../symbols/19.md#sym-19a6e072efcbf33c6ba588b37161be2dcca285bc)
- [L115–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L115-L130) `void CPageEdit1::OnBnClickedButtonPageNext()` → [`OnBnClickedButtonPageNext`](../../symbols/20.md#sym-206853d39e92b378a880d7227b7596c80a0ac981)
- [L132–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L132-L137) `void CPageEdit1::OnBnClickedButtonPageCancel()` → [`OnBnClickedButtonPageCancel`](../../symbols/cc.md#sym-cce765c62709b09a5beaf2f0603d7a9f99505339)
- [L139–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L139-L154) `void CPageEdit1::OnBnClickedButtonPageSave()` → [`OnBnClickedButtonPageSave`](../../symbols/33.md#sym-336f5952aa1acaed56d78a1ccc69914bfaec5d70)
- [L156–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L156-L162) `void CPageEdit1::CheckReqSkill()` → [`CheckReqSkill`](../../symbols/b1.md#sym-b11be43d42153bbf7564dad59e271fae6da80dce)
- [L164–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L164-L170) `void CPageEdit1::ShowAnimationNumber()` → [`ShowAnimationNumber`](../../symbols/60.md#sym-60628a767137a48dde1023619a852e7f85313b5f)
- [L172–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L172-L185) `void CPageEdit1::InitBasicType()` → [`InitBasicType`](../../symbols/0f.md#sym-0f8bff865fb3b085dd1a552bab51d108039c69e9)
- [L187–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L187-L190) `void CPageEdit1::OnCbnSelchangeComboAniMain()` → [`OnCbnSelchangeComboAniMain`](../../symbols/c9.md#sym-c9d2951e8fceda09b1eb525474c766595a2c423b)
- [L192–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L192-L195) `void CPageEdit1::OnCbnSelchangeComboAniSub()` → [`OnCbnSelchangeComboAniSub`](../../symbols/1d.md#sym-1d772861c74e12471445f5f3452ad2bdc29233d2)
- [L197–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L197-L204) `void CPageEdit1::OnBnClickedButtonEffectMinus()` → [`OnBnClickedButtonEffectMinus`](../../symbols/3c.md#sym-3cc2643acf0b01836d9edffe396b5e14c7fc68b0)
- [L206–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L206-L213) `void CPageEdit1::OnBnClickedButtonEffectAdd()` → [`OnBnClickedButtonEffectAdd`](../../symbols/66.md#sym-66039d79157fae3bdc8fad4c23f25541f3916f62)
- [L215–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L215-L218) `void CPageEdit1::OnBnClickedButtonEffTarget1()` → [`OnBnClickedButtonEffTarget1`](../../symbols/8a.md#sym-8a07e6a0fca2058c39ea1766bb787a0e616229a4)
- [L220–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L220-L223) `void CPageEdit1::OnBnClickedButtonEffTarget2()` → [`OnBnClickedButtonEffTarget2`](../../symbols/78.md#sym-78386c6a72a53c8c6866172b38c9c37725ff8d83)
- [L225–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L225-L228) `void CPageEdit1::OnBnClickedButtonEffSelf1()` → [`OnBnClickedButtonEffSelf1`](../../symbols/5d.md#sym-5defa4f246e8195a66c360768d1f2c33e6155730)
- [L230–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L230-L233) `void CPageEdit1::OnBnClickedButtonEffSelf2()` → [`OnBnClickedButtonEffSelf2`](../../symbols/fc.md#sym-fc8ff541d5838196e5d6a370cbc1a4dd66316e33)
- [L235–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L235-L238) `void CPageEdit1::OnBnClickedButtonEffTarg()` → [`OnBnClickedButtonEffTarg`](../../symbols/d0.md#sym-d01ae123c9719c2f4ed72de234c1d0aa6905f48a)
- [L240–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L240-L243) `void CPageEdit1::OnBnClickedButtonEffSelfbody()` → [`OnBnClickedButtonEffSelfbody`](../../symbols/3b.md#sym-3b4b2f511e704907a470148ba6be3bdb399083c7)
- [L245–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L245-L248) `void CPageEdit1::OnBnClickedButtonEffTargetbody1()` → [`OnBnClickedButtonEffTargetbody1`](../../symbols/dd.md#sym-dd5fe2dbdf11d258c5c1e5a5f82f94b77c4956e6)
- [L250–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L250-L253) `void CPageEdit1::OnBnClickedButtonEffTargetbody2()` → [`OnBnClickedButtonEffTargetbody2`](../../symbols/70.md#sym-708261236fb4e38b34b279ba8e080e52e9b3e873)
- [L255–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L255-L258) `void CPageEdit1::OnBnClickedButtonEffHoldout()` → [`OnBnClickedButtonEffHoldout`](../../symbols/4a.md#sym-4a736255bb445ddcd726fd1122c6346065cf1c74)
- [L260–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L260-L262) `void CPageEdit1::OnCbnSelchangeComboEmelement()` → [`OnCbnSelchangeComboEmelement`](../../symbols/b5.md#sym-b59cb0e45725c21623776e61312b4f27639ed538)
- [L264–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L264-L267) `void CPageEdit1::OnCbnSelchangeComboEmtypes()` → [`OnCbnSelchangeComboEmtypes`](../../symbols/3d.md#sym-3d6eb1629be04d650a84d3f3b899db7862807afc)
- [L269–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L269-L277) `void CPageEdit1::Loadegp( int nID )` → [`Loadegp`](../../symbols/2e.md#sym-2e0ed067310c2f1fd4213fa2e4e9cc95d6a3403f)
- [L279–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L279-L287) `void CPageEdit1::Loadeffskin( int nID )` → [`Loadeffskin`](../../symbols/30.md#sym-30879e3acb166f588e578d3c8e45855f8281d2d2)
- [L289–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L289-L297) `void CPageEdit1::Loadtexture( int nID )` → [`Loadtexture`](../../symbols/89.md#sym-89c71eb3c73d6056f7fe6cd3b48377746787baf0)
- [L299–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L299-L302) `void CPageEdit1::OnBnClickedButtonIcon()` → [`OnBnClickedButtonIcon`](../../symbols/d7.md#sym-d79ad70366ba91a57f14c21becc5e8103406c8c4)
- [L304–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L304-L311) `void CPageEdit1::OnBnClickedButtonSklvlMinus()` → [`OnBnClickedButtonSklvlMinus`](../../symbols/64.md#sym-64e4e96c3d549fa92fe87e6908661537cd5b6ddb)
- [L313–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L313-L320) `void CPageEdit1::OnBnClickedButtonSklvlAdd()` → [`OnBnClickedButtonSklvlAdd`](../../symbols/da.md#sym-da9d8fcc37a3684942fa9e0527a0d02b7abee4ac)
- [L322–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L322-L332) `void CPageEdit1::OnBnClickedButtonSkill()` → [`OnBnClickedButtonSkill`](../../symbols/38.md#sym-3800a1f9c9982fe5db86785c9f69651f35b2fe52)
- [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L334-L337) `void CPageEdit1::OnEnChangeEditReqskillMid()` → [`OnEnChangeEditReqskillMid`](../../symbols/ee.md#sym-ee996b763d525563042b066244a021ca69be2c2d)
- [L339–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L339-L342) `void CPageEdit1::OnEnChangeEditReqskillSid()` → [`OnEnChangeEditReqskillSid`](../../symbols/05.md#sym-059c9a617bdeb0fec593ce5968731abc848141a7)
- [L344–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L344-L351) `void CPageEdit1::OnBnClickedButtonImpactMinus()` → [`OnBnClickedButtonImpactMinus`](../../symbols/ea.md#sym-ea3b88571ba3420287cb9903e18d6ebf976d6365)
- [L353–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L353-L360) `void CPageEdit1::OnBnClickedButtonImpactAdd()` → [`OnBnClickedButtonImpactAdd`](../../symbols/86.md#sym-8624278e45f6ba5a8f523beaff033a68ce769dcd)
- [L362–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L362-L369) `void CPageEdit1::OnBnClickedButtonSpecMinus()` → [`OnBnClickedButtonSpecMinus`](../../symbols/b5.md#sym-b579db993027397e70920ff4db3c8840907cbb23)
- [L371–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L371-L378) `void CPageEdit1::OnBnClickedButtonSpecAdd()` → [`OnBnClickedButtonSpecAdd`](../../symbols/49.md#sym-493442d5af3e01ef1351f4e32ca693a23a53ca24)
- [L380–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L380-L383) `void CPageEdit1::OnBnClickedButtonEffTarget3()` → [`OnBnClickedButtonEffTarget3`](../../symbols/e2.md#sym-e291a08b9f165464950e4684c10f928827989695)
- [L385–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L385-L388) `void CPageEdit1::OnBnClickedButtonEffSelf3()` → [`OnBnClickedButtonEffSelf3`](../../symbols/eb.md#sym-eb60bc3704d390d414231c05580157eaf81dc66f)

### CPageEdit1::CPageEdit1 — [L20–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L20-L34)

`CPageEdit1::CPageEdit1(LOGFONT logfont) : CPropertyPage(CPageEdit1::IDD), m_pFont ( NULL ), m_nElement(0), m_nLevel(0), m_nIndexImpact(0), m_nIndexSpec(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L28) **assignment_expression** `m_bDlgInit = FALSE`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L29) **assignment_expression** `m_pFont = new CFont()`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L29) **new_expression** `new CFont()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L30) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L32) **assignment_expression** `m_pSkill = NULL`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L33) **assignment_expression** `m_pDummySkill = new GLSKILL`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L33) **new_expression** `new GLSKILL`

### CPageEdit1::~CPageEdit1 — [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L36-L40)

`CPageEdit1::~CPageEdit1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L38) **call_expression** `SAFE_DELETE ( m_pFont )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L39) **call_expression** `SAFE_DELETE ( m_pDummySkill )`

### CPageEdit1::DoDataExchange — [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L42-L45)

`void CPageEdit1::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L44) **call_expression** `CPropertyPage::DoDataExchange(pDX)`

### CPageEdit1::OnInitDialog — [L83–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L83-L93)

`BOOL CPageEdit1::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L85) **call_expression** `CPropertyPage::OnInitDialog()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L86) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L87) **assignment_expression** `m_bDlgInit = TRUE`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L89) **call_expression** `DataDefault()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L90) **call_expression** `DataShow()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L92) **return_statement** `return TRUE;`

### CPageEdit1::SkillSet — [L95–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L95-L108)

`BOOL CPageEdit1::SkillSet ( PGLSKILL pSKILL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L97) **if_statement** `if ( m_pSkill )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L97) **return_statement** `return FALSE;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L98) **assignment_expression** `m_pSkill = pSKILL`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L99) **assignment_expression** `*m_pDummySkill = *m_pSkill`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L101) **if_statement** `if ( m_bDlgInit )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L103) **call_expression** `DataDefault()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L104) **call_expression** `DataShow()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L107) **return_statement** `return TRUE;`

### CPageEdit1::SkillClear — [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L110-L113)

`void CPageEdit1::SkillClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L112) **assignment_expression** `m_pSkill = NULL`

### CPageEdit1::OnBnClickedButtonPageNext — [L115–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L115-L130)

`void CPageEdit1::OnBnClickedButtonPageNext()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L117) **call_expression** `DataSave()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L117) **if_statement** `if ( !DataSave() )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L117) **return_statement** `return;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L117) **unary_expression** `!DataSave()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L119) **assignment_expression** `*m_pSkill = *m_pDummySkill`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L121) **init_declarator** `strNAME = m_pDummySkill->m_sBASIC.szNAME`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L122) **call_expression** `m_pDummySkill->m_sEXT_DATA.strCOMMENTS.c_str()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L122) **init_declarator** `strDESC = m_pDummySkill->m_sEXT_DATA.strCOMMENTS.c_str()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L123) **call_expression** `GetWin_Text(this, IDC_EDIT_NAME2 )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L123) **call_expression** `GetWin_Text(this, IDC_EDIT_NAME2 ).GetString()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L123) **init_declarator** `strNAME_NEW = GetWin_Text(this, IDC_EDIT_NAME2 ).GetString()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L124) **call_expression** `GetWin_Text(this, IDC_EDIT_COMMENT2 )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L124) **call_expression** `GetWin_Text(this, IDC_EDIT_COMMENT2 ).GetString()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L124) **init_declarator** `strDESC_NEW = GetWin_Text(this, IDC_EDIT_COMMENT2 ).GetString()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L125) **call_expression** `GLStringTable::GetInstance()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L125) **call_expression** `GLStringTable::GetInstance().InsertString ( strNAME, strNAME_NEW, GLStringTable::SKILL )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L126) **call_expression** `GLStringTable::GetInstance()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L126) **call_expression** `GLStringTable::GetInstance().InsertString ( strDESC, strDESC_NEW, GLStringTable::SKILL )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L128) **call_expression** `m_pSheetTab->ActivePageEdit2( m_CallPage, m_pSkill )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L129) **assignment_expression** `m_pSkill = NULL`

### CPageEdit1::OnBnClickedButtonPageCancel — [L132–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L132-L137)

`void CPageEdit1::OnBnClickedButtonPageCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L134) **assignment_expression** `m_pSkill = NULL`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L135) **if_statement** `if ( m_pSheetTab )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L136) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`

### CPageEdit1::OnBnClickedButtonPageSave — [L139–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L139-L154)

`void CPageEdit1::OnBnClickedButtonPageSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L141) **call_expression** `DataSave()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L141) **if_statement** `if ( !DataSave() )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L141) **return_statement** `return;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L141) **unary_expression** `!DataSave()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L143) **assignment_expression** `*m_pSkill = *m_pDummySkill`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L145) **init_declarator** `strNAME = m_pDummySkill->m_sBASIC.szNAME`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L146) **call_expression** `m_pDummySkill->m_sEXT_DATA.strCOMMENTS.c_str()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L146) **init_declarator** `strDESC = m_pDummySkill->m_sEXT_DATA.strCOMMENTS.c_str()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L147) **call_expression** `GetWin_Text(this, IDC_EDIT_NAME2 )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L147) **call_expression** `GetWin_Text(this, IDC_EDIT_NAME2 ).GetString()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L147) **init_declarator** `strNAME_NEW = GetWin_Text(this, IDC_EDIT_NAME2 ).GetString()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L148) **call_expression** `GetWin_Text(this, IDC_EDIT_COMMENT2 )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L148) **call_expression** `GetWin_Text(this, IDC_EDIT_COMMENT2 ).GetString()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L148) **init_declarator** `strDESC_NEW = GetWin_Text(this, IDC_EDIT_COMMENT2 ).GetString()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L149) **call_expression** `GLStringTable::GetInstance()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L149) **call_expression** `GLStringTable::GetInstance().InsertString ( strNAME, strNAME_NEW, GLStringTable::SKILL )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L150) **call_expression** `GLStringTable::GetInstance()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L150) **call_expression** `GLStringTable::GetInstance().InsertString ( strDESC, strDESC_NEW, GLStringTable::SKILL )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L152) **assignment_expression** `m_pSkill = NULL`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L153) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`

### CPageEdit1::CheckReqSkill — [L156–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L156-L162)

`void CPageEdit1::CheckReqSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L158) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQSKILL_MID )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L158) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_REQSKILL_MID )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L159) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQSKILL_SID )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L159) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_REQSKILL_SID )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L160) **call_expression** `GLSkillMan::GetInstance()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L160) **call_expression** `GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L160) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L161) **call_expression** `SetWin_Text( this, IDC_EDIT_REQSKILL_NAME, pSKILL? pSKILL->GetName() : "<string>" )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L161) **call_expression** `pSKILL->GetName()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L161) **conditional_expression** `pSKILL? pSKILL->GetName() : "<string>"`

### CPageEdit1::ShowAnimationNumber — [L164–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L164-L170)

`void CPageEdit1::ShowAnimationNumber()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L166) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_ANI_MAIN )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L166) **call_expression** `static_cast<EMANI_MAINTYPE> ( GetWin_Combo_Sel( this, IDC_COMBO_ANI_MAIN ) )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L166) **init_declarator** `emMain = static_cast<EMANI_MAINTYPE> ( GetWin_Combo_Sel( this, IDC_COMBO_ANI_MAIN ) )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L167) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_ANI_SUB )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L167) **call_expression** `static_cast<EMANI_SUBTYPE> ( GetWin_Combo_Sel( this, IDC_COMBO_ANI_SUB ) )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L167) **init_declarator** `emSub = static_cast<EMANI_SUBTYPE> ( GetWin_Combo_Sel( this, IDC_COMBO_ANI_SUB ) )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L168) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ANI_MAIN, emMain )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L169) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ANI_SUB, emSub )`

### CPageEdit1::InitBasicType — [L172–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L172-L185)

`void CPageEdit1::InitBasicType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L174) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_EMTYPES )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L174) **call_expression** `static_cast<SKILL::EMTYPES> ( GetWin_Combo_Sel( this, IDC_COMBO_EMTYPES ) )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L174) **init_declarator** `emTYPE = static_cast<SKILL::EMTYPES> ( GetWin_Combo_Sel( this, IDC_COMBO_EMTYPES ) )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L176) **binary_expression** `emTYPE == SKILL::EMFOR_CURE`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L176) **init_declarator** `bCURE = ( emTYPE == SKILL::EMFOR_CURE )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L177) **call_expression** `SetWin_Enable ( this, IDC_CHECK_CURE_NUMB, bCURE )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L178) **call_expression** `SetWin_Enable ( this, IDC_CHECK_CURE_STUN, bCURE )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L179) **call_expression** `SetWin_Enable ( this, IDC_CHECK_CURE_STONE, bCURE )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L180) **call_expression** `SetWin_Enable ( this, IDC_CHECK_CURE_BURN, bCURE )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L181) **call_expression** `SetWin_Enable ( this, IDC_CHECK_CURE_FROZEN, bCURE )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L182) **call_expression** `SetWin_Enable ( this, IDC_CHECK_CURE_MAD, bCURE )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L183) **call_expression** `SetWin_Enable ( this, IDC_CHECK_CURE_POISON, bCURE )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L184) **call_expression** `SetWin_Enable ( this, IDC_CHECK_CURE_CURSE, bCURE )`

### CPageEdit1::OnCbnSelchangeComboAniMain — [L187–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L187-L190)

`void CPageEdit1::OnCbnSelchangeComboAniMain()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L189) **call_expression** `ShowAnimationNumber()`

### CPageEdit1::OnCbnSelchangeComboAniSub — [L192–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L192-L195)

`void CPageEdit1::OnCbnSelchangeComboAniSub()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L194) **call_expression** `ShowAnimationNumber()`

### CPageEdit1::OnBnClickedButtonEffectMinus — [L197–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L197-L204)

`void CPageEdit1::OnBnClickedButtonEffectMinus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L199) **call_expression** `EffectsSave()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L200) **update_expression** `m_nElement --`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L201) **binary_expression** `m_nElement <= EMELEMENT_SPIRIT`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L201) **if_statement** `if ( m_nElement <= EMELEMENT_SPIRIT )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L202) **assignment_expression** `m_nElement = 0`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L203) **call_expression** `EffectsShow()`

### CPageEdit1::OnBnClickedButtonEffectAdd — [L206–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L206-L213)

`void CPageEdit1::OnBnClickedButtonEffectAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L208) **call_expression** `EffectsSave()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L209) **update_expression** `m_nElement ++`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L210) **binary_expression** `m_nElement >= EMELEMENT_MAXNUM`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L210) **if_statement** `if ( m_nElement >= EMELEMENT_MAXNUM )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L211) **update_expression** `m_nElement --`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L212) **call_expression** `EffectsShow()`

### CPageEdit1::OnBnClickedButtonEffTarget1 — [L215–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L215-L218)

`void CPageEdit1::OnBnClickedButtonEffTarget1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L217) **call_expression** `Loadegp( IDC_EDIT_EFF_TARGET1 )`

### CPageEdit1::OnBnClickedButtonEffTarget2 — [L220–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L220-L223)

`void CPageEdit1::OnBnClickedButtonEffTarget2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L222) **call_expression** `Loadegp( IDC_EDIT_EFF_TARGET2 )`

### CPageEdit1::OnBnClickedButtonEffSelf1 — [L225–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L225-L228)

`void CPageEdit1::OnBnClickedButtonEffSelf1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L227) **call_expression** `Loadegp( IDC_EDIT_EFF_SELF1 )`

### CPageEdit1::OnBnClickedButtonEffSelf2 — [L230–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L230-L233)

`void CPageEdit1::OnBnClickedButtonEffSelf2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L232) **call_expression** `Loadegp( IDC_EDIT_EFF_SELF2 )`

### CPageEdit1::OnBnClickedButtonEffTarg — [L235–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L235-L238)

`void CPageEdit1::OnBnClickedButtonEffTarg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L237) **call_expression** `Loadegp( IDC_EDIT_EFF_TARG )`

### CPageEdit1::OnBnClickedButtonEffSelfbody — [L240–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L240-L243)

`void CPageEdit1::OnBnClickedButtonEffSelfbody()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L242) **call_expression** `Loadeffskin( IDC_EDIT_EFF_SELFBODY )`

### CPageEdit1::OnBnClickedButtonEffTargetbody1 — [L245–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L245-L248)

`void CPageEdit1::OnBnClickedButtonEffTargetbody1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L247) **call_expression** `Loadeffskin( IDC_EDIT_EFF_TARGETBODY1)`

### CPageEdit1::OnBnClickedButtonEffTargetbody2 — [L250–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L250-L253)

`void CPageEdit1::OnBnClickedButtonEffTargetbody2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L252) **call_expression** `Loadeffskin( IDC_EDIT_EFF_TARGETBODY2 )`

### CPageEdit1::OnBnClickedButtonEffHoldout — [L255–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L255-L258)

`void CPageEdit1::OnBnClickedButtonEffHoldout()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L257) **call_expression** `Loadegp( IDC_EDIT_EFF_HOLDOUT )`

### CPageEdit1::OnCbnSelchangeComboEmelement — [L260–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L260-L262)

`void CPageEdit1::OnCbnSelchangeComboEmelement()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPageEdit1::OnCbnSelchangeComboEmtypes — [L264–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L264-L267)

`void CPageEdit1::OnCbnSelchangeComboEmtypes()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L266) **call_expression** `InitBasicType()`

### CPageEdit1::Loadegp — [L269–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L269-L277)

`void CPageEdit1::Loadegp( int nID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L271) **init_declarator** `szFilter = "<string>"`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L272) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L272) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L273) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L273) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L273) **call_expression** `DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L275) **binary_expression** `dlg.DoModal() == IDOK`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L275) **call_expression** `dlg.DoModal()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L275) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L276) **call_expression** `SetWin_Text ( this, nID, dlg.GetFileName().GetString() )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L276) **call_expression** `dlg.GetFileName()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L276) **call_expression** `dlg.GetFileName().GetString()`

### CPageEdit1::Loadeffskin — [L279–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L279-L287)

`void CPageEdit1::Loadeffskin( int nID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L281) **init_declarator** `szFilter = "<string>"`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L282) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L282) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L283) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffcharDataMan::GetInstance().GetPath ()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L283) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L283) **call_expression** `DxEffcharDataMan::GetInstance().GetPath ()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L285) **binary_expression** `dlg.DoModal() == IDOK`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L285) **call_expression** `dlg.DoModal()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L285) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L286) **call_expression** `SetWin_Text ( this, nID, dlg.GetFileName().GetString() )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L286) **call_expression** `dlg.GetFileName()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L286) **call_expression** `dlg.GetFileName().GetString()`

### CPageEdit1::Loadtexture — [L289–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L289-L297)

`void CPageEdit1::Loadtexture( int nID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L291) **init_declarator** `szFilter = "<string>"`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L292) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L292) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L293) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = TextureManager::GetTexturePath()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L293) **call_expression** `TextureManager::GetTexturePath()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L295) **binary_expression** `dlg.DoModal() == IDOK`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L295) **call_expression** `dlg.DoModal()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L295) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L296) **call_expression** `SetWin_Text ( this, nID, dlg.GetFileName().GetString() )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L296) **call_expression** `dlg.GetFileName()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L296) **call_expression** `dlg.GetFileName().GetString()`

### CPageEdit1::OnBnClickedButtonIcon — [L299–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L299-L302)

`void CPageEdit1::OnBnClickedButtonIcon()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L301) **call_expression** `Loadtexture( IDC_EDIT_ICONFILE )`

### CPageEdit1::OnBnClickedButtonSklvlMinus — [L304–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L304-L311)

`void CPageEdit1::OnBnClickedButtonSklvlMinus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L306) **call_expression** `SkillLearnSave()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L307) **update_expression** `m_nLevel --`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L308) **binary_expression** `m_nLevel <= 0`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L308) **if_statement** `if ( m_nLevel <= 0 )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L309) **assignment_expression** `m_nLevel = 0`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L310) **call_expression** `SkillLearnShow()`

### CPageEdit1::OnBnClickedButtonSklvlAdd — [L313–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L313-L320)

`void CPageEdit1::OnBnClickedButtonSklvlAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L315) **call_expression** `SkillLearnSave()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L316) **update_expression** `m_nLevel ++`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L317) **binary_expression** `m_nLevel >= SKILL::MAX_LEVEL`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L317) **if_statement** `if ( m_nLevel >= SKILL::MAX_LEVEL )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L318) **update_expression** `m_nLevel --`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L319) **call_expression** `SkillLearnShow()`

### CPageEdit1::OnBnClickedButtonSkill — [L322–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L322-L332)

`void CPageEdit1::OnBnClickedButtonSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L325) **binary_expression** `dlg.DoModal() == IDOK`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L325) **call_expression** `dlg.DoModal()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L325) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L327) **init_declarator** `sID = dlg.m_SELECTED`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L328) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQSKILL_MID, sID.wMainID )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L329) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQSKILL_SID, sID.wSubID )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L330) **call_expression** `CheckReqSkill()`

### CPageEdit1::OnEnChangeEditReqskillMid — [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L334-L337)

`void CPageEdit1::OnEnChangeEditReqskillMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L336) **call_expression** `CheckReqSkill()`

### CPageEdit1::OnEnChangeEditReqskillSid — [L339–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L339-L342)

`void CPageEdit1::OnEnChangeEditReqskillSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L341) **call_expression** `CheckReqSkill()`

### CPageEdit1::OnBnClickedButtonImpactMinus — [L344–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L344-L351)

`void CPageEdit1::OnBnClickedButtonImpactMinus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L346) **call_expression** `SaveImpact()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L347) **update_expression** `m_nIndexImpact --`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L348) **binary_expression** `m_nIndexImpact <= 0`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L348) **if_statement** `if ( m_nIndexImpact <= 0 )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L349) **assignment_expression** `m_nIndexImpact = 0`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L350) **call_expression** `ShowImpact()`

### CPageEdit1::OnBnClickedButtonImpactAdd — [L353–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L353-L360)

`void CPageEdit1::OnBnClickedButtonImpactAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L355) **call_expression** `SaveImpact()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L356) **update_expression** `m_nIndexImpact ++`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L357) **binary_expression** `m_nIndexImpact >= SKILL::MAX_IMPACT`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L357) **if_statement** `if ( m_nIndexImpact >= SKILL::MAX_IMPACT )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L358) **update_expression** `m_nIndexImpact--`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L359) **call_expression** `ShowImpact()`

### CPageEdit1::OnBnClickedButtonSpecMinus — [L362–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L362-L369)

`void CPageEdit1::OnBnClickedButtonSpecMinus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L364) **call_expression** `SaveSpec()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L365) **update_expression** `m_nIndexSpec --`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L366) **binary_expression** `m_nIndexSpec <=0`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L366) **if_statement** `if ( m_nIndexSpec <=0 )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L367) **assignment_expression** `m_nIndexSpec = 0`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L368) **call_expression** `ShowSpec()`

### CPageEdit1::OnBnClickedButtonSpecAdd — [L371–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L371-L378)

`void CPageEdit1::OnBnClickedButtonSpecAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L373) **call_expression** `SaveSpec()`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L374) **update_expression** `m_nIndexSpec ++`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L375) **binary_expression** `m_nIndexSpec >= SKILL::MAX_SPEC`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L375) **if_statement** `if ( m_nIndexSpec >= SKILL::MAX_SPEC )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L376) **update_expression** `m_nIndexSpec--`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L377) **call_expression** `ShowSpec()`

### CPageEdit1::OnBnClickedButtonEffTarget3 — [L380–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L380-L383)

`void CPageEdit1::OnBnClickedButtonEffTarget3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L382) **call_expression** `Loadegp( IDC_EDIT_EFF_TARGET3 )`

### CPageEdit1::OnBnClickedButtonEffSelf3 — [L385–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L385-L388)

`void CPageEdit1::OnBnClickedButtonEffSelf3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L387) **call_expression** `Loadegp( IDC_EDIT_EFF_SELF3 )`

## Global, member initializer and inline expression evidence
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L18) **call_expression** `IMPLEMENT_DYNAMIC(CPageEdit1, CPropertyPage)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L48) **call_expression** `BEGIN_MESSAGE_MAP(CPageEdit1, CPropertyPage)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L49) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_NEXT, OnBnClickedButtonPageNext)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L50) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_CANCEL, OnBnClickedButtonPageCancel)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_SAVE, OnBnClickedButtonPageSave)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L52) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_ANI_MAIN, OnCbnSelchangeComboAniMain)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L53) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_ANI_SUB, OnCbnSelchangeComboAniSub)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L54) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFFECT_MINUS, OnBnClickedButtonEffectMinus)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L55) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFFECT_ADD, OnBnClickedButtonEffectAdd)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L56) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_TARGET1, OnBnClickedButtonEffTarget1)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L57) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_TARGET2, OnBnClickedButtonEffTarget2)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L58) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_SELF1, OnBnClickedButtonEffSelf1)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_SELF2, OnBnClickedButtonEffSelf2)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_TARG, OnBnClickedButtonEffTarg)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_SELFBODY, OnBnClickedButtonEffSelfbody)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L62) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_TARGETBODY1, OnBnClickedButtonEffTargetbody1)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L63) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_TARGETBODY2, OnBnClickedButtonEffTargetbody2)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_HOLDOUT, OnBnClickedButtonEffHoldout)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L65) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_EMELEMENT, OnCbnSelchangeComboEmelement)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L66) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_EMTYPES, OnCbnSelchangeComboEmtypes)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ICON, OnBnClickedButtonIcon)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L68) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SKLVL_MINUS,OnBnClickedButtonSklvlMinus)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L69) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SKLVL_ADD, OnBnClickedButtonSklvlAdd)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L70) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SKILL, OnBnClickedButtonSkill)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L71) **call_expression** `ON_EN_CHANGE(IDC_EDIT_REQSKILL_MID, OnEnChangeEditReqskillMid)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L72) **call_expression** `ON_EN_CHANGE(IDC_EDIT_REQSKILL_SID, OnEnChangeEditReqskillSid)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L73) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_IMPACT_MINUS, OnBnClickedButtonImpactMinus)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L74) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_IMPACT_ADD, OnBnClickedButtonImpactAdd)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L75) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SPEC_MINUS, OnBnClickedButtonSpecMinus)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L76) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SPEC_ADD, OnBnClickedButtonSpecAdd)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L77) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_TARGET3, OnBnClickedButtonEffTarget3)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L78) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EFF_SELF3, OnBnClickedButtonEffSelf3)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L79) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ActivePageEdit2`](../../symbols/cf.md#sym-cfdf3ed63b73faaf44465db90b0029316554ba8d): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L128)
- [`ActivePageTree`](../../symbols/b0.md#sym-b0ba7e07cc4f82729e01cb314910576d807c73f1): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L136), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L153)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L48)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L86)
- [`CheckReqSkill`](../../symbols/b1.md#sym-b11be43d42153bbf7564dad59e271fae6da80dce): [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L330), [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L336), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L341)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L30)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L89), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L103)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L117), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L141)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L90), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L104)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L44)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L275), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L285), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L295), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L325)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L79)
- [`EffectsSave`](../../symbols/f7.md#sym-f73c859da925dc052b47138659224c9c8cbdb48e): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L199), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L208)
- [`EffectsShow`](../../symbols/bd.md#sym-bdfd4a37eb450d4e9dfc67e7189e387d86bc0f52): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L203), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L212)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L160)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L276), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L286), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L296)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L125), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L126), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L149), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L150), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L160), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L273), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L283)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L161)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L273), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L283)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L123), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L124), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L147), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L148), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L276), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L286), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L296)
- [`GetTexturePath`](../../symbols/67.md#sym-679d96187398edb2bcb85f722afaab4bbf862735): [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L293)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L166), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L167), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L174)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L158), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L159)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L123), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L124), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L147), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L148)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L18)
- [`InitBasicType`](../../symbols/0f.md#sym-0f8bff865fb3b085dd1a552bab51d108039c69e9): [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L266)
- [`InsertString`](../../symbols/7a.md#sym-7a83b0c5ec172d6ae0564a98d92838300359872f): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L125), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L126), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L149), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L150)
- [`Loadeffskin`](../../symbols/30.md#sym-30879e3acb166f588e578d3c8e45855f8281d2d2): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L242), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L247), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L252)
- [`Loadegp`](../../symbols/2e.md#sym-2e0ed067310c2f1fd4213fa2e4e9cc95d6a3403f): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L217), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L222), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L227), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L232), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L237), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L257), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L382), [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L387)
- [`Loadtexture`](../../symbols/89.md#sym-89c71eb3c73d6056f7fe6cd3b48377746787baf0): [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L301)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L51), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L57), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L58), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L62), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L64), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L70), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L73), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L75), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L76), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L77), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L78)
- [`ON_CBN_SELCHANGE`](../../symbols/f1.md#sym-f1887ad7bfdd53ec3d6bb26ef1ad04b58fe11d4e): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L52), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L53), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L66)
- [`ON_EN_CHANGE`](../../symbols/f7.md#sym-f7be6045c542c88eca9bf9b1642b0cb3aba53e71): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L71), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L72)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L85)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L38), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L39)
- [`SaveImpact`](../../symbols/26.md#sym-26985f4e7599a68b4df82aa85aea29f9d4dbb685): [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L346), [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L355)
- [`SaveSpec`](../../symbols/85.md#sym-85f08ee079d22f8196e23ea8974747af9fdcf6f4): [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L364), [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L373)
- [`SetWin_Enable`](../../symbols/c3.md#sym-c3f612b88cc05254fa28f89d7417287e8ef1f2e7): [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L177), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L178), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L179), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L180), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L181), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L182), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L183), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L184)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L168), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L169), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L328), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L329)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L161), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L276), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L286), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L296)
- [`ShowAnimationNumber`](../../symbols/60.md#sym-60628a767137a48dde1023619a852e7f85313b5f): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L189), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L194)
- [`ShowImpact`](../../symbols/6b.md#sym-6b81b797787c5db342dd42df4a046893aeda598c): [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L350), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L359)
- [`ShowSpec`](../../symbols/ae.md#sym-ae7bbc4c00f928ebd3ef8ce26e58ec09875a7c2c): [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L368), [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L377)
- [`SkillLearnSave`](../../symbols/18.md#sym-189dbca8ca19d478c27243e4a61eaf2a1e3cb1f3): [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L306), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L315)
- [`SkillLearnShow`](../../symbols/84.md#sym-848f8470058315cb307e2eff7c65303828902d48): [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L310), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L319)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L122), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L146)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L166), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L167), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L174)

## Lexical fallback (review macro or parser coverage)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit1.cpp#L42) `void CPageEdit1::DoDataExchange(CDataExchange* pDX)`
