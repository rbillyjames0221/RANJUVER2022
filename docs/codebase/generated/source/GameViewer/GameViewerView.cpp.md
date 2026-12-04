# RanSource/GameViewer/GameViewerView.cpp

Source: [RanSource/GameViewer/GameViewerView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp)

- Encoding: `utf-8-sig`; lines: 454
- Parsed function definitions: 48; syntax errors: 0
- Project membership: [RanSource/GameViewer/GameViewer.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewer.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L6) `GameViewer.h` — relative-exact: [RanSource/GameViewer/GameViewer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewer.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L7) `GameViewerDoc.h` — relative-exact: [RanSource/GameViewer/GameViewerDoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerDoc.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L9) `GameViewerView.h` — relative-exact: [RanSource/GameViewer/GameViewerView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L10) `DxViewPort.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)

## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L16) **declaration** `extern int g_nITEMLEVEL;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L17) **declaration** `extern BOOL g_bCHAR_EDIT_RUN;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L19) **declaration** `extern BOOL g_bEffectAABBBox;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L20) **declaration** `extern BOOL g_bEffectTool;`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L14) `#endif`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L178) `#ifdef _DEBUG`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L194) `#endif`

## Function list
- [L75–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L75-L109) `CGameViewerView::CGameViewerView() : CD3DApplication() , m_bCreated(FALSE) , m_hCursorDefault(NULL) , m_pSkinChar( NULL ) , m_pEffSingle( NULL ) , m_pPropGroup( NULL ) , m_bRenderDebug( TRUE ) , m_bRenderPlane( TRUE ) , m_bRenderAABB( FALSE ) , m_bRenderSkeleton( FALSE ) , m_bAniAttack( TRUE ) , m_bAniLoop( FALSE ) , m_dwANIPLAY( 0 ) , m_pPIE(NULL) /*ABL system, Juver, 2017/06/02 */ , m_pAttBone(NULL) , m_pAttBoneRender(NULL) , m_pMaskPiece(NULL) /*vehicle system, Juver, 2017/08/05 */ , m_pVehicle(NULL) , m_bVCFFront(TRUE)` → [`CGameViewerView`](../../symbols/c9.md#sym-c9f288100eac4c45ce88f657273eecc7324e743b)
- [L111–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L111-L153) `CGameViewerView::~CGameViewerView()` → [`~CGameViewerView`](../../symbols/01.md#sym-0100a38e0d3e88127a79fabf345f0d8a3a3cab58)
- [L155–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L155-L161) `BOOL CGameViewerView::PreCreateWindow(CREATESTRUCT& cs)` → [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe)
- [L165–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L165-L173) `void CGameViewerView::OnDraw(CDC* /*pDC*/)` → [`OnDraw`](../../symbols/a3.md#sym-a333e00977a28bd8cf40eb2189eef86009722f88)
- [L179–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L179-L182) `void CGameViewerView::AssertValid() const` → [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f)
- [L184–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L184-L187) `void CGameViewerView::Dump(CDumpContext& dc) const` → [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120)
- [L198–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L198-L214) `CGameViewerView * CGameViewerView::GetView()` → [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446)
- [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L216-L219) `void CGameViewerView::OnRenderDebug()` → [`OnRenderDebug`](../../symbols/a5.md#sym-a52030383a14414b9cd1c1ca989770797257ce9c)
- [L221–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L221-L227) `void CGameViewerView::OnUpdateRenderDebug(CCmdUI *pCmdUI)` → [`OnUpdateRenderDebug`](../../symbols/3a.md#sym-3a6e4c57c7d11d373db70fe9522391a945eeaee3)
- [L229–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L229-L232) `void CGameViewerView::OnRenderPlane()` → [`OnRenderPlane`](../../symbols/ea.md#sym-ea8d8d8e57c9d443b2a3839e602d55349ba86ced)
- [L234–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L234-L240) `void CGameViewerView::OnUpdateRenderPlane(CCmdUI *pCmdUI)` → [`OnUpdateRenderPlane`](../../symbols/65.md#sym-65a3339deb23f825fe6defe97d17ce3c4605ca34)
- [L242–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L242-L246) `void CGameViewerView::OnRenderAabb()` → [`OnRenderAabb`](../../symbols/ef.md#sym-efa820dcec0b4bbb14e8192760dd25d059baa0a4)
- [L248–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L248-L254) `void CGameViewerView::OnUpdateRenderAabb(CCmdUI *pCmdUI)` → [`OnUpdateRenderAabb`](../../symbols/18.md#sym-1861584674071574165de01d09dffb3fef463d9a)
- [L256–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L256-L259) `void CGameViewerView::OnRenderSkeleton()` → [`OnRenderSkeleton`](../../symbols/25.md#sym-25c00158cf28b575fb90e0c05b383ff2bfd0d3b8)
- [L261–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L261-L267) `void CGameViewerView::OnUpdateRenderSkeleton(CCmdUI *pCmdUI)` → [`OnUpdateRenderSkeleton`](../../symbols/22.md#sym-22099b7aee9a04901f5c747e29bd219b04ae8372)
- [L269–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L269-L277) `void CGameViewerView::OnRenderResetcamera()` → [`OnRenderResetcamera`](../../symbols/28.md#sym-28e5460f1546b4ef830083345b4f80e11f95a87e)
- [L280–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L280-L283) `void CGameViewerView::OnItemlevelOff()` → [`OnItemlevelOff`](../../symbols/bc.md#sym-bc5bc71ee326075eaa5fc3d6f5e3b7bd875d1c23)
- [L285–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L285-L289) `void CGameViewerView::OnUpdateItemlevelOff(CCmdUI *pCmdUI)` → [`OnUpdateItemlevelOff`](../../symbols/f8.md#sym-f8909e760823e881a1b9e5fc54c47c5515898817)
- [L291–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L291-L294) `void CGameViewerView::OnItemlevel01()` → [`OnItemlevel01`](../../symbols/7e.md#sym-7e8570e17954bcd5611884e98ecbcfe57cefe393)
- [L296–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L296-L300) `void CGameViewerView::OnUpdateItemlevel01(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel01`](../../symbols/4e.md#sym-4ebd882964623650b289d04457f572fb31b950aa)
- [L302–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L302-L305) `void CGameViewerView::OnItemlevel02()` → [`OnItemlevel02`](../../symbols/12.md#sym-120982a40b790fb1bc1e74d5d2ab3c00a7e25c37)
- [L307–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L307-L311) `void CGameViewerView::OnUpdateItemlevel02(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel02`](../../symbols/93.md#sym-939b77fc0b5342767455696e6d32803f8147b367)
- [L313–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L313-L316) `void CGameViewerView::OnItemlevel03()` → [`OnItemlevel03`](../../symbols/db.md#sym-dbf59c80f3aa172e930eddc6b462f07dd7dfcbec)
- [L318–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L318-L322) `void CGameViewerView::OnUpdateItemlevel03(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel03`](../../symbols/89.md#sym-896f8fa3a110290b449a30f9d196fb37556708f5)
- [L324–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L324-L327) `void CGameViewerView::OnItemlevel04()` → [`OnItemlevel04`](../../symbols/2a.md#sym-2a61bac740437e0a6b4b94735424aacfb7783ba9)
- [L329–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L329-L333) `void CGameViewerView::OnUpdateItemlevel04(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel04`](../../symbols/40.md#sym-40208f26fce4f159299a04f729b7679ddb270f0f)
- [L335–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L335-L338) `void CGameViewerView::OnItemlevel05()` → [`OnItemlevel05`](../../symbols/63.md#sym-63f4e6e4cf50d8d9946217113044d0fcc36f9687)
- [L340–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L340-L344) `void CGameViewerView::OnUpdateItemlevel05(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel05`](../../symbols/14.md#sym-1442aacda3ed8e5c730accf2846cb0f4495e3c64)
- [L346–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L346-L349) `void CGameViewerView::OnItemlevel06()` → [`OnItemlevel06`](../../symbols/1e.md#sym-1ee713695830d55bc39289034207c3c1e0ea9af9)
- [L351–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L351-L355) `void CGameViewerView::OnUpdateItemlevel06(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel06`](../../symbols/2e.md#sym-2e40e96a6b7e29af1430c2db0ea6aabe853e5ed5)
- [L357–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L357-L360) `void CGameViewerView::OnItemlevel07()` → [`OnItemlevel07`](../../symbols/9d.md#sym-9d0ba0470f2a962805b7d8ab069165be1fa19330)
- [L362–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L362-L366) `void CGameViewerView::OnUpdateItemlevel07(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel07`](../../symbols/d4.md#sym-d41ff96066793983899ec5e34e277369c5be4053)
- [L368–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L368-L371) `void CGameViewerView::OnItemlevel08()` → [`OnItemlevel08`](../../symbols/5f.md#sym-5f867199bd7158200d0ada94d2230c917078571f)
- [L373–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L373-L377) `void CGameViewerView::OnUpdateItemlevel08(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel08`](../../symbols/d2.md#sym-d23eb056d1d39e56d62a7dc73c5d2d11c7482676)
- [L379–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L379-L382) `void CGameViewerView::OnItemlevel09()` → [`OnItemlevel09`](../../symbols/88.md#sym-8836b839f8621a90b73076e5621f285416328a7e)
- [L384–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L384-L388) `void CGameViewerView::OnUpdateItemlevel09(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel09`](../../symbols/7a.md#sym-7aa17b7f6d36908354a8b185f1cccac2e174804b)
- [L390–393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L390-L393) `void CGameViewerView::OnItemlevel10()` → [`OnItemlevel10`](../../symbols/70.md#sym-70adf0e5631a81ecd124229d732e8f794f9ce3ad)
- [L395–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L395-L399) `void CGameViewerView::OnUpdateItemlevel10(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel10`](../../symbols/9d.md#sym-9d6872cefbafb9c523647fff904f4a4dc43353c4)
- [L401–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L401-L404) `void CGameViewerView::OnItemlevel11()` → [`OnItemlevel11`](../../symbols/ef.md#sym-effb43103e273b26ace9fbcaaf9a6186de987090)
- [L406–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L406-L410) `void CGameViewerView::OnUpdateItemlevel11(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel11`](../../symbols/7a.md#sym-7af3a88e21dbb0716c5aa673bed301b1f5de39a5)
- [L412–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L412-L415) `void CGameViewerView::OnSettingAttackpos()` → [`OnSettingAttackpos`](../../symbols/fe.md#sym-fe395e166efaf8b239aea8d972a392b3a28857e1)
- [L417–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L417-L421) `void CGameViewerView::OnUpdateSettingAttackpos(CCmdUI *pCmdUI)` → [`OnUpdateSettingAttackpos`](../../symbols/f2.md#sym-f203e96e64e47307bf7bda88deeef1770c7e76ff)
- [L423–426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L423-L426) `void CGameViewerView::OnSettingLoopplay()` → [`OnSettingLoopplay`](../../symbols/f2.md#sym-f2f09c8bc1e5d6da6b3e7fa1aa0d09fb3a3758da)
- [L428–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L428-L432) `void CGameViewerView::OnUpdateSettingLoopplay(CCmdUI *pCmdUI)` → [`OnUpdateSettingLoopplay`](../../symbols/3b.md#sym-3be8b37e7004d66741501ac60665c560e3e6bfd2)
- [L434–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L434-L437) `void CGameViewerView::OnRenderVcffront()` → [`OnRenderVcffront`](../../symbols/cc.md#sym-cc9474801ed874436059b0430fbc729c69ae83fb)
- [L439–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L439-L443) `void CGameViewerView::OnUpdateRenderVcffront(CCmdUI *pCmdUI)` → [`OnUpdateRenderVcffront`](../../symbols/2c.md#sym-2cdda87b9430169c446a85d533dfe4606cf7c495)
- [L445–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L445-L448) `void CGameViewerView::OnRenderVcfback()` → [`OnRenderVcfback`](../../symbols/55.md#sym-551de4be72f932278eee726b418a3e5b62de5603)
- [L450–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L450-L454) `void CGameViewerView::OnUpdateRenderVcfback(CCmdUI *pCmdUI)` → [`OnUpdateRenderVcfback`](../../symbols/4b.md#sym-4bc41a7664a0f6b6a36f9dd50a8d8e829c42204e)

### CGameViewerView::CGameViewerView — [L75–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L75-L109)

`CGameViewerView::CGameViewerView() : CD3DApplication() , m_bCreated(FALSE) , m_hCursorDefault(NULL) , m_pSkinChar( NULL ) , m_pEffSingle( NULL ) , m_pPropGroup( NULL ) , m_bRenderDebug( TRUE ) , m_bRenderPlane( TRUE ) , m_bRenderAABB( FALSE ) , m_bRenderSkeleton( FALSE ) , m_bAniAttack( TRUE ) , m_bAniLoop( FALSE ) , m_dwANIPLAY( 0 ) , m_pPIE(NULL) /*ABL system, Juver, 2017/06/02 */ , m_pAttBone(NULL) , m_pAttBoneRender(NULL) , m_pMaskPiece(NULL) /*vehicle system, Juver, 2017/08/05 */ , m_pVehicle(NULL) , m_bVCFFront(TRUE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L100) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L100) **call_expression** `memset( m_szAppPath, 0, sizeof(char) * (MAX_PATH) )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L100) **sizeof_expression** `sizeof(char)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L101) **assignment_expression** `m_bUseDepthBuffer = TRUE`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L102) **call_expression** `D3DXMatrixIdentity ( &m_matLocal )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L104) **assignment_expression** `g_nITEMLEVEL = 0`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L105) **assignment_expression** `g_bCHAR_EDIT_RUN = TRUE`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L107) **assignment_expression** `g_bEffectAABBBox = m_bRenderAABB`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L108) **assignment_expression** `g_bEffectTool = TRUE`

### CGameViewerView::~CGameViewerView — [L111–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L111-L153)

`CGameViewerView::~CGameViewerView()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L113) **if_statement** `if ( m_pSkinChar )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L115) **call_expression** `m_pSkinChar->ClearAll()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L116) **call_expression** `SAFE_DELETE ( m_pSkinChar )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L120) **if_statement** `if ( m_pAttBone )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L122) **call_expression** `m_pAttBone->ClearAll()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L123) **call_expression** `SAFE_DELETE ( m_pAttBone )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L127) **if_statement** `if ( m_pAttBoneRender )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L129) **call_expression** `m_pAttBoneRender->ClearAll()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L130) **call_expression** `SAFE_DELETE ( m_pAttBoneRender )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L133) **if_statement** `if ( m_pEffSingle )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L135) **call_expression** `m_pEffSingle->CleanUp()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L136) **call_expression** `SAFE_DELETE ( m_pEffSingle )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L139) **if_statement** `if ( m_pPIE )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L141) **call_expression** `m_pPIE->CleanUp()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L142) **call_expression** `SAFE_DELETE(m_pPIE)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L146) **if_statement** `if ( m_pVehicle )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L148) **call_expression** `m_pVehicle->ClearAll()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L149) **call_expression** `SAFE_DELETE( m_pVehicle )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L152) **assignment_expression** `m_pPropGroup = NULL`

### CGameViewerView::PreCreateWindow — [L155–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L155-L161)

`BOOL CGameViewerView::PreCreateWindow(CREATESTRUCT& cs)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L160) **call_expression** `CView::PreCreateWindow(cs)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L160) **return_statement** `return CView::PreCreateWindow(cs);`

### CGameViewerView::OnDraw — [L165–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L165-L173)

`void CGameViewerView::OnDraw(CDC* /*pDC*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CGameViewerView::AssertValid — [L179–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L179-L182)

`void CGameViewerView::AssertValid() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L181) **call_expression** `CView::AssertValid()`

### CGameViewerView::Dump — [L184–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L184-L187)

`void CGameViewerView::Dump(CDumpContext& dc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L186) **call_expression** `CView::Dump(dc)`

### CGameViewerView::GetView — [L198–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L198-L214)

`CGameViewerView * CGameViewerView::GetView()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L200) **call_expression** `AfxGetApp()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L200) **cast_expression** `(CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L200) **init_declarator** `* pFrame = (CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L202) **call_expression** `pFrame->GetActiveView()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L202) **init_declarator** `* pView = pFrame->GetActiveView()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L204) **if_statement** `if ( !pView )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L204) **unary_expression** `!pView`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L205) **return_statement** `return NULL;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L210) **call_expression** `RUNTIME_CLASS(CGameViewerView)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L210) **call_expression** `pView->IsKindOf( RUNTIME_CLASS(CGameViewerView) )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L210) **if_statement** `if ( ! pView->IsKindOf( RUNTIME_CLASS(CGameViewerView) ) )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L210) **unary_expression** `! pView->IsKindOf( RUNTIME_CLASS(CGameViewerView) )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L211) **return_statement** `return NULL;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L213) **cast_expression** `(CGameViewerView *) pView`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L213) **return_statement** `return (CGameViewerView *) pView;`

### CGameViewerView::OnRenderDebug — [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L216-L219)

`void CGameViewerView::OnRenderDebug()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L218) **assignment_expression** `m_bRenderDebug = !m_bRenderDebug`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L218) **unary_expression** `!m_bRenderDebug`

### CGameViewerView::OnUpdateRenderDebug — [L221–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L221-L227)

`void CGameViewerView::OnUpdateRenderDebug(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L223) **if_statement** `if ( pCmdUI )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L225) **call_expression** `pCmdUI->SetCheck( m_bRenderDebug )`

### CGameViewerView::OnRenderPlane — [L229–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L229-L232)

`void CGameViewerView::OnRenderPlane()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L231) **assignment_expression** `m_bRenderPlane = !m_bRenderPlane`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L231) **unary_expression** `!m_bRenderPlane`

### CGameViewerView::OnUpdateRenderPlane — [L234–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L234-L240)

`void CGameViewerView::OnUpdateRenderPlane(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L236) **if_statement** `if ( pCmdUI )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L238) **call_expression** `pCmdUI->SetCheck( m_bRenderPlane )`

### CGameViewerView::OnRenderAabb — [L242–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L242-L246)

`void CGameViewerView::OnRenderAabb()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L244) **assignment_expression** `m_bRenderAABB = !m_bRenderAABB`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L244) **unary_expression** `!m_bRenderAABB`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L245) **assignment_expression** `g_bEffectAABBBox = m_bRenderAABB`

### CGameViewerView::OnUpdateRenderAabb — [L248–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L248-L254)

`void CGameViewerView::OnUpdateRenderAabb(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L250) **if_statement** `if ( pCmdUI )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L252) **call_expression** `pCmdUI->SetCheck( m_bRenderAABB )`

### CGameViewerView::OnRenderSkeleton — [L256–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L256-L259)

`void CGameViewerView::OnRenderSkeleton()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L258) **assignment_expression** `m_bRenderSkeleton = !m_bRenderSkeleton`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L258) **unary_expression** `!m_bRenderSkeleton`

### CGameViewerView::OnUpdateRenderSkeleton — [L261–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L261-L267)

`void CGameViewerView::OnUpdateRenderSkeleton(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L263) **if_statement** `if ( pCmdUI )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L265) **call_expression** `pCmdUI->SetCheck( m_bRenderSkeleton )`

### CGameViewerView::OnRenderResetcamera — [L269–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L269-L277)

`void CGameViewerView::OnRenderResetcamera()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L271) **call_expression** `D3DXVECTOR3( 0.0f, 70.0f, -70.0f )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L271) **init_declarator** `vFromPt = D3DXVECTOR3( 0.0f, 70.0f, -70.0f )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L272) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L272) **init_declarator** `vLookatPt = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L273) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L273) **init_declarator** `vUpVec = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L274) **call_expression** `DxViewPort::GetInstance()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L274) **call_expression** `DxViewPort::GetInstance().SetViewTrans ( vFromPt, vLookatPt, vUpVec )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L275) **call_expression** `DxViewPort::GetInstance()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L275) **call_expression** `DxViewPort::GetInstance().MoveVelocityReset()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L276) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L276) **call_expression** `DxViewPort::GetInstance()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L276) **call_expression** `DxViewPort::GetInstance().CameraJump ( D3DXVECTOR3( 0.0f, 0.0f, 0.0f ) )`

### CGameViewerView::OnItemlevelOff — [L280–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L280-L283)

`void CGameViewerView::OnItemlevelOff()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L282) **assignment_expression** `g_nITEMLEVEL = 0`

### CGameViewerView::OnUpdateItemlevelOff — [L285–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L285-L289)

`void CGameViewerView::OnUpdateItemlevelOff(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L287) **if_statement** `if (pCmdUI)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L288) **binary_expression** `g_nITEMLEVEL == 0`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L288) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 0 )`

### CGameViewerView::OnItemlevel01 — [L291–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L291-L294)

`void CGameViewerView::OnItemlevel01()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L293) **assignment_expression** `g_nITEMLEVEL = 1`

### CGameViewerView::OnUpdateItemlevel01 — [L296–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L296-L300)

`void CGameViewerView::OnUpdateItemlevel01(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L298) **if_statement** `if (pCmdUI)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L299) **binary_expression** `g_nITEMLEVEL == 1`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L299) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 1 )`

### CGameViewerView::OnItemlevel02 — [L302–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L302-L305)

`void CGameViewerView::OnItemlevel02()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L304) **assignment_expression** `g_nITEMLEVEL = 2`

### CGameViewerView::OnUpdateItemlevel02 — [L307–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L307-L311)

`void CGameViewerView::OnUpdateItemlevel02(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L309) **if_statement** `if (pCmdUI)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L310) **binary_expression** `g_nITEMLEVEL == 2`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L310) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 2 )`

### CGameViewerView::OnItemlevel03 — [L313–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L313-L316)

`void CGameViewerView::OnItemlevel03()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L315) **assignment_expression** `g_nITEMLEVEL = 3`

### CGameViewerView::OnUpdateItemlevel03 — [L318–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L318-L322)

`void CGameViewerView::OnUpdateItemlevel03(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L320) **if_statement** `if (pCmdUI)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L321) **binary_expression** `g_nITEMLEVEL == 3`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L321) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 3 )`

### CGameViewerView::OnItemlevel04 — [L324–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L324-L327)

`void CGameViewerView::OnItemlevel04()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L326) **assignment_expression** `g_nITEMLEVEL = 4`

### CGameViewerView::OnUpdateItemlevel04 — [L329–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L329-L333)

`void CGameViewerView::OnUpdateItemlevel04(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L331) **if_statement** `if (pCmdUI)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L332) **binary_expression** `g_nITEMLEVEL == 4`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L332) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 4 )`

### CGameViewerView::OnItemlevel05 — [L335–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L335-L338)

`void CGameViewerView::OnItemlevel05()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L337) **assignment_expression** `g_nITEMLEVEL = 5`

### CGameViewerView::OnUpdateItemlevel05 — [L340–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L340-L344)

`void CGameViewerView::OnUpdateItemlevel05(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L342) **if_statement** `if (pCmdUI)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L343) **binary_expression** `g_nITEMLEVEL == 5`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L343) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 5 )`

### CGameViewerView::OnItemlevel06 — [L346–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L346-L349)

`void CGameViewerView::OnItemlevel06()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L348) **assignment_expression** `g_nITEMLEVEL = 6`

### CGameViewerView::OnUpdateItemlevel06 — [L351–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L351-L355)

`void CGameViewerView::OnUpdateItemlevel06(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L353) **if_statement** `if (pCmdUI)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L354) **binary_expression** `g_nITEMLEVEL == 6`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L354) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 6 )`

### CGameViewerView::OnItemlevel07 — [L357–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L357-L360)

`void CGameViewerView::OnItemlevel07()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L359) **assignment_expression** `g_nITEMLEVEL = 7`

### CGameViewerView::OnUpdateItemlevel07 — [L362–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L362-L366)

`void CGameViewerView::OnUpdateItemlevel07(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L364) **if_statement** `if (pCmdUI)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L365) **binary_expression** `g_nITEMLEVEL == 7`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L365) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 7 )`

### CGameViewerView::OnItemlevel08 — [L368–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L368-L371)

`void CGameViewerView::OnItemlevel08()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L370) **assignment_expression** `g_nITEMLEVEL = 8`

### CGameViewerView::OnUpdateItemlevel08 — [L373–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L373-L377)

`void CGameViewerView::OnUpdateItemlevel08(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L375) **if_statement** `if (pCmdUI)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L376) **binary_expression** `g_nITEMLEVEL == 8`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L376) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 8 )`

### CGameViewerView::OnItemlevel09 — [L379–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L379-L382)

`void CGameViewerView::OnItemlevel09()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L381) **assignment_expression** `g_nITEMLEVEL = 9`

### CGameViewerView::OnUpdateItemlevel09 — [L384–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L384-L388)

`void CGameViewerView::OnUpdateItemlevel09(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L386) **if_statement** `if (pCmdUI)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L387) **binary_expression** `g_nITEMLEVEL == 9`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L387) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 9 )`

### CGameViewerView::OnItemlevel10 — [L390–393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L390-L393)

`void CGameViewerView::OnItemlevel10()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L392) **assignment_expression** `g_nITEMLEVEL = 10`

### CGameViewerView::OnUpdateItemlevel10 — [L395–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L395-L399)

`void CGameViewerView::OnUpdateItemlevel10(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L397) **if_statement** `if (pCmdUI)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L398) **binary_expression** `g_nITEMLEVEL == 10`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L398) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 10 )`

### CGameViewerView::OnItemlevel11 — [L401–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L401-L404)

`void CGameViewerView::OnItemlevel11()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L403) **assignment_expression** `g_nITEMLEVEL = 11`

### CGameViewerView::OnUpdateItemlevel11 — [L406–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L406-L410)

`void CGameViewerView::OnUpdateItemlevel11(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L408) **if_statement** `if (pCmdUI)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L409) **binary_expression** `g_nITEMLEVEL == 11`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L409) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 11 )`

### CGameViewerView::OnSettingAttackpos — [L412–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L412-L415)

`void CGameViewerView::OnSettingAttackpos()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L414) **assignment_expression** `m_bAniAttack = !m_bAniAttack`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L414) **unary_expression** `!m_bAniAttack`

### CGameViewerView::OnUpdateSettingAttackpos — [L417–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L417-L421)

`void CGameViewerView::OnUpdateSettingAttackpos(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L419) **if_statement** `if (pCmdUI)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L420) **call_expression** `pCmdUI->SetCheck( m_bAniAttack )`

### CGameViewerView::OnSettingLoopplay — [L423–426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L423-L426)

`void CGameViewerView::OnSettingLoopplay()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L425) **assignment_expression** `m_bAniLoop = !m_bAniLoop`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L425) **unary_expression** `!m_bAniLoop`

### CGameViewerView::OnUpdateSettingLoopplay — [L428–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L428-L432)

`void CGameViewerView::OnUpdateSettingLoopplay(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L430) **if_statement** `if (pCmdUI)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L431) **call_expression** `pCmdUI->SetCheck( m_bAniLoop )`

### CGameViewerView::OnRenderVcffront — [L434–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L434-L437)

`void CGameViewerView::OnRenderVcffront()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L436) **assignment_expression** `m_bVCFFront = TRUE`

### CGameViewerView::OnUpdateRenderVcffront — [L439–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L439-L443)

`void CGameViewerView::OnUpdateRenderVcffront(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L441) **if_statement** `if (pCmdUI)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L442) **call_expression** `pCmdUI->SetCheck( m_bVCFFront )`

### CGameViewerView::OnRenderVcfback — [L445–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L445-L448)

`void CGameViewerView::OnRenderVcfback()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L447) **assignment_expression** `m_bVCFFront = FALSE`

### CGameViewerView::OnUpdateRenderVcfback — [L450–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L450-L454)

`void CGameViewerView::OnUpdateRenderVcfback(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L452) **if_statement** `if (pCmdUI)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L453) **call_expression** `pCmdUI->SetCheck( !m_bVCFFront )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L453) **unary_expression** `!m_bVCFFront`

## Global, member initializer and inline expression evidence
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L24) **call_expression** `IMPLEMENT_DYNCREATE(CGameViewerView, CView)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L26) **call_expression** `BEGIN_MESSAGE_MAP(CGameViewerView, CView)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L27) **call_expression** `ON_WM_SETCURSOR()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L28) **call_expression** `ON_WM_SIZE()`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L29) **call_expression** `ON_COMMAND(ID_RENDER_DEBUG, OnRenderDebug)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L30) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_DEBUG, OnUpdateRenderDebug)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L31) **call_expression** `ON_COMMAND(ID_RENDER_PLANE, OnRenderPlane)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L32) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_PLANE, OnUpdateRenderPlane)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L33) **call_expression** `ON_COMMAND(ID_RENDER_AABB, OnRenderAabb)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L34) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_AABB, OnUpdateRenderAabb)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L35) **call_expression** `ON_COMMAND(ID_RENDER_SKELETON, OnRenderSkeleton)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L36) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_SKELETON, OnUpdateRenderSkeleton)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L37) **call_expression** `ON_COMMAND(ID_RENDER_RESETCAMERA, OnRenderResetcamera)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L39) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_OFF, OnItemlevelOff)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L40) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_OFF, OnUpdateItemlevelOff)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L41) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_01, OnItemlevel01)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L42) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_01, OnUpdateItemlevel01)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L43) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_02, OnItemlevel02)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L44) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_02, OnUpdateItemlevel02)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L45) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_03, OnItemlevel03)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L46) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_03, OnUpdateItemlevel03)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L47) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_04, OnItemlevel04)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L48) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_04, OnUpdateItemlevel04)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L49) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_05, OnItemlevel05)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L50) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_05, OnUpdateItemlevel05)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L51) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_06, OnItemlevel06)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L52) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_06, OnUpdateItemlevel06)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L53) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_07, OnItemlevel07)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L54) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_07, OnUpdateItemlevel07)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L55) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_08, OnItemlevel08)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L56) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_08, OnUpdateItemlevel08)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L57) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_09, OnItemlevel09)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L58) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_09, OnUpdateItemlevel09)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L59) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_10, OnItemlevel10)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L60) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_10, OnUpdateItemlevel10)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L61) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_11, OnItemlevel11)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L62) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_11, OnUpdateItemlevel11)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L63) **call_expression** `ON_COMMAND(ID_SETTING_ATTACKPOS, OnSettingAttackpos)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L64) **call_expression** `ON_UPDATE_COMMAND_UI(ID_SETTING_ATTACKPOS, OnUpdateSettingAttackpos)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L65) **call_expression** `ON_COMMAND(ID_SETTING_LOOPPLAY, OnSettingLoopplay)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L66) **call_expression** `ON_UPDATE_COMMAND_UI(ID_SETTING_LOOPPLAY, OnUpdateSettingLoopplay)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L67) **call_expression** `ON_COMMAND(ID_RENDER_VCFFRONT, OnRenderVcffront)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L68) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_VCFFRONT, OnUpdateRenderVcffront)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L69) **call_expression** `ON_COMMAND(ID_RENDER_VCFBACK, OnRenderVcfback)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L70) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_VCFBACK, OnUpdateRenderVcfback)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L71) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L200)
- [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L181)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L26)
- [`CameraJump`](../../symbols/f8.md#sym-f803d67a3cb302d5cf306c5c305ba14eb7d44e4c): [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L276)
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L135), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L141)
- [`ClearAll`](../../symbols/d8.md#sym-d8b49800c6b846b28cc7fc99640f3a5d732d43b1): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L115), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L122), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L129), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L148)
- [`D3DXMatrixIdentity`](../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L102)
- [`D3DXVECTOR3`](../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L271), [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L272), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L273), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L276)
- [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L186)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L71)
- [`GetActiveView`](../../symbols/13.md#sym-136317b6b054535e63917ddf1091c674033c8347): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L202)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L274), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L275), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L276)
- [`IMPLEMENT_DYNCREATE`](../../symbols/84.md#sym-84e042df9ce13fe2986194bc04575c885c2e6d36): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L24)
- [`IsKindOf`](../../symbols/b2.md#sym-b2de38b3d874d85691aa6e4b10ccbe66b0b4d4ef): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L210)
- [`MoveVelocityReset`](../../symbols/ee.md#sym-eeced6c71b71bd58f11360eace444a8e04a419e0): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L275)
- [`ON_COMMAND`](../../symbols/8a.md#sym-8aab9dd3125e41b0b7e5e4b04b4b5130ce59eb4f): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L29), [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L31), [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L33), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L35), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L37), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L39), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L41), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L43), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L45), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L47), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L49), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L51), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L53), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L55), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L57), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L59), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L61), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L63), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L65), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L67), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L69)
- [`ON_UPDATE_COMMAND_UI`](../../symbols/ee.md#sym-ee91bea0baf2b7137f02e23794bf6ce6473fb635): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L30), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L32), [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L34), [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L36), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L40), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L42), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L44), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L46), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L48), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L50), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L52), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L54), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L56), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L58), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L60), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L62), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L64), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L66), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L68), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L70)
- [`ON_WM_SETCURSOR`](../../symbols/ea.md#sym-eadb7a39f6ef5343fc11ec51ebb9b25a10cfde14): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L27)
- [`ON_WM_SIZE`](../../symbols/ab.md#sym-ab0e7cb0de2c9c0ff4ec86a02c1a58da17b74d2f): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L28)
- [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L160)
- [`RUNTIME_CLASS`](../../symbols/17.md#sym-17f9b5a85f8d0e8c79c3ef4fd46d16194aea7129): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L210)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L116), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L123), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L130), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L136), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L142), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L149)
- [`SetCheck`](../../symbols/84.md#sym-846df13270253e24823c230c4de171f3a82816cf): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L225), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L238), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L252), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L265), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L288), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L299), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L310), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L321), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L332), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L343), [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L354), [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L365), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L376), [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L387), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L398), [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L409), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L420), [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L431), [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L442), [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L453)
- [`SetViewTrans`](../../symbols/9b.md#sym-9b23418d70acbc20a6a21fb85b81ef85dd30b38c): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L274)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L100)

## Lexical fallback (review macro or parser coverage)
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L165) `void CGameViewerView::OnDraw(CDC* )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L198) `CGameViewerView * CGameViewerView::GetView()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L221) `void CGameViewerView::OnUpdateRenderDebug(CCmdUI *pCmdUI)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L234) `void CGameViewerView::OnUpdateRenderPlane(CCmdUI *pCmdUI)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L248) `void CGameViewerView::OnUpdateRenderAabb(CCmdUI *pCmdUI)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L261) `void CGameViewerView::OnUpdateRenderSkeleton(CCmdUI *pCmdUI)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L285) `void CGameViewerView::OnUpdateItemlevelOff(CCmdUI *pCmdUI)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L296) `void CGameViewerView::OnUpdateItemlevel01(CCmdUI *pCmdUI)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L307) `void CGameViewerView::OnUpdateItemlevel02(CCmdUI *pCmdUI)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L318) `void CGameViewerView::OnUpdateItemlevel03(CCmdUI *pCmdUI)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L329) `void CGameViewerView::OnUpdateItemlevel04(CCmdUI *pCmdUI)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L340) `void CGameViewerView::OnUpdateItemlevel05(CCmdUI *pCmdUI)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L351) `void CGameViewerView::OnUpdateItemlevel06(CCmdUI *pCmdUI)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L362) `void CGameViewerView::OnUpdateItemlevel07(CCmdUI *pCmdUI)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L373) `void CGameViewerView::OnUpdateItemlevel08(CCmdUI *pCmdUI)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L384) `void CGameViewerView::OnUpdateItemlevel09(CCmdUI *pCmdUI)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L395) `void CGameViewerView::OnUpdateItemlevel10(CCmdUI *pCmdUI)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L406) `void CGameViewerView::OnUpdateItemlevel11(CCmdUI *pCmdUI)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L417) `void CGameViewerView::OnUpdateSettingAttackpos(CCmdUI *pCmdUI)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L428) `void CGameViewerView::OnUpdateSettingLoopplay(CCmdUI *pCmdUI)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L439) `void CGameViewerView::OnUpdateRenderVcffront(CCmdUI *pCmdUI)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.cpp#L450) `void CGameViewerView::OnUpdateRenderVcfback(CCmdUI *pCmdUI)`
