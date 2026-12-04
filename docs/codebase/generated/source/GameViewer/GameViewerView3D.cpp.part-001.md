# RanSource/GameViewer/GameViewerView3D.cpp — part 1

[Back to file index](GameViewerView3D.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L6) `GameViewer.h` — relative-exact: [RanSource/GameViewer/GameViewer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewer.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L7) `GameViewerDoc.h` — relative-exact: [RanSource/GameViewer/GameViewerDoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerDoc.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L9) `GameViewerView.h` — relative-exact: [RanSource/GameViewer/GameViewerView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L10) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L12) `DxResponseMan.h` — basename-candidate: [RanSource/Lib_Engine/DxResponseMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxResponseMan.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L13) `DxGlobalStage.h` — basename-candidate: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L14) `GLLandMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L15) `DxLandMan.h` — basename-candidate: [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L16) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L17) `GLogicData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L18) `DxInputDevice.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L19) `SUBPATH.h` — basename-candidate: [RanSource/Lib_Engine/Common/SUBPATH.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SUBPATH.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L20) `DxParamSet.h` — basename-candidate: [RanSource/Lib_Client/DxParamSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxParamSet.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L21) `DxServerInstance.h` — basename-candidate: [RanSource/Lib_Client/DxServerInstance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxServerInstance.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L22) `GLMapAxisInfo.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L23) `Cursor.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/Cursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/Cursor.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L24) `DxViewPort.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L25) `DxFontMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L26) `DxGlowMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxGlowMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L27) `DxLightMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxLightMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxLightMan.h)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L28) `DxBoneCollector.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxBoneCollector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxBoneCollector.h)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L29) `DxSkinMeshMan.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L30) `DxPostProcess.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxPostProcess.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPostProcess.h)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L31) `DxEffProj.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L32) `DxEffGroupPlayer.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L33) `DxEffectMan.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L34) `DxCubeMap.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxCubeMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCubeMap.h)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L35) `DxDynamicVB.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxDynamicVB.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDynamicVB.h)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L36) `DXUTmisc.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon9/DXUTmisc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h)


## Types, fields, declarations, enumerators and macros
- [L39–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L39-L40) **preproc_def** `#define new DEBUG_NEW`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L42) **declaration** `extern std::string g_strPICK_BONE;`


## Conditional compilation and directives
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L38) `#ifdef _DEBUG`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L39) `#define new DEBUG_NEW`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L40) `#endif`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L908) `#ifdef _DEBUG`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L910) `#endif`


## Function list
- [L44–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L44-L52) `void CGameViewerView::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L54–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L54-L61) `void CGameViewerView::OnActivateView(BOOL bActivate, CView* pActivateView, CView* pDeactiveView)` → [`OnActivateView`](../../symbols/58.md#sym-58de79ab4ce5bf0f7c8eb31ffef024e786b414ce)
- [L63–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L63-L77) `void CGameViewerView::OnSize(UINT nType, int cx, int cy)` → [`OnSize`](../../symbols/db.md#sym-db64bbb6cc9609968df36da2bec2e445e6c0b66f)
- [L79–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L79-L82) `void CGameViewerView::SetActive ( BOOL bActive )` → [`SetActive`](../../symbols/49.md#sym-494385b88c39f2c654dadb57eea92acf3e0978ba)
- [L84–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L84-L96) `BOOL CGameViewerView::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)` → [`OnSetCursor`](../../symbols/f4.md#sym-f4fa4cbc679af9c7ec8345824d9e2c26fc47f246)
- [L99–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L99-L125) `void CGameViewerView::OnInitialUpdate()` → [`OnInitialUpdate`](../../symbols/f4.md#sym-f4fd68d8c20167d7168f42ef98c9bb2db3829c56)
- [L127–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L127-L143) `HRESULT CGameViewerView::FrameMove3DEnvironment ()` → [`FrameMove3DEnvironment`](../../symbols/d3.md#sym-d3f85d0d293233ec9ec68fa0663866ff1d0b2421)
- [L145–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L145-L161) `HRESULT CGameViewerView::Render3DEnvironment ()` → [`Render3DEnvironment`](../../symbols/e8.md#sym-e8fb894b2095e3420ec191512dedb7938d640087)
- [L163–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L163-L172) `HRESULT CGameViewerView::OneTimeSceneInit()` → [`OneTimeSceneInit`](../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L174–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L174-L180) `HRESULT CGameViewerView::ConfirmDevice ( D3DCAPSQ* pCaps, DWORD dwBehavior, D3DFORMAT Format )` → [`ConfirmDevice`](../../symbols/15.md#sym-15ed46dfc80cff2a4c702c33ac1f1aab54f08893)
- [L182–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L182-L205) `HRESULT CGameViewerView::CreateObjects()` → [`CreateObjects`](../../symbols/b9.md#sym-b9749dfc9cb99261af503ff79df3839c4ec9c28e)
- [L207–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L207-L272) `HRESULT CGameViewerView::InitDeviceObjects()` → [`InitDeviceObjects`](../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L274–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L274-L340) `HRESULT CGameViewerView::RestoreDeviceObjects()` → [`RestoreDeviceObjects`](../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L342–539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L342-L539) `HRESULT CGameViewerView::FrameMove()` → [`FrameMove`](../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L541–879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L541-L879) `HRESULT CGameViewerView::Render()` → [`Render`](../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L881–904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L881-L904) `HRESULT CGameViewerView::InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L906–935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L906-L935) `HRESULT CGameViewerView::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L937–947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L937-L947) `HRESULT CGameViewerView::FinalCleanup()` → [`FinalCleanup`](../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)


### CGameViewerView::PostNcDestroy — [L44–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L44-L52)

`void CGameViewerView::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L46) **call_expression** `CD3DApplication::Cleanup3DEnvironment()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L48) **call_expression** `::SetCursor ( NULL )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L49) **call_expression** `::DestroyCursor ( m_hCursorDefault )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L51) **call_expression** `__super::PostNcDestroy()`


### CGameViewerView::OnActivateView — [L54–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L54-L61)

`void CGameViewerView::OnActivateView(BOOL bActivate, CView* pActivateView, CView* pDeactiveView)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L56) **call_expression** `AfxGetApp()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L56) **cast_expression** `(CGameViewerApp*) AfxGetApp()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L56) **init_declarator** `*pApp = (CGameViewerApp*) AfxGetApp()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L57) **call_expression** `pApp->SetActive ( bActivate )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L58) **call_expression** `CGameViewerView::SetActive ( bActivate )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L60) **call_expression** `__super::OnActivateView(bActivate, pActivateView, pDeactiveView)`


### CGameViewerView::OnSize — [L63–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L63-L77)

`void CGameViewerView::OnSize(UINT nType, int cx, int cy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L65) **call_expression** `__super::OnSize(nType, cx, cy)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L67) **if_statement** `if ( m_bCreated )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L69) **call_expression** `ReSizeWindow(cx,cy)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L71) **if_statement** `if ( m_pd3dDevice )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L73) **call_expression** `InvalidateDeviceObjects()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L74) **call_expression** `RestoreDeviceObjects()`


### CGameViewerView::SetActive — [L79–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L79-L82)

`void CGameViewerView::SetActive ( BOOL bActive )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L81) **call_expression** `DxInputDevice::GetInstance()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L81) **call_expression** `DxInputDevice::GetInstance().OnActivate ( bActive )`


### CGameViewerView::OnSetCursor — [L84–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L84-L96)

`BOOL CGameViewerView::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L86) **call_expression** `CCursor::GetInstance()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L86) **call_expression** `CCursor::GetInstance().GetCurCursor()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L86) **init_declarator** `hCursl = CCursor::GetInstance().GetCurCursor()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L87) **if_statement** `if ( !hCursl )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L87) **unary_expression** `!hCursl`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L89) **assignment_expression** `m_hCursorDefault = LoadCursor ( NULL, IDC_ARROW )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L89) **call_expression** `LoadCursor ( NULL, IDC_ARROW )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L89) **if_statement** `if ( !m_hCursorDefault )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L89) **unary_expression** `!m_hCursorDefault`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L90) **assignment_expression** `hCursl = m_hCursorDefault`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L93) **call_expression** `::SetCursor ( hCursl )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L93) **if_statement** `if ( hCursl )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L95) **return_statement** `return TRUE;`


### CGameViewerView::OnInitialUpdate — [L99–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L99-L125)

`void CGameViewerView::OnInitialUpdate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L101) **call_expression** `AfxGetApp()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L101) **cast_expression** `(CGameViewerApp *) AfxGetApp()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L101) **init_declarator** `*pApp = (CGameViewerApp *) AfxGetApp()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L103) **call_expression** `StringCchCopy ( m_szAppPath, MAX_PATH, pApp->m_szAppPath )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L105) **init_declarator** `szFullPath[MAX_PATH] = {0}`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L106) **call_expression** `strcpy ( szFullPath, m_szAppPath )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L107) **call_expression** `strcat ( szFullPath, SUBPATH::GLOGIC_FILE )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L108) **call_expression** `GLOGIC::SetPath ( szFullPath )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L110) **call_expression** `RANPARAM::LOAD ( m_szAppPath )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L110) **init_declarator** `bOK = RANPARAM::LOAD ( m_szAppPath )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L111) **call_expression** `DXPARAMSET::INIT ()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L113) **if_statement** `if (!bOK )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L113) **unary_expression** `!bOK`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L115) **call_expression** `MessageBox("<string>","<string>", MB_OK )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L119) **call_expression** `CD3DApplication::SetScreen ( RANPARAM::dwScrWidth, RANPARAM::dwScrHeight, RANPARAM::emScrFormat, RANPARAM::uScrRefreshHz, TRUE )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L120) **call_expression** `AfxGetInstanceHandle()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L120) **call_expression** `CD3DApplication::Create ( m_hWnd, m_hWnd, AfxGetInstanceHandle() )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L120) **call_expression** `FAILED( CD3DApplication::Create ( m_hWnd, m_hWnd, AfxGetInstanceHandle() ) )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L120) **if_statement** `if ( FAILED( CD3DApplication::Create ( m_hWnd, m_hWnd, AfxGetInstanceHandle() ) ) )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L120) **return_statement** `return;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L121) **assignment_expression** `m_bCreated = TRUE`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L124) **call_expression** `__super::OnInitialUpdate()`


### CGameViewerView::FrameMove3DEnvironment — [L127–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L127-L143)

`HRESULT CGameViewerView::FrameMove3DEnvironment ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L129) **init_declarator** `hr=S_OK`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L131) **call_expression** `PROFILE_BLOCKSTART()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L133) **if_statement** `if ( m_pd3dDevice )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L135) **assignment_expression** `hr = CD3DApplication::FrameMove3DEnvironment ()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L135) **call_expression** `CD3DApplication::FrameMove3DEnvironment ()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L136) **call_expression** `FAILED(hr)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L136) **if_statement** `if ( FAILED(hr) )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L136) **return_statement** `return hr;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L139) **call_expression** `PROFILE_BLOCKEND()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L140) **call_expression** `PROFILE_DUMPOUTPUT()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L142) **return_statement** `return S_OK;`


### CGameViewerView::Render3DEnvironment — [L145–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L145-L161)

`HRESULT CGameViewerView::Render3DEnvironment ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L147) **init_declarator** `hr=S_OK`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L149) **call_expression** `PROFILE_BLOCKSTART()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L151) **if_statement** `if ( m_pd3dDevice )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L153) **assignment_expression** `hr = CD3DApplication::Render3DEnvironment ()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L153) **call_expression** `CD3DApplication::Render3DEnvironment ()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L154) **call_expression** `FAILED(hr)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L154) **if_statement** `if ( FAILED(hr) )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L154) **return_statement** `return hr;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L157) **call_expression** `PROFILE_BLOCKEND()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L158) **call_expression** `PROFILE_DUMPOUTPUT()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L160) **return_statement** `return S_OK;`


### CGameViewerView::OneTimeSceneInit — [L163–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L163-L172)

`HRESULT CGameViewerView::OneTimeSceneInit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L165) **init_declarator** `hr = S_OK`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L167) **call_expression** `DxResponseMan::GetInstance()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L167) **call_expression** `DxResponseMan::GetInstance().OneTimeSceneInit ( m_szAppPath, this, RANPARAM::strFontType, RANPARAM::dwLangSet, RANPARAM::strGDIFont )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L168) **call_expression** `GMTOOL::Create( m_szAppPath )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L169) **call_expression** `CCursor::GetInstance()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L169) **call_expression** `CCursor::GetInstance().SetGameCursor ( RANPARAM::bGameCursor )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L171) **return_statement** `return S_OK;`


### CGameViewerView::ConfirmDevice — [L174–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L174-L180)

`HRESULT CGameViewerView::ConfirmDevice ( D3DCAPSQ* pCaps, DWORD dwBehavior, D3DFORMAT Format )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L176) **binary_expression** `dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L176) **if_statement** `if ( dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L177) **return_statement** `return E_FAIL;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L179) **return_statement** `return S_OK;`


### CGameViewerView::CreateObjects — [L182–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L182-L205)

`HRESULT CGameViewerView::CreateObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L184) **call_expression** `DxFontMan::GetInstance()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L184) **call_expression** `DxFontMan::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L185) **call_expression** `DxFontMan::GetInstance()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L185) **call_expression** `DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L185) **init_declarator** `* pD3dFont9 = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L186) **call_expression** `CDebugSet::InitDeviceObjects( pD3dFont9 )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L188) **init_declarator** `hr = S_OK`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L190) **assignment_expression** `hr = InitDeviceObjects()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L190) **call_expression** `InitDeviceObjects()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L191) **call_expression** `FAILED(hr)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L191) **if_statement** `if( FAILED(hr) )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L193) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L194) **return_statement** `return hr;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L197) **assignment_expression** `hr = RestoreDeviceObjects()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L197) **call_expression** `RestoreDeviceObjects()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L198) **call_expression** `FAILED(hr)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L198) **if_statement** `if( FAILED(hr) )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L200) **call_expression** `CDebugSet::MsgBox( "<string>" )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L201) **return_statement** `return hr;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L204) **return_statement** `return hr;`


### CGameViewerView::InitDeviceObjects — [L207–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L207-L272)

`HRESULT CGameViewerView::InitDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L209) **init_declarator** `hr = S_OK`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L211) **call_expression** `DxViewPort::GetInstance()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L211) **call_expression** `DxViewPort::GetInstance().InitDeviceObjects ( m_pd3dDevice, m_hWnd )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L212) **call_expression** `DxResponseMan::GetInstance()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L212) **call_expression** `DxResponseMan::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L213) **call_expression** `GLogicData::GetInstance()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L213) **call_expression** `GLogicData::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L216) **call_expression** `sDirectional.SetDefault()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L217) **assignment_expression** `sDirectional.m_Light.Diffuse = D3DXCOLOR(1.1f,1.1f,1.1f,1)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L217) **call_expression** `D3DXCOLOR(1.1f,1.1f,1.1f,1)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L218) **assignment_expression** `sDirectional.m_Light.Ambient = D3DXCOLOR(1.1f,1.1f,1.1f,1)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L218) **call_expression** `D3DXCOLOR(1.1f,1.1f,1.1f,1)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L219) **call_expression** `DxLightMan::SetDefDirect ( sDirectional )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L221) **assignment_expression** `hr = m_pd3dDevice->GetDeviceCaps ( &m_d3dCaps )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L221) **call_expression** `m_pd3dDevice->GetDeviceCaps ( &m_d3dCaps )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L222) **call_expression** `DxBoneCollector::GetInstance()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L222) **call_expression** `DxBoneCollector::GetInstance().PreLoad ( _PRELOAD_BONE, m_pd3dDevice )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L223) **call_expression** `DxSkinAniMan::GetInstance()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L223) **call_expression** `DxSkinAniMan::GetInstance().PreLoad ( _PRELOAD_ANI, m_pd3dDevice )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L224) **call_expression** `DxSkinMeshMan::GetInstance()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L224) **call_expression** `DxSkinMeshMan::GetInstance().PreLoad( _PRELOAD_SKIN, m_pd3dDevice, FALSE )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L226) **init_declarator** `wWidth = 1024`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L227) **init_declarator** `wHeight = 768`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L229) **init_declarator** `pBackBuffer=NULL`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L230) **call_expression** `m_pd3dDevice->GetBackBuffer ( 0, 0, D3DBACKBUFFER_TYPE_MONO, &pBackBuffer )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L232) **if_statement** `if ( pBackBuffer )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L234) **call_expression** `pBackBuffer->GetDesc( &m_d3dsdBackBuffer )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L235) **call_expression** `pBackBuffer->Release()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L237) **assignment_expression** `wWidth = static_cast<WORD> ( m_d3dsdBackBuffer.Width )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L237) **call_expression** `static_cast<WORD> ( m_d3dsdBackBuffer.Width )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L238) **assignment_expression** `wHeight = static_cast<WORD> ( m_d3dsdBackBuffer.Height )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L238) **call_expression** `static_cast<WORD> ( m_d3dsdBackBuffer.Height )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L241) **call_expression** `DxViewPort::GetInstance()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L241) **call_expression** `DxViewPort::GetInstance().SetCameraType ((CAMERA_TYPE)2)`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L241) **cast_expression** `(CAMERA_TYPE)2`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L243) **call_expression** `D3DXVECTOR3( 0.0f, 70.0f, -70.0f )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L243) **init_declarator** `vFromPt = D3DXVECTOR3( 0.0f, 70.0f, -70.0f )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L244) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L244) **init_declarator** `vLookatPt = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L245) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L245) **init_declarator** `vUpVec = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L246) **call_expression** `DxViewPort::GetInstance()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L246) **call_expression** `DxViewPort::GetInstance().SetViewTrans ( vFromPt, vLookatPt, vUpVec )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L247) **call_expression** `DxViewPort::GetInstance()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L247) **call_expression** `DxViewPort::GetInstance().MoveVelocityReset()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L248) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L248) **call_expression** `DxViewPort::GetInstance()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L248) **call_expression** `DxViewPort::GetInstance().CameraJump ( D3DXVECTOR3( 0.0f, 0.0f, 0.0f ) )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L250) **if_statement** `if ( m_pSkinChar )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L251) **call_expression** `m_pSkinChar->InitDeviceObjects( m_pd3dDevice )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L254) **call_expression** `m_pAttBone->InitDeviceObjects( m_pd3dDevice )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L254) **if_statement** `if ( m_pAttBone )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L255) **call_expression** `m_pAttBoneRender->InitDeviceObjects( m_pd3dDevice )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L255) **if_statement** `if ( m_pAttBoneRender )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L256) **call_expression** `m_pMaskPiece->InitDeviceObjects( m_pd3dDevice )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L256) **if_statement** `if ( m_pMaskPiece )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L258) **if_statement** `if ( m_pEffSingle )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L259) **call_expression** `m_pEffSingle->InitDeviceObjects( m_pd3dDevice )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L261) **if_statement** `if ( m_pPIE )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L262) **call_expression** `m_pPIE->OnCreateDevice( m_pd3dDevice )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L265) **if_statement** `if ( m_pVehicle )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L266) **call_expression** `m_pVehicle->InitDeviceObjects( m_pd3dDevice )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L268) **call_expression** `CCursor::GetInstance()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L268) **call_expression** `CCursor::GetInstance().InitDeviceObjects ()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L269) **call_expression** `DxResponseMan::GetInstance()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L269) **call_expression** `DxResponseMan::GetInstance().SetRenderState ()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L271) **return_statement** `return S_OK;`


### CGameViewerView::RestoreDeviceObjects — [L274–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L274-L340)

`HRESULT CGameViewerView::RestoreDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L276) **init_declarator** `hr=S_OK`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L278) **call_expression** `DxResponseMan::GetInstance()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L278) **call_expression** `DxResponseMan::GetInstance().RestoreDeviceObjects ()`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L280) **if_statement** `if ( m_pd3dDevice )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L282) **binary_expression** `m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L282) **if_statement** `if ( m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L284) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, TRUE )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L287) **init_declarator** `fFogEnd=790.0f`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L287) **init_declarator** `fFogStart=720.0f`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L287) **init_declarator** `fFongDensity=0.0f`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L289) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGSTART, *((DWORD *)(&fFogStart)) )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L289) **cast_expression** `(DWORD *)(&fFogStart)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L290) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGEND, *((DWORD *)(&fFogEnd)) )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L290) **cast_expression** `(DWORD *)(&fFogEnd)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L291) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGDENSITY, *((DWORD *)(&fFongDensity)) )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L291) **cast_expression** `(DWORD *)(&fFongDensity)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L293) **call_expression** `m_pd3dDevice->SetRenderState( D3DRS_FOGVERTEXMODE, D3DFOG_LINEAR )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L294) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGTABLEMODE, D3DFOG_NONE )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L296) **binary_expression** `m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGRANGE`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L296) **if_statement** `if ( m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGRANGE )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L298) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_RANGEFOGENABLE, TRUE )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L303) **call_expression** `m_pd3dDevice->GetBackBuffer ( 0, 0, D3DBACKBUFFER_TYPE_MONO, &pBackBuffer )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L305) **call_expression** `pBackBuffer->GetDesc( &m_d3dsdBackBuffer )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L306) **call_expression** `pBackBuffer->Release()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L308) **binary_expression** `D3DX_PI/4`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L308) **call_expression** `DxViewPort::GetInstance()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L308) **cast_expression** `(float)m_d3dsdBackBuffer.Width`
- [L308–309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L308-L309) **call_expression** `DxViewPort::GetInstance().SetProjection ( D3DX_PI/4, (float)m_d3dsdBackBuffer.Width, (float)m_d3dsdBackBuffer.Height, 1.0f, 1500000.0f )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L309) **cast_expression** `(float)m_d3dsdBackBuffer.Height`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L311) **assignment_expression** `hr = DxViewPort::GetInstance().SetViewPort ()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L311) **call_expression** `DxViewPort::GetInstance()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L311) **call_expression** `DxViewPort::GetInstance().SetViewPort ()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L312) **call_expression** `FAILED(hr)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L312) **if_statement** `if ( FAILED(hr) )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L312) **return_statement** `return hr;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L314) **if_statement** `if ( m_pSkinChar )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L315) **call_expression** `m_pSkinChar->RestoreDeviceObjects( m_pd3dDevice )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L318) **call_expression** `m_pAttBone->RestoreDeviceObjects( m_pd3dDevice )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L318) **if_statement** `if ( m_pAttBone )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L319) **call_expression** `m_pAttBoneRender->RestoreDeviceObjects( m_pd3dDevice )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L319) **if_statement** `if ( m_pAttBoneRender )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L320) **call_expression** `m_pMaskPiece->RestoreDeviceObjects( m_pd3dDevice )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L320) **if_statement** `if ( m_pMaskPiece )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L322) **if_statement** `if ( m_pEffSingle )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L323) **call_expression** `m_pEffSingle->RestoreDeviceObjects( m_pd3dDevice )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L325) **if_statement** `if ( m_pPIE )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L326) **call_expression** `m_pPIE->OnResetDevice( m_pd3dDevice )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L329) **if_statement** `if ( m_pVehicle )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L330) **call_expression** `m_pVehicle->RestoreDeviceObjects( m_pd3dDevice )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L333) **call_expression** `DXPARAMSET::INIT ()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L334) **call_expression** `DxGlowMan::GetInstance()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L334) **call_expression** `DxGlowMan::GetInstance().SetProjectActiveON()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L335) **call_expression** `DxPostProcess::GetInstance()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L335) **call_expression** `DxPostProcess::GetInstance().SetProjectActiveON()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L337) **call_expression** `PROFILE_INIT()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L339) **return_statement** `return S_OK;`


### CGameViewerView::FrameMove — [L342–539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L342-L539)

`HRESULT CGameViewerView::FrameMove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L344) **call_expression** `PROFILE_BEGIN("<string>")`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L346) **call_expression** `CheckControlfp()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L347) **call_expression** `GLPeriod::GetInstance()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L347) **call_expression** `GLPeriod::GetInstance().UpdateWeather ( m_fElapsedTime )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L348) **call_expression** `DxResponseMan::GetInstance()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L348) **call_expression** `DxResponseMan::GetInstance().FrameMove( m_fTime, m_fElapsedTime, m_bDefWin )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L350) **call_expression** `DxEffProjMan::GetInstance()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L350) **call_expression** `DxEffProjMan::GetInstance().FrameMove( m_fElapsedTime )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L351) **call_expression** `DxViewPort::GetInstance()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L351) **call_expression** `DxViewPort::GetInstance().FrameMove ( m_fTime, m_fElapsedTime )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L353) **if_statement** `if ( m_pSkinChar )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L355) **call_expression** `m_pSkinChar->FrameMove( m_fTime, m_fElapsedTime, TRUE, FALSE, m_bAniAttack )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L356) **call_expression** `D3DXVECTOR3( 0.0f, 10.0f, 0.0f )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L356) **call_expression** `m_pSkinChar->SetPosition( D3DXVECTOR3( 0.0f, 10.0f, 0.0f ) )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L358) **call_expression** `m_pSkinChar->GETCURANIMNODE()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L358) **if_statement** `if ( m_pSkinChar->GETCURANIMNODE() )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L360) **call_expression** `m_pSkinChar->GETCURMTYPE()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L360) **init_declarator** `emMAIN = m_pSkinChar->GETCURMTYPE()`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L361) **call_expression** `m_pSkinChar->GETCURSTYPE()`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L361) **init_declarator** `emSUB = m_pSkinChar->GETCURSTYPE()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L363) **call_expression** `m_pSkinChar->ISENDANIM()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L363) **if_statement** `if ( m_pSkinChar->ISENDANIM() )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L365) **if_statement** `if ( m_bAniLoop )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L367) **call_expression** `m_pSkinChar->GETANIAMOUNT ( emMAIN, emSUB )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L367) **init_declarator** `dwAMOUNT = m_pSkinChar->GETANIAMOUNT ( emMAIN, emSUB )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L368) **assignment_expression** `m_dwANIPLAY = m_dwANIPLAY++`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L368) **update_expression** `m_dwANIPLAY++`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L369) **binary_expression** `m_dwANIPLAY >= dwAMOUNT`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L369) **if_statement** `if ( m_dwANIPLAY >= dwAMOUNT )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L370) **assignment_expression** `m_dwANIPLAY = 0`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L372) **call_expression** `m_pSkinChar->SELECTANI ( emMAIN, emSUB, NULL, m_dwANIPLAY )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L376) **call_expression** `m_pSkinChar->SELECTANI ( AN_GUARD_N, AN_SUB_NONE )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L378) **call_expression** `m_pSkinChar->GETCURANIMNODE()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L378) **if_statement** `if ( !m_pSkinChar->GETCURANIMNODE() )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L378) **unary_expression** `!m_pSkinChar->GETCURANIMNODE()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L379) **call_expression** `m_pSkinChar->DEFAULTANI()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L386) **if_statement** `if ( m_pAttBone )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L388) **call_expression** `m_pAttBone->FrameMove( m_fTime, m_fElapsedTime, TRUE, FALSE, m_bAniAttack )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L389) **call_expression** `D3DXVECTOR3( 0.0f, 10.0f, 0.0f )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L389) **call_expression** `m_pAttBone->SetPosition( D3DXVECTOR3( 0.0f, 10.0f, 0.0f ) )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L391) **if_statement** `if ( m_pMaskPiece )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L392) **call_expression** `m_pMaskPiece->FrameMove( m_fTime, m_fElapsedTime )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L394) **call_expression** `m_pAttBone->GETCURANIMNODE()`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L394) **if_statement** `if ( m_pAttBone->GETCURANIMNODE() )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L396) **call_expression** `m_pAttBone->GETCURMTYPE()`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L396) **init_declarator** `emMAIN = m_pAttBone->GETCURMTYPE()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L397) **call_expression** `m_pAttBone->GETCURSTYPE()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L397) **init_declarator** `emSUB = m_pAttBone->GETCURSTYPE()`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L399) **call_expression** `m_pAttBone->ISENDANIM()`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L399) **if_statement** `if ( m_pAttBone->ISENDANIM() )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L401) **if_statement** `if ( m_bAniLoop )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L403) **call_expression** `m_pAttBone->GETANIAMOUNT ( emMAIN, emSUB )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L403) **init_declarator** `dwAMOUNT = m_pAttBone->GETANIAMOUNT ( emMAIN, emSUB )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L404) **assignment_expression** `m_dwANIPLAY = m_dwANIPLAY++`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L404) **update_expression** `m_dwANIPLAY++`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L405) **binary_expression** `m_dwANIPLAY >= dwAMOUNT`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L405) **if_statement** `if ( m_dwANIPLAY >= dwAMOUNT )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L406) **assignment_expression** `m_dwANIPLAY = 0`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L408) **call_expression** `m_pAttBone->SELECTANI ( emMAIN, emSUB, NULL, m_dwANIPLAY )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L412) **call_expression** `m_pAttBone->SELECTANI ( AN_ABL_STAY, AN_SUB_NONE )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L414) **call_expression** `m_pAttBone->GETCURANIMNODE()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L414) **if_statement** `if ( !m_pAttBone->GETCURANIMNODE() )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L414) **unary_expression** `!m_pAttBone->GETCURANIMNODE()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L415) **call_expression** `m_pAttBone->DEFAULTANI()`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L421) **if_statement** `if ( m_pAttBoneRender )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L423) **call_expression** `m_pAttBoneRender->FrameMove( m_fTime, m_fElapsedTime, TRUE, FALSE, m_bAniAttack )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L424) **call_expression** `D3DXVECTOR3( 0.0f, 10.0f, 0.0f )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L424) **call_expression** `m_pAttBoneRender->SetPosition( D3DXVECTOR3( 0.0f, 10.0f, 0.0f ) )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L426) **call_expression** `m_pAttBoneRender->GETCURANIMNODE()`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L426) **if_statement** `if ( m_pAttBoneRender->GETCURANIMNODE() )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L428) **call_expression** `m_pAttBoneRender->GETCURMTYPE()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L428) **init_declarator** `emMAIN = m_pAttBoneRender->GETCURMTYPE()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L429) **call_expression** `m_pAttBoneRender->GETCURSTYPE()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L429) **init_declarator** `emSUB = m_pAttBoneRender->GETCURSTYPE()`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L431) **call_expression** `m_pAttBoneRender->ISENDANIM()`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L431) **if_statement** `if ( m_pAttBoneRender->ISENDANIM() )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L433) **if_statement** `if ( m_bAniLoop )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L435) **call_expression** `m_pAttBoneRender->GETANIAMOUNT ( emMAIN, emSUB )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L435) **init_declarator** `dwAMOUNT = m_pAttBoneRender->GETANIAMOUNT ( emMAIN, emSUB )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L436) **assignment_expression** `m_dwANIPLAY = m_dwANIPLAY++`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L436) **update_expression** `m_dwANIPLAY++`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L437) **binary_expression** `m_dwANIPLAY >= dwAMOUNT`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L437) **if_statement** `if ( m_dwANIPLAY >= dwAMOUNT )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L438) **assignment_expression** `m_dwANIPLAY = 0`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L440) **call_expression** `m_pAttBoneRender->SELECTANI ( emMAIN, emSUB, NULL, m_dwANIPLAY )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L444) **call_expression** `m_pAttBoneRender->SELECTANI ( AN_ABL_STAY, AN_SUB_NONE )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L446) **call_expression** `m_pAttBoneRender->GETCURANIMNODE()`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L446) **if_statement** `if ( !m_pAttBoneRender->GETCURANIMNODE() )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L446) **unary_expression** `!m_pAttBoneRender->GETCURANIMNODE()`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L447) **call_expression** `m_pAttBoneRender->DEFAULTANI()`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L453) **if_statement** `if ( m_pEffSingle )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L454) **call_expression** `m_pEffSingle->FrameMove( m_fTime, m_fElapsedTime )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L456) **if_statement** `if ( m_pPIE )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L457) **call_expression** `m_pPIE->FrameMove( m_fTime, m_fElapsedTime )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L461) **if_statement** `if ( m_pVehicle )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L463) **call_expression** `m_pVehicle->FrameMove( m_fTime, m_fElapsedTime, TRUE, FALSE, m_bAniAttack )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L464) **call_expression** `D3DXVECTOR3( 0.0f, 10.0f, 0.0f )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L464) **call_expression** `m_pVehicle->SetPosition( D3DXVECTOR3( 0.0f, 10.0f, 0.0f ) )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L466) **call_expression** `m_pVehicle->GETCURANIMNODE()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L466) **if_statement** `if ( m_pVehicle->GETCURANIMNODE() )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L468) **call_expression** `m_pVehicle->GETCURMTYPE()`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L468) **init_declarator** `emMAIN = m_pVehicle->GETCURMTYPE()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L469) **call_expression** `m_pVehicle->GETCURSTYPE()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L469) **init_declarator** `emSUB = m_pVehicle->GETCURSTYPE()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L471) **call_expression** `m_pVehicle->ISENDANIM()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L471) **if_statement** `if ( m_pVehicle->ISENDANIM() )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L473) **if_statement** `if ( m_bAniLoop )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L475) **call_expression** `m_pVehicle->GETANIAMOUNT ( emMAIN, emSUB )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L475) **init_declarator** `dwAMOUNT = m_pVehicle->GETANIAMOUNT ( emMAIN, emSUB )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L476) **assignment_expression** `m_dwANIPLAY = m_dwANIPLAY++`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L476) **update_expression** `m_dwANIPLAY++`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L477) **binary_expression** `m_dwANIPLAY >= dwAMOUNT`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L477) **if_statement** `if ( m_dwANIPLAY >= dwAMOUNT )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L478) **assignment_expression** `m_dwANIPLAY = 0`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L480) **call_expression** `m_pVehicle->SELECTANI ( emMAIN, emSUB, NULL, m_dwANIPLAY )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L484) **call_expression** `m_pVehicle->SELECTANI ( AN_VEHICLE_STAY, AN_SUB_NONE )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L486) **call_expression** `m_pVehicle->GETCURANIMNODE()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L486) **if_statement** `if ( !m_pVehicle->GETCURANIMNODE() )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L486) **unary_expression** `!m_pVehicle->GETCURANIMNODE()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L487) **call_expression** `m_pVehicle->DEFAULTANI()`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L493) **call_expression** `DxInputDevice::GetInstance()`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L493) **init_declarator** `&dxInputDev = DxInputDevice::GetInstance()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L494) **call_expression** `dxInputDev.GetMouseState ( DXMOUSE_LEFT )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L494) **init_declarator** `dwML = dxInputDev.GetMouseState ( DXMOUSE_LEFT )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L495) **binary_expression** `DXKEY_DOWNED\|DXKEY_UP`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L495) **binary_expression** `DXKEY_DOWNED\|DXKEY_UP\|DXKEY_DUP`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L495) **binary_expression** `NULL != (dwML&(DXKEY_DOWNED\|DXKEY_UP\|DXKEY_DUP))`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L495) **binary_expression** `dwML&(DXKEY_DOWNED\|DXKEY_UP\|DXKEY_DUP)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L495) **init_declarator** `bCLICK_LEFT = NULL != (dwML&(DXKEY_DOWNED\|DXKEY_UP\|DXKEY_DUP))`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L498) **assignment_expression** `vFromPt = DxViewPort::GetInstance().GetFromPt ()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L498) **call_expression** `DxViewPort::GetInstance()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L498) **call_expression** `DxViewPort::GetInstance().GetFromPt ()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L499) **call_expression** `DxViewPort::GetInstance()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L499) **call_expression** `DxViewPort::GetInstance().GetMouseTargetPosWnd ( vTargetPt )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L499) **init_declarator** `bOk = DxViewPort::GetInstance().GetMouseTargetPosWnd ( vTargetPt )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L503) **binary_expression** `bOk && bCLICK_LEFT`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L503) **binary_expression** `bOk && bCLICK_LEFT && ( dwML&DXKEY_UP )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L503) **binary_expression** `dwML&DXKEY_UP`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L503) **if_statement** `if ( bOk && bCLICK_LEFT && ( dwML&DXKEY_UP ) )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L505) **init_declarator** `* pSkeleton = NULL`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L507) **if_statement** `if ( m_pSkinChar )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L508) **assignment_expression** `pSkeleton = m_pSkinChar->GetSkeleton()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L508) **call_expression** `m_pSkinChar->GetSkeleton()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L511) **if_statement** `if ( m_pAttBone )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L512) **assignment_expression** `pSkeleton = m_pAttBone->m_pSkeletonLink`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L514) **if_statement** `if ( m_pAttBoneRender )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L515) **assignment_expression** `pSkeleton = m_pAttBoneRender->GetSkeleton()`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L515) **call_expression** `m_pAttBoneRender->GetSkeleton()`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L518) **if_statement** `if ( m_pVehicle )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L519) **assignment_expression** `pSkeleton = m_pVehicle->GetSkeleton()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L519) **call_expression** `m_pVehicle->GetSkeleton()`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L521) **init_declarator** `bBONE = FALSE`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L522) **init_declarator** `strBONE = "<string>"`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L523) **binary_expression** `m_bRenderSkeleton && pSkeleton`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L523) **if_statement** `if ( m_bRenderSkeleton && pSkeleton )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L525) **assignment_expression** `bBONE = pSkeleton->IsCollision( vFromPt, vTargetPt, strBONE, 0.006f*DxViewPort::GetInstance().GetDistance() )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L525) **binary_expression** `0.006f*DxViewPort::GetInstance().GetDistance()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L525) **call_expression** `DxViewPort::GetInstance()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L525) **call_expression** `DxViewPort::GetInstance().GetDistance()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L525) **call_expression** `pSkeleton->IsCollision( vFromPt, vTargetPt, strBONE, 0.006f*DxViewPort::GetInstance().GetDistance() )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L528) **if_statement** `if ( bBONE )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L530) **assignment_expression** `g_strPICK_BONE = strBONE.c_str()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L530) **call_expression** `strBONE.c_str()`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L532) **assignment_expression** `g_strPICK_BONE = "<string>"`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L536) **call_expression** `PROFILE_END("<string>")`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L538) **return_statement** `return S_OK;`


### CGameViewerView::Render — [L541–879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L541-L879)

`HRESULT CGameViewerView::Render()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L544) **if_statement** `if ( !m_pd3dDevice )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L544) **return_statement** `return S_FALSE;`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L544) **unary_expression** `!m_pd3dDevice`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L546) **call_expression** `PROFILE_BEGIN("<string>")`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L548) **call_expression** `D3DCOLOR_XRGB(100,100,100)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L548) **init_declarator** `colorClear = D3DCOLOR_XRGB(100,100,100)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L549) **binary_expression** `D3DCLEAR_TARGET\|D3DCLEAR_ZBUFFER`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L549) **call_expression** `m_pd3dDevice->Clear( 0L, NULL, D3DCLEAR_TARGET\|D3DCLEAR_ZBUFFER,colorClear, 1.0f, 0L )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L549) **init_declarator** `hr = m_pd3dDevice->Clear( 0L, NULL, D3DCLEAR_TARGET\|D3DCLEAR_ZBUFFER,colorClear, 1.0f, 0L )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L551) **call_expression** `SUCCEEDED( m_pd3dDevice->BeginScene() )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L551) **call_expression** `m_pd3dDevice->BeginScene()`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L551) **if_statement** `if( SUCCEEDED( m_pd3dDevice->BeginScene() ) )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L553) **call_expression** `DxGlowMan::GetInstance()`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L553) **call_expression** `DxGlowMan::GetInstance().RenderTex ( m_pd3dDevice )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L554) **call_expression** `DxLightMan::GetInstance()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L554) **call_expression** `DxLightMan::GetInstance()->Render ( m_pd3dDevice )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L555) **call_expression** `DxLightMan::GetInstance()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L555) **call_expression** `DxLightMan::GetInstance()->GetDirectLight ()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L555) **init_declarator** `&Light = *DxLightMan::GetInstance()->GetDirectLight ()`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L556) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTDIRECT, (float*)&Light.m_Light.Direction, 1 )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L556) **cast_expression** `(float*)&Light.m_Light.Direction`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L557) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTDIFFUSE, (float*)&Light.m_Light.Diffuse, 1 )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L557) **cast_expression** `(float*)&Light.m_Light.Diffuse`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L558) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTAMBIENT, (float*)&Light.m_Light.Ambient, 1 )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L558) **cast_expression** `(float*)&Light.m_Light.Ambient`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L559) **call_expression** `DxViewPort::GetInstance()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L559) **call_expression** `DxViewPort::GetInstance().GetFromPt ()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L559) **init_declarator** `&vFromPt = DxViewPort::GetInstance().GetFromPt ()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L560) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_CAMERAPOSITION, (float*)&vFromPt, 1 )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L560) **cast_expression** `(float*)&vFromPt`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L565) **binary_expression** `i<7`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L565) **for_statement** `for ( int i=0; i<7; i++ )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L565) **init_declarator** `i=0`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L565) **update_expression** `i++`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L567) **binary_expression** `i+1`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L567) **call_expression** `DxLightMan::GetInstance()`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L567) **call_expression** `DxLightMan::GetInstance()->GetClosedLight(i+1)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L567) **if_statement** `if ( DxLightMan::GetInstance()->GetClosedLight(i+1) )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L569) **assignment_expression** `pLight = DxLightMan::GetInstance()->GetClosedLight(i+1)->m_Light`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L569) **binary_expression** `i+1`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L569) **call_expression** `DxLightMan::GetInstance()`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L569) **call_expression** `DxLightMan::GetInstance()->GetClosedLight(i+1)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L570) **assignment_expression** `vPointDiff = D3DXVECTOR3 ( pLight.Diffuse.r, pLight.Diffuse.g, pLight.Diffuse.b )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L570) **call_expression** `D3DXVECTOR3 ( pLight.Diffuse.r, pLight.Diffuse.g, pLight.Diffuse.b )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L571) **assignment_expression** `vPointPos.x = pLight.Position.x`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L572) **assignment_expression** `vPointPos.y = pLight.Position.y`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L573) **assignment_expression** `vPointPos.z = pLight.Position.z`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L574) **assignment_expression** `vPointPos.w = pLight.Range`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L576) **assignment_expression** `vPointPos = D3DXVECTOR4 ( 0.f, 0.f, 0.f, 0.1f )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L576) **call_expression** `D3DXVECTOR4 ( 0.f, 0.f, 0.f, 0.1f )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L577) **assignment_expression** `vPointDiff = D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L577) **call_expression** `D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L579) **binary_expression** `i*2`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L579) **binary_expression** `i*2+VSC_PLIGHTPOS01`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L579) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF (i*2+VSC_PLIGHTPOS01, (float*)&vPointPos, 1)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L579) **cast_expression** `(float*)&vPointPos`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L580) **binary_expression** `i*2`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L580) **binary_expression** `i*2+VSC_PLIGHTDIFF01`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L580) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF (i*2+VSC_PLIGHTDIFF01, (float*)&vPointDiff, 1)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L580) **cast_expression** `(float*)&vPointDiff`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L583) **call_expression** `DxViewPort::GetInstance()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L583) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L583) **init_declarator** `matView = DxViewPort::GetInstance().GetMatView()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L584) **call_expression** `DxViewPort::GetInstance()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L584) **call_expression** `DxViewPort::GetInstance().GetMatProj()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L584) **init_declarator** `matProj = DxViewPort::GetInstance().GetMatProj()`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L585) **call_expression** `D3DXVECTOR4 (1.f, 0.5f, 0.f, 765.01f)`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L585) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_SKIN_DEFAULT, (float*)&D3DXVECTOR4 (1.f, 0.5f, 0.f, 765.01f), 1 )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L585) **cast_expression** `(float*)&D3DXVECTOR4 (1.f, 0.5f, 0.f, 765.01f)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L586) **call_expression** `DxLightMan::GetInstance()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L586) **call_expression** `DxLightMan::GetInstance()->GetDirectLight()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L586) **init_declarator** `vLightVector = DxLightMan::GetInstance()->GetDirectLight()->m_Light.Direction`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L587) **call_expression** `D3DXVec3TransformNormal ( &vLightVector, &vLightVector, &matView )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L588) **call_expression** `D3DXVec3Normalize ( &vLightVector, &vLightVector)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L589) **assignment_expression** `vLightVector = -vLightVector`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L589) **unary_expression** `-vLightVector`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L590) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTDIRECT_VIEW, (float*)&vLightVector, 1 )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L590) **cast_expression** `(float*)&vLightVector`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L591) **call_expression** `D3DXMatrixTranspose( &matView, &matView )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L592) **call_expression** `D3DXMatrixTranspose( &matProj, &matProj )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L594) **call_expression** `D3DXMatrixIdentity( &matIdentity )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L595) **call_expression** `m_pd3dDevice->SetTransform( D3DTS_WORLD, &matIdentity )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L596) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L598) **binary_expression** `m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L598) **if_statement** `if ( m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L599) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, FALSE )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L601) **call_expression** `DxViewPort::GetInstance()`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L601) **call_expression** `DxViewPort::GetInstance().GetClipVolume ()`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L601) **init_declarator** `&CV = DxViewPort::GetInstance().GetClipVolume ()`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L603) **if_statement** `if ( m_bRenderPlane )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L605) **init_declarator** `vCenter ( 0.0f, 0.f, 0.0f )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L606) **init_declarator** `vSize ( 20.0f, 0.f, 20.0f )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L607) **init_declarator** `vSnap ( 5.0f, 0, 5.0f )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L610) **call_expression** `m_pd3dDevice->GetRenderState ( D3DRS_ZFUNC, &dwZFunc )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L611) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, D3DCMP_ALWAYS )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L612) **call_expression** `EDITMESHS::RENDERPLANE ( m_pd3dDevice, vCenter, vSize, vSnap )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L613) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, dwZFunc )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L616) **binary_expression** `m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L616) **if_statement** `if ( m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L617) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, TRUE )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L619) **if_statement** `if ( m_bRenderAABB )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L623) **call_expression** `m_pSkinChar->GetAABBBox( vMAX, vMIN )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L623) **if_statement** `if ( m_pSkinChar )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L626) **call_expression** `m_pAttBone->GetAABBBox( vMAX, vMIN )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L626) **if_statement** `if ( m_pAttBone )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L627) **call_expression** `m_pAttBoneRender->GetAABBBox( vMAX, vMIN )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L627) **if_statement** `if ( m_pAttBoneRender )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L630) **call_expression** `m_pVehicle->GetAABBBox( vMAX, vMIN )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L630) **if_statement** `if ( m_pVehicle )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L632) **binary_expression** `vMIN != D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L632) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L632) **if_statement** `if ( vMIN != D3DXVECTOR3( 0.0f, 0.0f, 0.0f ) && vMAX != D3DXVECTOR3( 0.0f, 0.0f, 0.0f ) )`
- [L632–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L632-L633) **binary_expression** `vMIN != D3DXVECTOR3( 0.0f, 0.0f, 0.0f ) && vMAX != D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L633) **binary_expression** `vMAX != D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L633) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L636) **call_expression** `m_pd3dDevice->GetRenderState ( D3DRS_ZFUNC, &dwZFunc )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L637) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, D3DCMP_ALWAYS )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L638) **call_expression** `EDITMESHS::RENDERAABB( m_pd3dDevice, vMAX, vMIN )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L639) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, dwZFunc )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L644) **call_expression** `D3DUtil_InitLight( light, D3DLIGHT_DIRECTIONAL, 0.0f, 10.0f, -5.0f )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L645) **assignment_expression** `light.Direction = DxViewPort::GetInstance().GetLookDir()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L645) **call_expression** `DxViewPort::GetInstance()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L645) **call_expression** `DxViewPort::GetInstance().GetLookDir()`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L646) **call_expression** `m_pd3dDevice->SetLight(0, &light)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L648) **if_statement** `if ( m_pSkinChar )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L651) **if_statement** `if ( m_pSkinChar->m_pVehicle )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L652) **call_expression** `m_pSkinChar->RenderVehicle( m_pd3dDevice, m_matLocal, !m_bVCFFront )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L652) **unary_expression** `!m_bVCFFront`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L654) **call_expression** `m_pSkinChar->Render( m_pd3dDevice, m_matLocal )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L656) **if_statement** `if ( m_bRenderSkeleton )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L659) **if_statement** `if ( m_pSkinChar->m_pVehicle )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L661) **call_expression** `m_pSkinChar->m_pVehicle->GetSkeleton()`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L661) **init_declarator** `* pSkeleton = m_pSkinChar->m_pVehicle->GetSkeleton()`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L662) **if_statement** `if ( pSkeleton )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L665) **call_expression** `m_pd3dDevice->GetRenderState ( D3DRS_ZFUNC, &dwZFunc )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L666) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, D3DCMP_ALWAYS )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L667) **call_expression** `pSkeleton->EditLineSphere( m_pd3dDevice )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L668) **call_expression** `g_strPICK_BONE.c_str()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L668) **call_expression** `pSkeleton->CheckSphere( m_pd3dDevice, g_strPICK_BONE.c_str() )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L669) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, dwZFunc )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L673) **call_expression** `m_pSkinChar->GetSkeleton()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L673) **init_declarator** `* pSkeleton = m_pSkinChar->GetSkeleton()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L674) **if_statement** `if ( pSkeleton )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L677) **call_expression** `m_pd3dDevice->GetRenderState ( D3DRS_ZFUNC, &dwZFunc )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L678) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, D3DCMP_ALWAYS )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L679) **call_expression** `pSkeleton->EditLineSphere( m_pd3dDevice )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L680) **call_expression** `g_strPICK_BONE.c_str()`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L680) **call_expression** `pSkeleton->CheckSphere( m_pd3dDevice, g_strPICK_BONE.c_str() )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L681) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, dwZFunc )`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L687) **if_statement** `if ( m_pAttBone )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L689) **if_statement** `if ( m_pAttBone->m_pSkeletonLink )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L691) **if_statement** `if ( m_pAttBone->m_pSkeletonLink->pBoneRoot )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L693) **call_expression** `m_pAttBone->m_pSkeletonLink->pBoneRoot->ResetBone()`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L694) **call_expression** `m_pAttBone->m_pSkeletonLink->UpdateBones( m_pAttBone->m_pSkeletonLink->pBoneRoot, m_matLocal )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L697) **call_expression** `m_pAttBone->Render( m_pd3dDevice, m_pAttBone->m_pSkeletonLink )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L699) **if_statement** `if ( m_pMaskPiece )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L700) **call_expression** `m_pMaskPiece->Render( m_pd3dDevice, m_matLocal, m_pAttBone->m_pSkeletonLink )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L703) **if_statement** `if ( m_bRenderSkeleton )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L705) **call_expression** `m_pAttBone->GetSkeleton()`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L705) **init_declarator** `* pSkeleton = m_pAttBone->GetSkeleton()`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L706) **if_statement** `if ( pSkeleton )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L709) **call_expression** `m_pd3dDevice->GetRenderState ( D3DRS_ZFUNC, &dwZFunc )`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L710) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, D3DCMP_ALWAYS )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L711) **call_expression** `pSkeleton->EditLineSphere( m_pd3dDevice )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L712) **call_expression** `g_strPICK_BONE.c_str()`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L712) **call_expression** `pSkeleton->CheckSphere( m_pd3dDevice, g_strPICK_BONE.c_str() )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L713) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, dwZFunc )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L716) **init_declarator** `* pSkeletonLink = m_pAttBone->m_pSkeletonLink`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L717) **if_statement** `if ( pSkeletonLink )`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L720) **call_expression** `m_pd3dDevice->GetRenderState ( D3DRS_ZFUNC, &dwZFunc )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L721) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, D3DCMP_ALWAYS )`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L722) **call_expression** `pSkeletonLink->EditLineSphere( m_pd3dDevice )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L723) **call_expression** `g_strPICK_BONE.c_str()`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L723) **call_expression** `pSkeletonLink->CheckSphere( m_pd3dDevice, g_strPICK_BONE.c_str() )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L724) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, dwZFunc )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L729) **if_statement** `if ( m_pAttBoneRender )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L731) **call_expression** `m_pAttBoneRender->Render( m_pd3dDevice, m_matLocal )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L733) **if_statement** `if ( m_bRenderSkeleton )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L735) **call_expression** `m_pAttBoneRender->GetSkeleton()`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L735) **init_declarator** `* pSkeleton = m_pAttBoneRender->GetSkeleton()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L736) **if_statement** `if ( pSkeleton )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L739) **call_expression** `m_pd3dDevice->GetRenderState ( D3DRS_ZFUNC, &dwZFunc )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L740) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, D3DCMP_ALWAYS )`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L741) **call_expression** `pSkeleton->EditLineSphere( m_pd3dDevice )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L742) **call_expression** `g_strPICK_BONE.c_str()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L742) **call_expression** `pSkeleton->CheckSphere( m_pd3dDevice, g_strPICK_BONE.c_str() )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L743) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, dwZFunc )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L748) **if_statement** `if ( m_pEffSingle )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L749) **call_expression** `m_pEffSingle->Render( m_pd3dDevice )`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L752) **if_statement** `if ( m_pPIE )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L753) **call_expression** `m_pPIE->Render( m_pd3dDevice, CV, m_matLocal )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L757) **if_statement** `if ( m_pVehicle )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L759) **call_expression** `m_pVehicle->Render( m_pd3dDevice, m_matLocal )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L761) **if_statement** `if ( m_bRenderSkeleton )`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L763) **call_expression** `m_pVehicle->GetSkeleton()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L763) **init_declarator** `* pSkeleton = m_pVehicle->GetSkeleton()`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L764) **if_statement** `if ( pSkeleton )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L767) **call_expression** `m_pd3dDevice->GetRenderState ( D3DRS_ZFUNC, &dwZFunc )`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L768) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, D3DCMP_ALWAYS )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L769) **call_expression** `pSkeleton->EditLineSphere( m_pd3dDevice )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L770) **call_expression** `g_strPICK_BONE.c_str()`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L770) **call_expression** `pSkeleton->CheckSphere( m_pd3dDevice, g_strPICK_BONE.c_str() )`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L771) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_ZFUNC, dwZFunc )`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L776) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L776) **call_expression** `DxEffGroupPlayer::GetInstance().Render ( m_pd3dDevice )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L777) **call_expression** `OPTMManager::GetInstance()`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L777) **call_expression** `OPTMManager::GetInstance().Render( m_pd3dDevice )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L779) **binary_expression** `m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L779) **if_statement** `if ( m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L780) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, FALSE )`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L782) **call_expression** `DxWeatherMan::GetInstance()`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L782) **call_expression** `DxWeatherMan::GetInstance()->Render ( m_pd3dDevice )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L783) **call_expression** `DxCubeMap::GetInstance()`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L783) **call_expression** `DxCubeMap::GetInstance().Render ( m_pd3dDevice )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L784) **call_expression** `DxGlowMan::GetInstance()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L784) **call_expression** `DxGlowMan::GetInstance().RenderTex ( m_pd3dDevice )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L785) **call_expression** `DxGlowMan::GetInstance()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L785) **call_expression** `DxGlowMan::GetInstance().Render ( m_pd3dDevice )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L786) **call_expression** `DxGlowMan::GetInstance()`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L786) **call_expression** `DxGlowMan::GetInstance().RenderBURN( m_pd3dDevice )`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L787) **call_expression** `DxPostProcess::GetInstance()`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L787) **call_expression** `DxPostProcess::GetInstance().Render( m_pd3dDevice )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L788) **call_expression** `DxEffProjMan::GetInstance()`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L788) **call_expression** `DxEffProjMan::GetInstance().Render( m_pd3dDevice )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L790) **call_expression** `CCursor::GetInstance()`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L790) **call_expression** `CCursor::GetInstance().Render ( m_pd3dDevice, DxInputDevice::GetInstance().GetMouseLocateX(), DxInputDevice::GetInstance().GetMouseLocateY() )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L790) **call_expression** `DxInputDevice::GetInstance()`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L790) **call_expression** `DxInputDevice::GetInstance().GetMouseLocateX()`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L790) **call_expression** `DxInputDevice::GetInstance().GetMouseLocateY()`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L791) **call_expression** `m_pd3dDevice->EndScene()`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L794) **if_statement** `if ( !m_bRenderDebug )`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L794) **unary_expression** `!m_bRenderDebug`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L796) **call_expression** `PROFILE_END("<string>")`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L797) **return_statement** `return S_OK;`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L800) **call_expression** `D3DCOLOR_ARGB(255,255,0,0)`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L800) **init_declarator** `fontColor = D3DCOLOR_ARGB(255,255,0,0)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L801) **call_expression** `D3DCOLOR_ARGB(255,255,0,0)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L801) **init_declarator** `fontWarningColor = D3DCOLOR_ARGB(255,255,0,0)`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L802) **call_expression** `TEXT("<string>")`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L802) **init_declarator** `szMsg[MAX_PATH] = TEXT("<string>")`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L804) **call_expression** `DxFontMan::GetInstance()`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L804) **call_expression** `DxFontMan::GetInstance().FindFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L804) **init_declarator** `* pD3dFont = DxFontMan::GetInstance().FindFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L805) **if_statement** `if ( !pD3dFont )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L805) **return_statement** `return S_OK;`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L805) **unary_expression** `!pD3dFont`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L807) **init_declarator** `fNextLine = 40.0f`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L809) **call_expression** `lstrcpy( szMsg, m_strDeviceStats )`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L810) **assignment_expression** `fNextLine -= 20.0f`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L811) **call_expression** `pD3dFont->DrawText( 2, fNextLine, fontColor, szMsg )`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L813) **call_expression** `lstrcpy( szMsg, m_strFrameStats )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L814) **assignment_expression** `fNextLine -= 20.0f`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L815) **call_expression** `pD3dFont->DrawText( 2, fNextLine, fontColor, szMsg )`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L817) **call_expression** `CDebugSet::Render ()`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L819) **init_declarator** `emMAIN = AN_NONE`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L820) **init_declarator** `emSUB = AN_SUB_NONE`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L822) **if_statement** `if ( m_pSkinChar )`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L824) **assignment_expression** `emMAIN = m_pSkinChar->GETCURMTYPE()`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L824) **call_expression** `m_pSkinChar->GETCURMTYPE()`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L825) **assignment_expression** `emSUB = m_pSkinChar->GETCURSTYPE()`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L825) **call_expression** `m_pSkinChar->GETCURSTYPE()`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L827) **binary_expression** `emMAIN < AN_TYPE_SIZE`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L827) **binary_expression** `emMAIN < AN_TYPE_SIZE && emSUB < AN_SUB_00_SIZE`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L827) **binary_expression** `emSUB < AN_SUB_00_SIZE`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L827) **if_statement** `if ( emMAIN < AN_TYPE_SIZE && emSUB < AN_SUB_00_SIZE )`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L829) **call_expression** `CDebugSet::ToView ( 0, 5, COMMENT::ANI_MAINTYPE_CHAR[emMAIN].c_str() )`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L829) **call_expression** `COMMENT::ANI_MAINTYPE_CHAR[emMAIN].c_str()`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L830) **call_expression** `CDebugSet::ToView ( 0, 6, COMMENT::ANI_SUBTYPE_WEAPON[emSUB].c_str() )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L830) **call_expression** `COMMENT::ANI_SUBTYPE_WEAPON[emSUB].c_str()`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L831) **call_expression** `CDebugSet::ToView ( 0, 7, COMMENT::ANI_SUBTYPE_SKILL[emSUB].c_str() )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L831) **call_expression** `COMMENT::ANI_SUBTYPE_SKILL[emSUB].c_str()`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L836) **if_statement** `if ( m_pAttBone )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L838) **assignment_expression** `emMAIN = m_pAttBone->GETCURMTYPE()`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L838) **call_expression** `m_pAttBone->GETCURMTYPE()`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L839) **assignment_expression** `emSUB = m_pAttBone->GETCURSTYPE()`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L839) **call_expression** `m_pAttBone->GETCURSTYPE()`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L841) **binary_expression** `emMAIN < AN_TYPE_SIZE`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L841) **binary_expression** `emMAIN < AN_TYPE_SIZE && emSUB < AN_SUB_00_SIZE`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L841) **binary_expression** `emSUB < AN_SUB_00_SIZE`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L841) **if_statement** `if ( emMAIN < AN_TYPE_SIZE && emSUB < AN_SUB_00_SIZE )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L843) **call_expression** `CDebugSet::ToView ( 0, 5, COMMENT::ANI_MAINTYPE_ABL[emMAIN].c_str() )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L843) **call_expression** `COMMENT::ANI_MAINTYPE_ABL[emMAIN].c_str()`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L844) **call_expression** `CDebugSet::ToView ( 0, 6, COMMENT::ANI_SUBTYPE_SKILL[emSUB].c_str() )`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L844) **call_expression** `COMMENT::ANI_SUBTYPE_SKILL[emSUB].c_str()`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L848) **if_statement** `if ( m_pAttBoneRender )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L850) **assignment_expression** `emMAIN = m_pAttBoneRender->GETCURMTYPE()`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L850) **call_expression** `m_pAttBoneRender->GETCURMTYPE()`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L851) **assignment_expression** `emSUB = m_pAttBoneRender->GETCURSTYPE()`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L851) **call_expression** `m_pAttBoneRender->GETCURSTYPE()`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L853) **binary_expression** `emMAIN < AN_TYPE_SIZE`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L853) **binary_expression** `emMAIN < AN_TYPE_SIZE && emSUB < AN_SUB_00_SIZE`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L853) **binary_expression** `emSUB < AN_SUB_00_SIZE`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L853) **if_statement** `if ( emMAIN < AN_TYPE_SIZE && emSUB < AN_SUB_00_SIZE )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L855) **call_expression** `CDebugSet::ToView ( 0, 5, COMMENT::ANI_MAINTYPE_ABL[emMAIN].c_str() )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L855) **call_expression** `COMMENT::ANI_MAINTYPE_ABL[emMAIN].c_str()`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L856) **call_expression** `CDebugSet::ToView ( 0, 6, COMMENT::ANI_SUBTYPE_SKILL[emSUB].c_str() )`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L856) **call_expression** `COMMENT::ANI_SUBTYPE_SKILL[emSUB].c_str()`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L861) **if_statement** `if ( m_pVehicle )`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L863) **assignment_expression** `emMAIN = m_pVehicle->GETCURMTYPE()`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L863) **call_expression** `m_pVehicle->GETCURMTYPE()`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L864) **assignment_expression** `emSUB = m_pVehicle->GETCURSTYPE()`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L864) **call_expression** `m_pVehicle->GETCURSTYPE()`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L866) **binary_expression** `emMAIN < AN_TYPE_SIZE`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L866) **binary_expression** `emMAIN < AN_TYPE_SIZE && emSUB < AN_SUB_00_SIZE`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L866) **binary_expression** `emSUB < AN_SUB_00_SIZE`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L866) **if_statement** `if ( emMAIN < AN_TYPE_SIZE && emSUB < AN_SUB_00_SIZE )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L868) **call_expression** `CDebugSet::ToView ( 0, 5, COMMENT::ANI_MAINTYPE_VEHICLE[emMAIN].c_str() )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L868) **call_expression** `COMMENT::ANI_MAINTYPE_VEHICLE[emMAIN].c_str()`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L869) **call_expression** `CDebugSet::ToView ( 0, 6, COMMENT::ANI_SUBTYPE_SKILL[emSUB].c_str() )`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L869) **call_expression** `COMMENT::ANI_SUBTYPE_SKILL[emSUB].c_str()`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L873) **call_expression** `CDebugSet::ToView ( 0, 8, "<string>", m_dwANIPLAY )`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L874) **call_expression** `CDebugSet::ToView( 0, 15, "<string>", g_strPICK_BONE.c_str() )`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L874) **call_expression** `g_strPICK_BONE.c_str()`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L877) **call_expression** `PROFILE_END("<string>")`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L878) **return_statement** `return S_OK;`


### CGameViewerView::InvalidateDeviceObjects — [L881–904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L881-L904)

`HRESULT CGameViewerView::InvalidateDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L883) **call_expression** `DxResponseMan::GetInstance()`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L883) **call_expression** `DxResponseMan::GetInstance().InvalidateDeviceObjects ()`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L885) **if_statement** `if ( m_pSkinChar )`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L886) **call_expression** `m_pSkinChar->InvalidateDeviceObjects()`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L889) **call_expression** `m_pAttBone->InvalidateDeviceObjects()`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L889) **if_statement** `if ( m_pAttBone )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L890) **call_expression** `m_pAttBoneRender->InvalidateDeviceObjects()`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L890) **if_statement** `if ( m_pAttBoneRender )`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L891) **call_expression** `m_pMaskPiece->InvalidateDeviceObjects()`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L891) **if_statement** `if ( m_pMaskPiece )`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L893) **if_statement** `if ( m_pEffSingle )`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L894) **call_expression** `m_pEffSingle->InvalidateDeviceObjects()`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L896) **if_statement** `if ( m_pPIE )`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L897) **call_expression** `m_pPIE->OnLostDevice()`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L900) **if_statement** `if ( m_pVehicle )`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L901) **call_expression** `m_pVehicle->InvalidateDeviceObjects()`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L903) **return_statement** `return S_OK;`


### CGameViewerView::DeleteDeviceObjects — [L906–935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L906-L935)

`HRESULT CGameViewerView::DeleteDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L909) **call_expression** `_CrtCheckMemory()`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L912) **if_statement** `if ( m_pSkinChar )`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L913) **call_expression** `m_pSkinChar->DeleteDeviceObjects()`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L916) **call_expression** `m_pAttBone->DeleteDeviceObjects()`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L916) **if_statement** `if ( m_pAttBone )`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L917) **call_expression** `m_pAttBoneRender->DeleteDeviceObjects()`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L917) **if_statement** `if ( m_pAttBoneRender )`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L918) **call_expression** `m_pMaskPiece->DeleteDeviceObjects()`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L918) **if_statement** `if ( m_pMaskPiece )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L920) **if_statement** `if ( m_pEffSingle )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L921) **call_expression** `m_pEffSingle->DeleteDeviceObjects()`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L923) **if_statement** `if ( m_pPIE )`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView3D.cpp#L924) **call_expression** `m_pPIE->OnDestroyDevice()`
