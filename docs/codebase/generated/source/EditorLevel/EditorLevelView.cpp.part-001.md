# RanSource/EditorLevel/EditorLevelView.cpp — part 1

[Back to file index](EditorLevelView.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L6) `EditorLevel.h` — relative-exact: [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L7) `EditorLevelView.h` — relative-exact: [RanSource/EditorLevel/EditorLevelView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L8) `MainFrm.h` — relative-exact: [RanSource/EditorLevel/MainFrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/MainFrm.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L9) `SheetWithTab.h` — relative-exact: [RanSource/EditorLevel/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/SheetWithTab.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L10) `GLLandMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L11) `DxLandMan.h` — basename-candidate: [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L12) `DxSoundMan.h` — basename-candidate: [RanSource/Lib_Engine/DxSound/DxSoundMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/DxSoundMan.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L13) `BgmSound.h` — basename-candidate: [RanSource/Lib_Engine/DxSound/BgmSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L14) `DxViewPort.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L15) `GLMobSchedule.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLMobSchedule.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L16) `DxSkinCharData.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinCharData.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L18) `DxReplaceContainer.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxReplaceContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L19) `DxSkinMeshMan.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L20) `DxEffGroupPlayer.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L21) `DxPieceContainer.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/DxPieceContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceContainer.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L22) `DxAttBone.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxAttBone.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBone.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L25) `DxAttBoneData.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxAttBoneData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneData.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L26) `DxAttBoneLink.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxAttBoneLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneLink.h)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L27) `DxVehicle.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxVehicle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxVehicle.h)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L30) `DxVehicleData.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxVehicleData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxVehicleData.h)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L31) `.\editorlevelview.h` — relative-casefold: [RanSource/EditorLevel/EditorLevelView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.h)


## Types, fields, declarations, enumerators and macros
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L35-L36) **preproc_def** `#define new DEBUG_NEW`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L38) **declaration** `extern BOOL g_bLEVEL_EDIT_RUN;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L39) **declaration** `extern BOOL g_bWORLD_TOOL;`


## Conditional compilation and directives
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L34) `#ifdef _DEBUG`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L35) `#define new DEBUG_NEW`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L36) `#endif`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L183) `#ifdef _DEBUG`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L199) `#endif`


## Function list
- [L122–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L122-L154) `CEditorLevelView::CEditorLevelView() : CD3DApplication() , m_bCreated(FALSE) , m_hCursorDefault(NULL) , m_pGLLandServer( NULL ) , m_pDxLandMan( NULL ) , m_strFileName( "<string>" ) , m_bSettingRenderDebugInfo( TRUE ) , m_bSettingRenderCrowModel( TRUE ) , m_bSettingRenderCrowSched( TRUE ) , m_bSettingRenderCrowGenPos( FALSE ) //too slow , m_bSettingRenderQuadTree( TRUE ) , m_bSettingRenderGate( TRUE ) , m_bSettingRenderLandEffect( TRUE ) , m_bSettingSoundBGM( TRUE ) , m_bSettingSoundENV( TRUE ) , m_bSettingSoundSFX( TRUE ) , m_bEDITSMAT( FALSE ) , m_bEDITBOX( FALSE ) , m_bEDITMRS( FALSE ) , m_bDETECTCROW( FALSE ) , m_bDETECTGATE( FALSE ) , m_vPos( 0.0f, 0.0f, 0.0f ) , m_pSelectSched( NULL ) , m_pSelectedGate( NULL ) , m_bRenderGroupLine(TRUE)` → [`CEditorLevelView`](../../symbols/ed.md#sym-ed37c85d55c174ce3cb60cc1dda61503fa020fe8)
- [L156–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L156-L158) `CEditorLevelView::~CEditorLevelView()` → [`~CEditorLevelView`](../../symbols/f5.md#sym-f51b5803959b8bf8b4a7cb7f5845e27ee8081a61)
- [L160–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L160-L166) `BOOL CEditorLevelView::PreCreateWindow(CREATESTRUCT& cs)` → [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe)
- [L170–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L170-L178) `void CEditorLevelView::OnDraw(CDC* /*pDC*/)` → [`OnDraw`](../../symbols/a3.md#sym-a333e00977a28bd8cf40eb2189eef86009722f88)
- [L184–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L184-L187) `void CEditorLevelView::AssertValid() const` → [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f)
- [L189–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L189-L192) `void CEditorLevelView::Dump(CDumpContext& dc) const` → [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120)
- [L203–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L203-L219) `CEditorLevelView * CEditorLevelView::GetView()` → [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446)
- [L221–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L221-L259) `void CEditorLevelView::OnLevelNew()` → [`OnLevelNew`](../../symbols/ae.md#sym-ae171d6291a4ce3c989d645558d8a04547ef39dd)
- [L261–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L261-L323) `void CEditorLevelView::OnLevelOpen()` → [`OnLevelOpen`](../../symbols/be.md#sym-be9a08c8444d576974a6cb1cb60d807bbbf3a3fd)
- [L325–398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L325-L398) `void CEditorLevelView::OnLevelOpenex()` → [`OnLevelOpenex`](../../symbols/02.md#sym-028c4ba51bd84327809db5e74e1dde596b7bb57e)
- [L400–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L400-L443) `void CEditorLevelView::OnLevelSave()` → [`OnLevelSave`](../../symbols/5d.md#sym-5dc00c41e8a4bb91651cbfe568d8240bc91ffa19)
- [L445–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L445-L453) `void CEditorLevelView::ApplySettings()` → [`ApplySettings`](../../symbols/9e.md#sym-9efd5775a20c7d1d998e526ec5b03a551f08b3d8)
- [L455–482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L455-L482) `void CEditorLevelView::LoadWLD( std::string strName )` → [`LoadWLD`](../../symbols/7e.md#sym-7e9765f1e7af3d57cba6c4441157bc12bebe8d02)
- [L484–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L484-L498) `void CEditorLevelView::ResetEditor()` → [`ResetEditor`](../../symbols/1e.md#sym-1ee4fba86bf4215d8f51b2cb97dd3fb4ab288c9d)
- [L500–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L500-L508) `void CEditorLevelView::ResetMouseEdit()` → [`ResetMouseEdit`](../../symbols/4f.md#sym-4fa73406b0a1d85c3463c3ab09ea7d2d346e844b)
- [L510–514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L510-L514) `void CEditorLevelView::EditSmatSet( BOOL bENABLE )` → [`EditSmatSet`](../../symbols/9e.md#sym-9eb57b412554cceed11bdfcece5039e3a9a8b220)
- [L516–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L516-L520) `void CEditorLevelView::EditBoxSet( BOOL bENABLE )` → [`EditBoxSet`](../../symbols/f2.md#sym-f2f246d6f1926d754420c8b3561f4fa7d8022bb1)
- [L522–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L522-L526) `void CEditorLevelView::EditMRSSet( BOOL bENABLE )` → [`EditMRSSet`](../../symbols/93.md#sym-93a920095c8a78da20b9ed3fe41959f3ec64bd06)
- [L528–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L528-L531) `void CEditorLevelView::OnSettingRenderDebuginfo()` → [`OnSettingRenderDebuginfo`](../../symbols/9a.md#sym-9acc05decd06f15955a5327847e1e0c27f6d8efa)
- [L533–537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L533-L537) `void CEditorLevelView::OnUpdateSettingRenderDebuginfo(CCmdUI *pCmdUI)` → [`OnUpdateSettingRenderDebuginfo`](../../symbols/2a.md#sym-2ab11517d871998a9461787dcaacaf2774afd180)
- [L539–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L539-L542) `void CEditorLevelView::OnSettingRenderCrowmodel()` → [`OnSettingRenderCrowmodel`](../../symbols/c4.md#sym-c4f8ab6510eef7df8e1e2e9470cb600e97fb77dd)
- [L544–548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L544-L548) `void CEditorLevelView::OnUpdateSettingRenderCrowmodel(CCmdUI *pCmdUI)` → [`OnUpdateSettingRenderCrowmodel`](../../symbols/4e.md#sym-4e4c7c2661049a8c25d1d930e8cbcc601079866c)
- [L550–553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L550-L553) `void CEditorLevelView::OnSettingRenderCrowschedule()` → [`OnSettingRenderCrowschedule`](../../symbols/25.md#sym-251bbbac8a5e7d117c06c0cc81265d07c91dd8af)
- [L555–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L555-L559) `void CEditorLevelView::OnUpdateSettingRenderCrowschedule(CCmdUI *pCmdUI)` → [`OnUpdateSettingRenderCrowschedule`](../../symbols/59.md#sym-5990af16730e06f8960e3ae4bcd68e83d9fc3183)
- [L561–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L561-L564) `void CEditorLevelView::OnSettingRenderCrowgenpos()` → [`OnSettingRenderCrowgenpos`](../../symbols/0b.md#sym-0b769d522381926b0da56cafff9de32fccec5c30)
- [L566–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L566-L570) `void CEditorLevelView::OnUpdateSettingRenderCrowgenpos(CCmdUI *pCmdUI)` → [`OnUpdateSettingRenderCrowgenpos`](../../symbols/73.md#sym-736ceb238538051e60cb2d0848cbe3e206f6f1f4)
- [L572–575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L572-L575) `void CEditorLevelView::OnSettingRenderQuadtree()` → [`OnSettingRenderQuadtree`](../../symbols/61.md#sym-61b18992e7cb63234bc17e5e2cdb6db0407f4c5b)
- [L577–581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L577-L581) `void CEditorLevelView::OnUpdateSettingRenderQuadtree(CCmdUI *pCmdUI)` → [`OnUpdateSettingRenderQuadtree`](../../symbols/bf.md#sym-bff3ff183fff8fd0a3f704c5d8412d4e47b5af79)
- [L583–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L583-L586) `void CEditorLevelView::OnRenderRenderGate()` → [`OnRenderRenderGate`](../../symbols/c9.md#sym-c9e4d43a343f4828a5e42cbcddfdb805a4c6a91a)
- [L588–592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L588-L592) `void CEditorLevelView::OnUpdateRenderRenderGate(CCmdUI *pCmdUI)` → [`OnUpdateRenderRenderGate`](../../symbols/c1.md#sym-c18a5a80c17c7128f42ff098a989fb6d4fc833d7)
- [L594–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L594-L597) `void CEditorLevelView::OnSettingRenderLandeffect()` → [`OnSettingRenderLandeffect`](../../symbols/04.md#sym-0436c86825c0fbb486fdc1ccb3ae031ba4babe2e)
- [L599–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L599-L603) `void CEditorLevelView::OnUpdateSettingRenderLandeffect(CCmdUI *pCmdUI)` → [`OnUpdateSettingRenderLandeffect`](../../symbols/be.md#sym-be13131dc48e1ad613abeab3e6c88f9cccafd1dc)
- [L605–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L605-L608) `void CEditorLevelView::OnCameraResetcamerapos()` → [`OnCameraResetcamerapos`](../../symbols/45.md#sym-457ba6785ca3dd1b12992621f616a7a2e6562309)
- [L610–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L610-L613) `void CEditorLevelView::OnSettingCameraspeeddefault()` → [`OnSettingCameraspeeddefault`](../../symbols/11.md#sym-1149a576fc99db36ba8be9df6932446690496949)
- [L615–620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L615-L620) `void CEditorLevelView::OnUpdateSettingCameraspeeddefault(CCmdUI *pCmdUI)` → [`OnUpdateSettingCameraspeeddefault`](../../symbols/28.md#sym-280945279e2a8aaa092dd12fffea1b07689b439c)
- [L622–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L622-L625) `void CEditorLevelView::OnSettingCameraspeed500()` → [`OnSettingCameraspeed500`](../../symbols/7a.md#sym-7a6f9490c264efc69c15e56b77463785e73ed105)
- [L627–632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L627-L632) `void CEditorLevelView::OnUpdateSettingCameraspeed500(CCmdUI *pCmdUI)` → [`OnUpdateSettingCameraspeed500`](../../symbols/51.md#sym-51a51e097626c8ada7d381f5d2b1634cf90dd5e1)
- [L634–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L634-L637) `void CEditorLevelView::OnSettingCameraspeed1000()` → [`OnSettingCameraspeed1000`](../../symbols/a8.md#sym-a89ac4ddb8b6819849d5df73a50795a90327dc78)
- [L639–644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L639-L644) `void CEditorLevelView::OnUpdateSettingCameraspeed1000(CCmdUI *pCmdUI)` → [`OnUpdateSettingCameraspeed1000`](../../symbols/d2.md#sym-d2d356cfd1b0d274ffa08a111184dad888f1ff15)
- [L646–649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L646-L649) `void CEditorLevelView::OnSettingCameraspeed1500()` → [`OnSettingCameraspeed1500`](../../symbols/cd.md#sym-cd8f72555f760ba9d344a0f585cfee527127dffb)
- [L651–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L651-L656) `void CEditorLevelView::OnUpdateSettingCameraspeed1500(CCmdUI *pCmdUI)` → [`OnUpdateSettingCameraspeed1500`](../../symbols/4f.md#sym-4f56b82697f5f00fb97eace709c732a61410c91b)
- [L658–662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L658-L662) `void CEditorLevelView::OnSettingSoundBgm()` → [`OnSettingSoundBgm`](../../symbols/ea.md#sym-eaae3376a4e7cba09d9d4710798754e0525e3dbf)
- [L664–667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L664-L667) `void CEditorLevelView::OnUpdateSettingSoundBgm(CCmdUI *pCmdUI)` → [`OnUpdateSettingSoundBgm`](../../symbols/7c.md#sym-7ce679e54017a029b1e9f574523af284b6224263)
- [L669–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L669-L673) `void CEditorLevelView::OnSettingSoundEnv()` → [`OnSettingSoundEnv`](../../symbols/20.md#sym-20088859f107b23381117f63fe2a625b11e3223a)
- [L675–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L675-L678) `void CEditorLevelView::OnUpdateSettingSoundEnv(CCmdUI *pCmdUI)` → [`OnUpdateSettingSoundEnv`](../../symbols/71.md#sym-7188e1cd7e4343c482671c0ab029095c09c90311)
- [L680–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L680-L684) `void CEditorLevelView::OnSettingSoundSfx()` → [`OnSettingSoundSfx`](../../symbols/2e.md#sym-2ecd342dc941be8ffe51ca7ccff9297e0e092cb8)
- [L686–689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L686-L689) `void CEditorLevelView::OnUpdateSettingSoundSfx(CCmdUI *pCmdUI)` → [`OnUpdateSettingSoundSfx`](../../symbols/9c.md#sym-9cbebd11660f39648983d55379c4397b4be17b36)
- [L691–694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L691-L694) `void CEditorLevelView::OnSettingFograngeDefault()` → [`OnSettingFograngeDefault`](../../symbols/18.md#sym-18ff1d20df54296c6ee6fe872dbea76fb463e73d)
- [L696–701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L696-L701) `void CEditorLevelView::OnUpdateSettingFograngeDefault(CCmdUI *pCmdUI)` → [`OnUpdateSettingFograngeDefault`](../../symbols/5e.md#sym-5ef8af94ce74117dafd82aeef627874d4d89b06c)
- [L703–709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L703-L709) `void CEditorLevelView::OnSettingFogrange5k()` → [`OnSettingFogrange5k`](../../symbols/54.md#sym-54e9c756c554a161e10fe0d468685dfc905bc64c)
- [L711–718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L711-L718) `void CEditorLevelView::OnUpdateSettingFogrange5k(CCmdUI *pCmdUI)` → [`OnUpdateSettingFogrange5k`](../../symbols/c8.md#sym-c80a240870e97906b1b975eaa669354e5cbf1777)
- [L720–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L720-L726) `void CEditorLevelView::OnSettingFogrange10k()` → [`OnSettingFogrange10k`](../../symbols/e9.md#sym-e995974ec0fe2f9abca124b7141126a343bfd50d)
- [L728–735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L728-L735) `void CEditorLevelView::OnUpdateSettingFogrange10k(CCmdUI *pCmdUI)` → [`OnUpdateSettingFogrange10k`](../../symbols/54.md#sym-541dac03db68fd0a4fb4a9c676964a4c60df7d91)
- [L737–743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L737-L743) `void CEditorLevelView::OnSettingFogrange20k()` → [`OnSettingFogrange20k`](../../symbols/49.md#sym-492c98fad7a6b8d755ccbd4cedec422a035e4a29)
- [L745–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L745-L752) `void CEditorLevelView::OnUpdateSettingFogrange20k(CCmdUI *pCmdUI)` → [`OnUpdateSettingFogrange20k`](../../symbols/be.md#sym-bef180b3613983263b14bd8b71163781f5d542f9)
- [L754–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L754-L760) `void CEditorLevelView::OnSettingFogrange50k()` → [`OnSettingFogrange50k`](../../symbols/71.md#sym-71dbeb767c6f18a6a5cbe82e37a01fa453547883)
- [L762–769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L762-L769) `void CEditorLevelView::OnUpdateSettingFogrange50k(CCmdUI *pCmdUI)` → [`OnUpdateSettingFogrange50k`](../../symbols/8d.md#sym-8d34de711aff176545f1e41983a01d2916c54a87)
- [L771–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L771-L775) `void CEditorLevelView::OnCameraJumptosphere()` → [`OnCameraJumptosphere`](../../symbols/8c.md#sym-8c437576707275237773056c486839bb9cb33780)
- [L777–780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L777-L780) `void CEditorLevelView::OnEditSmatrixMove()` → [`OnEditSmatrixMove`](../../symbols/fb.md#sym-fb4781ac3600699d4290f84bc4826d4a53bfd71e)
- [L782–789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L782-L789) `void CEditorLevelView::OnUpdateEditSmatrixMove(CCmdUI *pCmdUI)` → [`OnUpdateEditSmatrixMove`](../../symbols/4a.md#sym-4a49ae40759dd5ff794654aa4b531fe7bc45cb36)
- [L791–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L791-L794) `void CEditorLevelView::OnEditSmatrixRotate()` → [`OnEditSmatrixRotate`](../../symbols/b8.md#sym-b886e2afa14328918edb30b95e940cfadd44e2ea)
- [L796–803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L796-L803) `void CEditorLevelView::OnUpdateEditSmatrixRotate(CCmdUI *pCmdUI)` → [`OnUpdateEditSmatrixRotate`](../../symbols/4f.md#sym-4f3c3fe76fd0ad295ae59a7a9b668d8669fccf83)
- [L805–808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L805-L808) `void CEditorLevelView::OnEditSmatrixScale()` → [`OnEditSmatrixScale`](../../symbols/9b.md#sym-9b638047b4d3cec20a03fdc71850ab355cb50978)
- [L810–817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L810-L817) `void CEditorLevelView::OnUpdateEditSmatrixScale(CCmdUI *pCmdUI)` → [`OnUpdateEditSmatrixScale`](../../symbols/9d.md#sym-9d6797965f7e0e848f84b5c5863cba57827fa484)
- [L819–822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L819-L822) `void CEditorLevelView::OnEditBoxMove()` → [`OnEditBoxMove`](../../symbols/d1.md#sym-d14d5695063a6114d8ae093112267c89f7d8d005)
- [L824–831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L824-L831) `void CEditorLevelView::OnUpdateEditBoxMove(CCmdUI *pCmdUI)` → [`OnUpdateEditBoxMove`](../../symbols/4e.md#sym-4ef05df3d2a874ad92f27c86df36984036ee0611)
- [L833–836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L833-L836) `void CEditorLevelView::OnEditBoxScale()` → [`OnEditBoxScale`](../../symbols/d6.md#sym-d68eb20a1d1849141ce8aaca31b1448c9ed75f6b)
- [L838–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L838-L845) `void CEditorLevelView::OnUpdateEditBoxScale(CCmdUI *pCmdUI)` → [`OnUpdateEditBoxScale`](../../symbols/99.md#sym-99df2dbf3798dbab712ee220dd3b8c5e9706aefe)
- [L847–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L847-L850) `void CEditorLevelView::OnEditBoxSelscale()` → [`OnEditBoxSelscale`](../../symbols/31.md#sym-31f40c047a63db27d1da0cc1f46c075bf97c11c8)
- [L852–859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L852-L859) `void CEditorLevelView::OnUpdateEditBoxSelscale(CCmdUI *pCmdUI)` → [`OnUpdateEditBoxSelscale`](../../symbols/d6.md#sym-d6202e60d726287fd90c90842ca081b991b61697)
- [L861–864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L861-L864) `void CEditorLevelView::OnEditMatrixMove()` → [`OnEditMatrixMove`](../../symbols/77.md#sym-77dd48bf7fea87f3a020bd841c13deb874482dfa)
- [L866–873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L866-L873) `void CEditorLevelView::OnUpdateEditMatrixMove(CCmdUI *pCmdUI)` → [`OnUpdateEditMatrixMove`](../../symbols/71.md#sym-71bafeb47e7b4f3ced3d9a5750a6492cf4bc0e82)
- [L875–878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L875-L878) `void CEditorLevelView::OnEditMatrixRotate()` → [`OnEditMatrixRotate`](../../symbols/99.md#sym-993c6dc78431943fc79e968aab03da25d0b82537)
- [L880–887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L880-L887) `void CEditorLevelView::OnUpdateEditMatrixRotate(CCmdUI *pCmdUI)` → [`OnUpdateEditMatrixRotate`](../../symbols/7f.md#sym-7f357301fb49a3b651e36454bda9e671f3bdaa1c)
- [L889–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L889-L892) `void CEditorLevelView::OnEditMatrixScale()` → [`OnEditMatrixScale`](../../symbols/1d.md#sym-1daa585bdf8975dd523033dcbcd65ec16d0a4355)
- [L894–901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L894-L901) `void CEditorLevelView::OnUpdateEditMatrixScale(CCmdUI *pCmdUI)` → [`OnUpdateEditMatrixScale`](../../symbols/9f.md#sym-9f053e8a5325610df02c7a871122c81f048b8067)
- [L903–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L903-L906) `void CEditorLevelView::OnDetectSelectCrow()` → [`OnDetectSelectCrow`](../../symbols/de.md#sym-dec99c74b616c7d14da88e453645c0998b192079)
- [L908–914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L908-L914) `void CEditorLevelView::OnUpdateDetectSelectCrow(CCmdUI *pCmdUI)` → [`OnUpdateDetectSelectCrow`](../../symbols/73.md#sym-738063aba7d389bfd9eea7d6d48dc58ae86ab3ae)
- [L916–919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L916-L919) `void CEditorLevelView::OnDetectSelectGate()` → [`OnDetectSelectGate`](../../symbols/dc.md#sym-dcabe1428eb379c551656c00618c279388969f35)
- [L921–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L921-L927) `void CEditorLevelView::OnUpdateDetectSelectGate(CCmdUI *pCmdUI)` → [`OnUpdateDetectSelectGate`](../../symbols/1d.md#sym-1deeef2baa4fe0e56dd361f5126ee43ef31e29eb)
- [L929–949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L929-L949) `void CEditorLevelView::DataCleanUp()` → [`DataCleanUp`](../../symbols/9b.md#sym-9b5364f6530aa824b70c9ff4e81fbbe486e53a01)
- [L951–973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L951-L973) `void CEditorLevelView::OnLevelSaveWld()` → [`OnLevelSaveWld`](../../symbols/d2.md#sym-d2bdcc876d41bbc03407456fec5605a34ec8847a)
- [L975–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L975-L978) `void CEditorLevelView::OnRenderRendergroupline()` → [`OnRenderRendergroupline`](../../symbols/98.md#sym-98681d9b9257dda97cd5989568f62914182ca840)
- [L980–986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L980-L986) `void CEditorLevelView::OnUpdateRenderRendergroupline(CCmdUI *pCmdUI)` → [`OnUpdateRenderRendergroupline`](../../symbols/75.md#sym-750992372e186fc23b1fa247425a8d27121769cc)


### CEditorLevelView::CEditorLevelView — [L122–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L122-L154)

`CEditorLevelView::CEditorLevelView() : CD3DApplication() , m_bCreated(FALSE) , m_hCursorDefault(NULL) , m_pGLLandServer( NULL ) , m_pDxLandMan( NULL ) , m_strFileName( "<string>" ) , m_bSettingRenderDebugInfo( TRUE ) , m_bSettingRenderCrowModel( TRUE ) , m_bSettingRenderCrowSched( TRUE ) , m_bSettingRenderCrowGenPos( FALSE ) //too slow , m_bSettingRenderQuadTree( TRUE ) , m_bSettingRenderGate( TRUE ) , m_bSettingRenderLandEffect( TRUE ) , m_bSettingSoundBGM( TRUE ) , m_bSettingSoundENV( TRUE ) , m_bSettingSoundSFX( TRUE ) , m_bEDITSMAT( FALSE ) , m_bEDITBOX( FALSE ) , m_bEDITMRS( FALSE ) , m_bDETECTCROW( FALSE ) , m_bDETECTGATE( FALSE ) , m_vPos( 0.0f, 0.0f, 0.0f ) , m_pSelectSched( NULL ) , m_pSelectedGate( NULL ) , m_bRenderGroupLine(TRUE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L149) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L149) **call_expression** `memset( m_szAppPath, 0, sizeof(char) * (MAX_PATH) )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L149) **sizeof_expression** `sizeof(char)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L150) **assignment_expression** `m_bUseDepthBuffer = TRUE`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L152) **assignment_expression** `g_bLEVEL_EDIT_RUN = TRUE`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L153) **assignment_expression** `g_bWORLD_TOOL = TRUE`


### CEditorLevelView::~CEditorLevelView — [L156–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L156-L158)

`CEditorLevelView::~CEditorLevelView()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CEditorLevelView::PreCreateWindow — [L160–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L160-L166)

`BOOL CEditorLevelView::PreCreateWindow(CREATESTRUCT& cs)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L165) **call_expression** `CView::PreCreateWindow(cs)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L165) **return_statement** `return CView::PreCreateWindow(cs);`


### CEditorLevelView::OnDraw — [L170–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L170-L178)

`void CEditorLevelView::OnDraw(CDC* /*pDC*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CEditorLevelView::AssertValid — [L184–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L184-L187)

`void CEditorLevelView::AssertValid() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L186) **call_expression** `CView::AssertValid()`


### CEditorLevelView::Dump — [L189–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L189-L192)

`void CEditorLevelView::Dump(CDumpContext& dc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L191) **call_expression** `CView::Dump(dc)`


### CEditorLevelView::GetView — [L203–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L203-L219)

`CEditorLevelView * CEditorLevelView::GetView()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L205) **call_expression** `AfxGetApp()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L205) **cast_expression** `(CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L205) **init_declarator** `* pFrame = (CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L207) **call_expression** `pFrame->GetActiveView()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L207) **init_declarator** `* pView = pFrame->GetActiveView()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L209) **if_statement** `if ( !pView )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L209) **unary_expression** `!pView`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L210) **return_statement** `return NULL;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L215) **call_expression** `RUNTIME_CLASS(CEditorLevelView)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L215) **call_expression** `pView->IsKindOf( RUNTIME_CLASS(CEditorLevelView) )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L215) **if_statement** `if ( ! pView->IsKindOf( RUNTIME_CLASS(CEditorLevelView) ) )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L215) **unary_expression** `! pView->IsKindOf( RUNTIME_CLASS(CEditorLevelView) )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L216) **return_statement** `return NULL;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L218) **cast_expression** `(CEditorLevelView *) pView`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L218) **return_statement** `return (CEditorLevelView *) pView;`


### CEditorLevelView::OnLevelNew — [L221–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L221-L259)

`void CEditorLevelView::OnLevelNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L223) **if_statement** `if ( m_pGLLandServer )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L224) **call_expression** `m_pGLLandServer->CleanUp()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L226) **if_statement** `if ( m_pDxLandMan )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L227) **call_expression** `m_pDxLandMan->CleanUp()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L229) **call_expression** `SAFE_DELETE( m_pGLLandServer )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L230) **call_expression** `SAFE_DELETE( m_pDxLandMan )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L232) **call_expression** `ResetEditor()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L233) **call_expression** `DataCleanUp()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L235) **assignment_expression** `m_pGLLandServer = new GLLandMan`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L235) **new_expression** `new GLLandMan`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L236) **assignment_expression** `m_pDxLandMan = new DxLandMan`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L236) **new_expression** `new DxLandMan`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L238) **call_expression** `m_pGLLandServer->SetD3dDevice( m_pd3dDevice )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L239) **call_expression** `m_pGLLandServer->SetEmulator( TRUE )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L241) **call_expression** `m_pGLLandServer->ReSetMap()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L242) **call_expression** `m_pGLLandServer->CleanUp()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L243) **call_expression** `m_pDxLandMan->CleanUp()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L245) **assignment_expression** `GLMobSchedule::m_bRENDACT = TRUE`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L247) **call_expression** `m_pGLLandServer->InitDeviceObjects( m_pd3dDevice )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L248) **call_expression** `m_pGLLandServer->RestoreDeviceObjects( m_pd3dDevice )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L249) **call_expression** `m_pDxLandMan->ActiveMap()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L250) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L250) **call_expression** `m_pDxLandMan->LoadBasicPos ( m_pd3dDevice, D3DXVECTOR3( 0.0f, 0.0f, 0.0f ))`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L251) **call_expression** `m_pDxLandMan->InitDeviceObjects ( m_pd3dDevice )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L252) **call_expression** `m_pDxLandMan->RestoreDeviceObjects ( m_pd3dDevice )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L254) **call_expression** `ApplySettings()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L256) **assignment_expression** `m_strFileName = "<string>"`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L257) **call_expression** `AfxGetApp()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L257) **cast_expression** `(CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L257) **init_declarator** `* pFrame = (CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L258) **call_expression** `m_strFileName.c_str()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L258) **call_expression** `pFrame->SetWindowText( m_strFileName.c_str() )`


### CEditorLevelView::OnLevelOpen — [L261–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L261-L323)

`void CEditorLevelView::OnLevelOpen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L263) **init_declarator** `szFilter = "<string>"`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L264) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L264) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L265) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLLevelFile::GetLevelPath()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L265) **call_expression** `GLLevelFile::GetLevelPath()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L266) **binary_expression** `dlg.DoModal() == IDOK`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L266) **call_expression** `dlg.DoModal()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L266) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L269) **call_expression** `dlg.GetFileName()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L269) **call_expression** `sLev.LoadFile ( dlg.GetFileName(), FALSE, m_pd3dDevice )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L269) **init_declarator** `bOk = sLev.LoadFile ( dlg.GetFileName(), FALSE, m_pd3dDevice )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L270) **if_statement** `if ( bOk )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L272) **if_statement** `if ( m_pGLLandServer )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L273) **call_expression** `m_pGLLandServer->CleanUp()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L275) **if_statement** `if ( m_pDxLandMan )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L276) **call_expression** `m_pDxLandMan->CleanUp()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L278) **call_expression** `SAFE_DELETE( m_pGLLandServer )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L279) **call_expression** `SAFE_DELETE( m_pDxLandMan )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L281) **call_expression** `ResetEditor()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L282) **call_expression** `DataCleanUp()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L284) **assignment_expression** `m_pGLLandServer = new GLLandMan`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L284) **new_expression** `new GLLandMan`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L285) **assignment_expression** `m_pDxLandMan = new DxLandMan`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L285) **new_expression** `new DxLandMan`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L287) **call_expression** `m_pGLLandServer->SetD3dDevice( m_pd3dDevice )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L288) **call_expression** `m_pGLLandServer->SetEmulator( TRUE )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L290) **call_expression** `m_pGLLandServer->CleanUp()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L291) **call_expression** `m_pDxLandMan->CleanUp()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L293) **assignment_expression** `GLMobSchedule::m_bRENDACT = TRUE`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L295) **call_expression** `dlg.GetFileName()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L295) **call_expression** `m_pGLLandServer->LoadFile( dlg.GetFileName() )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L295) **init_declarator** `bOK = m_pGLLandServer->LoadFile( dlg.GetFileName() )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L296) **if_statement** `if ( !bOK )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L296) **unary_expression** `!bOK`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L298) **call_expression** `SAFE_DELETE( m_pGLLandServer )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L299) **call_expression** `SAFE_DELETE( m_pDxLandMan )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L300) **return_statement** `return;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L303) **assignment_expression** `bOK = m_pDxLandMan->LoadFile( m_pGLLandServer->GetWldFileName(), m_pd3dDevice, TRUE )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L303) **call_expression** `m_pDxLandMan->LoadFile( m_pGLLandServer->GetWldFileName(), m_pd3dDevice, TRUE )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L303) **call_expression** `m_pGLLandServer->GetWldFileName()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L304) **if_statement** `if ( !bOK )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L304) **unary_expression** `!bOK`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L306) **call_expression** `SAFE_DELETE( m_pGLLandServer )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L307) **call_expression** `SAFE_DELETE( m_pDxLandMan )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L308) **return_statement** `return;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L311) **call_expression** `m_pDxLandMan->ActiveMap()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L312) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L312) **call_expression** `m_pDxLandMan->LoadBasicPos ( m_pd3dDevice, D3DXVECTOR3( 0.0f, 0.0f, 0.0f ))`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L313) **call_expression** `m_pDxLandMan->InitDeviceObjects ( m_pd3dDevice )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L314) **call_expression** `m_pDxLandMan->RestoreDeviceObjects ( m_pd3dDevice )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L316) **call_expression** `ApplySettings()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L318) **assignment_expression** `m_strFileName = dlg.GetFileName()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L318) **call_expression** `dlg.GetFileName()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L319) **call_expression** `AfxGetApp()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L319) **cast_expression** `(CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L319) **init_declarator** `* pFrame = (CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L320) **call_expression** `m_strFileName.c_str()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L320) **call_expression** `pFrame->SetWindowText( m_strFileName.c_str() )`


### CEditorLevelView::OnLevelOpenex — [L325–398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L325-L398)

`void CEditorLevelView::OnLevelOpenex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L327) **init_declarator** `strLEV = "<string>"`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L328) **init_declarator** `strWLD = "<string>"`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L331) **init_declarator** `szFilter = "<string>"`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L332) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L332) **init_declarator** `dlg ( TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L333) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLLevelFile::GetLevelPath()`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L333) **call_expression** `GLLevelFile::GetLevelPath()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L334) **binary_expression** `dlg.DoModal() == IDOK`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L334) **call_expression** `dlg.DoModal()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L334) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L335) **assignment_expression** `strLEV = dlg.GetFileName()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L335) **call_expression** `dlg.GetFileName()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L339) **init_declarator** `szFilter = "<string>"`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L340) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L340) **init_declarator** `dlg ( TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L341) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxLandMan::GetPath ()`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L341) **call_expression** `DxLandMan::GetPath ()`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L342) **binary_expression** `dlg.DoModal() == IDOK`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L342) **call_expression** `dlg.DoModal()`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L342) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L343) **assignment_expression** `strWLD = dlg.GetFileName()`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L343) **call_expression** `dlg.GetFileName()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L346) **binary_expression** `strLEV.size() == 0`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L346) **binary_expression** `strLEV.size() == 0 \|\| strWLD.size() == 0`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L346) **binary_expression** `strWLD.size() == 0`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L346) **call_expression** `strLEV.size()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L346) **call_expression** `strWLD.size()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L346) **if_statement** `if ( strLEV.size() == 0 \|\| strWLD.size() == 0 )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L347) **return_statement** `return;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L349) **if_statement** `if ( m_pGLLandServer )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L350) **call_expression** `m_pGLLandServer->CleanUp()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L352) **if_statement** `if ( m_pDxLandMan )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L353) **call_expression** `m_pDxLandMan->CleanUp()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L355) **call_expression** `SAFE_DELETE( m_pGLLandServer )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L356) **call_expression** `SAFE_DELETE( m_pDxLandMan )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L358) **call_expression** `ResetEditor()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L359) **call_expression** `DataCleanUp()`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L361) **assignment_expression** `m_pGLLandServer = new GLLandMan`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L361) **new_expression** `new GLLandMan`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L362) **assignment_expression** `m_pDxLandMan = new DxLandMan`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L362) **new_expression** `new DxLandMan`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L364) **call_expression** `m_pGLLandServer->SetD3dDevice( m_pd3dDevice )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L365) **call_expression** `m_pGLLandServer->SetEmulator( TRUE )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L367) **call_expression** `m_pGLLandServer->CleanUp()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L368) **call_expression** `m_pDxLandMan->CleanUp()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L370) **assignment_expression** `GLMobSchedule::m_bRENDACT = TRUE`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L372) **call_expression** `m_pGLLandServer->LoadFile( strLEV.c_str(), strWLD.c_str() )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L372) **call_expression** `strLEV.c_str()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L372) **call_expression** `strWLD.c_str()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L372) **init_declarator** `bOK = m_pGLLandServer->LoadFile( strLEV.c_str(), strWLD.c_str() )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L373) **if_statement** `if ( !bOK )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L373) **unary_expression** `!bOK`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L375) **call_expression** `SAFE_DELETE( m_pGLLandServer )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L376) **call_expression** `SAFE_DELETE( m_pDxLandMan )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L377) **return_statement** `return;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L380) **assignment_expression** `bOK = m_pDxLandMan->LoadFile( strWLD.c_str(), m_pd3dDevice, FALSE )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L380) **call_expression** `m_pDxLandMan->LoadFile( strWLD.c_str(), m_pd3dDevice, FALSE )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L380) **call_expression** `strWLD.c_str()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L381) **if_statement** `if ( !bOK )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L381) **unary_expression** `!bOK`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L383) **call_expression** `SAFE_DELETE( m_pGLLandServer )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L384) **call_expression** `SAFE_DELETE( m_pDxLandMan )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L385) **return_statement** `return;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L388) **call_expression** `m_pDxLandMan->ActiveMap()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L389) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L389) **call_expression** `m_pDxLandMan->LoadBasicPos ( m_pd3dDevice, D3DXVECTOR3( 0.0f, 0.0f, 0.0f ))`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L390) **call_expression** `m_pDxLandMan->InitDeviceObjects ( m_pd3dDevice )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L391) **call_expression** `m_pDxLandMan->RestoreDeviceObjects ( m_pd3dDevice )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L393) **call_expression** `ApplySettings()`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L395) **assignment_expression** `m_strFileName = strLEV.c_str()`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L395) **call_expression** `strLEV.c_str()`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L396) **call_expression** `AfxGetApp()`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L396) **cast_expression** `(CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L396) **init_declarator** `* pFrame = (CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L397) **call_expression** `m_strFileName.c_str()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L397) **call_expression** `pFrame->SetWindowText( m_strFileName.c_str() )`


### CEditorLevelView::OnLevelSave — [L400–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L400-L443)

`void CEditorLevelView::OnLevelSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L402) **if_statement** `if ( m_pGLLandServer )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L404) **init_declarator** `szFilter = "<string>"`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L405) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L405) **call_expression** `m_strFileName.c_str()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L405) **init_declarator** `dlg ( false,"<string>", m_strFileName.c_str(),OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L406) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLLevelFile::GetLevelPath()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L406) **call_expression** `GLLevelFile::GetLevelPath()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L407) **binary_expression** `dlg.DoModal() == IDOK`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L407) **call_expression** `dlg.DoModal()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L407) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L410) **call_expression** `m_pGLLandServer->GetMobSchMan()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L410) **call_expression** `m_pGLLandServer->GetMobSchMan()->GetMobSchList()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L410) **init_declarator** `*pMobScheduleList = m_pGLLandServer->GetMobSchMan()->GetMobSchList()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L411) **init_declarator** `*pHead = pMobScheduleList->m_pHead`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L413) **while_statement** `while(pHead)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L415) **init_declarator** `*pSchdule = pHead->Data`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L416) **init_declarator** `voffset( 0.0f, 0.0f, 0.0f )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L419) **call_expression** `m_pGLLandServer->GetNavi()`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L419) **call_expression** `pSchdule->ModifierSchList( &voffset, m_pGLLandServer->GetNavi() )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L422) **if_statement** `if ( pSchdule->m_bRendGenPos )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L423) **call_expression** `m_pGLLandServer->GetNavi()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L423) **call_expression** `pSchdule->GenerateRendGenPos( m_pGLLandServer->GetNavi() )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L425) **call_expression** `pSchdule->m_vectorRendGenPos.clear()`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L427) **assignment_expression** `pHead = pHead->pNext`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L430) **call_expression** `dlg.GetFileName()`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L430) **call_expression** `m_pGLLandServer->SaveFile( dlg.GetFileName() )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L430) **init_declarator** `bOk = m_pGLLandServer->SaveFile( dlg.GetFileName() )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L431) **if_statement** `if ( bOk )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L433) **assignment_expression** `m_strFileName = dlg.GetFileName()`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L433) **call_expression** `dlg.GetFileName()`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L434) **call_expression** `AfxGetApp()`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L434) **cast_expression** `(CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L434) **init_declarator** `* pFrame = (CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L435) **call_expression** `m_strFileName.c_str()`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L435) **call_expression** `pFrame->SetWindowText( m_strFileName.c_str() )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L437) **call_expression** `CDebugSet::MsgBox( "<string>", m_strFileName.c_str() )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L437) **call_expression** `m_strFileName.c_str()`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L439) **call_expression** `CDebugSet::MsgBox( "<string>", dlg.GetFileName() )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L439) **call_expression** `dlg.GetFileName()`


### CEditorLevelView::ApplySettings — [L445–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L445-L453)

`void CEditorLevelView::ApplySettings()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L450) **call_expression** `DxBgmSound::GetInstance()`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L450) **call_expression** `DxBgmSound::GetInstance().SetMute ( !m_bSettingSoundBGM )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L450) **unary_expression** `!m_bSettingSoundBGM`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L451) **call_expression** `DxSoundMan::GetInstance()`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L451) **call_expression** `DxSoundMan::GetInstance().SetMapMute ( !m_bSettingSoundENV )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L451) **unary_expression** `!m_bSettingSoundENV`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L452) **call_expression** `DxSoundMan::GetInstance()`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L452) **call_expression** `DxSoundMan::GetInstance().SetSfxMute ( !m_bSettingSoundSFX )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L452) **unary_expression** `!m_bSettingSoundSFX`


### CEditorLevelView::LoadWLD — [L455–482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L455-L482)

`void CEditorLevelView::LoadWLD( std::string strName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L457) **if_statement** `if ( m_pDxLandMan )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L458) **call_expression** `m_pDxLandMan->CleanUp()`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L460) **call_expression** `SAFE_DELETE( m_pDxLandMan )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L462) **assignment_expression** `m_pDxLandMan = new DxLandMan`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L462) **new_expression** `new DxLandMan`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L463) **call_expression** `m_pDxLandMan->CleanUp()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L465) **assignment_expression** `GLMobSchedule::m_bRENDACT = TRUE`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L467) **init_declarator** `hr = S_OK`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L469) **assignment_expression** `hr = m_pDxLandMan->LoadFile( strName.c_str(), m_pd3dDevice, FALSE )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L469) **call_expression** `m_pDxLandMan->LoadFile( strName.c_str(), m_pd3dDevice, FALSE )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L469) **call_expression** `strName.c_str()`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L470) **call_expression** `FAILED(hr)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L470) **if_statement** `if ( FAILED(hr) )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L472) **call_expression** `SAFE_DELETE( m_pDxLandMan )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L473) **return_statement** `return;`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L476) **call_expression** `m_pDxLandMan->ActiveMap()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L477) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L477) **call_expression** `m_pDxLandMan->LoadBasicPos ( m_pd3dDevice, D3DXVECTOR3( 0.0f, 0.0f, 0.0f ))`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L478) **call_expression** `m_pDxLandMan->InitDeviceObjects ( m_pd3dDevice )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L479) **call_expression** `m_pDxLandMan->RestoreDeviceObjects ( m_pd3dDevice )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L481) **call_expression** `ApplySettings()`


### CEditorLevelView::ResetEditor — [L484–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L484-L498)

`void CEditorLevelView::ResetEditor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L486) **call_expression** `AfxGetMainWnd()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L486) **cast_expression** `(CMainFrame*) AfxGetMainWnd()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L486) **init_declarator** `*pMainFrame = (CMainFrame*) AfxGetMainWnd()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L487) **if_statement** `if ( pMainFrame )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L489) **init_declarator** `* pSheetTab = pMainFrame->m_wndEditor.m_pSheetTab`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L490) **if_statement** `if ( pSheetTab )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L491) **call_expression** `pSheetTab->ResetEditor()`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L493) **call_expression** `ResetMouseEdit()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L496) **assignment_expression** `m_pSelectedGate = NULL`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L497) **assignment_expression** `m_pSelectSched = NULL`


### CEditorLevelView::ResetMouseEdit — [L500–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L500-L508)

`void CEditorLevelView::ResetMouseEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L502) **assignment_expression** `m_bEDITSMAT = FALSE`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L503) **assignment_expression** `m_bEDITBOX = FALSE`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L504) **assignment_expression** `m_bEDITMRS = FALSE`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L506) **call_expression** `m_DxEditMRS.SetMatrix( NULL )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L507) **call_expression** `m_DxEditMat.SetAffineMatrix( NULL )`


### CEditorLevelView::EditSmatSet — [L510–514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L510-L514)

`void CEditorLevelView::EditSmatSet( BOOL bENABLE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L512) **call_expression** `ResetMouseEdit()`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L513) **assignment_expression** `m_bEDITSMAT = bENABLE`


### CEditorLevelView::EditBoxSet — [L516–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L516-L520)

`void CEditorLevelView::EditBoxSet( BOOL bENABLE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L518) **call_expression** `ResetMouseEdit()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L519) **assignment_expression** `m_bEDITBOX = bENABLE`


### CEditorLevelView::EditMRSSet — [L522–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L522-L526)

`void CEditorLevelView::EditMRSSet( BOOL bENABLE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L524) **call_expression** `ResetMouseEdit()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L525) **assignment_expression** `m_bEDITMRS = bENABLE`


### CEditorLevelView::OnSettingRenderDebuginfo — [L528–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L528-L531)

`void CEditorLevelView::OnSettingRenderDebuginfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L530) **assignment_expression** `m_bSettingRenderDebugInfo = !m_bSettingRenderDebugInfo`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L530) **unary_expression** `!m_bSettingRenderDebugInfo`


### CEditorLevelView::OnUpdateSettingRenderDebuginfo — [L533–537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L533-L537)

`void CEditorLevelView::OnUpdateSettingRenderDebuginfo(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L535) **if_statement** `if ( pCmdUI )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L536) **call_expression** `pCmdUI->SetCheck( m_bSettingRenderDebugInfo )`


### CEditorLevelView::OnSettingRenderCrowmodel — [L539–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L539-L542)

`void CEditorLevelView::OnSettingRenderCrowmodel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L541) **assignment_expression** `m_bSettingRenderCrowModel = !m_bSettingRenderCrowModel`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L541) **unary_expression** `!m_bSettingRenderCrowModel`


### CEditorLevelView::OnUpdateSettingRenderCrowmodel — [L544–548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L544-L548)

`void CEditorLevelView::OnUpdateSettingRenderCrowmodel(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L546) **if_statement** `if ( pCmdUI )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L547) **call_expression** `pCmdUI->SetCheck( m_bSettingRenderCrowModel )`


### CEditorLevelView::OnSettingRenderCrowschedule — [L550–553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L550-L553)

`void CEditorLevelView::OnSettingRenderCrowschedule()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L552) **assignment_expression** `m_bSettingRenderCrowSched = !m_bSettingRenderCrowSched`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L552) **unary_expression** `!m_bSettingRenderCrowSched`


### CEditorLevelView::OnUpdateSettingRenderCrowschedule — [L555–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L555-L559)

`void CEditorLevelView::OnUpdateSettingRenderCrowschedule(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L557) **if_statement** `if ( pCmdUI )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L558) **call_expression** `pCmdUI->SetCheck( m_bSettingRenderCrowSched )`


### CEditorLevelView::OnSettingRenderCrowgenpos — [L561–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L561-L564)

`void CEditorLevelView::OnSettingRenderCrowgenpos()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L563) **assignment_expression** `m_bSettingRenderCrowGenPos = !m_bSettingRenderCrowGenPos`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L563) **unary_expression** `!m_bSettingRenderCrowGenPos`


### CEditorLevelView::OnUpdateSettingRenderCrowgenpos — [L566–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L566-L570)

`void CEditorLevelView::OnUpdateSettingRenderCrowgenpos(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L568) **if_statement** `if ( pCmdUI )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L569) **call_expression** `pCmdUI->SetCheck( m_bSettingRenderCrowGenPos )`


### CEditorLevelView::OnSettingRenderQuadtree — [L572–575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L572-L575)

`void CEditorLevelView::OnSettingRenderQuadtree()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L574) **assignment_expression** `m_bSettingRenderQuadTree = !m_bSettingRenderQuadTree`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L574) **unary_expression** `!m_bSettingRenderQuadTree`


### CEditorLevelView::OnUpdateSettingRenderQuadtree — [L577–581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L577-L581)

`void CEditorLevelView::OnUpdateSettingRenderQuadtree(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L579) **if_statement** `if ( pCmdUI )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L580) **call_expression** `pCmdUI->SetCheck( m_bSettingRenderQuadTree )`


### CEditorLevelView::OnRenderRenderGate — [L583–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L583-L586)

`void CEditorLevelView::OnRenderRenderGate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L585) **assignment_expression** `m_bSettingRenderGate = !m_bSettingRenderGate`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L585) **unary_expression** `!m_bSettingRenderGate`


### CEditorLevelView::OnUpdateRenderRenderGate — [L588–592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L588-L592)

`void CEditorLevelView::OnUpdateRenderRenderGate(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L590) **if_statement** `if ( pCmdUI )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L591) **call_expression** `pCmdUI->SetCheck( m_bSettingRenderGate )`


### CEditorLevelView::OnSettingRenderLandeffect — [L594–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L594-L597)

`void CEditorLevelView::OnSettingRenderLandeffect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L596) **assignment_expression** `m_bSettingRenderLandEffect = !m_bSettingRenderLandEffect`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L596) **unary_expression** `!m_bSettingRenderLandEffect`


### CEditorLevelView::OnUpdateSettingRenderLandeffect — [L599–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L599-L603)

`void CEditorLevelView::OnUpdateSettingRenderLandeffect(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L601) **if_statement** `if ( pCmdUI )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L602) **call_expression** `pCmdUI->SetCheck( m_bSettingRenderLandEffect )`


### CEditorLevelView::OnCameraResetcamerapos — [L605–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L605-L608)

`void CEditorLevelView::OnCameraResetcamerapos()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L607) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L607) **call_expression** `DxViewPort::GetInstance()`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L607) **call_expression** `DxViewPort::GetInstance().CameraJump( D3DXVECTOR3( 0.0f, 0.0f, 0.0f ) )`


### CEditorLevelView::OnSettingCameraspeeddefault — [L610–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L610-L613)

`void CEditorLevelView::OnSettingCameraspeeddefault()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L612) **call_expression** `DxViewPort::GetInstance()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L612) **call_expression** `DxViewPort::GetInstance().MoveVelocityReset()`


### CEditorLevelView::OnUpdateSettingCameraspeeddefault — [L615–620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L615-L620)

`void CEditorLevelView::OnUpdateSettingCameraspeeddefault(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L617) **call_expression** `DxViewPort::GetInstance()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L617) **call_expression** `DxViewPort::GetInstance().MoveVelocityGet()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L617) **init_declarator** `fVelocity = DxViewPort::GetInstance().MoveVelocityGet()`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L618) **if_statement** `if ( pCmdUI )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L619) **binary_expression** `fVelocity == VIEWPORT_MOVEVELO_DEFAULT`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L619) **call_expression** `pCmdUI->SetCheck( fVelocity == VIEWPORT_MOVEVELO_DEFAULT )`


### CEditorLevelView::OnSettingCameraspeed500 — [L622–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L622-L625)

`void CEditorLevelView::OnSettingCameraspeed500()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L624) **call_expression** `DxViewPort::GetInstance()`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L624) **call_expression** `DxViewPort::GetInstance().MoveVelocitySet( 500.0f )`


### CEditorLevelView::OnUpdateSettingCameraspeed500 — [L627–632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L627-L632)

`void CEditorLevelView::OnUpdateSettingCameraspeed500(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L629) **call_expression** `DxViewPort::GetInstance()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L629) **call_expression** `DxViewPort::GetInstance().MoveVelocityGet()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L629) **init_declarator** `fVelocity = DxViewPort::GetInstance().MoveVelocityGet()`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L630) **if_statement** `if ( pCmdUI )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L631) **binary_expression** `fVelocity == 500.0f`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L631) **call_expression** `pCmdUI->SetCheck( fVelocity == 500.0f )`


### CEditorLevelView::OnSettingCameraspeed1000 — [L634–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L634-L637)

`void CEditorLevelView::OnSettingCameraspeed1000()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L636) **call_expression** `DxViewPort::GetInstance()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L636) **call_expression** `DxViewPort::GetInstance().MoveVelocitySet( 1000.0f )`


### CEditorLevelView::OnUpdateSettingCameraspeed1000 — [L639–644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L639-L644)

`void CEditorLevelView::OnUpdateSettingCameraspeed1000(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L641) **call_expression** `DxViewPort::GetInstance()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L641) **call_expression** `DxViewPort::GetInstance().MoveVelocityGet()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L641) **init_declarator** `fVelocity = DxViewPort::GetInstance().MoveVelocityGet()`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L642) **if_statement** `if ( pCmdUI )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L643) **binary_expression** `fVelocity == 1000.0f`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L643) **call_expression** `pCmdUI->SetCheck( fVelocity == 1000.0f )`


### CEditorLevelView::OnSettingCameraspeed1500 — [L646–649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L646-L649)

`void CEditorLevelView::OnSettingCameraspeed1500()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L648) **call_expression** `DxViewPort::GetInstance()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L648) **call_expression** `DxViewPort::GetInstance().MoveVelocitySet( 1500.0f )`


### CEditorLevelView::OnUpdateSettingCameraspeed1500 — [L651–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L651-L656)

`void CEditorLevelView::OnUpdateSettingCameraspeed1500(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L653) **call_expression** `DxViewPort::GetInstance()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L653) **call_expression** `DxViewPort::GetInstance().MoveVelocityGet()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L653) **init_declarator** `fVelocity = DxViewPort::GetInstance().MoveVelocityGet()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L654) **if_statement** `if ( pCmdUI )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L655) **binary_expression** `fVelocity == 1500.0f`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L655) **call_expression** `pCmdUI->SetCheck( fVelocity == 1500.0f )`


### CEditorLevelView::OnSettingSoundBgm — [L658–662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L658-L662)

`void CEditorLevelView::OnSettingSoundBgm()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L660) **assignment_expression** `m_bSettingSoundBGM = !m_bSettingSoundBGM`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L660) **unary_expression** `!m_bSettingSoundBGM`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L661) **call_expression** `DxBgmSound::GetInstance()`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L661) **call_expression** `DxBgmSound::GetInstance().SetMute ( !m_bSettingSoundBGM )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L661) **unary_expression** `!m_bSettingSoundBGM`


### CEditorLevelView::OnUpdateSettingSoundBgm — [L664–667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L664-L667)

`void CEditorLevelView::OnUpdateSettingSoundBgm(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L666) **call_expression** `pCmdUI->SetCheck( m_bSettingSoundBGM )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L666) **if_statement** `if ( pCmdUI )`


### CEditorLevelView::OnSettingSoundEnv — [L669–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L669-L673)

`void CEditorLevelView::OnSettingSoundEnv()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L671) **assignment_expression** `m_bSettingSoundENV = !m_bSettingSoundENV`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L671) **unary_expression** `!m_bSettingSoundENV`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L672) **call_expression** `DxSoundMan::GetInstance()`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L672) **call_expression** `DxSoundMan::GetInstance().SetMapMute ( !m_bSettingSoundENV )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L672) **unary_expression** `!m_bSettingSoundENV`


### CEditorLevelView::OnUpdateSettingSoundEnv — [L675–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L675-L678)

`void CEditorLevelView::OnUpdateSettingSoundEnv(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L677) **call_expression** `pCmdUI->SetCheck( m_bSettingSoundENV )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L677) **if_statement** `if ( pCmdUI )`


### CEditorLevelView::OnSettingSoundSfx — [L680–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L680-L684)

`void CEditorLevelView::OnSettingSoundSfx()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L682) **assignment_expression** `m_bSettingSoundSFX = !m_bSettingSoundSFX`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L682) **unary_expression** `!m_bSettingSoundSFX`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L683) **call_expression** `DxSoundMan::GetInstance()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L683) **call_expression** `DxSoundMan::GetInstance().SetSfxMute ( !m_bSettingSoundSFX )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L683) **unary_expression** `!m_bSettingSoundSFX`


### CEditorLevelView::OnUpdateSettingSoundSfx — [L686–689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L686-L689)

`void CEditorLevelView::OnUpdateSettingSoundSfx(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L688) **call_expression** `pCmdUI->SetCheck( m_bSettingSoundSFX )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L688) **if_statement** `if ( pCmdUI )`


### CEditorLevelView::OnSettingFograngeDefault — [L691–694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L691-L694)

`void CEditorLevelView::OnSettingFograngeDefault()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L693) **call_expression** `DxFogMan::GetInstance()`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L693) **call_expression** `DxFogMan::GetInstance().ManualRangeSet( FALSE, 0.0f, 0.0f )`


### CEditorLevelView::OnUpdateSettingFograngeDefault — [L696–701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L696-L701)

`void CEditorLevelView::OnUpdateSettingFograngeDefault(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L698) **call_expression** `DxFogMan::GetInstance()`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L698) **call_expression** `DxFogMan::GetInstance().ManualRangeIsDefault()`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L698) **init_declarator** `bENABLE = DxFogMan::GetInstance().ManualRangeIsDefault()`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L699) **if_statement** `if ( pCmdUI )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L700) **call_expression** `pCmdUI->SetCheck( bENABLE )`


### CEditorLevelView::OnSettingFogrange5k — [L703–709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L703-L709)

`void CEditorLevelView::OnSettingFogrange5k()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L705) **init_declarator** `fNEAR = 0.0f`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L706) **init_declarator** `fFAR = 0.0f`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L707) **call_expression** `DxFogMan::GetInstance()`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L707) **call_expression** `DxFogMan::GetInstance().ManualRangeGet( fNEAR, fFAR )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L708) **call_expression** `DxFogMan::GetInstance()`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L708) **call_expression** `DxFogMan::GetInstance().ManualRangeSet( TRUE, fNEAR, 5000.0f )`


### CEditorLevelView::OnUpdateSettingFogrange5k — [L711–718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L711-L718)

`void CEditorLevelView::OnUpdateSettingFogrange5k(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L713) **init_declarator** `fNEAR = 0.0f`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L714) **init_declarator** `fFAR = 0.0f`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L715) **call_expression** `DxFogMan::GetInstance()`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L715) **call_expression** `DxFogMan::GetInstance().ManualRangeGet( fNEAR, fFAR )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L716) **if_statement** `if ( pCmdUI )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L717) **binary_expression** `fFAR == 5000.0f`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L717) **call_expression** `pCmdUI->SetCheck( fFAR == 5000.0f )`


### CEditorLevelView::OnSettingFogrange10k — [L720–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L720-L726)

`void CEditorLevelView::OnSettingFogrange10k()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L722) **init_declarator** `fNEAR = 0.0f`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L723) **init_declarator** `fFAR = 0.0f`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L724) **call_expression** `DxFogMan::GetInstance()`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L724) **call_expression** `DxFogMan::GetInstance().ManualRangeGet( fNEAR, fFAR )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L725) **call_expression** `DxFogMan::GetInstance()`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L725) **call_expression** `DxFogMan::GetInstance().ManualRangeSet( TRUE, fNEAR, 10000.0f )`


### CEditorLevelView::OnUpdateSettingFogrange10k — [L728–735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L728-L735)

`void CEditorLevelView::OnUpdateSettingFogrange10k(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L730) **init_declarator** `fNEAR = 0.0f`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L731) **init_declarator** `fFAR = 0.0f`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L732) **call_expression** `DxFogMan::GetInstance()`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L732) **call_expression** `DxFogMan::GetInstance().ManualRangeGet( fNEAR, fFAR )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L733) **if_statement** `if ( pCmdUI )`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L734) **binary_expression** `fFAR == 10000.0f`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L734) **call_expression** `pCmdUI->SetCheck( fFAR == 10000.0f )`


### CEditorLevelView::OnSettingFogrange20k — [L737–743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L737-L743)

`void CEditorLevelView::OnSettingFogrange20k()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L739) **init_declarator** `fNEAR = 0.0f`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L740) **init_declarator** `fFAR = 0.0f`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L741) **call_expression** `DxFogMan::GetInstance()`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L741) **call_expression** `DxFogMan::GetInstance().ManualRangeGet( fNEAR, fFAR )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L742) **call_expression** `DxFogMan::GetInstance()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L742) **call_expression** `DxFogMan::GetInstance().ManualRangeSet( TRUE, fNEAR, 20000.0f )`


### CEditorLevelView::OnUpdateSettingFogrange20k — [L745–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L745-L752)

`void CEditorLevelView::OnUpdateSettingFogrange20k(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L747) **init_declarator** `fNEAR = 0.0f`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L748) **init_declarator** `fFAR = 0.0f`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L749) **call_expression** `DxFogMan::GetInstance()`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L749) **call_expression** `DxFogMan::GetInstance().ManualRangeGet( fNEAR, fFAR )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L750) **if_statement** `if ( pCmdUI )`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L751) **binary_expression** `fFAR == 20000.0f`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L751) **call_expression** `pCmdUI->SetCheck( fFAR == 20000.0f )`


### CEditorLevelView::OnSettingFogrange50k — [L754–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L754-L760)

`void CEditorLevelView::OnSettingFogrange50k()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L756) **init_declarator** `fNEAR = 0.0f`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L757) **init_declarator** `fFAR = 0.0f`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L758) **call_expression** `DxFogMan::GetInstance()`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L758) **call_expression** `DxFogMan::GetInstance().ManualRangeGet( fNEAR, fFAR )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L759) **call_expression** `DxFogMan::GetInstance()`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L759) **call_expression** `DxFogMan::GetInstance().ManualRangeSet( TRUE, fNEAR, 50000.0f )`


### CEditorLevelView::OnUpdateSettingFogrange50k — [L762–769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L762-L769)

`void CEditorLevelView::OnUpdateSettingFogrange50k(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L764) **init_declarator** `fNEAR = 0.0f`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L765) **init_declarator** `fFAR = 0.0f`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L766) **call_expression** `DxFogMan::GetInstance()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L766) **call_expression** `DxFogMan::GetInstance().ManualRangeGet( fNEAR, fFAR )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L767) **if_statement** `if ( pCmdUI )`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L768) **binary_expression** `fFAR == 50000.0f`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L768) **call_expression** `pCmdUI->SetCheck( fFAR == 50000.0f )`


### CEditorLevelView::OnCameraJumptosphere — [L771–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L771-L775)

`void CEditorLevelView::OnCameraJumptosphere()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L774) **call_expression** `DxViewPort::GetInstance()`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L774) **call_expression** `DxViewPort::GetInstance().CameraJump( m_vPos )`


### CEditorLevelView::OnEditSmatrixMove — [L777–780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L777-L780)

`void CEditorLevelView::OnEditSmatrixMove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L779) **call_expression** `m_DxEditMat.SetType( TRANS_MAT )`


### CEditorLevelView::OnUpdateEditSmatrixMove — [L782–789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L782-L789)

`void CEditorLevelView::OnUpdateEditSmatrixMove(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L784) **if_statement** `if ( pCmdUI )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L786) **call_expression** `pCmdUI->Enable(m_bEDITSMAT)`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L787) **binary_expression** `m_DxEditMat.GetType() == TRANS_MAT`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L787) **binary_expression** `m_bEDITSMAT && m_DxEditMat.GetType() == TRANS_MAT`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L787) **call_expression** `m_DxEditMat.GetType()`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L787) **call_expression** `pCmdUI->SetCheck( m_bEDITSMAT && m_DxEditMat.GetType() == TRANS_MAT )`


### CEditorLevelView::OnEditSmatrixRotate — [L791–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L791-L794)

`void CEditorLevelView::OnEditSmatrixRotate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L793) **call_expression** `m_DxEditMat.SetType( ROTATE_MAT )`


### CEditorLevelView::OnUpdateEditSmatrixRotate — [L796–803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L796-L803)

`void CEditorLevelView::OnUpdateEditSmatrixRotate(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L798) **if_statement** `if ( pCmdUI )`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L800) **call_expression** `pCmdUI->Enable(m_bEDITSMAT)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L801) **binary_expression** `m_DxEditMat.GetType() == ROTATE_MAT`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L801) **binary_expression** `m_bEDITSMAT && m_DxEditMat.GetType() == ROTATE_MAT`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L801) **call_expression** `m_DxEditMat.GetType()`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L801) **call_expression** `pCmdUI->SetCheck( m_bEDITSMAT && m_DxEditMat.GetType() == ROTATE_MAT )`


### CEditorLevelView::OnEditSmatrixScale — [L805–808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L805-L808)

`void CEditorLevelView::OnEditSmatrixScale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L807) **call_expression** `m_DxEditMat.SetType( SCALE_MAT )`


### CEditorLevelView::OnUpdateEditSmatrixScale — [L810–817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L810-L817)

`void CEditorLevelView::OnUpdateEditSmatrixScale(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L812) **if_statement** `if ( pCmdUI )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L814) **call_expression** `pCmdUI->Enable(m_bEDITSMAT)`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L815) **binary_expression** `m_DxEditMat.GetType() == SCALE_MAT`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L815) **binary_expression** `m_bEDITSMAT && m_DxEditMat.GetType() == SCALE_MAT`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L815) **call_expression** `m_DxEditMat.GetType()`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L815) **call_expression** `pCmdUI->SetCheck( m_bEDITSMAT && m_DxEditMat.GetType() == SCALE_MAT )`


### CEditorLevelView::OnEditBoxMove — [L819–822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L819-L822)

`void CEditorLevelView::OnEditBoxMove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L821) **call_expression** `m_DxEditBox.SetEdit( DxEditBox::EM_MOVE )`


### CEditorLevelView::OnUpdateEditBoxMove — [L824–831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L824-L831)

`void CEditorLevelView::OnUpdateEditBoxMove(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L826) **if_statement** `if ( pCmdUI )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L828) **call_expression** `pCmdUI->Enable(m_bEDITBOX)`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L829) **binary_expression** `m_DxEditBox.GetEdit() == DxEditBox::EM_MOVE`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L829) **binary_expression** `m_bEDITBOX && m_DxEditBox.GetEdit() == DxEditBox::EM_MOVE`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L829) **call_expression** `m_DxEditBox.GetEdit()`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L829) **call_expression** `pCmdUI->SetCheck( m_bEDITBOX && m_DxEditBox.GetEdit() == DxEditBox::EM_MOVE )`


### CEditorLevelView::OnEditBoxScale — [L833–836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L833-L836)

`void CEditorLevelView::OnEditBoxScale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L835) **call_expression** `m_DxEditBox.SetEdit( DxEditBox::EM_SCALE )`


### CEditorLevelView::OnUpdateEditBoxScale — [L838–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L838-L845)

`void CEditorLevelView::OnUpdateEditBoxScale(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L840) **if_statement** `if ( pCmdUI )`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L842) **call_expression** `pCmdUI->Enable(m_bEDITBOX)`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L843) **binary_expression** `m_DxEditBox.GetEdit() == DxEditBox::EM_SCALE`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L843) **binary_expression** `m_bEDITBOX && m_DxEditBox.GetEdit() == DxEditBox::EM_SCALE`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L843) **call_expression** `m_DxEditBox.GetEdit()`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L843) **call_expression** `pCmdUI->SetCheck( m_bEDITBOX && m_DxEditBox.GetEdit() == DxEditBox::EM_SCALE )`


### CEditorLevelView::OnEditBoxSelscale — [L847–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L847-L850)

`void CEditorLevelView::OnEditBoxSelscale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L849) **call_expression** `m_DxEditBox.SetEdit( DxEditBox::EM_SELECTSCALE )`


### CEditorLevelView::OnUpdateEditBoxSelscale — [L852–859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L852-L859)

`void CEditorLevelView::OnUpdateEditBoxSelscale(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L854) **if_statement** `if ( pCmdUI )`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L856) **call_expression** `pCmdUI->Enable(m_bEDITBOX)`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L857) **binary_expression** `m_DxEditBox.GetEdit() == DxEditBox::EM_SELECTSCALE`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L857) **binary_expression** `m_bEDITBOX && m_DxEditBox.GetEdit() == DxEditBox::EM_SELECTSCALE`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L857) **call_expression** `m_DxEditBox.GetEdit()`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L857) **call_expression** `pCmdUI->SetCheck( m_bEDITBOX && m_DxEditBox.GetEdit() == DxEditBox::EM_SELECTSCALE )`


### CEditorLevelView::OnEditMatrixMove — [L861–864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L861-L864)

`void CEditorLevelView::OnEditMatrixMove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L863) **call_expression** `m_DxEditMRS.SetMode( OBECTMRS_M )`


### CEditorLevelView::OnUpdateEditMatrixMove — [L866–873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L866-L873)

`void CEditorLevelView::OnUpdateEditMatrixMove(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L868) **if_statement** `if ( pCmdUI )`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L870) **call_expression** `pCmdUI->Enable(m_bEDITMRS)`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L871) **binary_expression** `m_DxEditMRS.GetMode() == OBECTMRS_M`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L871) **binary_expression** `m_bEDITMRS && m_DxEditMRS.GetMode() == OBECTMRS_M`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L871) **call_expression** `m_DxEditMRS.GetMode()`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L871) **call_expression** `pCmdUI->SetCheck( m_bEDITMRS && m_DxEditMRS.GetMode() == OBECTMRS_M )`


### CEditorLevelView::OnEditMatrixRotate — [L875–878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L875-L878)

`void CEditorLevelView::OnEditMatrixRotate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L877) **call_expression** `m_DxEditMRS.SetMode( OBECTMRS_R )`


### CEditorLevelView::OnUpdateEditMatrixRotate — [L880–887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L880-L887)

`void CEditorLevelView::OnUpdateEditMatrixRotate(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L882) **if_statement** `if ( pCmdUI )`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L884) **call_expression** `pCmdUI->Enable(m_bEDITMRS)`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L885) **binary_expression** `m_DxEditMRS.GetMode() == OBECTMRS_R`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L885) **binary_expression** `m_bEDITMRS && m_DxEditMRS.GetMode() == OBECTMRS_R`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L885) **call_expression** `m_DxEditMRS.GetMode()`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L885) **call_expression** `pCmdUI->SetCheck( m_bEDITMRS && m_DxEditMRS.GetMode() == OBECTMRS_R )`


### CEditorLevelView::OnEditMatrixScale — [L889–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L889-L892)

`void CEditorLevelView::OnEditMatrixScale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L891) **call_expression** `m_DxEditMRS.SetMode( OBECTMRS_S )`


### CEditorLevelView::OnUpdateEditMatrixScale — [L894–901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L894-L901)

`void CEditorLevelView::OnUpdateEditMatrixScale(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L896) **if_statement** `if ( pCmdUI )`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L898) **call_expression** `pCmdUI->Enable(m_bEDITMRS)`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L899) **binary_expression** `m_DxEditMRS.GetMode() == OBECTMRS_S`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L899) **binary_expression** `m_bEDITMRS && m_DxEditMRS.GetMode() == OBECTMRS_S`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L899) **call_expression** `m_DxEditMRS.GetMode()`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L899) **call_expression** `pCmdUI->SetCheck( m_bEDITMRS && m_DxEditMRS.GetMode() == OBECTMRS_S )`


### CEditorLevelView::OnDetectSelectCrow — [L903–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L903-L906)

`void CEditorLevelView::OnDetectSelectCrow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L905) **assignment_expression** `m_bDETECTCROW = !m_bDETECTCROW`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L905) **unary_expression** `!m_bDETECTCROW`


### CEditorLevelView::OnUpdateDetectSelectCrow — [L908–914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L908-L914)

`void CEditorLevelView::OnUpdateDetectSelectCrow(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L910) **if_statement** `if ( pCmdUI )`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L912) **call_expression** `pCmdUI->SetCheck( m_bDETECTCROW )`


### CEditorLevelView::OnDetectSelectGate — [L916–919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L916-L919)

`void CEditorLevelView::OnDetectSelectGate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L918) **assignment_expression** `m_bDETECTGATE = !m_bDETECTGATE`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L918) **unary_expression** `!m_bDETECTGATE`


### CEditorLevelView::OnUpdateDetectSelectGate — [L921–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L921-L927)

`void CEditorLevelView::OnUpdateDetectSelectGate(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L923) **if_statement** `if ( pCmdUI )`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L925) **call_expression** `pCmdUI->SetCheck( m_bDETECTGATE )`


### CEditorLevelView::DataCleanUp — [L929–949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L929-L949)

`void CEditorLevelView::DataCleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L931) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L931) **call_expression** `DxSkinCharDataContainer::GetInstance().CleanUp ()`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L934) **call_expression** `DxAttBoneDataContainer::GetInstance()`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L934) **call_expression** `DxAttBoneDataContainer::GetInstance().CleanUp ()`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L935) **call_expression** `DxAttBoneLinkContainer::GetInstance()`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L935) **call_expression** `DxAttBoneLinkContainer::GetInstance().CleanUp ()`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L938) **call_expression** `DxVehicleDataContainer::GetInstance()`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L938) **call_expression** `DxVehicleDataContainer::GetInstance().CleanUp()`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L940) **call_expression** `DxReplaceContainer::GetInstance()`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L940) **call_expression** `DxReplaceContainer::GetInstance().CleanUp ()`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L941) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L941) **call_expression** `DxSkinPieceContainer::GetInstance().CleanUp ()`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L942) **call_expression** `DxSkinAniMan::GetInstance()`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L942) **call_expression** `DxSkinAniMan::GetInstance().ClearBinLoadingData ()`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L943) **call_expression** `DxBoneCollector::GetInstance()`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L943) **call_expression** `DxBoneCollector::GetInstance().DoInterimClean ( m_pd3dDevice )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L944) **call_expression** `DxSkinAniMan::GetInstance()`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L944) **call_expression** `DxSkinAniMan::GetInstance().DoInterimClean ( m_pd3dDevice )`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L945) **call_expression** `DxSkinMeshMan::GetInstance()`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L945) **call_expression** `DxSkinMeshMan::GetInstance().DoInterimClean ( m_pd3dDevice )`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L946) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L946) **call_expression** `DxEffSinglePropGMan::GetInstance().CleanUp ()`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L947) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L947) **call_expression** `DxEffGroupPlayer::GetInstance().RemoveAllEff ()`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L948) **call_expression** `DxPieceContainer::GetInstance()`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L948) **call_expression** `DxPieceContainer::GetInstance().CleanUp()`


### CEditorLevelView::OnLevelSaveWld — [L951–973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L951-L973)

`void CEditorLevelView::OnLevelSaveWld()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L953) **if_statement** `if ( !m_pDxLandMan )`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L953) **return_statement** `return;`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L953) **unary_expression** `!m_pDxLandMan`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L955) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>") != IDYES`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L955) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>")`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L955) **call_expression** `GetSafeHwnd()`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L955) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>") != IDYES )`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L955) **return_statement** `return;`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L957) **init_declarator** `szFilter = "<string>"`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L958) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L958) **init_declarator** `dlg ( false,"<string>", "<string>",OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L959) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxLandMan::GetPath ()`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L959) **call_expression** `DxLandMan::GetPath ()`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L960) **binary_expression** `dlg.DoModal() == IDOK`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L960) **call_expression** `dlg.DoModal()`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L960) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L962) **call_expression** `dlg.GetPathName()`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L962) **call_expression** `m_pDxLandMan->SaveFile( dlg.GetPathName() )`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L962) **init_declarator** `bOk = m_pDxLandMan->SaveFile( dlg.GetPathName() )`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L963) **if_statement** `if ( bOk )`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L965) **call_expression** `CDebugSet::MsgBox( "<string>", dlg.GetPathName() )`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L965) **call_expression** `dlg.GetPathName()`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L967) **call_expression** `OnLevelNew()`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L970) **call_expression** `CDebugSet::MsgBox( "<string>", dlg.GetPathName() )`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L970) **call_expression** `dlg.GetPathName()`


### CEditorLevelView::OnRenderRendergroupline — [L975–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L975-L978)

`void CEditorLevelView::OnRenderRendergroupline()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.cpp#L977) **assignment_expression** `m_bRenderGroupLine = !m_bRenderGroupLine`
