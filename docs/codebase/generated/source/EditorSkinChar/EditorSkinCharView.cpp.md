# RanSource/EditorSkinChar/EditorSkinCharView.cpp

Source: [RanSource/EditorSkinChar/EditorSkinCharView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp)

- Encoding: `utf-8-sig`; lines: 436
- Parsed function definitions: 51; syntax errors: 0
- Project membership: [RanSource/EditorSkinChar/EditorSkinChar.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L6) `EditorSkinChar.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L7) `EditorSkinCharDoc.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinCharDoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharDoc.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L8) `EditorSkinCharView.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinCharView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L9) `DxViewPort.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)

## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L12-L13) **preproc_def** `#define new DEBUG_NEW`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L15) **declaration** `extern int g_nITEMLEVEL;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L16) **declaration** `extern BOOL g_bCHAR_EDIT_RUN;`

## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L11) `#ifdef _DEBUG`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L12) `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L13) `#endif`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L142) `#ifdef _DEBUG`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L158) `#endif`

## Function list
- [L71–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L71-L104) `CEditorSkinCharView::CEditorSkinCharView() : CD3DApplication() , m_bCreated(FALSE) , m_hCursorDefault(NULL) , m_pSkinChar( NULL ) , m_pSkinCharData( NULL ) /*ABL system, Juver, 2017/05/30 */ , m_pAttBoneData( NULL ) , m_pAttBoneRender( NULL ) , m_pAttBoneLink( NULL ) , m_pAttBone( NULL ) , m_pMaskPiece(NULL) /*vehicle system, Juver, 2017/08/05 */ , m_pVehicleData(NULL) , m_pVehicle(NULL) , m_pVehicleSkin(NULL) , m_bEditBack(FALSE) , m_bRenderDebug( TRUE ) , m_bRenderPlane( TRUE ) , m_bRenderAABB( FALSE ) , m_bRenderSkeleton( TRUE ) , m_bEDITSMAT(FALSE)` → [`CEditorSkinCharView`](../../symbols/1b.md#sym-1b6430f5fa4e1e754b53e6c51af7912a7bb5f092)
- [L106–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L106-L117) `CEditorSkinCharView::~CEditorSkinCharView()` → [`~CEditorSkinCharView`](../../symbols/1f.md#sym-1f4fb27c962075adbcecae373aab15bb662ce8a7)
- [L119–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L119-L125) `BOOL CEditorSkinCharView::PreCreateWindow(CREATESTRUCT& cs)` → [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe)
- [L129–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L129-L137) `void CEditorSkinCharView::OnDraw(CDC* /*pDC*/)` → [`OnDraw`](../../symbols/a3.md#sym-a333e00977a28bd8cf40eb2189eef86009722f88)
- [L143–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L143-L146) `void CEditorSkinCharView::AssertValid() const` → [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f)
- [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L148-L151) `void CEditorSkinCharView::Dump(CDumpContext& dc) const` → [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120)
- [L162–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L162-L178) `CEditorSkinCharView * CEditorSkinCharView::GetView()` → [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446)
- [L180–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L180-L183) `void CEditorSkinCharView::OnRenderDebuginfo()` → [`OnRenderDebuginfo`](../../symbols/65.md#sym-65a1e0342ded0609b7bde52f1c16b670b7c10b89)
- [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L185-L189) `void CEditorSkinCharView::OnUpdateRenderDebuginfo(CCmdUI *pCmdUI)` → [`OnUpdateRenderDebuginfo`](../../symbols/4e.md#sym-4eb00e3de68a64a1239579e9c1da30895f7de64e)
- [L191–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L191-L194) `void CEditorSkinCharView::OnRenderPlane()` → [`OnRenderPlane`](../../symbols/ea.md#sym-ea8d8d8e57c9d443b2a3839e602d55349ba86ced)
- [L196–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L196-L200) `void CEditorSkinCharView::OnUpdateRenderPlane(CCmdUI *pCmdUI)` → [`OnUpdateRenderPlane`](../../symbols/65.md#sym-65a3339deb23f825fe6defe97d17ce3c4605ca34)
- [L202–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L202-L205) `void CEditorSkinCharView::OnRenderAabbbox()` → [`OnRenderAabbbox`](../../symbols/b9.md#sym-b98ceac8789279fa2635b4947ed85b5769792d78)
- [L207–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L207-L211) `void CEditorSkinCharView::OnUpdateRenderAabbbox(CCmdUI *pCmdUI)` → [`OnUpdateRenderAabbbox`](../../symbols/66.md#sym-66bb7840d308fa4c3012274a54b4b637b6b42a84)
- [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L213-L216) `void CEditorSkinCharView::OnRenderSkeleton()` → [`OnRenderSkeleton`](../../symbols/25.md#sym-25c00158cf28b575fb90e0c05b383ff2bfd0d3b8)
- [L218–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L218-L222) `void CEditorSkinCharView::OnUpdateRenderSkeleton(CCmdUI *pCmdUI)` → [`OnUpdateRenderSkeleton`](../../symbols/22.md#sym-22099b7aee9a04901f5c747e29bd219b04ae8372)
- [L224–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L224-L227) `void CEditorSkinCharView::OnRenderAttackstance()` → [`OnRenderAttackstance`](../../symbols/60.md#sym-602c9143afa827f52c0565103275ddab0485e383)
- [L229–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L229-L233) `void CEditorSkinCharView::OnUpdateRenderAttackstance(CCmdUI *pCmdUI)` → [`OnUpdateRenderAttackstance`](../../symbols/1b.md#sym-1bfcc1aec1422aafb07f0cfde25496e587b2d1da)
- [L235–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L235-L243) `void CEditorSkinCharView::OnRenderResetcamera()` → [`OnRenderResetcamera`](../../symbols/28.md#sym-28e5460f1546b4ef830083345b4f80e11f95a87e)
- [L245–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L245-L248) `void CEditorSkinCharView::OnUpdateRenderResetcamera(CCmdUI *pCmdUI)` → [`OnUpdateRenderResetcamera`](../../symbols/8b.md#sym-8bb0fff0dc21b96c27cb11776fa76d153f281fe7)
- [L250–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L250-L253) `void CEditorSkinCharView::OnItemlevelOff()` → [`OnItemlevelOff`](../../symbols/bc.md#sym-bc5bc71ee326075eaa5fc3d6f5e3b7bd875d1c23)
- [L255–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L255-L259) `void CEditorSkinCharView::OnUpdateItemlevelOff(CCmdUI *pCmdUI)` → [`OnUpdateItemlevelOff`](../../symbols/f8.md#sym-f8909e760823e881a1b9e5fc54c47c5515898817)
- [L261–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L261-L264) `void CEditorSkinCharView::OnItemlevel01()` → [`OnItemlevel01`](../../symbols/7e.md#sym-7e8570e17954bcd5611884e98ecbcfe57cefe393)
- [L266–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L266-L270) `void CEditorSkinCharView::OnUpdateItemlevel01(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel01`](../../symbols/4e.md#sym-4ebd882964623650b289d04457f572fb31b950aa)
- [L272–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L272-L275) `void CEditorSkinCharView::OnItemlevel02()` → [`OnItemlevel02`](../../symbols/12.md#sym-120982a40b790fb1bc1e74d5d2ab3c00a7e25c37)
- [L277–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L277-L281) `void CEditorSkinCharView::OnUpdateItemlevel02(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel02`](../../symbols/93.md#sym-939b77fc0b5342767455696e6d32803f8147b367)
- [L283–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L283-L286) `void CEditorSkinCharView::OnItemlevel03()` → [`OnItemlevel03`](../../symbols/db.md#sym-dbf59c80f3aa172e930eddc6b462f07dd7dfcbec)
- [L288–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L288-L292) `void CEditorSkinCharView::OnUpdateItemlevel03(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel03`](../../symbols/89.md#sym-896f8fa3a110290b449a30f9d196fb37556708f5)
- [L294–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L294-L297) `void CEditorSkinCharView::OnItemlevel04()` → [`OnItemlevel04`](../../symbols/2a.md#sym-2a61bac740437e0a6b4b94735424aacfb7783ba9)
- [L299–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L299-L303) `void CEditorSkinCharView::OnUpdateItemlevel04(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel04`](../../symbols/40.md#sym-40208f26fce4f159299a04f729b7679ddb270f0f)
- [L305–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L305-L308) `void CEditorSkinCharView::OnItemlevel05()` → [`OnItemlevel05`](../../symbols/63.md#sym-63f4e6e4cf50d8d9946217113044d0fcc36f9687)
- [L310–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L310-L314) `void CEditorSkinCharView::OnUpdateItemlevel05(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel05`](../../symbols/14.md#sym-1442aacda3ed8e5c730accf2846cb0f4495e3c64)
- [L316–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L316-L319) `void CEditorSkinCharView::OnItemlevel06()` → [`OnItemlevel06`](../../symbols/1e.md#sym-1ee713695830d55bc39289034207c3c1e0ea9af9)
- [L321–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L321-L325) `void CEditorSkinCharView::OnUpdateItemlevel06(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel06`](../../symbols/2e.md#sym-2e40e96a6b7e29af1430c2db0ea6aabe853e5ed5)
- [L327–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L327-L330) `void CEditorSkinCharView::OnItemlevel07()` → [`OnItemlevel07`](../../symbols/9d.md#sym-9d0ba0470f2a962805b7d8ab069165be1fa19330)
- [L332–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L332-L336) `void CEditorSkinCharView::OnUpdateItemlevel07(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel07`](../../symbols/d4.md#sym-d41ff96066793983899ec5e34e277369c5be4053)
- [L338–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L338-L341) `void CEditorSkinCharView::OnItemlevel08()` → [`OnItemlevel08`](../../symbols/5f.md#sym-5f867199bd7158200d0ada94d2230c917078571f)
- [L343–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L343-L347) `void CEditorSkinCharView::OnUpdateItemlevel08(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel08`](../../symbols/d2.md#sym-d23eb056d1d39e56d62a7dc73c5d2d11c7482676)
- [L349–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L349-L352) `void CEditorSkinCharView::OnItemlevel09()` → [`OnItemlevel09`](../../symbols/88.md#sym-8836b839f8621a90b73076e5621f285416328a7e)
- [L354–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L354-L358) `void CEditorSkinCharView::OnUpdateItemlevel09(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel09`](../../symbols/7a.md#sym-7aa17b7f6d36908354a8b185f1cccac2e174804b)
- [L360–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L360-L363) `void CEditorSkinCharView::OnItemlevel10()` → [`OnItemlevel10`](../../symbols/70.md#sym-70adf0e5631a81ecd124229d732e8f794f9ce3ad)
- [L365–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L365-L369) `void CEditorSkinCharView::OnUpdateItemlevel10(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel10`](../../symbols/9d.md#sym-9d6872cefbafb9c523647fff904f4a4dc43353c4)
- [L371–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L371-L374) `void CEditorSkinCharView::OnItemlevel11()` → [`OnItemlevel11`](../../symbols/ef.md#sym-effb43103e273b26ace9fbcaaf9a6186de987090)
- [L376–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L376-L380) `void CEditorSkinCharView::OnUpdateItemlevel11(CCmdUI *pCmdUI)` → [`OnUpdateItemlevel11`](../../symbols/7a.md#sym-7af3a88e21dbb0716c5aa673bed301b1f5de39a5)
- [L382–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L382-L388) `void CEditorSkinCharView::ResetMouseEdit()` → [`ResetMouseEdit`](../../symbols/4f.md#sym-4fa73406b0a1d85c3463c3ab09ea7d2d346e844b)
- [L390–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L390-L394) `void CEditorSkinCharView::EditSmatSet( BOOL bENABLE )` → [`EditSmatSet`](../../symbols/9e.md#sym-9eb57b412554cceed11bdfcece5039e3a9a8b220)
- [L396–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L396-L399) `void CEditorSkinCharView::OnEditMatrixMove()` → [`OnEditMatrixMove`](../../symbols/77.md#sym-77dd48bf7fea87f3a020bd841c13deb874482dfa)
- [L401–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L401-L408) `void CEditorSkinCharView::OnUpdateEditMatrixMove(CCmdUI *pCmdUI)` → [`OnUpdateEditMatrixMove`](../../symbols/71.md#sym-71bafeb47e7b4f3ced3d9a5750a6492cf4bc0e82)
- [L410–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L410-L413) `void CEditorSkinCharView::OnEditMatrixRotate()` → [`OnEditMatrixRotate`](../../symbols/99.md#sym-993c6dc78431943fc79e968aab03da25d0b82537)
- [L415–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L415-L422) `void CEditorSkinCharView::OnUpdateEditMatrixRotate(CCmdUI *pCmdUI)` → [`OnUpdateEditMatrixRotate`](../../symbols/7f.md#sym-7f357301fb49a3b651e36454bda9e671f3bdaa1c)
- [L424–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L424-L427) `void CEditorSkinCharView::OnEditMatrixScale()` → [`OnEditMatrixScale`](../../symbols/1d.md#sym-1daa585bdf8975dd523033dcbcd65ec16d0a4355)
- [L429–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L429-L436) `void CEditorSkinCharView::OnUpdateEditMatrixScale(CCmdUI *pCmdUI)` → [`OnUpdateEditMatrixScale`](../../symbols/9f.md#sym-9f053e8a5325610df02c7a871122c81f048b8067)

### CEditorSkinCharView::CEditorSkinCharView — [L71–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L71-L104)

`CEditorSkinCharView::CEditorSkinCharView() : CD3DApplication() , m_bCreated(FALSE) , m_hCursorDefault(NULL) , m_pSkinChar( NULL ) , m_pSkinCharData( NULL ) /*ABL system, Juver, 2017/05/30 */ , m_pAttBoneData( NULL ) , m_pAttBoneRender( NULL ) , m_pAttBoneLink( NULL ) , m_pAttBone( NULL ) , m_pMaskPiece(NULL) /*vehicle system, Juver, 2017/08/05 */ , m_pVehicleData(NULL) , m_pVehicle(NULL) , m_pVehicleSkin(NULL) , m_bEditBack(FALSE) , m_bRenderDebug( TRUE ) , m_bRenderPlane( TRUE ) , m_bRenderAABB( FALSE ) , m_bRenderSkeleton( TRUE ) , m_bEDITSMAT(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L98) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L98) **call_expression** `memset( m_szAppPath, 0, sizeof(char) * (MAX_PATH) )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L98) **sizeof_expression** `sizeof(char)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L99) **assignment_expression** `m_bUseDepthBuffer = TRUE`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L100) **call_expression** `D3DXMatrixIdentity ( &m_matLocal )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L102) **assignment_expression** `g_nITEMLEVEL = 0`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L103) **assignment_expression** `g_bCHAR_EDIT_RUN = TRUE`

### CEditorSkinCharView::~CEditorSkinCharView — [L106–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L106-L117)

`CEditorSkinCharView::~CEditorSkinCharView()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L108) **call_expression** `SAFE_DELETE( m_pSkinChar )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L111) **call_expression** `SAFE_DELETE( m_pAttBone )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L112) **call_expression** `SAFE_DELETE( m_pAttBoneRender )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L115) **call_expression** `SAFE_DELETE( m_pVehicle )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L116) **call_expression** `SAFE_DELETE( m_pVehicleSkin )`

### CEditorSkinCharView::PreCreateWindow — [L119–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L119-L125)

`BOOL CEditorSkinCharView::PreCreateWindow(CREATESTRUCT& cs)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L124) **call_expression** `CView::PreCreateWindow(cs)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L124) **return_statement** `return CView::PreCreateWindow(cs);`

### CEditorSkinCharView::OnDraw — [L129–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L129-L137)

`void CEditorSkinCharView::OnDraw(CDC* /*pDC*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CEditorSkinCharView::AssertValid — [L143–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L143-L146)

`void CEditorSkinCharView::AssertValid() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L145) **call_expression** `CView::AssertValid()`

### CEditorSkinCharView::Dump — [L148–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L148-L151)

`void CEditorSkinCharView::Dump(CDumpContext& dc) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L150) **call_expression** `CView::Dump(dc)`

### CEditorSkinCharView::GetView — [L162–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L162-L178)

`CEditorSkinCharView * CEditorSkinCharView::GetView()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L164) **call_expression** `AfxGetApp()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L164) **cast_expression** `(CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L164) **init_declarator** `* pFrame = (CFrameWnd *)(AfxGetApp()->m_pMainWnd)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L166) **call_expression** `pFrame->GetActiveView()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L166) **init_declarator** `* pView = pFrame->GetActiveView()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L168) **if_statement** `if ( !pView )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L168) **unary_expression** `!pView`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L169) **return_statement** `return NULL;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L174) **call_expression** `RUNTIME_CLASS(CEditorSkinCharView)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L174) **call_expression** `pView->IsKindOf( RUNTIME_CLASS(CEditorSkinCharView) )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L174) **if_statement** `if ( ! pView->IsKindOf( RUNTIME_CLASS(CEditorSkinCharView) ) )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L174) **unary_expression** `! pView->IsKindOf( RUNTIME_CLASS(CEditorSkinCharView) )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L175) **return_statement** `return NULL;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L177) **cast_expression** `(CEditorSkinCharView *) pView`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L177) **return_statement** `return (CEditorSkinCharView *) pView;`

### CEditorSkinCharView::OnRenderDebuginfo — [L180–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L180-L183)

`void CEditorSkinCharView::OnRenderDebuginfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L182) **assignment_expression** `m_bRenderDebug = !m_bRenderDebug`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L182) **unary_expression** `!m_bRenderDebug`

### CEditorSkinCharView::OnUpdateRenderDebuginfo — [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L185-L189)

`void CEditorSkinCharView::OnUpdateRenderDebuginfo(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L187) **if_statement** `if ( pCmdUI )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L188) **call_expression** `pCmdUI->SetCheck( m_bRenderDebug )`

### CEditorSkinCharView::OnRenderPlane — [L191–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L191-L194)

`void CEditorSkinCharView::OnRenderPlane()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L193) **assignment_expression** `m_bRenderPlane = !m_bRenderPlane`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L193) **unary_expression** `!m_bRenderPlane`

### CEditorSkinCharView::OnUpdateRenderPlane — [L196–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L196-L200)

`void CEditorSkinCharView::OnUpdateRenderPlane(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L198) **if_statement** `if ( pCmdUI )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L199) **call_expression** `pCmdUI->SetCheck( m_bRenderPlane )`

### CEditorSkinCharView::OnRenderAabbbox — [L202–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L202-L205)

`void CEditorSkinCharView::OnRenderAabbbox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L204) **assignment_expression** `m_bRenderAABB = !m_bRenderAABB`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L204) **unary_expression** `!m_bRenderAABB`

### CEditorSkinCharView::OnUpdateRenderAabbbox — [L207–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L207-L211)

`void CEditorSkinCharView::OnUpdateRenderAabbbox(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L209) **if_statement** `if ( pCmdUI )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L210) **call_expression** `pCmdUI->SetCheck( m_bRenderAABB )`

### CEditorSkinCharView::OnRenderSkeleton — [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L213-L216)

`void CEditorSkinCharView::OnRenderSkeleton()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L215) **assignment_expression** `m_bRenderSkeleton = !m_bRenderSkeleton`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L215) **unary_expression** `!m_bRenderSkeleton`

### CEditorSkinCharView::OnUpdateRenderSkeleton — [L218–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L218-L222)

`void CEditorSkinCharView::OnUpdateRenderSkeleton(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L220) **if_statement** `if ( pCmdUI )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L221) **call_expression** `pCmdUI->SetCheck( m_bRenderSkeleton )`

### CEditorSkinCharView::OnRenderAttackstance — [L224–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L224-L227)

`void CEditorSkinCharView::OnRenderAttackstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L226) **assignment_expression** `m_bAniAttack = !m_bAniAttack`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L226) **unary_expression** `!m_bAniAttack`

### CEditorSkinCharView::OnUpdateRenderAttackstance — [L229–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L229-L233)

`void CEditorSkinCharView::OnUpdateRenderAttackstance(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L231) **if_statement** `if (pCmdUI)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L232) **call_expression** `pCmdUI->SetCheck( m_bAniAttack )`

### CEditorSkinCharView::OnRenderResetcamera — [L235–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L235-L243)

`void CEditorSkinCharView::OnRenderResetcamera()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L237) **call_expression** `D3DXVECTOR3( 0.0f, 70.0f, -70.0f )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L237) **init_declarator** `vFromPt = D3DXVECTOR3( 0.0f, 70.0f, -70.0f )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L238) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L238) **init_declarator** `vLookatPt = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L239) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L239) **init_declarator** `vUpVec = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L240) **call_expression** `DxViewPort::GetInstance()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L240) **call_expression** `DxViewPort::GetInstance().SetViewTrans ( vFromPt, vLookatPt, vUpVec )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L241) **call_expression** `DxViewPort::GetInstance()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L241) **call_expression** `DxViewPort::GetInstance().MoveVelocityReset()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L242) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L242) **call_expression** `DxViewPort::GetInstance()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L242) **call_expression** `DxViewPort::GetInstance().CameraJump ( D3DXVECTOR3( 0.0f, 0.0f, 0.0f ) )`

### CEditorSkinCharView::OnUpdateRenderResetcamera — [L245–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L245-L248)

`void CEditorSkinCharView::OnUpdateRenderResetcamera(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CEditorSkinCharView::OnItemlevelOff — [L250–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L250-L253)

`void CEditorSkinCharView::OnItemlevelOff()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L252) **assignment_expression** `g_nITEMLEVEL = 0`

### CEditorSkinCharView::OnUpdateItemlevelOff — [L255–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L255-L259)

`void CEditorSkinCharView::OnUpdateItemlevelOff(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L257) **if_statement** `if (pCmdUI)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L258) **binary_expression** `g_nITEMLEVEL == 0`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L258) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 0 )`

### CEditorSkinCharView::OnItemlevel01 — [L261–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L261-L264)

`void CEditorSkinCharView::OnItemlevel01()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L263) **assignment_expression** `g_nITEMLEVEL = 1`

### CEditorSkinCharView::OnUpdateItemlevel01 — [L266–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L266-L270)

`void CEditorSkinCharView::OnUpdateItemlevel01(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L268) **if_statement** `if (pCmdUI)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L269) **binary_expression** `g_nITEMLEVEL == 1`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L269) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 1 )`

### CEditorSkinCharView::OnItemlevel02 — [L272–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L272-L275)

`void CEditorSkinCharView::OnItemlevel02()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L274) **assignment_expression** `g_nITEMLEVEL = 2`

### CEditorSkinCharView::OnUpdateItemlevel02 — [L277–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L277-L281)

`void CEditorSkinCharView::OnUpdateItemlevel02(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L279) **if_statement** `if (pCmdUI)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L280) **binary_expression** `g_nITEMLEVEL == 2`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L280) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 2 )`

### CEditorSkinCharView::OnItemlevel03 — [L283–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L283-L286)

`void CEditorSkinCharView::OnItemlevel03()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L285) **assignment_expression** `g_nITEMLEVEL = 3`

### CEditorSkinCharView::OnUpdateItemlevel03 — [L288–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L288-L292)

`void CEditorSkinCharView::OnUpdateItemlevel03(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L290) **if_statement** `if (pCmdUI)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L291) **binary_expression** `g_nITEMLEVEL == 3`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L291) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 3 )`

### CEditorSkinCharView::OnItemlevel04 — [L294–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L294-L297)

`void CEditorSkinCharView::OnItemlevel04()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L296) **assignment_expression** `g_nITEMLEVEL = 4`

### CEditorSkinCharView::OnUpdateItemlevel04 — [L299–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L299-L303)

`void CEditorSkinCharView::OnUpdateItemlevel04(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L301) **if_statement** `if (pCmdUI)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L302) **binary_expression** `g_nITEMLEVEL == 4`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L302) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 4 )`

### CEditorSkinCharView::OnItemlevel05 — [L305–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L305-L308)

`void CEditorSkinCharView::OnItemlevel05()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L307) **assignment_expression** `g_nITEMLEVEL = 5`

### CEditorSkinCharView::OnUpdateItemlevel05 — [L310–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L310-L314)

`void CEditorSkinCharView::OnUpdateItemlevel05(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L312) **if_statement** `if (pCmdUI)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L313) **binary_expression** `g_nITEMLEVEL == 5`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L313) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 5 )`

### CEditorSkinCharView::OnItemlevel06 — [L316–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L316-L319)

`void CEditorSkinCharView::OnItemlevel06()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L318) **assignment_expression** `g_nITEMLEVEL = 6`

### CEditorSkinCharView::OnUpdateItemlevel06 — [L321–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L321-L325)

`void CEditorSkinCharView::OnUpdateItemlevel06(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L323) **if_statement** `if (pCmdUI)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L324) **binary_expression** `g_nITEMLEVEL == 6`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L324) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 6 )`

### CEditorSkinCharView::OnItemlevel07 — [L327–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L327-L330)

`void CEditorSkinCharView::OnItemlevel07()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L329) **assignment_expression** `g_nITEMLEVEL = 7`

### CEditorSkinCharView::OnUpdateItemlevel07 — [L332–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L332-L336)

`void CEditorSkinCharView::OnUpdateItemlevel07(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L334) **if_statement** `if (pCmdUI)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L335) **binary_expression** `g_nITEMLEVEL == 7`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L335) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 7 )`

### CEditorSkinCharView::OnItemlevel08 — [L338–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L338-L341)

`void CEditorSkinCharView::OnItemlevel08()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L340) **assignment_expression** `g_nITEMLEVEL = 8`

### CEditorSkinCharView::OnUpdateItemlevel08 — [L343–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L343-L347)

`void CEditorSkinCharView::OnUpdateItemlevel08(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L345) **if_statement** `if (pCmdUI)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L346) **binary_expression** `g_nITEMLEVEL == 8`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L346) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 8 )`

### CEditorSkinCharView::OnItemlevel09 — [L349–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L349-L352)

`void CEditorSkinCharView::OnItemlevel09()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L351) **assignment_expression** `g_nITEMLEVEL = 9`

### CEditorSkinCharView::OnUpdateItemlevel09 — [L354–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L354-L358)

`void CEditorSkinCharView::OnUpdateItemlevel09(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L356) **if_statement** `if (pCmdUI)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L357) **binary_expression** `g_nITEMLEVEL == 9`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L357) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 9 )`

### CEditorSkinCharView::OnItemlevel10 — [L360–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L360-L363)

`void CEditorSkinCharView::OnItemlevel10()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L362) **assignment_expression** `g_nITEMLEVEL = 10`

### CEditorSkinCharView::OnUpdateItemlevel10 — [L365–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L365-L369)

`void CEditorSkinCharView::OnUpdateItemlevel10(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L367) **if_statement** `if (pCmdUI)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L368) **binary_expression** `g_nITEMLEVEL == 10`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L368) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 10 )`

### CEditorSkinCharView::OnItemlevel11 — [L371–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L371-L374)

`void CEditorSkinCharView::OnItemlevel11()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L373) **assignment_expression** `g_nITEMLEVEL = 11`

### CEditorSkinCharView::OnUpdateItemlevel11 — [L376–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L376-L380)

`void CEditorSkinCharView::OnUpdateItemlevel11(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L378) **if_statement** `if (pCmdUI)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L379) **binary_expression** `g_nITEMLEVEL == 11`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L379) **call_expression** `pCmdUI->SetCheck( g_nITEMLEVEL == 11 )`

### CEditorSkinCharView::ResetMouseEdit — [L382–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L382-L388)

`void CEditorSkinCharView::ResetMouseEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L384) **assignment_expression** `m_bEDITSMAT = FALSE`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L386) **call_expression** `m_DxEditMat.SetFrameMatrix( m_matLocal )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L387) **call_expression** `m_DxEditMat.SetAffineMatrix( NULL )`

### CEditorSkinCharView::EditSmatSet — [L390–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L390-L394)

`void CEditorSkinCharView::EditSmatSet( BOOL bENABLE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L392) **call_expression** `ResetMouseEdit()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L393) **assignment_expression** `m_bEDITSMAT = bENABLE`

### CEditorSkinCharView::OnEditMatrixMove — [L396–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L396-L399)

`void CEditorSkinCharView::OnEditMatrixMove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L398) **call_expression** `m_DxEditMat.SetType( TRANS_MAT )`

### CEditorSkinCharView::OnUpdateEditMatrixMove — [L401–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L401-L408)

`void CEditorSkinCharView::OnUpdateEditMatrixMove(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L403) **if_statement** `if ( pCmdUI )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L405) **call_expression** `pCmdUI->Enable(m_bEDITSMAT)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L406) **binary_expression** `m_DxEditMat.GetType() == TRANS_MAT`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L406) **binary_expression** `m_bEDITSMAT && m_DxEditMat.GetType() == TRANS_MAT`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L406) **call_expression** `m_DxEditMat.GetType()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L406) **call_expression** `pCmdUI->SetCheck( m_bEDITSMAT && m_DxEditMat.GetType() == TRANS_MAT )`

### CEditorSkinCharView::OnEditMatrixRotate — [L410–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L410-L413)

`void CEditorSkinCharView::OnEditMatrixRotate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L412) **call_expression** `m_DxEditMat.SetType( ROTATE_MAT )`

### CEditorSkinCharView::OnUpdateEditMatrixRotate — [L415–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L415-L422)

`void CEditorSkinCharView::OnUpdateEditMatrixRotate(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L417) **if_statement** `if ( pCmdUI )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L419) **call_expression** `pCmdUI->Enable(m_bEDITSMAT)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L420) **binary_expression** `m_DxEditMat.GetType() == ROTATE_MAT`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L420) **binary_expression** `m_bEDITSMAT && m_DxEditMat.GetType() == ROTATE_MAT`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L420) **call_expression** `m_DxEditMat.GetType()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L420) **call_expression** `pCmdUI->SetCheck( m_bEDITSMAT && m_DxEditMat.GetType() == ROTATE_MAT )`

### CEditorSkinCharView::OnEditMatrixScale — [L424–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L424-L427)

`void CEditorSkinCharView::OnEditMatrixScale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L426) **call_expression** `m_DxEditMat.SetType( SCALE_MAT )`

### CEditorSkinCharView::OnUpdateEditMatrixScale — [L429–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L429-L436)

`void CEditorSkinCharView::OnUpdateEditMatrixScale(CCmdUI *pCmdUI)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L431) **if_statement** `if ( pCmdUI )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L433) **call_expression** `pCmdUI->Enable(m_bEDITSMAT)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L434) **binary_expression** `m_DxEditMat.GetType() == SCALE_MAT`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L434) **binary_expression** `m_bEDITSMAT && m_DxEditMat.GetType() == SCALE_MAT`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L434) **call_expression** `m_DxEditMat.GetType()`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L434) **call_expression** `pCmdUI->SetCheck( m_bEDITSMAT && m_DxEditMat.GetType() == SCALE_MAT )`

## Global, member initializer and inline expression evidence
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L20) **call_expression** `IMPLEMENT_DYNCREATE(CEditorSkinCharView, CView)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L22) **call_expression** `BEGIN_MESSAGE_MAP(CEditorSkinCharView, CView)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L23) **call_expression** `ON_WM_SETCURSOR()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L24) **call_expression** `ON_WM_SIZE()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L25) **call_expression** `ON_COMMAND(ID_RENDER_DEBUGINFO, OnRenderDebuginfo)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L26) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_DEBUGINFO, OnUpdateRenderDebuginfo)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L27) **call_expression** `ON_COMMAND(ID_RENDER_PLANE, OnRenderPlane)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L28) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_PLANE, OnUpdateRenderPlane)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L29) **call_expression** `ON_COMMAND(ID_RENDER_AABBBOX, OnRenderAabbbox)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L30) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_AABBBOX, OnUpdateRenderAabbbox)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L31) **call_expression** `ON_COMMAND(ID_RENDER_SKELETON, OnRenderSkeleton)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L32) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_SKELETON, OnUpdateRenderSkeleton)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L33) **call_expression** `ON_COMMAND(ID_RENDER_ATTACKSTANCE, OnRenderAttackstance)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L34) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_ATTACKSTANCE, OnUpdateRenderAttackstance)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L35) **call_expression** `ON_COMMAND(ID_RENDER_RESETCAMERA, OnRenderResetcamera)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L36) **call_expression** `ON_UPDATE_COMMAND_UI(ID_RENDER_RESETCAMERA, OnUpdateRenderResetcamera)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L37) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_OFF, OnItemlevelOff)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L38) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_OFF, OnUpdateItemlevelOff)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L39) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_01, OnItemlevel01)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L40) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_01, OnUpdateItemlevel01)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L41) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_02, OnItemlevel02)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L42) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_02, OnUpdateItemlevel02)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L43) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_03, OnItemlevel03)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L44) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_03, OnUpdateItemlevel03)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L45) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_04, OnItemlevel04)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L46) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_04, OnUpdateItemlevel04)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L47) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_05, OnItemlevel05)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L48) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_05, OnUpdateItemlevel05)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L49) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_06, OnItemlevel06)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L50) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_06, OnUpdateItemlevel06)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L51) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_07, OnItemlevel07)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L52) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_07, OnUpdateItemlevel07)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L53) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_08, OnItemlevel08)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L54) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_08, OnUpdateItemlevel08)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L55) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_09, OnItemlevel09)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L56) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_09, OnUpdateItemlevel09)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L57) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_10, OnItemlevel10)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L58) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_10, OnUpdateItemlevel10)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L59) **call_expression** `ON_COMMAND(ID_ITEMLEVEL_11, OnItemlevel11)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L60) **call_expression** `ON_UPDATE_COMMAND_UI(ID_ITEMLEVEL_11, OnUpdateItemlevel11)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L61) **call_expression** `ON_COMMAND(ID_EDIT_MATRIX_MOVE, OnEditMatrixMove)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L62) **call_expression** `ON_UPDATE_COMMAND_UI(ID_EDIT_MATRIX_MOVE, OnUpdateEditMatrixMove)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L63) **call_expression** `ON_COMMAND(ID_EDIT_MATRIX_ROTATE, OnEditMatrixRotate)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L64) **call_expression** `ON_UPDATE_COMMAND_UI(ID_EDIT_MATRIX_ROTATE, OnUpdateEditMatrixRotate)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L65) **call_expression** `ON_COMMAND(ID_EDIT_MATRIX_SCALE, OnEditMatrixScale)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L66) **call_expression** `ON_UPDATE_COMMAND_UI(ID_EDIT_MATRIX_SCALE, OnUpdateEditMatrixScale)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L67) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L164)
- [`AssertValid`](../../symbols/4f.md#sym-4f8da0361558ffe173e99f2accc413c8bb5a732f): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L145)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L22)
- [`CameraJump`](../../symbols/f8.md#sym-f803d67a3cb302d5cf306c5c305ba14eb7d44e4c): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L242)
- [`D3DXMatrixIdentity`](../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L100)
- [`D3DXVECTOR3`](../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L237), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L238), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L239), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L242)
- [`Dump`](../../symbols/d8.md#sym-d8d218c02974bb1de20e1d664e3a90526498d120): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L150)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L67)
- [`Enable`](../../symbols/20.md#sym-20063ad9053289cecaa20ae630ed2dd758282a07): [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L405), [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L419), [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L433)
- [`GetActiveView`](../../symbols/13.md#sym-136317b6b054535e63917ddf1091c674033c8347): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L166)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L240), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L241), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L242)
- [`GetType`](../../symbols/8c.md#sym-8c906d9e0e2439238b3263e087aee3d98fa86dea): [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L406), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L420), [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L434)
- [`IMPLEMENT_DYNCREATE`](../../symbols/84.md#sym-84e042df9ce13fe2986194bc04575c885c2e6d36): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L20)
- [`IsKindOf`](../../symbols/b2.md#sym-b2de38b3d874d85691aa6e4b10ccbe66b0b4d4ef): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L174)
- [`MoveVelocityReset`](../../symbols/ee.md#sym-eeced6c71b71bd58f11360eace444a8e04a419e0): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L241)
- [`ON_COMMAND`](../../symbols/8a.md#sym-8aab9dd3125e41b0b7e5e4b04b4b5130ce59eb4f): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L25), [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L27), [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L29), [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L31), [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L33), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L35), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L37), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L39), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L41), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L43), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L45), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L47), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L49), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L51), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L53), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L55), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L57), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L59), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L61), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L63), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L65)
- [`ON_UPDATE_COMMAND_UI`](../../symbols/ee.md#sym-ee91bea0baf2b7137f02e23794bf6ce6473fb635): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L26), [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L28), [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L30), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L32), [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L34), [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L36), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L38), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L40), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L42), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L44), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L46), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L48), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L50), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L52), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L54), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L56), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L58), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L60), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L62), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L64), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L66)
- [`ON_WM_SETCURSOR`](../../symbols/ea.md#sym-eadb7a39f6ef5343fc11ec51ebb9b25a10cfde14): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L23)
- [`ON_WM_SIZE`](../../symbols/ab.md#sym-ab0e7cb0de2c9c0ff4ec86a02c1a58da17b74d2f): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L24)
- [`PreCreateWindow`](../../symbols/af.md#sym-af5b4cafabdbdf1b9a95d40325a6ba81518b48fe): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L124)
- [`RUNTIME_CLASS`](../../symbols/17.md#sym-17f9b5a85f8d0e8c79c3ef4fd46d16194aea7129): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L174)
- [`ResetMouseEdit`](../../symbols/4f.md#sym-4fa73406b0a1d85c3463c3ab09ea7d2d346e844b): [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L392)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L108), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L111), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L112), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L115), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L116)
- [`SetAffineMatrix`](../../symbols/2a.md#sym-2a068f5dfb3d08fbde962ec6c0846b6b906c1ef9): [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L387)
- [`SetCheck`](../../symbols/84.md#sym-846df13270253e24823c230c4de171f3a82816cf): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L188), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L199), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L210), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L221), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L232), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L258), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L269), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L280), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L291), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L302), [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L313), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L324), [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L335), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L346), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L357), [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L368), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L379), [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L406), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L420), [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L434)
- [`SetFrameMatrix`](../../symbols/75.md#sym-75a5bba69c57660dd1b9a03fad13c8f980ac6659): [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L386)
- [`SetType`](../../symbols/e1.md#sym-e1e1cddda1979479d06faf84f220976e2c0da246): [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L398), [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L412), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L426)
- [`SetViewTrans`](../../symbols/9b.md#sym-9b23418d70acbc20a6a21fb85b81ef85dd30b38c): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L240)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L98)

## Lexical fallback (review macro or parser coverage)
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L129) `void CEditorSkinCharView::OnDraw(CDC* )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L162) `CEditorSkinCharView * CEditorSkinCharView::GetView()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L185) `void CEditorSkinCharView::OnUpdateRenderDebuginfo(CCmdUI *pCmdUI)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L196) `void CEditorSkinCharView::OnUpdateRenderPlane(CCmdUI *pCmdUI)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L207) `void CEditorSkinCharView::OnUpdateRenderAabbbox(CCmdUI *pCmdUI)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L218) `void CEditorSkinCharView::OnUpdateRenderSkeleton(CCmdUI *pCmdUI)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L229) `void CEditorSkinCharView::OnUpdateRenderAttackstance(CCmdUI *pCmdUI)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L245) `void CEditorSkinCharView::OnUpdateRenderResetcamera(CCmdUI *pCmdUI)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L255) `void CEditorSkinCharView::OnUpdateItemlevelOff(CCmdUI *pCmdUI)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L266) `void CEditorSkinCharView::OnUpdateItemlevel01(CCmdUI *pCmdUI)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L277) `void CEditorSkinCharView::OnUpdateItemlevel02(CCmdUI *pCmdUI)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L288) `void CEditorSkinCharView::OnUpdateItemlevel03(CCmdUI *pCmdUI)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L299) `void CEditorSkinCharView::OnUpdateItemlevel04(CCmdUI *pCmdUI)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L310) `void CEditorSkinCharView::OnUpdateItemlevel05(CCmdUI *pCmdUI)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L321) `void CEditorSkinCharView::OnUpdateItemlevel06(CCmdUI *pCmdUI)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L332) `void CEditorSkinCharView::OnUpdateItemlevel07(CCmdUI *pCmdUI)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L343) `void CEditorSkinCharView::OnUpdateItemlevel08(CCmdUI *pCmdUI)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L354) `void CEditorSkinCharView::OnUpdateItemlevel09(CCmdUI *pCmdUI)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L365) `void CEditorSkinCharView::OnUpdateItemlevel10(CCmdUI *pCmdUI)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L376) `void CEditorSkinCharView::OnUpdateItemlevel11(CCmdUI *pCmdUI)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L401) `void CEditorSkinCharView::OnUpdateEditMatrixMove(CCmdUI *pCmdUI)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L415) `void CEditorSkinCharView::OnUpdateEditMatrixRotate(CCmdUI *pCmdUI)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.cpp#L429) `void CEditorSkinCharView::OnUpdateEditMatrixScale(CCmdUI *pCmdUI)`
