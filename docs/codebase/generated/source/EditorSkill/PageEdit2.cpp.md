# RanSource/EditorSkill/PageEdit2.cpp

Source: [RanSource/EditorSkill/PageEdit2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp)

- Encoding: `utf-8-sig`; lines: 511
- Parsed function definitions: 46; syntax errors: 0
- Project membership: [RanSource/EditorSkill/EditorSkill.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkill.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L5) `EditorSkill.h` — relative-exact: [RanSource/EditorSkill/EditorSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkill.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L6) `PageEdit2.h` — relative-exact: [RanSource/EditorSkill/PageEdit2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkill/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L10) `GLSkill.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L11) `DlgSkill.h` — relative-exact: [RanSource/EditorSkill/DlgSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/DlgSkill.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L13) `DxEffSinglePropGMan.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L14) `DxSkinPieceContainer.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinPieceContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceContainer.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L15) `GLCrowData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L17) `DlgCrow.h` — relative-exact: [RanSource/EditorSkill/DlgCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/DlgCrow.h)

## Function list
- [L23–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L23-L36) `CPageEdit2::CPageEdit2(LOGFONT logfont) : CPropertyPage(CPageEdit2::IDD), m_pFont ( NULL ), m_nLevel(0), m_nIndexImpact(0), m_nIndexSpec(0)` → [`CPageEdit2`](../../symbols/5c.md#sym-5c7b7cee194e430e4e87f80109580b11c012e595)
- [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L38-L42) `CPageEdit2::~CPageEdit2()` → [`~CPageEdit2`](../../symbols/a2.md#sym-a2a156a70f326cca3b430a7cb481a37e7850e926)
- [L44–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L44-L47) `void CPageEdit2::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L87–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L87-L97) `BOOL CPageEdit2::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L99–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L99-L112) `BOOL CPageEdit2::SkillSet ( PGLSKILL pSKILL )` → [`SkillSet`](../../symbols/49.md#sym-49dfae3ed3862906723060cc7aeac98d6c5a1c61)
- [L114–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L114-L117) `void CPageEdit2::SkillClear()` → [`SkillClear`](../../symbols/19.md#sym-19a6e072efcbf33c6ba588b37161be2dcca285bc)
- [L119–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L119-L126) `void CPageEdit2::OnBnClickedButtonPageBack()` → [`OnBnClickedButtonPageBack`](../../symbols/16.md#sym-16a2e40a7eed25c16fdb4aebf18f6a8738dec91d)
- [L128–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L128-L133) `void CPageEdit2::OnBnClickedButtonPageCancel()` → [`OnBnClickedButtonPageCancel`](../../symbols/cc.md#sym-cce765c62709b09a5beaf2f0603d7a9f99505339)
- [L135–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L135-L142) `void CPageEdit2::OnBnClickedButtonPageSave()` → [`OnBnClickedButtonPageSave`](../../symbols/33.md#sym-336f5952aa1acaed56d78a1ccc69914bfaec5d70)
- [L144–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L144-L151) `void CPageEdit2::OnBnClickedButtonLevelMinus()` → [`OnBnClickedButtonLevelMinus`](../../symbols/f9.md#sym-f973f5d89303ab49bb072a97d8c7d0ab6ddeb9a2)
- [L153–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L153-L160) `void CPageEdit2::OnBnClickedButtonLevelAdd()` → [`OnBnClickedButtonLevelAdd`](../../symbols/8a.md#sym-8a0bd5e9c77d5652a41f044742e8acafbe1f4bf8)
- [L162–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L162-L186) `void CPageEdit2::InitStateBlow()` → [`InitStateBlow`](../../symbols/f5.md#sym-f586fbf8778fb42e2d6a38a6a64378a4f4da1c00)
- [L188–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L188-L199) `void CPageEdit2::InitImpact()` → [`InitImpact`](../../symbols/b2.md#sym-b238829a02282018a95a267b3f3c9432f8cf5dad)
- [L201–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L201-L252) `void CPageEdit2::InitSpec()` → [`InitSpec`](../../symbols/99.md#sym-99304c8b378014eebbd38ca4ec89bf007bcf8c36)
- [L254–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L254-L260) `void CPageEdit2::CheckActiveSkill()` → [`CheckActiveSkill`](../../symbols/7b.md#sym-7bc4d3d4fb15a9ebb98cf19675d760e7d772140a)
- [L262–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L262-L272) `void CPageEdit2::OnBnClickedButtonSkill()` → [`OnBnClickedButtonSkill`](../../symbols/38.md#sym-3800a1f9c9982fe5db86785c9f69651f35b2fe52)
- [L274–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L274-L322) `void CPageEdit2::InitSpecialSkill()` → [`InitSpecialSkill`](../../symbols/44.md#sym-449a6714e575882246c24d1bafcea0873e96eab0)
- [L324–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L324-L327) `void CPageEdit2::OnBnClickedButtonSpsEffect()` → [`OnBnClickedButtonSpsEffect`](../../symbols/2b.md#sym-2b95cfd27000fc0d45b2107e822dd77afe2444ce)
- [L329–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L329-L332) `void CPageEdit2::OnBnClickedButtonHeadM()` → [`OnBnClickedButtonHeadM`](../../symbols/16.md#sym-16bb63954b7beab044ac71fef19fce1964ed1387)
- [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L334-L337) `void CPageEdit2::OnBnClickedButtonUpperM()` → [`OnBnClickedButtonUpperM`](../../symbols/b4.md#sym-b40e7d76c63cdef3b30c4de00ec3505e2f96dd11)
- [L339–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L339-L342) `void CPageEdit2::OnBnClickedButtonLowerM()` → [`OnBnClickedButtonLowerM`](../../symbols/5e.md#sym-5e55a195f54f73293aeb7700e0290003f873d376)
- [L344–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L344-L347) `void CPageEdit2::OnBnClickedButtonHandM()` → [`OnBnClickedButtonHandM`](../../symbols/2d.md#sym-2d4e84c514cfb9f2aee23c3a388037072ebcf47b)
- [L349–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L349-L352) `void CPageEdit2::OnBnClickedButtonLhandM()` → [`OnBnClickedButtonLhandM`](../../symbols/08.md#sym-082c229d7127847931bca9fea6199767f23d2fa0)
- [L354–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L354-L357) `void CPageEdit2::OnBnClickedButtonRhandM()` → [`OnBnClickedButtonRhandM`](../../symbols/57.md#sym-57f2ae60e1f88b9f71f8959b0f361d4afa0ace89)
- [L359–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L359-L362) `void CPageEdit2::OnBnClickedButtonFootM()` → [`OnBnClickedButtonFootM`](../../symbols/40.md#sym-40d1d10db86e3e90f6a42b4a59264e3984e8eba2)
- [L364–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L364-L367) `void CPageEdit2::OnBnClickedButtonFaceM()` → [`OnBnClickedButtonFaceM`](../../symbols/2e.md#sym-2e617bbd62a924ca63645ce76f499d42518ae27a)
- [L369–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L369-L372) `void CPageEdit2::OnBnClickedButtonHeadF()` → [`OnBnClickedButtonHeadF`](../../symbols/3b.md#sym-3b31e67aca6f23e5a3310c893c622c88017d6df1)
- [L374–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L374-L377) `void CPageEdit2::OnBnClickedButtonUpperF()` → [`OnBnClickedButtonUpperF`](../../symbols/1e.md#sym-1ed68b9bc0638c248288c45af8284da4ea6e6ceb)
- [L379–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L379-L382) `void CPageEdit2::OnBnClickedButtonLowerF()` → [`OnBnClickedButtonLowerF`](../../symbols/b6.md#sym-b6515ec79273a870d734b3a6bab0e64f1e400c5c)
- [L384–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L384-L387) `void CPageEdit2::OnBnClickedButtonHandF()` → [`OnBnClickedButtonHandF`](../../symbols/4c.md#sym-4c5d94dd87fc44aafdbb426bea5d04fb168f2066)
- [L389–392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L389-L392) `void CPageEdit2::OnBnClickedButtonLhandF()` → [`OnBnClickedButtonLhandF`](../../symbols/ff.md#sym-ff53e53e59b0647a94d9bedd5c279519a85fceff)
- [L394–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L394-L397) `void CPageEdit2::OnBnClickedButtonRhandF()` → [`OnBnClickedButtonRhandF`](../../symbols/0b.md#sym-0bd79109695bb808af8b465d7617f3b314455bbd)
- [L399–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L399-L402) `void CPageEdit2::OnBnClickedButtonFootF()` → [`OnBnClickedButtonFootF`](../../symbols/6d.md#sym-6d5759d0c3240da7c9db2db91c73fa4dd5b81afe)
- [L404–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L404-L407) `void CPageEdit2::OnBnClickedButtonFaceF()` → [`OnBnClickedButtonFaceF`](../../symbols/19.md#sym-19ca50127e2f1082e9f293ecace3dfaa189cdd8f)
- [L409–417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L409-L417) `void CPageEdit2::Loadegp( int nID )` → [`Loadegp`](../../symbols/2e.md#sym-2e0ed067310c2f1fd4213fa2e4e9cc95d6a3403f)
- [L419–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L419-L427) `void CPageEdit2::LoadPiece( int nID )` → [`LoadPiece`](../../symbols/be.md#sym-be42e58443a527dbc568976848c16a3e810595c3)
- [L429–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L429-L432) `void CPageEdit2::OnEnChangeEditAsMid()` → [`OnEnChangeEditAsMid`](../../symbols/bf.md#sym-bfb9056caa164b74a5f3644ea45ee2b5a71bb67a)
- [L434–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L434-L437) `void CPageEdit2::OnEnChangeEditAsSid()` → [`OnEnChangeEditAsSid`](../../symbols/79.md#sym-793592d48f43bb38fae6e578a56e8a868b8a8c99)
- [L439–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L439-L448) `void CPageEdit2::OnBnClickedButtonImpactMinus()` → [`OnBnClickedButtonImpactMinus`](../../symbols/ea.md#sym-ea3b88571ba3420287cb9903e18d6ebf976d6365)
- [L450–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L450-L459) `void CPageEdit2::OnBnClickedButtonImpactAdd()` → [`OnBnClickedButtonImpactAdd`](../../symbols/86.md#sym-8624278e45f6ba5a8f523beaff033a68ce769dcd)
- [L461–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L461-L470) `void CPageEdit2::OnBnClickedButtonSpecMinus()` → [`OnBnClickedButtonSpecMinus`](../../symbols/b5.md#sym-b579db993027397e70920ff4db3c8840907cbb23)
- [L472–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L472-L481) `void CPageEdit2::OnBnClickedButtonSpecAdd2()` → [`OnBnClickedButtonSpecAdd2`](../../symbols/e9.md#sym-e9e605f838c8d2801d4f9852b80075ae802b2e79)
- [L483–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L483-L493) `void CPageEdit2::OnBnClickedButtonSumCrow()` → [`OnBnClickedButtonSumCrow`](../../symbols/c8.md#sym-c8c8e82296cff851eda7473f912c0ce22d8c58aa)
- [L495–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L495-L498) `void CPageEdit2::OnEnChangeEditSumMid()` → [`OnEnChangeEditSumMid`](../../symbols/e7.md#sym-e71c7f75d5bfeaa09425df0014b6ec4801413e7c)
- [L500–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L500-L503) `void CPageEdit2::OnEnChangeEditSumSid()` → [`OnEnChangeEditSumSid`](../../symbols/8b.md#sym-8ba93e1e4b920c23c87f117fb609c680e897ce60)
- [L505–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L505-L511) `void CPageEdit2::CheckSummonCrow()` → [`CheckSummonCrow`](../../symbols/b0.md#sym-b03a661ba8d69d8aac731e5ac1fff12c593658d2)

### CPageEdit2::CPageEdit2 — [L23–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L23-L36)

`CPageEdit2::CPageEdit2(LOGFONT logfont) : CPropertyPage(CPageEdit2::IDD), m_pFont ( NULL ), m_nLevel(0), m_nIndexImpact(0), m_nIndexSpec(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L30) **assignment_expression** `m_bDlgInit = FALSE`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L31) **assignment_expression** `m_pFont = new CFont()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L31) **new_expression** `new CFont()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L32) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L34) **assignment_expression** `m_pSkill = NULL`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L35) **assignment_expression** `m_pDummySkill = new GLSKILL`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L35) **new_expression** `new GLSKILL`

### CPageEdit2::~CPageEdit2 — [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L38-L42)

`CPageEdit2::~CPageEdit2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L40) **call_expression** `SAFE_DELETE ( m_pFont )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L41) **call_expression** `SAFE_DELETE ( m_pDummySkill )`

### CPageEdit2::DoDataExchange — [L44–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L44-L47)

`void CPageEdit2::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L46) **call_expression** `CPropertyPage::DoDataExchange(pDX)`

### CPageEdit2::OnInitDialog — [L87–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L87-L97)

`BOOL CPageEdit2::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L89) **call_expression** `CPropertyPage::OnInitDialog()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L90) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L91) **assignment_expression** `m_bDlgInit = TRUE`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L93) **call_expression** `DataDefault()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L94) **call_expression** `DataShow()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L96) **return_statement** `return TRUE;`

### CPageEdit2::SkillSet — [L99–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L99-L112)

`BOOL CPageEdit2::SkillSet ( PGLSKILL pSKILL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L101) **if_statement** `if ( m_pSkill )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L101) **return_statement** `return FALSE;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L102) **assignment_expression** `m_pSkill = pSKILL`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L103) **assignment_expression** `*m_pDummySkill = *m_pSkill`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L105) **if_statement** `if ( m_bDlgInit )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L107) **call_expression** `DataDefault()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L108) **call_expression** `DataShow()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L111) **return_statement** `return TRUE;`

### CPageEdit2::SkillClear — [L114–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L114-L117)

`void CPageEdit2::SkillClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L116) **assignment_expression** `m_pSkill = NULL`

### CPageEdit2::OnBnClickedButtonPageBack — [L119–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L119-L126)

`void CPageEdit2::OnBnClickedButtonPageBack()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L121) **call_expression** `DataSave()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L121) **if_statement** `if ( !DataSave() )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L121) **return_statement** `return;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L121) **unary_expression** `!DataSave()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L123) **assignment_expression** `*m_pSkill = *m_pDummySkill`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L124) **call_expression** `m_pSheetTab->ActivePageEdit1( m_CallPage, m_pSkill )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L125) **assignment_expression** `m_pSkill = NULL`

### CPageEdit2::OnBnClickedButtonPageCancel — [L128–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L128-L133)

`void CPageEdit2::OnBnClickedButtonPageCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L130) **assignment_expression** `m_pSkill = NULL`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L131) **if_statement** `if ( m_pSheetTab )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L132) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`

### CPageEdit2::OnBnClickedButtonPageSave — [L135–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L135-L142)

`void CPageEdit2::OnBnClickedButtonPageSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L137) **call_expression** `DataSave()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L137) **if_statement** `if ( !DataSave() )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L137) **return_statement** `return;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L137) **unary_expression** `!DataSave()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L139) **assignment_expression** `*m_pSkill = *m_pDummySkill`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L140) **assignment_expression** `m_pSkill = NULL`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L141) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`

### CPageEdit2::OnBnClickedButtonLevelMinus — [L144–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L144-L151)

`void CPageEdit2::OnBnClickedButtonLevelMinus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L146) **call_expression** `LevelSave()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L147) **update_expression** `m_nLevel --`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L148) **binary_expression** `m_nLevel <= 0`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L148) **if_statement** `if ( m_nLevel <= 0 )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L149) **assignment_expression** `m_nLevel = 0`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L150) **call_expression** `LevelShow()`

### CPageEdit2::OnBnClickedButtonLevelAdd — [L153–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L153-L160)

`void CPageEdit2::OnBnClickedButtonLevelAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L155) **call_expression** `LevelSave()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L156) **update_expression** `m_nLevel ++`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L157) **binary_expression** `m_nLevel >= SKILL::MAX_LEVEL`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L157) **if_statement** `if ( m_nLevel >= SKILL::MAX_LEVEL )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L158) **update_expression** `m_nLevel --`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L159) **call_expression** `LevelShow()`

### CPageEdit2::InitStateBlow — [L162–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L162-L186)

`void CPageEdit2::InitStateBlow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L164) **if_statement** `if ( !m_pDummySkill )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L164) **return_statement** `return;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L164) **unary_expression** `!m_pDummySkill`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L166) **init_declarator** `emTYPE = m_pDummySkill->m_sAPPLY.emSTATE_BLOW`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L169) **call_expression** `COMMENT::BLOW[emTYPE].c_str()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L169) **call_expression** `strText.Format( "<string>", COMMENT::BLOW[emTYPE].c_str() )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L170) **call_expression** `SetWin_Text ( this, IDC_STATIC_BLOW, strText.GetString() )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L170) **call_expression** `strText.GetString()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L172) **binary_expression** `emTYPE!=EMBLOW_NONE`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L172) **init_declarator** `bSTATE_BLOW = ( emTYPE!=EMBLOW_NONE )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L173) **init_declarator** `bBLOW_VAR1(TRUE)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L173) **init_declarator** `bBLOW_VAR2(TRUE)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L174) **call_expression** `COMMENT::BLOW_VAR1[emTYPE].c_str()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L174) **init_declarator** `*szBLOW_VAR1 = COMMENT::BLOW_VAR1[emTYPE].c_str()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L175) **call_expression** `COMMENT::BLOW_VAR2[emTYPE].c_str()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L175) **init_declarator** `*szBLOW_VAR2 = COMMENT::BLOW_VAR2[emTYPE].c_str()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L176) **assignment_expression** `bBLOW_VAR1 = FALSE`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L176) **call_expression** `COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L176) **call_expression** `strcmp(szBLOW_VAR1, COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str())`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L176) **if_statement** `if ( !strcmp(szBLOW_VAR1, COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str()) )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L176) **unary_expression** `!strcmp(szBLOW_VAR1, COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str())`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L177) **assignment_expression** `bBLOW_VAR2 = FALSE`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L177) **call_expression** `COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L177) **call_expression** `strcmp(szBLOW_VAR2, COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str())`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L177) **if_statement** `if ( !strcmp(szBLOW_VAR2, COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str()) )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L177) **unary_expression** `!strcmp(szBLOW_VAR2, COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str())`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L179) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_GEN, bSTATE_BLOW )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L180) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_VAR1, bBLOW_VAR1 )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L181) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_VAR2, bBLOW_VAR2 )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L183) **call_expression** `SetWin_Text ( this, IDC_STATIC_BLOW_1, "<string>" )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L184) **call_expression** `SetWin_Text ( this, IDC_STATIC_BLOW_2, szBLOW_VAR1 )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L185) **call_expression** `SetWin_Text ( this, IDC_STATIC_BLOW_3, szBLOW_VAR2 )`

### CPageEdit2::InitImpact — [L188–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L188-L199)

`void CPageEdit2::InitImpact()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L190) **if_statement** `if ( !m_pDummySkill )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L190) **return_statement** `return;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L190) **unary_expression** `!m_pDummySkill`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L191) **binary_expression** `m_nIndexImpact < 0`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L191) **if_statement** `if ( m_nIndexImpact < 0 )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L191) **return_statement** `return;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L192) **binary_expression** `m_nIndexImpact >= SKILL::MAX_IMPACT`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L192) **if_statement** `if ( m_nIndexImpact >= SKILL::MAX_IMPACT )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L192) **return_statement** `return;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L194) **init_declarator** `emIMPACT = m_pDummySkill->m_sAPPLY.sImpacts[m_nIndexImpact].emADDON`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L197) **call_expression** `COMMENT::IMPACT_ADDON[emIMPACT].c_str()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L197) **call_expression** `strText.Format( "<string>", COMMENT::IMPACT_ADDON[emIMPACT].c_str() )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L198) **call_expression** `SetWin_Text ( this, IDC_STATIC_IMPACT, strText.GetString() )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L198) **call_expression** `strText.GetString()`

### CPageEdit2::InitSpec — [L201–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L201-L252)

`void CPageEdit2::InitSpec()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L203) **if_statement** `if ( !m_pDummySkill )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L203) **return_statement** `return;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L203) **unary_expression** `!m_pDummySkill`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L204) **binary_expression** `m_nIndexSpec < 0`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L204) **if_statement** `if ( m_nIndexSpec < 0 )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L204) **return_statement** `return;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L205) **binary_expression** `m_nIndexSpec >= SKILL::MAX_SPEC`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L205) **if_statement** `if ( m_nIndexSpec >= SKILL::MAX_SPEC )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L205) **return_statement** `return;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L208) **init_declarator** `emSPEC = m_pDummySkill->m_sAPPLY.sSpecs[m_nIndexSpec].emSPEC`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L211) **call_expression** `COMMENT::SPEC_ADDON[emSPEC].c_str()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L211) **call_expression** `strText.Format( "<string>", COMMENT::SPEC_ADDON[emSPEC].c_str() )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L212) **call_expression** `SetWin_Text ( this, IDC_STATIC_SPEC, strText.GetString() )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L212) **call_expression** `strText.GetString()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L214) **init_declarator** `bSPEC_VAR1(TRUE)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L214) **init_declarator** `bSPEC_VAR2(TRUE)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L215) **call_expression** `COMMENT::SPEC_ADDON_VAR1[emSPEC].c_str()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L215) **init_declarator** `*szSPEC_VAR1 = COMMENT::SPEC_ADDON_VAR1[emSPEC].c_str()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L216) **call_expression** `COMMENT::SPEC_ADDON_VAR2[emSPEC].c_str()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L216) **init_declarator** `*szSPEC_VAR2 = COMMENT::SPEC_ADDON_VAR2[emSPEC].c_str()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L217) **assignment_expression** `bSPEC_VAR1 = FALSE`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L217) **call_expression** `COMMENT::SPEC_ADDON_VAR1[EMSPECA_NULL].c_str()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L217) **call_expression** `strcmp(szSPEC_VAR1, COMMENT::SPEC_ADDON_VAR1[EMSPECA_NULL].c_str())`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L217) **if_statement** `if ( !strcmp(szSPEC_VAR1, COMMENT::SPEC_ADDON_VAR1[EMSPECA_NULL].c_str()) )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L217) **unary_expression** `!strcmp(szSPEC_VAR1, COMMENT::SPEC_ADDON_VAR1[EMSPECA_NULL].c_str())`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L218) **assignment_expression** `bSPEC_VAR2 = FALSE`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L218) **call_expression** `COMMENT::SPEC_ADDON_VAR2[EMSPECA_NULL].c_str()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L218) **call_expression** `strcmp(szSPEC_VAR2, COMMENT::SPEC_ADDON_VAR2[EMSPECA_NULL].c_str())`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L218) **if_statement** `if ( !strcmp(szSPEC_VAR2, COMMENT::SPEC_ADDON_VAR2[EMSPECA_NULL].c_str()) )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L218) **unary_expression** `!strcmp(szSPEC_VAR2, COMMENT::SPEC_ADDON_VAR2[EMSPECA_NULL].c_str())`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L220) **call_expression** `SetWin_Enable ( this, IDC_EDIT_SPEC_VAR1, bSPEC_VAR1 )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L221) **call_expression** `SetWin_Enable ( this, IDC_EDIT_SPEC_VAR2, bSPEC_VAR2 )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L223) **call_expression** `SetWin_Text ( this, IDC_STATIC_SPEC_1, szSPEC_VAR1 )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L224) **call_expression** `SetWin_Text ( this, IDC_STATIC_SPEC_2, szSPEC_VAR2 )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L226) **binary_expression** `emSPEC == EMSPECA_NONBLOW`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L226) **binary_expression** `emSPEC == EMSPECA_NONBLOW \|\| emSPEC == EMSPECA_RECBLOW`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L226) **binary_expression** `emSPEC == EMSPECA_RECBLOW`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L226) **init_declarator** `bCURESPEC = ( emSPEC == EMSPECA_NONBLOW \|\| emSPEC == EMSPECA_RECBLOW )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L227) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_NUMB, bCURESPEC )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L228) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_STUN, bCURESPEC )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L229) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_STONE, bCURESPEC )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L230) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_BURN, bCURESPEC )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L231) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_FROZEN, bCURESPEC )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L232) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_MAD, bCURESPEC )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L233) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_POISON, bCURESPEC )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L234) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_CURSE, bCURESPEC )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L236) **binary_expression** `emSPEC == EMSPECA_DEFENSE_SKILL_ACTIVE`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L236) **init_declarator** `bACTIVESKILL = ( emSPEC == EMSPECA_DEFENSE_SKILL_ACTIVE )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L237) **call_expression** `SetWin_Enable( this, IDC_EDIT_AS_MID, bACTIVESKILL )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L238) **call_expression** `SetWin_Enable( this, IDC_EDIT_AS_SID, bACTIVESKILL )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L239) **call_expression** `SetWin_Enable( this, IDC_EDIT_AS_LVL, bACTIVESKILL )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L240) **call_expression** `SetWin_Enable( this, IDC_BUTTON_SKILL, bACTIVESKILL )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L243) **binary_expression** `emSPEC == EMSPECA_BUFF_REMOVE`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L243) **init_declarator** `bDEBUFF = ( emSPEC == EMSPECA_BUFF_REMOVE )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L244) **call_expression** `SetWin_Enable( this, IDC_STATIC_DEBUFF, bDEBUFF )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L245) **call_expression** `SetWin_Enable( this, IDC_COMBO_DEBUFF_ACTION, bDEBUFF )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L248) **binary_expression** `emSPEC == EMSPECA_ONWARD`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L248) **init_declarator** `bUSEACTION = ( emSPEC == EMSPECA_ONWARD )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L249) **call_expression** `SetWin_Enable( this, IDC_STATIC_ACTION, bUSEACTION )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L250) **call_expression** `SetWin_Enable( this, IDC_COMBO_ANI_SUB2, bUSEACTION )`

### CPageEdit2::CheckActiveSkill — [L254–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L254-L260)

`void CPageEdit2::CheckActiveSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L256) **call_expression** `GetWin_Num_int( this, IDC_EDIT_AS_MID )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L256) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_AS_MID )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L257) **call_expression** `GetWin_Num_int( this, IDC_EDIT_AS_SID )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L257) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_AS_SID )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L258) **call_expression** `GLSkillMan::GetInstance()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L258) **call_expression** `GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L258) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L259) **call_expression** `SetWin_Text( this, IDC_EDIT_AS_NAME, pSKILL? pSKILL->GetName() : "<string>" )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L259) **call_expression** `pSKILL->GetName()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L259) **conditional_expression** `pSKILL? pSKILL->GetName() : "<string>"`

### CPageEdit2::OnBnClickedButtonSkill — [L262–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L262-L272)

`void CPageEdit2::OnBnClickedButtonSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L265) **binary_expression** `dlg.DoModal() == IDOK`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L265) **call_expression** `dlg.DoModal()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L265) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L267) **init_declarator** `sID = dlg.m_SELECTED`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L268) **call_expression** `SetWin_Num_int( this, IDC_EDIT_AS_MID, sID.wMainID )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L269) **call_expression** `SetWin_Num_int( this, IDC_EDIT_AS_SID, sID.wSubID )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L270) **call_expression** `CheckActiveSkill()`

### CPageEdit2::InitSpecialSkill — [L274–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L274-L322)

`void CPageEdit2::InitSpecialSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L276) **if_statement** `if ( !m_pDummySkill )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L276) **return_statement** `return;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L276) **unary_expression** `!m_pDummySkill`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L278) **init_declarator** `emSSTYPE = m_pDummySkill->m_sSPECIAL_SKILL.emSSTYPE`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L280) **binary_expression** `emSSTYPE == SKILL::EMSSTYPE_TRANSFORM`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L280) **init_declarator** `bTRANSFORM = ( emSSTYPE == SKILL::EMSSTYPE_TRANSFORM )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L281) **call_expression** `SetWin_Enable( this, IDC_EDIT_HEAD_M, bTRANSFORM )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L282) **call_expression** `SetWin_Enable( this, IDC_EDIT_UPPER_M, bTRANSFORM )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L283) **call_expression** `SetWin_Enable( this, IDC_EDIT_LOWER_M, bTRANSFORM )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L284) **call_expression** `SetWin_Enable( this, IDC_EDIT_HAND_M, bTRANSFORM )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L285) **call_expression** `SetWin_Enable( this, IDC_EDIT_LHAND_M, bTRANSFORM )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L286) **call_expression** `SetWin_Enable( this, IDC_EDIT_RHAND_M, bTRANSFORM )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L287) **call_expression** `SetWin_Enable( this, IDC_EDIT_FOOT_M, bTRANSFORM )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L288) **call_expression** `SetWin_Enable( this, IDC_EDIT_FACE_M, bTRANSFORM )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L289) **call_expression** `SetWin_Enable( this, IDC_EDIT_HEAD_F, bTRANSFORM )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L290) **call_expression** `SetWin_Enable( this, IDC_EDIT_UPPER_F, bTRANSFORM )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L291) **call_expression** `SetWin_Enable( this, IDC_EDIT_LOWER_F, bTRANSFORM )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L292) **call_expression** `SetWin_Enable( this, IDC_EDIT_HAND_F, bTRANSFORM )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L293) **call_expression** `SetWin_Enable( this, IDC_EDIT_LHAND_F, bTRANSFORM )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L294) **call_expression** `SetWin_Enable( this, IDC_EDIT_RHAND_F, bTRANSFORM )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L295) **call_expression** `SetWin_Enable( this, IDC_EDIT_FOOT_F, bTRANSFORM )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L296) **call_expression** `SetWin_Enable( this, IDC_EDIT_FACE_F, bTRANSFORM )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L297) **call_expression** `SetWin_Enable( this, IDC_BUTTON_HEAD_M, bTRANSFORM )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L298) **call_expression** `SetWin_Enable( this, IDC_BUTTON_UPPER_M, bTRANSFORM )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L299) **call_expression** `SetWin_Enable( this, IDC_BUTTON_LOWER_M, bTRANSFORM )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L300) **call_expression** `SetWin_Enable( this, IDC_BUTTON_HAND_M, bTRANSFORM )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L301) **call_expression** `SetWin_Enable( this, IDC_BUTTON_LHAND_M, bTRANSFORM )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L302) **call_expression** `SetWin_Enable( this, IDC_BUTTON_RHAND_M, bTRANSFORM )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L303) **call_expression** `SetWin_Enable( this, IDC_BUTTON_FOOT_M, bTRANSFORM )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L304) **call_expression** `SetWin_Enable( this, IDC_BUTTON_FACE_M, bTRANSFORM )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L305) **call_expression** `SetWin_Enable( this, IDC_BUTTON_HEAD_F, bTRANSFORM )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L306) **call_expression** `SetWin_Enable( this, IDC_BUTTON_UPPER_F, bTRANSFORM )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L307) **call_expression** `SetWin_Enable( this, IDC_BUTTON_LOWER_F, bTRANSFORM )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L308) **call_expression** `SetWin_Enable( this, IDC_BUTTON_HAND_F, bTRANSFORM )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L309) **call_expression** `SetWin_Enable( this, IDC_BUTTON_LHAND_F, bTRANSFORM )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L310) **call_expression** `SetWin_Enable( this, IDC_BUTTON_RHAND_F, bTRANSFORM )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L311) **call_expression** `SetWin_Enable( this, IDC_BUTTON_FOOT_F, bTRANSFORM )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L312) **call_expression** `SetWin_Enable( this, IDC_BUTTON_FACE_F, bTRANSFORM )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L314) **binary_expression** `emSSTYPE == SKILL::EMSSTYPE_SUMMON`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L314) **init_declarator** `bSUMMON = ( emSSTYPE == SKILL::EMSSTYPE_SUMMON )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L315) **call_expression** `SetWin_Enable( this, IDC_EDIT_SUM_MID, bSUMMON )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L316) **call_expression** `SetWin_Enable( this, IDC_EDIT_SUM_SID, bSUMMON )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L317) **call_expression** `SetWin_Enable( this, IDC_EDIT_SUM_DELAY, bSUMMON )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L318) **call_expression** `SetWin_Enable( this, IDC_EDIT_SUM_LIFE, bSUMMON )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L319) **call_expression** `SetWin_Enable( this, IDC_EDIT_SUM_NUM, bSUMMON )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L320) **call_expression** `SetWin_Enable( this, IDC_EDIT_SUM_SKILLLEVEL, bSUMMON )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L321) **call_expression** `SetWin_Enable( this, IDC_BUTTON_SUM_CROW, bSUMMON )`

### CPageEdit2::OnBnClickedButtonSpsEffect — [L324–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L324-L327)

`void CPageEdit2::OnBnClickedButtonSpsEffect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L326) **call_expression** `Loadegp( IDC_EDIT_SPS_EFFECT )`

### CPageEdit2::OnBnClickedButtonHeadM — [L329–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L329-L332)

`void CPageEdit2::OnBnClickedButtonHeadM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L331) **call_expression** `LoadPiece( IDC_EDIT_HEAD_M )`

### CPageEdit2::OnBnClickedButtonUpperM — [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L334-L337)

`void CPageEdit2::OnBnClickedButtonUpperM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L336) **call_expression** `LoadPiece( IDC_EDIT_UPPER_M )`

### CPageEdit2::OnBnClickedButtonLowerM — [L339–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L339-L342)

`void CPageEdit2::OnBnClickedButtonLowerM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L341) **call_expression** `LoadPiece( IDC_EDIT_LOWER_M )`

### CPageEdit2::OnBnClickedButtonHandM — [L344–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L344-L347)

`void CPageEdit2::OnBnClickedButtonHandM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L346) **call_expression** `LoadPiece( IDC_EDIT_HAND_M )`

### CPageEdit2::OnBnClickedButtonLhandM — [L349–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L349-L352)

`void CPageEdit2::OnBnClickedButtonLhandM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L351) **call_expression** `LoadPiece( IDC_EDIT_LHAND_M )`

### CPageEdit2::OnBnClickedButtonRhandM — [L354–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L354-L357)

`void CPageEdit2::OnBnClickedButtonRhandM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L356) **call_expression** `LoadPiece( IDC_EDIT_RHAND_M )`

### CPageEdit2::OnBnClickedButtonFootM — [L359–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L359-L362)

`void CPageEdit2::OnBnClickedButtonFootM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L361) **call_expression** `LoadPiece( IDC_EDIT_FOOT_M )`

### CPageEdit2::OnBnClickedButtonFaceM — [L364–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L364-L367)

`void CPageEdit2::OnBnClickedButtonFaceM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L366) **call_expression** `LoadPiece( IDC_EDIT_FACE_M )`

### CPageEdit2::OnBnClickedButtonHeadF — [L369–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L369-L372)

`void CPageEdit2::OnBnClickedButtonHeadF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L371) **call_expression** `LoadPiece( IDC_EDIT_HEAD_F )`

### CPageEdit2::OnBnClickedButtonUpperF — [L374–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L374-L377)

`void CPageEdit2::OnBnClickedButtonUpperF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L376) **call_expression** `LoadPiece( IDC_EDIT_UPPER_F )`

### CPageEdit2::OnBnClickedButtonLowerF — [L379–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L379-L382)

`void CPageEdit2::OnBnClickedButtonLowerF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L381) **call_expression** `LoadPiece( IDC_EDIT_LOWER_F )`

### CPageEdit2::OnBnClickedButtonHandF — [L384–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L384-L387)

`void CPageEdit2::OnBnClickedButtonHandF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L386) **call_expression** `LoadPiece( IDC_EDIT_HAND_F )`

### CPageEdit2::OnBnClickedButtonLhandF — [L389–392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L389-L392)

`void CPageEdit2::OnBnClickedButtonLhandF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L391) **call_expression** `LoadPiece( IDC_EDIT_LHAND_F )`

### CPageEdit2::OnBnClickedButtonRhandF — [L394–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L394-L397)

`void CPageEdit2::OnBnClickedButtonRhandF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L396) **call_expression** `LoadPiece( IDC_EDIT_RHAND_F )`

### CPageEdit2::OnBnClickedButtonFootF — [L399–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L399-L402)

`void CPageEdit2::OnBnClickedButtonFootF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L401) **call_expression** `LoadPiece( IDC_EDIT_FOOT_F )`

### CPageEdit2::OnBnClickedButtonFaceF — [L404–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L404-L407)

`void CPageEdit2::OnBnClickedButtonFaceF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L406) **call_expression** `LoadPiece( IDC_EDIT_FACE_F )`

### CPageEdit2::Loadegp — [L409–417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L409-L417)

`void CPageEdit2::Loadegp( int nID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L411) **init_declarator** `szFilter = "<string>"`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L412) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L412) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L413) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L413) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L413) **call_expression** `DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L415) **binary_expression** `dlg.DoModal() == IDOK`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L415) **call_expression** `dlg.DoModal()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L415) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L416) **call_expression** `SetWin_Text ( this, nID, dlg.GetFileName().GetString() )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L416) **call_expression** `dlg.GetFileName()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L416) **call_expression** `dlg.GetFileName().GetString()`

### CPageEdit2::LoadPiece — [L419–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L419-L427)

`void CPageEdit2::LoadPiece( int nID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L421) **init_declarator** `szFilter = "<string>"`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L422) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L422) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L424) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSkinPieceContainer::GetInstance().GetPath ()`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L424) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L424) **call_expression** `DxSkinPieceContainer::GetInstance().GetPath ()`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L425) **binary_expression** `dlg.DoModal() == IDOK`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L425) **call_expression** `dlg.DoModal()`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L425) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L426) **call_expression** `SetWin_Text ( this, nID, dlg.GetFileName().GetString() )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L426) **call_expression** `dlg.GetFileName()`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L426) **call_expression** `dlg.GetFileName().GetString()`

### CPageEdit2::OnEnChangeEditAsMid — [L429–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L429-L432)

`void CPageEdit2::OnEnChangeEditAsMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L431) **call_expression** `CheckActiveSkill()`

### CPageEdit2::OnEnChangeEditAsSid — [L434–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L434-L437)

`void CPageEdit2::OnEnChangeEditAsSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L436) **call_expression** `CheckActiveSkill()`

### CPageEdit2::OnBnClickedButtonImpactMinus — [L439–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L439-L448)

`void CPageEdit2::OnBnClickedButtonImpactMinus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L441) **call_expression** `ImpactDataSave()`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L443) **update_expression** `m_nIndexImpact --`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L444) **binary_expression** `m_nIndexImpact <= 0`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L444) **if_statement** `if ( m_nIndexImpact <= 0 )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L445) **assignment_expression** `m_nIndexImpact = 0`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L447) **call_expression** `ImpactDataShow()`

### CPageEdit2::OnBnClickedButtonImpactAdd — [L450–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L450-L459)

`void CPageEdit2::OnBnClickedButtonImpactAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L452) **call_expression** `ImpactDataSave()`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L454) **update_expression** `m_nIndexImpact ++`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L455) **binary_expression** `m_nIndexImpact >= SKILL::MAX_IMPACT`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L455) **if_statement** `if ( m_nIndexImpact >= SKILL::MAX_IMPACT )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L456) **update_expression** `m_nIndexImpact--`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L458) **call_expression** `ImpactDataShow()`

### CPageEdit2::OnBnClickedButtonSpecMinus — [L461–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L461-L470)

`void CPageEdit2::OnBnClickedButtonSpecMinus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L463) **call_expression** `SpecDataSave()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L465) **update_expression** `m_nIndexSpec --`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L466) **binary_expression** `m_nIndexSpec <=0`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L466) **if_statement** `if ( m_nIndexSpec <=0 )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L467) **assignment_expression** `m_nIndexSpec = 0`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L469) **call_expression** `SpecDataShow()`

### CPageEdit2::OnBnClickedButtonSpecAdd2 — [L472–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L472-L481)

`void CPageEdit2::OnBnClickedButtonSpecAdd2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L474) **call_expression** `SpecDataSave()`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L476) **update_expression** `m_nIndexSpec ++`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L477) **binary_expression** `m_nIndexSpec >= SKILL::MAX_SPEC`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L477) **if_statement** `if ( m_nIndexSpec >= SKILL::MAX_SPEC )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L478) **update_expression** `m_nIndexSpec--`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L480) **call_expression** `SpecDataShow()`

### CPageEdit2::OnBnClickedButtonSumCrow — [L483–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L483-L493)

`void CPageEdit2::OnBnClickedButtonSumCrow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L486) **binary_expression** `dlg.DoModal() == IDOK`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L486) **call_expression** `dlg.DoModal()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L486) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L488) **init_declarator** `sID = dlg.m_SELECTED`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L489) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SUM_MID, sID.wMainID )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L490) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SUM_SID, sID.wSubID )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L491) **call_expression** `CheckSummonCrow()`

### CPageEdit2::OnEnChangeEditSumMid — [L495–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L495-L498)

`void CPageEdit2::OnEnChangeEditSumMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L497) **call_expression** `CheckSummonCrow()`

### CPageEdit2::OnEnChangeEditSumSid — [L500–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L500-L503)

`void CPageEdit2::OnEnChangeEditSumSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L502) **call_expression** `CheckSummonCrow()`

### CPageEdit2::CheckSummonCrow — [L505–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L505-L511)

`void CPageEdit2::CheckSummonCrow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L507) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SUM_MID )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L507) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_SUM_MID )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L508) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SUM_SID )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L508) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_SUM_SID )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L509) **call_expression** `GLCrowDataMan::GetInstance()`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L509) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L509) **init_declarator** `* pCROW = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L510) **call_expression** `SetWin_Text( this, IDC_EDIT_SUM_CROWNAME, pCROW? pCROW->GetName() : "<string>" )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L510) **call_expression** `pCROW->GetName()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L510) **conditional_expression** `pCROW? pCROW->GetName() : "<string>"`

## Global, member initializer and inline expression evidence
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L21) **call_expression** `IMPLEMENT_DYNAMIC(CPageEdit2, CPropertyPage)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L50) **call_expression** `BEGIN_MESSAGE_MAP(CPageEdit2, CPropertyPage)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_BACK, OnBnClickedButtonPageBack)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L52) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_CANCEL, OnBnClickedButtonPageCancel)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L53) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_SAVE, OnBnClickedButtonPageSave)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L54) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_LEVEL_MINUS, OnBnClickedButtonLevelMinus)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L55) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_LEVEL_ADD, OnBnClickedButtonLevelAdd)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L56) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SKILL, OnBnClickedButtonSkill)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L57) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SPS_EFFECT, OnBnClickedButtonSpsEffect)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L58) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_HEAD_M, OnBnClickedButtonHeadM)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_UPPER_M, OnBnClickedButtonUpperM)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_LOWER_M, OnBnClickedButtonLowerM)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_HAND_M, OnBnClickedButtonHandM)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L62) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_LHAND_M, OnBnClickedButtonLhandM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L63) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RHAND_M, OnBnClickedButtonRhandM)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_FOOT_M, OnBnClickedButtonFootM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L65) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_FACE_M, OnBnClickedButtonFaceM)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L66) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_HEAD_F, OnBnClickedButtonHeadF)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_UPPER_F, OnBnClickedButtonUpperF)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L68) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_LOWER_F, OnBnClickedButtonLowerF)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L69) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_HAND_F, OnBnClickedButtonHandF)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L70) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_LHAND_F, OnBnClickedButtonLhandF)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L71) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RHAND_F, OnBnClickedButtonRhandF)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L72) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_FOOT_F, OnBnClickedButtonFootF)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L73) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_FACE_F, OnBnClickedButtonFaceF)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L74) **call_expression** `ON_EN_CHANGE(IDC_EDIT_AS_MID, OnEnChangeEditAsMid)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L75) **call_expression** `ON_EN_CHANGE(IDC_EDIT_AS_SID, OnEnChangeEditAsSid)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L76) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_IMPACT_MINUS, OnBnClickedButtonImpactMinus)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L77) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_IMPACT_ADD, OnBnClickedButtonImpactAdd)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L78) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SPEC_MINUS, OnBnClickedButtonSpecMinus)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L79) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SPEC_ADD2, OnBnClickedButtonSpecAdd2)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L80) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SUM_CROW, OnBnClickedButtonSumCrow)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L81) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SUM_MID, OnEnChangeEditSumMid)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L82) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SUM_SID, OnEnChangeEditSumSid)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L83) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ActivePageEdit1`](../../symbols/c0.md#sym-c03f0b242fdc594f79d309da2e1521641d0adf30): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L124)
- [`ActivePageTree`](../../symbols/b0.md#sym-b0ba7e07cc4f82729e01cb314910576d807c73f1): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L132), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L141)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L50)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L90)
- [`CheckActiveSkill`](../../symbols/7b.md#sym-7bc4d3d4fb15a9ebb98cf19675d760e7d772140a): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L270), [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L431), [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L436)
- [`CheckSummonCrow`](../../symbols/b0.md#sym-b03a661ba8d69d8aac731e5ac1fff12c593658d2): [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L491), [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L497), [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L502)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L32)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L93), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L107)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L121), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L137)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L94), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L108)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L46)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L265), [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L415), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L425), [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L486)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L83)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L169), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L197), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L211)
- [`GetCrowData`](../../symbols/48.md#sym-4899c8eaaa0a153aa83a0f7528067047e2842bfb): [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L509)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L258)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L416), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L426)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L258), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L413), [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L424), [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L509)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L259), [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L510)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L413), [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L424)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L170), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L198), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L212), [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L416), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L426)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L256), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L257), [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L507), [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L508)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L21)
- [`ImpactDataSave`](../../symbols/eb.md#sym-ebf84ff3e6227b96b98539234a33c4d25508c141): [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L441), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L452)
- [`ImpactDataShow`](../../symbols/55.md#sym-55fd7f21e1564fec179fd59fce787aea5260a39d): [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L447), [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L458)
- [`LevelSave`](../../symbols/a7.md#sym-a7b02406820d23658827cb52d959bc107e3f34da): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L146), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L155)
- [`LevelShow`](../../symbols/5d.md#sym-5df0665219af6b23ce133e5fef4d38d590316003): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L150), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L159)
- [`LoadPiece`](../../symbols/be.md#sym-be42e58443a527dbc568976848c16a3e810595c3): [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L331), [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L336), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L341), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L346), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L351), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L356), [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L361), [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L366), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L371), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L376), [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L381), [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L386), [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L391), [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L396), [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L401), [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L406)
- [`Loadegp`](../../symbols/2e.md#sym-2e0ed067310c2f1fd4213fa2e4e9cc95d6a3403f): [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L326)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L52), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L57), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L58), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L62), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L70), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L71), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L72), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L73), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L76), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L77), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L78), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L79), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L80)
- [`ON_EN_CHANGE`](../../symbols/f7.md#sym-f7be6045c542c88eca9bf9b1642b0cb3aba53e71): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L75), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L81), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L82)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L89)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L41)
- [`SetWin_Enable`](../../symbols/c3.md#sym-c3f612b88cc05254fa28f89d7417287e8ef1f2e7): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L179), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L180), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L181), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L220), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L221), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L227), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L228), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L229), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L230), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L231), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L232), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L233), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L234), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L237), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L238), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L239), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L240), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L244), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L245), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L249), [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L250), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L281), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L282), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L283), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L284), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L285), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L286), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L287), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L288), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L289), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L290), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L291), [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L292), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L293), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L294), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L295), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L296), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L297), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L298), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L299), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L300), [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L301), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L302), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L303), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L304), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L305), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L306), [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L307), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L308), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L309), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L310), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L311), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L312), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L315), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L316), [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L317), [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L318), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L319), [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L320), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L321)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L268), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L269), [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L489), [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L490)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L170), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L183), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L184), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L185), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L198), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L212), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L223), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L224), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L259), [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L416), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L426), [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L510)
- [`SpecDataSave`](../../symbols/8e.md#sym-8ea43f74fea41ad7bac8267069d6812a80acdbff): [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L463), [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L474)
- [`SpecDataShow`](../../symbols/6c.md#sym-6caa3ee31a1afb1f4a60b3753179081d5933fb3a): [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L469), [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L480)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L169), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L174), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L175), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L176), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L177), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L197), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L211), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L215), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L216), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L217), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L218)
- [`strcmp`](../../symbols/32.md#sym-3289abc05c29277963cd4055ebe06c540bfdc397): [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L176), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L177), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L217), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L218)

## Lexical fallback (review macro or parser coverage)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageEdit2.cpp#L44) `void CPageEdit2::DoDataExchange(CDataExchange* pDX)`
