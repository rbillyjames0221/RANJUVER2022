# RanSource/GameEmulator/GameEmulatorView3D.cpp — part 1

[Back to file index](GameEmulatorView3D.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L6) `GameEmulator.h` — relative-exact: [RanSource/GameEmulator/GameEmulator.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulator.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L7) `GameEmulatorDoc.h` — relative-exact: [RanSource/GameEmulator/GameEmulatorDoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorDoc.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L9) `GameEmulatorView.h` — relative-exact: [RanSource/GameEmulator/GameEmulatorView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L10) `DlgCharset.h` — relative-exact: [RanSource/GameEmulator/DlgCharset.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L12) `DxServerInstance.h` — basename-candidate: [RanSource/Lib_Client/DxServerInstance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxServerInstance.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L15) `DxGlobalStage.h` — basename-candidate: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L16) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L18) `DxResponseMan.h` — basename-candidate: [RanSource/Lib_Engine/DxResponseMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxResponseMan.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L19) `GLOGIC.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L20) `SUBPATH.h` — basename-candidate: [RanSource/Lib_Engine/Common/SUBPATH.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SUBPATH.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L21) `dxparamset.h` — basename-candidate: [RanSource/Lib_Client/DxParamSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxParamSet.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L22) `CommonWeb.h` — basename-candidate: [RanSource/Lib_Engine/Common/CommonWeb.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CommonWeb.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L23) `Cursor.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/Cursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/Cursor.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L24) `DxFontMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L25) `D3DFont.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/d3dfont.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/d3dfont.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L26) `GameTextControl.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/GameTextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameTextControl.h)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L27) `DxEffectMan.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L29) `DxGlowMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxGlowMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L30) `DxPostProcess.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxPostProcess.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPostProcess.h)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L31) `DxLightMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxLightMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxLightMan.h)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L32) `DxInputDevice.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L33) `dxincommand.h` — basename-candidate: [RanSource/Lib_Client/dxincommand.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/dxincommand.h)


## Types, fields, declarations, enumerators and macros
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L36-L37) **preproc_def** `#define new DEBUG_NEW`
- [L40–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L40-L119) **class_specifier** `DxDirectMsgServer`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L118) **field_declaration** `static DxDirectMsgServer& GetInstance();`
- [L127–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L127-L157) **class_specifier** `DxSetConsoleMsg`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L156) **field_declaration** `static DxSetConsoleMsg& GetInstance();`


## Conditional compilation and directives
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L35) `#ifdef _DEBUG`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L36) `#define new DEBUG_NEW`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L37) `#endif`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L571) `#ifdef _DEBUG`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L573) `#endif`


## Function list
- [L43–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L43-L49) `virtual int SendClient ( DWORD dwClient, LPVOID pBuffer )` → [`SendClient`](../../symbols/97.md#sym-97a09109a9f0dd60ee7ec7a57a29a782cbf9338d)
- [L51–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L51-L55) `virtual int SendField ( DWORD dwClient, LPVOID pBuffer )` → [`SendField`](../../symbols/e0.md#sym-e0c32b9dbf9d322ba81ce3dc129ea00fef049feb)
- [L57–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L57-L61) `virtual int SendFieldSvr ( int nSvrNum, LPVOID pBuffer, int nServerChannel=0 )` → [`SendFieldSvr`](../../symbols/e0.md#sym-e0c9b921b838c7112ca124b6ea720eb9f58876a0)
- [L63–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L63-L78) `virtual int SendAgent ( DWORD dwClient, LPVOID pBuffer )` → [`SendAgent`](../../symbols/f8.md#sym-f8f3121b1430835ffb3b601513f857c8623521c3)
- [L80–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L80-L95) `virtual int SendAgent ( LPVOID pBuffer )` → [`SendAgent`](../../symbols/f8.md#sym-f8f3121b1430835ffb3b601513f857c8623521c3)
- [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L97-L100) `virtual void SendAllField ( LPVOID pBuffer )` → [`SendAllField`](../../symbols/2a.md#sym-2ac0841006834c674e4fac441de587569d488a25)
- [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L102-L105) `virtual void SendAllField ( LPVOID pBuffer, int nServerChannel=0 )` → [`SendAllField`](../../symbols/2a.md#sym-2ac0841006834c674e4fac441de587569d488a25)
- [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L107-L110) `virtual void SendChannel ( LPVOID pBuffer, int nServerChannel=0 )` → [`SendChannel`](../../symbols/a7.md#sym-a700cfe0485fb36f521ec0596a71b035e916472d)
- [L112–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L112-L115) `virtual void SendAllChannel ( LPVOID pBuffer )` → [`SendAllChannel`](../../symbols/b7.md#sym-b7ef928b44f024ef039fbde440cf2b52f55b5575)
- [L121–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L121-L125) `DxDirectMsgServer& DxDirectMsgServer::GetInstance()` → [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L130–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L130-L140) `virtual void Write ( int nType, const char* szFormat, ... )` → [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c)
- [L142–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L142-L154) `virtual void Write( const TCHAR* msg, ... )` → [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c)
- [L159–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L159-L163) `DxSetConsoleMsg& DxSetConsoleMsg::GetInstance()` → [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L165–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L165-L169) `void CGameEmulatorView::OnInitialUpdate()` → [`OnInitialUpdate`](../../symbols/f4.md#sym-f4fd68d8c20167d7168f42ef98c9bb2db3829c56)
- [L171–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L171-L187) `HRESULT CGameEmulatorView::FrameMove3DEnvironment ()` → [`FrameMove3DEnvironment`](../../symbols/d3.md#sym-d3f85d0d293233ec9ec68fa0663866ff1d0b2421)
- [L189–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L189-L205) `HRESULT CGameEmulatorView::Render3DEnvironment ()` → [`Render3DEnvironment`](../../symbols/e8.md#sym-e8fb894b2095e3420ec191512dedb7938d640087)
- [L207–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L207-L212) `HRESULT CGameEmulatorView::ConfirmDevice ( D3DCAPSQ* pCaps, DWORD dwBehavior, D3DFORMAT Format )` → [`ConfirmDevice`](../../symbols/15.md#sym-15ed46dfc80cff2a4c702c33ac1f1aab54f08893)
- [L214–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L214-L230) `HRESULT CGameEmulatorView::OneTimeSceneInit()` → [`OneTimeSceneInit`](../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L232–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L232-L257) `HRESULT CGameEmulatorView::CreateObjects()` → [`CreateObjects`](../../symbols/b9.md#sym-b9749dfc9cb99261af503ff79df3839c4ec9c28e)
- [L259–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L259-L432) `HRESULT CGameEmulatorView::InitDeviceObjects()` → [`InitDeviceObjects`](../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L434–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L434-L445) `HRESULT CGameEmulatorView::RestoreDeviceObjects()` → [`RestoreDeviceObjects`](../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L447–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L447-L461) `HRESULT CGameEmulatorView::FrameMove()` → [`FrameMove`](../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L463–527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L463-L527) `HRESULT CGameEmulatorView::Render()` → [`Render`](../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L530–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L530-L560) `HRESULT CGameEmulatorView::RenderText()` → [`RenderText`](../../symbols/b8.md#sym-b8278da50860fd2311b6617b5a6a43098e659935)
- [L562–567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L562-L567) `HRESULT CGameEmulatorView::InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L569–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L569-L580) `HRESULT CGameEmulatorView::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L582–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L582-L589) `HRESULT CGameEmulatorView::FinalCleanup()` → [`FinalCleanup`](../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L591–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L591-L594) `void CGameEmulatorView::SetActive ( BOOL bActive )` → [`SetActive`](../../symbols/49.md#sym-494385b88c39f2c654dadb57eea92acf3e0978ba)
- [L596–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L596-L602) `void CGameEmulatorView::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L604–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L604-L611) `void CGameEmulatorView::OnActivateView(BOOL bActivate, CView* pActivateView, CView* pDeactiveView)` → [`OnActivateView`](../../symbols/58.md#sym-58de79ab4ce5bf0f7c8eb31ffef024e786b414ce)
- [L613–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L613-L625) `void CGameEmulatorView::OnSize(UINT nType, int cx, int cy)` → [`OnSize`](../../symbols/db.md#sym-db64bbb6cc9609968df36da2bec2e445e6c0b66f)
- [L627–638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L627-L638) `BOOL CGameEmulatorView::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)` → [`OnSetCursor`](../../symbols/f4.md#sym-f4fa4cbc679af9c7ec8345824d9e2c26fc47f246)


### SendClient — [L43–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L43-L49)

`virtual int SendClient ( DWORD dwClient, LPVOID pBuffer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L45) **binary_expression** `GETMYCLIENTID()==dwClient`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L45) **call_expression** `GETMYCLIENTID()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L45) **if_statement** `if ( GETMYCLIENTID()==dwClient )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L46) **call_expression** `DxGlobalStage::GetInstance()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L46) **call_expression** `DxGlobalStage::GetInstance().MsgProcess ( reinterpret_cast<NET_MSG_GENERIC*> ( pBuffer ) )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L46) **call_expression** `reinterpret_cast<NET_MSG_GENERIC*> ( pBuffer )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L48) **return_statement** `return 0;`


### SendField — [L51–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L51-L55)

`virtual int SendField ( DWORD dwClient, LPVOID pBuffer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L53) **binary_expression** `0 && "<string>"`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L53) **call_expression** `GASSERT ( 0 && "<string>" )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L54) **return_statement** `return 0;`


### SendFieldSvr — [L57–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L57-L61)

`virtual int SendFieldSvr ( int nSvrNum, LPVOID pBuffer, int nServerChannel=0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L59) **binary_expression** `0 && "<string>"`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L59) **call_expression** `GASSERT ( 0 && "<string>" )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L60) **return_statement** `return 0;`


### SendAgent — [L63–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L63-L78)

`virtual int SendAgent ( DWORD dwClient, LPVOID pBuffer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L65) **cast_expression** `(NET_MSG_GENERIC *)pBuffer`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L65) **init_declarator** `*nmg = (NET_MSG_GENERIC *)pBuffer`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L67) **switch_statement** `switch ( nmg->nType )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L69) **case_statement** `default`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L70) **binary_expression** `GETMYCLIENTID()==dwClient`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L70) **call_expression** `GETMYCLIENTID()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L70) **if_statement** `if ( GETMYCLIENTID()==dwClient )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L72) **call_expression** `DxGlobalStage::GetInstance()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L72) **call_expression** `DxGlobalStage::GetInstance().MsgProcess ( reinterpret_cast<NET_MSG_GENERIC*> ( pBuffer ) )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L72) **call_expression** `reinterpret_cast<NET_MSG_GENERIC*> ( pBuffer )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L74) **break_statement** `break;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L77) **return_statement** `return 0;`


### SendAgent — [L80–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L80-L95)

`virtual int SendAgent ( LPVOID pBuffer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L82) **cast_expression** `(NET_MSG_GENERIC *)pBuffer`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L82) **init_declarator** `*nmg = (NET_MSG_GENERIC *)pBuffer`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L84) **switch_statement** `switch ( nmg->nType )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L86) **case_statement** `case NET_MSG_GCTRL_REQ_GATEOUT`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L87) **call_expression** `GLGaeaServer::GetInstance()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L87) **call_expression** `GLGaeaServer::GetInstance().MsgProcess ( nmg, 0, GAEAID_NULL )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L88) **break_statement** `break;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L90) **case_statement** `default`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L91) **break_statement** `break;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L94) **return_statement** `return 0;`


### SendAllField — [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L97-L100)

`virtual void SendAllField ( LPVOID pBuffer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L99) **binary_expression** `0&&"<string>"`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L99) **call_expression** `GASSERT(0&&"<string>")`


### SendAllField — [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L102-L105)

`virtual void SendAllField ( LPVOID pBuffer, int nServerChannel=0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L104) **binary_expression** `0&&"<string>"`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L104) **call_expression** `GASSERT(0&&"<string>")`


### SendChannel — [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L107-L110)

`virtual void SendChannel ( LPVOID pBuffer, int nServerChannel=0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L109) **binary_expression** `0&&"<string>"`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L109) **call_expression** `GASSERT(0&&"<string>")`


### SendAllChannel — [L112–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L112-L115)

`virtual void SendAllChannel ( LPVOID pBuffer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L114) **binary_expression** `0&&"<string>"`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L114) **call_expression** `GASSERT(0&&"<string>")`


### DxDirectMsgServer::GetInstance — [L121–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L121-L125)

`DxDirectMsgServer& DxDirectMsgServer::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L124) **return_statement** `return Instance;`


### Write — [L130–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L130-L140)

`virtual void Write ( int nType, const char* szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L135) **call_expression** `va_start(argList, szFormat)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L136) **call_expression** `StringCbVPrintf(szBuffer, 1024, szFormat, argList)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L137) **call_expression** `va_end(argList)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L139) **call_expression** `CDebugSet::ToListView ( szBuffer )`


### Write — [L142–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L142-L154)

`virtual void Write( const TCHAR* msg, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L144) **binary_expression** `msg == NULL`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L144) **if_statement** `if (msg == NULL)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L144) **return_statement** `return;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L146) **binary_expression** `C_BUFFER_SIZE+1`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L146) **init_declarator** `szBuf[C_BUFFER_SIZE+1] = {0}`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L149) **call_expression** `va_start(ap, msg)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L150) **binary_expression** `C_BUFFER_SIZE+1`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L150) **call_expression** `StringCchVPrintf(szBuf, C_BUFFER_SIZE+1, msg, ap)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L151) **call_expression** `va_end(ap)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L153) **call_expression** `CDebugSet::ToListView ( szBuf )`


### DxSetConsoleMsg::GetInstance — [L159–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L159-L163)

`DxSetConsoleMsg& DxSetConsoleMsg::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L162) **return_statement** `return Instance;`


### CGameEmulatorView::OnInitialUpdate — [L165–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L165-L169)

`void CGameEmulatorView::OnInitialUpdate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L167) **call_expression** `__super::OnInitialUpdate()`


### CGameEmulatorView::FrameMove3DEnvironment — [L171–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L171-L187)

`HRESULT CGameEmulatorView::FrameMove3DEnvironment ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L173) **init_declarator** `hr=S_OK`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L175) **call_expression** `PROFILE_BLOCKSTART()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L177) **if_statement** `if ( m_pd3dDevice )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L179) **assignment_expression** `hr = CD3DApplication::FrameMove3DEnvironment ()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L179) **call_expression** `CD3DApplication::FrameMove3DEnvironment ()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L180) **call_expression** `FAILED(hr)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L180) **if_statement** `if ( FAILED(hr) )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L180) **return_statement** `return hr;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L183) **call_expression** `PROFILE_BLOCKEND()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L184) **call_expression** `PROFILE_DUMPOUTPUT()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L186) **return_statement** `return S_OK;`


### CGameEmulatorView::Render3DEnvironment — [L189–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L189-L205)

`HRESULT CGameEmulatorView::Render3DEnvironment ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L191) **init_declarator** `hr=S_OK`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L193) **call_expression** `PROFILE_BLOCKSTART()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L195) **if_statement** `if ( m_pd3dDevice )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L197) **assignment_expression** `hr = CD3DApplication::Render3DEnvironment ()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L197) **call_expression** `CD3DApplication::Render3DEnvironment ()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L198) **call_expression** `FAILED(hr)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L198) **if_statement** `if ( FAILED(hr) )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L198) **return_statement** `return hr;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L201) **call_expression** `PROFILE_BLOCKEND()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L202) **call_expression** `PROFILE_DUMPOUTPUT()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L204) **return_statement** `return S_OK;`


### CGameEmulatorView::ConfirmDevice — [L207–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L207-L212)

`HRESULT CGameEmulatorView::ConfirmDevice ( D3DCAPSQ* pCaps, DWORD dwBehavior, D3DFORMAT Format )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L209) **binary_expression** `dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L209) **if_statement** `if ( dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L210) **return_statement** `return E_FAIL;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L211) **return_statement** `return S_OK;`


### CGameEmulatorView::OneTimeSceneInit — [L214–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L214-L230)

`HRESULT CGameEmulatorView::OneTimeSceneInit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L217) **call_expression** `AfxGetApp()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L217) **cast_expression** `(CGameEmulatorApp *) AfxGetApp()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L217) **init_declarator** `*pApp = (CGameEmulatorApp *) AfxGetApp()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L218) **call_expression** `DxResponseMan::GetInstance()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L218) **call_expression** `DxResponseMan::GetInstance().OneTimeSceneInit ( pApp->m_szAppPath, this,RANPARAM::strFontType, RANPARAM::dwLangSet, RANPARAM::strGDIFont )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L219) **call_expression** `RANPARAM::SETUSERID ( "<string>" )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L221) **assignment_expression** `hr = DxFieldInstance::Create ( pApp->m_szAppPath, &DxDirectMsgServer::GetInstance(), &DxSetConsoleMsg::GetInstance(), NULL, SP_MINCOMS, "<string>", FIELDSERVER_MAX , 1000, true, 0, FALSE, FALSE, 3)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L221) **call_expression** `DxDirectMsgServer::GetInstance()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L221) **call_expression** `DxFieldInstance::Create ( pApp->m_szAppPath, &DxDirectMsgServer::GetInstance(), &DxSetConsoleMsg::GetInstance(), NULL, SP_MINCOMS, "<string>", FIELDSERVER_MAX , 1000, true, 0, FALSE, FALSE, 3)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L221) **call_expression** `DxSetConsoleMsg::GetInstance()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L222) **call_expression** `FAILED(hr)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L222) **if_statement** `if ( FAILED(hr) )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L222) **return_statement** `return E_FAIL;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L224) **call_expression** `DxGlobalStage::GetInstance()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L224) **call_expression** `DxGlobalStage::GetInstance().SetD3DApp(this)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L225) **call_expression** `DxGlobalStage::GetInstance()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L225) **call_expression** `DxGlobalStage::GetInstance().OneTimeSceneInit ( pApp->m_szAppPath, m_hWndApp, TRUE, static_cast<WORD>(RANPARAM::dwScrWidth), static_cast<WORD>(RANPARAM::dwScrHeight), "<string>" )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L225) **call_expression** `static_cast<WORD>(RANPARAM::dwScrHeight)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L225) **call_expression** `static_cast<WORD>(RANPARAM::dwScrWidth)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L227) **call_expression** `CCommonWeb::Get()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L227) **call_expression** `CCommonWeb::Get()->Create( (CWnd*)this, &m_bVisibleGUI, &m_rtBoundGUI )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L227) **cast_expression** `(CWnd*)this`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L227) **if_statement** `if( m_bEnableGUI )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L229) **return_statement** `return S_OK;`


### CGameEmulatorView::CreateObjects — [L232–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L232-L257)

`HRESULT CGameEmulatorView::CreateObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L235) **call_expression** `DxFontMan::GetInstance()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L235) **call_expression** `DxFontMan::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L236) **call_expression** `DxFontMan::GetInstance()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L236) **call_expression** `DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_SHADOW_FLAG )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L236) **init_declarator** `* pD3dFont9 = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_SHADOW_FLAG )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L237) **binary_expression** `D3DFONT_SHADOW\|D3DFONT_ASCII`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L237) **call_expression** `DxFontMan::GetInstance()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L237) **call_expression** `DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 8, D3DFONT_SHADOW\|D3DFONT_ASCII )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L237) **init_declarator** `* pD3dFont8 = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 8, D3DFONT_SHADOW\|D3DFONT_ASCII )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L238) **call_expression** `CDebugSet::InitDeviceObjects( pD3dFont9 )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L239) **init_declarator** `szFullPath[MAX_PATH] = {0}`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L240) **call_expression** `AfxGetApp()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L240) **call_expression** `StringCchCopy( szFullPath, MAX_PATH, ((CGameEmulatorApp*)AfxGetApp())->m_szAppPath )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L240) **cast_expression** `(CGameEmulatorApp*)AfxGetApp()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L241) **call_expression** `StringCchCat( szFullPath, MAX_PATH, SUBPATH::GUI_FILE_ROOT )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L242) **call_expression** `CGameTextMan::GetInstance()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L242) **call_expression** `CGameTextMan::GetInstance().SetPath(szFullPath)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L243) **call_expression** `CGameTextMan::GetInstance()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L243) **call_expression** `CGameTextMan::GetInstance().LoadText(RANPARAM::strGameWord.GetString(), CGameTextMan::EM_GAME_WORD, RANPARAM::bXML_USE )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L243) **call_expression** `RANPARAM::strGameWord.GetString()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L244) **call_expression** `CGameTextMan::GetInstance()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L244) **call_expression** `CGameTextMan::GetInstance().LoadText(RANPARAM::strGameInText.GetString(), CGameTextMan::EM_GAME_IN_TEXT, RANPARAM::bXML_USE )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L244) **call_expression** `RANPARAM::strGameInText.GetString()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L245) **call_expression** `CGameTextMan::GetInstance()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L245) **call_expression** `CGameTextMan::GetInstance().LoadText(RANPARAM::strGameExText.GetString(), CGameTextMan::EM_GAME_EX_TEXT, RANPARAM::bXML_USE )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L245) **call_expression** `RANPARAM::strGameExText.GetString()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L248) **init_declarator** `hr = S_OK`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L250) **assignment_expression** `hr = InitDeviceObjects()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L250) **call_expression** `InitDeviceObjects()`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L251) **call_expression** `FAILED(hr)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L251) **if_statement** `if( FAILED(hr) )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L251) **return_statement** `return hr;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L253) **assignment_expression** `hr = RestoreDeviceObjects()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L253) **call_expression** `RestoreDeviceObjects()`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L254) **call_expression** `FAILED(hr)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L254) **if_statement** `if( FAILED(hr) )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L254) **return_statement** `return hr;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L256) **return_statement** `return hr;`


### CGameEmulatorView::InitDeviceObjects — [L259–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L259-L432)

`HRESULT CGameEmulatorView::InitDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L262) **call_expression** `sCharData2.LOADFILE( sCharacter.strCharSet.c_str() )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L262) **call_expression** `sCharacter.strCharSet.c_str()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L262) **init_declarator** `bLOAD = sCharData2.LOADFILE( sCharacter.strCharSet.c_str() )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L263) **if_statement** `if ( !bLOAD )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L263) **unary_expression** `!bLOAD`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L265) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", sCharacter.strCharSet.c_str() )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L265) **call_expression** `GetSafeHwnd()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L265) **call_expression** `sCharacter.strCharSet.c_str()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L268) **if_statement** `if ( sCharacter.bMaxLevel )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L270) **assignment_expression** `sCharData2.m_wLevel = GLCONST_CHAR::wMAX_LEVEL`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L273) **if_statement** `if ( sCharacter.bMaxStats )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L275) **assignment_expression** `sCharData2.m_sStats.wPow = 10000`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L276) **assignment_expression** `sCharData2.m_sStats.wStr = 10000`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L277) **assignment_expression** `sCharData2.m_sStats.wSpi = 10000`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L278) **assignment_expression** `sCharData2.m_sStats.wDex = 10000`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L279) **assignment_expression** `sCharData2.m_sStats.wInt = 10000`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L280) **assignment_expression** `sCharData2.m_sStats.wSta = 10000`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L281) **assignment_expression** `sCharData2.m_dwSkillPoint = 1000`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L284) **binary_expression** `sCharacter.strCharSet == "<string>"`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L284) **if_statement** `if ( sCharacter.strCharSet == "<string>" )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L286) **if_statement** `if ( sCharacter.bChaGenderM )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L287) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L287) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L288) **assignment_expression** `sCharData2.m_emClass = GLCC_SWORDSMAN_M`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L290) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L290) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L291) **assignment_expression** `sCharData2.m_emClass = GLCC_ARCHER_M`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L293) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L293) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L294) **assignment_expression** `sCharData2.m_emClass = GLCC_BRAWLER_M`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L296) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L296) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L297) **assignment_expression** `sCharData2.m_emClass = GLCC_SHAMAN_M`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L299) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L299) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L300) **assignment_expression** `sCharData2.m_emClass = GLCC_EXTREME_M`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L302) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L302) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L303) **assignment_expression** `sCharData2.m_emClass = GLCC_GUNNER_M`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L305) **assignment_expression** `sCharData2.m_emClass = GLCC_SWORDSMAN_M`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L308) **if_statement** `if( sCharacter.bChaGenderF )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L310) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L310) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L311) **assignment_expression** `sCharData2.m_emClass = GLCC_SWORDSMAN_W`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L313) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L313) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L314) **assignment_expression** `sCharData2.m_emClass = GLCC_ARCHER_W`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L316) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L316) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L317) **assignment_expression** `sCharData2.m_emClass = GLCC_BRAWLER_W`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L319) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L319) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L320) **assignment_expression** `sCharData2.m_emClass = GLCC_SHAMAN_W`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L322) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L322) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L323) **assignment_expression** `sCharData2.m_emClass = GLCC_EXTREME_W`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L325) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L325) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L326) **assignment_expression** `sCharData2.m_emClass = GLCC_GUNNER_W`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L328) **assignment_expression** `sCharData2.m_emClass = GLCC_SWORDSMAN_W`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L331) **binary_expression** `sCharacter.bChaGenderF == false`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L331) **binary_expression** `sCharacter.bChaGenderF == false && sCharacter.bChaGenderM == false`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L331) **binary_expression** `sCharacter.bChaGenderM == false`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L331) **if_statement** `if( sCharacter.bChaGenderF == false && sCharacter.bChaGenderM == false)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L332) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L332) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L333) **assignment_expression** `sCharData2.m_emClass = GLCC_SWORDSMAN_M`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L335) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L335) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L336) **assignment_expression** `sCharData2.m_emClass = GLCC_ARCHER_M`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L338) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L338) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L339) **assignment_expression** `sCharData2.m_emClass = GLCC_BRAWLER_M`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L341) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L341) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L342) **assignment_expression** `sCharData2.m_emClass = GLCC_SHAMAN_M`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L344) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L344) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L345) **assignment_expression** `sCharData2.m_emClass = GLCC_ARCHER_M`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L347) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L347) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L348) **assignment_expression** `sCharData2.m_emClass = GLCC_EXTREME_M`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L350) **binary_expression** `sCharacter.strChaClass == "<string>"`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L350) **if_statement** `if( sCharacter.strChaClass == "<string>")`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L351) **assignment_expression** `sCharData2.m_emClass = GLCC_GUNNER_M`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L353) **assignment_expression** `sCharData2.m_emClass = GLCC_SWORDSMAN_M`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L357) **assignment_expression** `sCharData2.m_emClass = GLCC_BRAWLER_M`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L361) **if_statement** `if ( sCharacter.bAllSkills )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L363) **binary_expression** `MID < EMSKILLCLASS_NSIZE`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L363) **for_statement** `for( int MID = 0; MID < EMSKILLCLASS_NSIZE; ++ MID )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L363) **init_declarator** `MID = 0`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L363) **update_expression** `++ MID`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L365) **binary_expression** `SID < GLSkillMan::MAX_CLASSSKILL`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L365) **for_statement** `for( int SID = 0; SID < GLSkillMan::MAX_CLASSSKILL; ++ SID )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L365) **init_declarator** `SID = 0`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L365) **update_expression** `++ SID`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L367) **call_expression** `GLSkillMan::GetInstance()`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L367) **call_expression** `GLSkillMan::GetInstance().GetData( MID, SID )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L367) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( MID, SID )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L368) **if_statement** `if ( pSKILL )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L370) **binary_expression** `pSKILL->m_sLEARN.dwCLASS&sCharData2.m_emClass`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L370) **if_statement** `if ( (pSKILL->m_sLEARN.dwCLASS&sCharData2.m_emClass) )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L372) **init_declarator** `wSkillLevel = 8`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L374) **binary_expression** `wSkillLevel >= pSKILL->m_sBASIC.dwMAXLEVEL`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L374) **if_statement** `if ( wSkillLevel >= pSKILL->m_sBASIC.dwMAXLEVEL )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L375) **assignment_expression** `wSkillLevel = (WORD)pSKILL->m_sBASIC.dwMAXLEVEL-1`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L375) **binary_expression** `(WORD)pSKILL->m_sBASIC.dwMAXLEVEL-1`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L375) **cast_expression** `(WORD)pSKILL->m_sBASIC.dwMAXLEVEL`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L378) **call_expression** `SCHARSKILL( pSKILL->m_sBASIC.sNATIVEID, wSkillLevel)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L378) **call_expression** `sCharData2.m_ExpSkills.insert( std::make_pair( pSKILL->m_sBASIC.sNATIVEID.dwID, SCHARSKILL( pSKILL->m_sBASIC.sNATIVEID, wSkillLevel)) )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L378) **call_expression** `std::make_pair( pSKILL->m_sBASIC.sNATIVEID.dwID, SCHARSKILL( pSKILL->m_sBASIC.sNATIVEID, wSkillLevel))`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L385) **if_statement** `if ( sCharacter.b1BGold )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L387) **assignment_expression** `sCharData2.m_lnMoney = 4000000000`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L389) **if_statement** `if ( sCharacter.b100KContrib )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L391) **assignment_expression** `sCharData2.m_llContributionPoint = 1000000`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L393) **if_statement** `if ( sCharacter.b100KActivity )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L395) **assignment_expression** `sCharData2.m_dwActivityPoint = 1000000`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L397) **if_statement** `if ( sCharacter.b100KSkillPoints )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L399) **assignment_expression** `sCharData2.m_dwSkillPoint = 1000`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L401) **call_expression** `StringCchCopy( sCharData2.m_szName, CHAR_SZNAME, sCharacter.strCharName.c_str() )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L401) **call_expression** `sCharacter.strCharName.c_str()`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L403) **call_expression** `sCharData2.m_cInventory.SetItemGenTime()`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L404) **assignment_expression** `sCharData2.m_dwUserLvl = sCharacter.nUserLevel`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L405) **assignment_expression** `sCharData2.m_wHairColor = HAIRCOLOR::GetHairColor( CharClassToIndex(sCharData2.m_emClass), sCharData2.m_wHair )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L405) **call_expression** `CharClassToIndex(sCharData2.m_emClass)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L405) **call_expression** `HAIRCOLOR::GetHairColor( CharClassToIndex(sCharData2.m_emClass), sCharData2.m_wHair )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L406) **assignment_expression** `sCharData2.m_wSex = CharClassToGender( sCharData2.m_emClass )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L406) **call_expression** `CharClassToGender( sCharData2.m_emClass )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L409) **call_expression** `GLGaeaServer::GetInstance()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L409) **call_expression** `GLGaeaServer::GetInstance().CreatePC ( &sCharData2, 0, 0, FALSE )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L409) **init_declarator** `pGLChar = GLGaeaServer::GetInstance().CreatePC ( &sCharData2, 0, 0, FALSE )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L410) **if_statement** `if ( pGLChar )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L412) **call_expression** `pGLChar->MsgGameJoin ()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L413) **call_expression** `DxGlobalStage::GetInstance()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L413) **call_expression** `DxGlobalStage::GetInstance().MsgProcessFrame ()`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L417) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L417) **call_expression** `GetSafeHwnd()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L420) **call_expression** `DxViewPort::GetInstance()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L420) **call_expression** `DxViewPort::GetInstance().InitDeviceObjects ( m_pd3dDevice, m_hWnd )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L421) **call_expression** `DxResponseMan::GetInstance()`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L421) **call_expression** `DxResponseMan::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L423) **call_expression** `sDirectional.SetDefault()`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L424) **assignment_expression** `sDirectional.m_Light.Diffuse = D3DXCOLOR(0,0,0,0)`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L424) **call_expression** `D3DXCOLOR(0,0,0,0)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L425) **assignment_expression** `sDirectional.m_Light.Ambient = D3DXCOLOR(0,0,0,0)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L425) **call_expression** `D3DXCOLOR(0,0,0,0)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L426) **call_expression** `DxLightMan::SetDefDirect ( sDirectional )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L428) **call_expression** `DxGlobalStage::GetInstance()`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L428) **call_expression** `DxGlobalStage::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L429) **call_expression** `CCursor::GetInstance()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L429) **call_expression** `CCursor::GetInstance().InitDeviceObjects ()`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L431) **return_statement** `return S_OK;`


### CGameEmulatorView::RestoreDeviceObjects — [L434–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L434-L445)

`HRESULT CGameEmulatorView::RestoreDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L436) **init_declarator** `hr=S_OK`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L437) **call_expression** `DxResponseMan::GetInstance()`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L437) **call_expression** `DxResponseMan::GetInstance().RestoreDeviceObjects ()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L438) **call_expression** `DxGlobalStage::GetInstance()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L438) **call_expression** `DxGlobalStage::GetInstance().RestoreDeviceObjects ()`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L439) **call_expression** `DXPARAMSET::INIT ()`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L440) **call_expression** `DxGlowMan::GetInstance()`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L440) **call_expression** `DxGlowMan::GetInstance().SetProjectActiveON()`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L441) **call_expression** `DxPostProcess::GetInstance()`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L441) **call_expression** `DxPostProcess::GetInstance().SetProjectActiveON()`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L442) **call_expression** `PROFILE_INIT()`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L444) **return_statement** `return S_OK;`


### CGameEmulatorView::FrameMove — [L447–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L447-L461)

`HRESULT CGameEmulatorView::FrameMove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L449) **call_expression** `PROFILE_BEGIN("<string>")`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L451) **call_expression** `CheckControlfp()`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L452) **call_expression** `GLPeriod::GetInstance()`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L452) **call_expression** `GLPeriod::GetInstance().UpdateWeather ( m_fElapsedTime )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L453) **call_expression** `GLGaeaServer::GetInstance()`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L453) **call_expression** `GLGaeaServer::GetInstance().FrameMove ( m_fTime, m_fElapsedTime )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L454) **call_expression** `DxResponseMan::GetInstance()`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L454) **call_expression** `DxResponseMan::GetInstance().FrameMove( m_fTime, m_fElapsedTime, m_bDefWin )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L455) **call_expression** `DxGlobalStage::GetInstance()`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L455) **call_expression** `DxGlobalStage::GetInstance().FrameMove ( m_fTime, m_fElapsedTime )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L456) **call_expression** `DxViewPort::GetInstance()`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L456) **call_expression** `DxViewPort::GetInstance().FrameMove ( m_fTime, m_fElapsedTime )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L458) **call_expression** `PROFILE_END("<string>")`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L460) **return_statement** `return S_OK;`


### CGameEmulatorView::Render — [L463–527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L463-L527)

`HRESULT CGameEmulatorView::Render()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L465) **call_expression** `PROFILE_BEGIN("<string>")`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L467) **call_expression** `D3DCOLOR_XRGB(141,167,178)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L467) **init_declarator** `colorClear = D3DCOLOR_XRGB(141,167,178)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L468) **call_expression** `DxFogMan::GetInstance()`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L468) **call_expression** `DxFogMan::GetInstance().RenderFogSB ( m_pd3dDevice )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L469) **assignment_expression** `colorClear = DxFogMan::GetInstance().GetFogColor()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L469) **call_expression** `DxFogMan::GetInstance()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L469) **call_expression** `DxFogMan::GetInstance().GetFogColor()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L471) **binary_expression** `D3DCLEAR_TARGET\|D3DCLEAR_ZBUFFER`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L471) **call_expression** `m_pd3dDevice->Clear( 0L, NULL, D3DCLEAR_TARGET\|D3DCLEAR_ZBUFFER,colorClear, 1.0f, 0L )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L471) **init_declarator** `hr = m_pd3dDevice->Clear( 0L, NULL, D3DCLEAR_TARGET\|D3DCLEAR_ZBUFFER,colorClear, 1.0f, 0L )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L473) **call_expression** `SUCCEEDED( m_pd3dDevice->BeginScene() )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L473) **call_expression** `m_pd3dDevice->BeginScene()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L473) **if_statement** `if( SUCCEEDED( m_pd3dDevice->BeginScene() ) )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L475) **call_expression** `DxGlowMan::GetInstance()`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L475) **call_expression** `DxGlowMan::GetInstance().RenderTex ( m_pd3dDevice )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L476) **call_expression** `DxLightMan::GetInstance()`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L476) **call_expression** `DxLightMan::GetInstance()->Render ( m_pd3dDevice )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L477) **call_expression** `DxLightMan::GetInstance()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L477) **call_expression** `DxLightMan::GetInstance()->GetDirectLight ()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L477) **init_declarator** `&Light = *DxLightMan::GetInstance()->GetDirectLight ()`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L478) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTDIRECT, (float*)&Light.m_Light.Direction, 1 )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L478) **cast_expression** `(float*)&Light.m_Light.Direction`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L479) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTDIFFUSE, (float*)&Light.m_Light.Diffuse, 1 )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L479) **cast_expression** `(float*)&Light.m_Light.Diffuse`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L480) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTAMBIENT, (float*)&Light.m_Light.Ambient, 1 )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L480) **cast_expression** `(float*)&Light.m_Light.Ambient`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L481) **call_expression** `DxViewPort::GetInstance()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L481) **call_expression** `DxViewPort::GetInstance().GetFromPt ()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L481) **init_declarator** `&vFromPt = DxViewPort::GetInstance().GetFromPt ()`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L482) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_CAMERAPOSITION, (float*)&vFromPt, 1 )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L482) **cast_expression** `(float*)&vFromPt`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L487) **binary_expression** `i<7`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L487) **for_statement** `for ( int i=0; i<7; i++ )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L487) **init_declarator** `i=0`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L487) **update_expression** `i++`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L489) **binary_expression** `i+1`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L489) **call_expression** `DxLightMan::GetInstance()`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L489) **call_expression** `DxLightMan::GetInstance()->GetClosedLight(i+1)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L489) **if_statement** `if ( DxLightMan::GetInstance()->GetClosedLight(i+1) )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L491) **assignment_expression** `pLight = DxLightMan::GetInstance()->GetClosedLight(i+1)->m_Light`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L491) **binary_expression** `i+1`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L491) **call_expression** `DxLightMan::GetInstance()`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L491) **call_expression** `DxLightMan::GetInstance()->GetClosedLight(i+1)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L492) **assignment_expression** `vPointDiff = D3DXVECTOR3 ( pLight.Diffuse.r, pLight.Diffuse.g, pLight.Diffuse.b )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L492) **call_expression** `D3DXVECTOR3 ( pLight.Diffuse.r, pLight.Diffuse.g, pLight.Diffuse.b )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L493) **assignment_expression** `vPointPos.x = pLight.Position.x`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L494) **assignment_expression** `vPointPos.y = pLight.Position.y`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L495) **assignment_expression** `vPointPos.z = pLight.Position.z`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L496) **assignment_expression** `vPointPos.w = pLight.Range`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L498) **assignment_expression** `vPointPos = D3DXVECTOR4 ( 0.f, 0.f, 0.f, 0.1f )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L498) **call_expression** `D3DXVECTOR4 ( 0.f, 0.f, 0.f, 0.1f )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L499) **assignment_expression** `vPointDiff = D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L499) **call_expression** `D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L501) **binary_expression** `i*2`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L501) **binary_expression** `i*2+VSC_PLIGHTPOS01`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L501) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF (i*2+VSC_PLIGHTPOS01, (float*)&vPointPos, 1)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L501) **cast_expression** `(float*)&vPointPos`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L502) **binary_expression** `i*2`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L502) **binary_expression** `i*2+VSC_PLIGHTDIFF01`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L502) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF (i*2+VSC_PLIGHTDIFF01, (float*)&vPointDiff, 1)`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L502) **cast_expression** `(float*)&vPointDiff`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L505) **call_expression** `DxViewPort::GetInstance()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L505) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L505) **init_declarator** `matView = DxViewPort::GetInstance().GetMatView()`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L506) **call_expression** `DxViewPort::GetInstance()`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L506) **call_expression** `DxViewPort::GetInstance().GetMatProj()`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L506) **init_declarator** `matProj = DxViewPort::GetInstance().GetMatProj()`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L507) **call_expression** `D3DXVECTOR4 (1.f, 0.5f, 0.f, 765.01f)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L507) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_SKIN_DEFAULT, (float*)&D3DXVECTOR4 (1.f, 0.5f, 0.f, 765.01f), 1 )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L507) **cast_expression** `(float*)&D3DXVECTOR4 (1.f, 0.5f, 0.f, 765.01f)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L508) **call_expression** `DxLightMan::GetInstance()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L508) **call_expression** `DxLightMan::GetInstance()->GetDirectLight()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L508) **init_declarator** `vLightVector = DxLightMan::GetInstance()->GetDirectLight()->m_Light.Direction`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L509) **call_expression** `D3DXVec3TransformNormal ( &vLightVector, &vLightVector, &matView )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L510) **call_expression** `D3DXVec3Normalize ( &vLightVector, &vLightVector)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L511) **assignment_expression** `vLightVector = -vLightVector`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L511) **unary_expression** `-vLightVector`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L512) **call_expression** `m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTDIRECT_VIEW, (float*)&vLightVector, 1 )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L512) **cast_expression** `(float*)&vLightVector`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L513) **call_expression** `D3DXMatrixTranspose( &matView, &matView )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L514) **call_expression** `D3DXMatrixTranspose( &matProj, &matProj )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L516) **call_expression** `D3DXMatrixIdentity( &matIdentity )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L517) **call_expression** `m_pd3dDevice->SetTransform( D3DTS_WORLD, &matIdentity )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L518) **call_expression** `m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L519) **call_expression** `DxGlobalStage::GetInstance()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L519) **call_expression** `DxGlobalStage::GetInstance().Render ()`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L520) **call_expression** `RenderText()`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L521) **call_expression** `CCursor::GetInstance()`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L521) **call_expression** `CCursor::GetInstance().Render ( m_pd3dDevice, DxInputDevice::GetInstance().GetMouseLocateX(), DxInputDevice::GetInstance().GetMouseLocateY() )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L521) **call_expression** `DxInputDevice::GetInstance()`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L521) **call_expression** `DxInputDevice::GetInstance().GetMouseLocateX()`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L521) **call_expression** `DxInputDevice::GetInstance().GetMouseLocateY()`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L522) **call_expression** `m_pd3dDevice->EndScene()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L525) **call_expression** `PROFILE_END("<string>")`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L526) **return_statement** `return S_OK;`


### CGameEmulatorView::RenderText — [L530–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L530-L560)

`HRESULT CGameEmulatorView::RenderText()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L532) **binary_expression** `!dxincommand::bDISP_CONSOLE && !dxincommand::bDISP_FPS`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L532) **if_statement** `if ( !dxincommand::bDISP_CONSOLE && !dxincommand::bDISP_FPS )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L532) **return_statement** `return S_OK;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L532) **unary_expression** `!dxincommand::bDISP_CONSOLE`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L532) **unary_expression** `!dxincommand::bDISP_FPS`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L534) **call_expression** `D3DCOLOR_ARGB(255,255,255,255)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L534) **init_declarator** `fontColor = D3DCOLOR_ARGB(255,255,255,255)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L536) **call_expression** `TEXT("<string>")`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L536) **init_declarator** `szMsg[MAX_PATH] = TEXT("<string>")`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L538) **call_expression** `DxFontMan::GetInstance()`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L538) **call_expression** `DxFontMan::GetInstance().FindFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_SHADOW_FLAG )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L538) **init_declarator** `* pD3dFont = DxFontMan::GetInstance().FindFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_SHADOW_FLAG )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L539) **if_statement** `if ( !pD3dFont )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L539) **return_statement** `return S_OK;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L539) **unary_expression** `!pD3dFont`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L541) **if_statement** `if ( dxincommand::bDISP_FPS )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L543) **init_declarator** `fNextLine = 40.0f`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L545) **call_expression** `lstrcpy( szMsg, m_strDeviceStats )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L546) **assignment_expression** `fNextLine -= 20.0f`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L547) **call_expression** `pD3dFont->DrawText( 2, fNextLine, fontColor, szMsg )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L549) **call_expression** `lstrcpy( szMsg, m_strFrameStats )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L550) **assignment_expression** `fNextLine -= 20.0f`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L551) **call_expression** `pD3dFont->DrawText( 2, fNextLine, fontColor, szMsg )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L554) **if_statement** `if ( dxincommand::bDISP_CONSOLE )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L556) **call_expression** `CDebugSet::Render ()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L559) **return_statement** `return S_OK;`


### CGameEmulatorView::InvalidateDeviceObjects — [L562–567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L562-L567)

`HRESULT CGameEmulatorView::InvalidateDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L564) **call_expression** `DxResponseMan::GetInstance()`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L564) **call_expression** `DxResponseMan::GetInstance().InvalidateDeviceObjects ()`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L565) **call_expression** `DxGlobalStage::GetInstance()`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L565) **call_expression** `DxGlobalStage::GetInstance().InvalidateDeviceObjects ()`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L566) **return_statement** `return S_OK;`


### CGameEmulatorView::DeleteDeviceObjects — [L569–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L569-L580)

`HRESULT CGameEmulatorView::DeleteDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L572) **call_expression** `_CrtCheckMemory()`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L575) **call_expression** `DxResponseMan::GetInstance()`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L575) **call_expression** `DxResponseMan::GetInstance().DeleteDeviceObjects ()`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L576) **call_expression** `DxGlobalStage::GetInstance()`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L576) **call_expression** `DxGlobalStage::GetInstance().DeleteDeviceObjects ()`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L577) **call_expression** `CCursor::GetInstance()`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L577) **call_expression** `CCursor::GetInstance().DeleteDeviceObjects ()`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L579) **return_statement** `return S_OK;`


### CGameEmulatorView::FinalCleanup — [L582–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L582-L589)

`HRESULT CGameEmulatorView::FinalCleanup()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L584) **call_expression** `DxFieldInstance::CleanUp ()`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L585) **call_expression** `DxGlobalStage::GetInstance()`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L585) **call_expression** `DxGlobalStage::GetInstance().FinalCleanup ()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L586) **call_expression** `DxResponseMan::GetInstance()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L586) **call_expression** `DxResponseMan::GetInstance().FinalCleanup ()`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L588) **return_statement** `return S_OK;`


### CGameEmulatorView::SetActive — [L591–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L591-L594)

`void CGameEmulatorView::SetActive ( BOOL bActive )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L593) **call_expression** `DxInputDevice::GetInstance()`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L593) **call_expression** `DxInputDevice::GetInstance().OnActivate ( bActive )`


### CGameEmulatorView::PostNcDestroy — [L596–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L596-L602)

`void CGameEmulatorView::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L598) **call_expression** `CD3DApplication::Cleanup3DEnvironment()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L599) **call_expression** `::SetCursor ( NULL )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L600) **call_expression** `::DestroyCursor ( m_hCursorDefault )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L601) **call_expression** `__super::PostNcDestroy()`


### CGameEmulatorView::OnActivateView — [L604–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L604-L611)

`void CGameEmulatorView::OnActivateView(BOOL bActivate, CView* pActivateView, CView* pDeactiveView)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L606) **call_expression** `AfxGetApp()`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L606) **cast_expression** `(CGameEmulatorApp*) AfxGetApp()`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L606) **init_declarator** `*pApp = (CGameEmulatorApp*) AfxGetApp()`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L607) **call_expression** `pApp->SetActive ( bActivate )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L608) **call_expression** `CGameEmulatorView::SetActive ( bActivate )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L610) **call_expression** `__super::OnActivateView(bActivate, pActivateView, pDeactiveView)`


### CGameEmulatorView::OnSize — [L613–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L613-L625)

`void CGameEmulatorView::OnSize(UINT nType, int cx, int cy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L615) **call_expression** `__super::OnSize(nType, cx, cy)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L617) **if_statement** `if ( m_bCreated )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L619) **call_expression** `ReSizeWindow(cx,cy)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L620) **if_statement** `if ( m_pd3dDevice )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L622) **call_expression** `DxGlobalStage::GetInstance()`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L622) **call_expression** `DxGlobalStage::GetInstance().ReSizeWindow ( cx, cy )`


### CGameEmulatorView::OnSetCursor — [L627–638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L627-L638)

`BOOL CGameEmulatorView::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L629) **call_expression** `CCursor::GetInstance()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L629) **call_expression** `CCursor::GetInstance().GetCurCursor()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L629) **init_declarator** `hCursl = CCursor::GetInstance().GetCurCursor()`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L630) **if_statement** `if ( !hCursl )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L630) **unary_expression** `!hCursl`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L632) **assignment_expression** `m_hCursorDefault = LoadCursor ( NULL, IDC_ARROW )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L632) **call_expression** `LoadCursor ( NULL, IDC_ARROW )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L632) **if_statement** `if ( !m_hCursorDefault )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L632) **unary_expression** `!m_hCursorDefault`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L633) **assignment_expression** `hCursl = m_hCursorDefault`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L636) **call_expression** `::SetCursor ( hCursl )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L636) **if_statement** `if ( hCursl )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L637) **return_statement** `return TRUE;`


## Call-name cross-reference candidates
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L217), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L240), [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L606)
- [`BeginScene`](../../symbols/dc.md#sym-dcb4971721d0bc8bb96553e54a5eb9833de6787f): [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L473)
- [`CharClassToGender`](../../symbols/1d.md#sym-1d44340c6e9980891bd1d3d4395ef23753f682ef): [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L406)
- [`CharClassToIndex`](../../symbols/3a.md#sym-3af710e563421c8d3bfc2219ebaa7c04a8761b6c): [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L405)
- [`CheckControlfp`](../../symbols/59.md#sym-599ca372abf6ee40f9a3c46277d6dd7d4f787775): [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L451)
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L584)
- [`Cleanup3DEnvironment`](../../symbols/ff.md#sym-ffd11117250822f1ff910712e5c0a114937a8969): [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L598)
- [`Clear`](../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d): [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L471)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L221), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L227)
- [`CreatePC`](../../symbols/de.md#sym-de8599fc18e10fb4e1b2064d659f3ccde7b55baa): [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L409)
- [`D3DCOLOR_ARGB`](../../symbols/07.md#sym-071b1627084a8bf38d0598ae54f8db3d8e3ac176): [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L534)
- [`D3DCOLOR_XRGB`](../../symbols/24.md#sym-2404ce4ddf3606ae7990d1a196f923d35979468e): [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L467)
- [`D3DXCOLOR`](../../symbols/9d.md#sym-9d682ec1d0cffaa7e2871bf6a157726a4df7e547): [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L424), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L425)
- [`D3DXMatrixIdentity`](../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L516)
- [`D3DXMatrixTranspose`](../../symbols/c1.md#sym-c1ba87bce721f487a7030c9bec18edaa799fef13): [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L513), [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L514)
- [`D3DXVECTOR3`](../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L492), [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L499)
- [`D3DXVECTOR4`](../../symbols/4a.md#sym-4afa83b71c434eaf6234b020c1ba5fff37b3918d): [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L498), [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L507)
- [`D3DXVec3Normalize`](../../symbols/5b.md#sym-5b88d5675080e19eff283f17bfcd066eda6e660c): [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L510)
- [`D3DXVec3TransformNormal`](../../symbols/aa.md#sym-aad48bdb85589d8b03e3c7f8d8d47c7d53ad11a3): [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L509)
- [`DeleteDeviceObjects`](../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3): [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L575), [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L576), [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L577)
- [`DestroyCursor`](../../symbols/89.md#sym-895dc2513adbf96f3f3570ba1bb4206c2412f828): [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L600)
- [`DrawText`](../../symbols/a4.md#sym-a477d229f26d02c9303be98474e64b188ad86163): [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L547), [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L551)
- [`EndScene`](../../symbols/4f.md#sym-4f986caac0e47c8f6b3c3cf0bac616d8effd70b3): [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L522)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L180), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L198), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L222), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L251), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L254)
- [`FinalCleanup`](../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003): [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L585), [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L586)
- [`FindFont`](../../symbols/af.md#sym-aff7e160cf7f5369f775b8922e2409defb7a54e2): [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L538)
- [`FrameMove`](../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799): [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L453), [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L454), [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L455), [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L456)
- [`FrameMove3DEnvironment`](../../symbols/d3.md#sym-d3f85d0d293233ec9ec68fa0663866ff1d0b2421): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L179)
- [`GASSERT`](../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L53), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L59), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L99), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L104), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L109), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L114)
- [`GETMYCLIENTID`](../../symbols/d9.md#sym-d98bb90a92fe9b233992371d00389149b827a660): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L45), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L70)
- [`Get`](../../symbols/bf.md#sym-bfffd736cddd08a4eee689949c3399cb61da773b): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L227)
- [`GetClosedLight`](../../symbols/1a.md#sym-1a7b3b70ec87c23c5e1687c896bff51e7274976d): [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L489), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L491)
- [`GetCurCursor`](../../symbols/bc.md#sym-bc694f4db41855917f5ff584a9ac142cbb9c6d55): [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L629)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L367)
- [`GetDirectLight`](../../symbols/e9.md#sym-e96d27a2771f26288155ddde311273f38441742b): [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L477), [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L508)
- [`GetFogColor`](../../symbols/ee.md#sym-eea152a25599e8427dd299bf1ec48a0d5ce8fe81): [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L469)
- [`GetFromPt`](../../symbols/0c.md#sym-0c4443e7bb03a397b0527ff473d8771bb611e6d0): [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L481)
- [`GetHairColor`](../../symbols/5c.md#sym-5c0362a58efb54716c54fc8bd56483a41f3ea648): [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L405)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L46), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L72), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L87), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L218), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L221), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L224), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L225), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L235), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L236), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L237), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L242), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L243), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L244), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L245), [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L367), [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L409), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L413), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L420), [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L421), [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L428), [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L429), [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L437), [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L438), [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L440), [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L441), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L452), [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L453), [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L454), [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L455), [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L456), [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L468), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L469), [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L475), [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L476), [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L477), [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L481), [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L489), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L491), [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L505), [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L506), [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L508), [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L519), [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L521), [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L538), [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L564), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L565), [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L575), [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L576), [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L577), [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L585), [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L586), [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L593), [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L622), [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L629)
- [`GetMatProj`](../../symbols/3b.md#sym-3b333cd31d405b5747fa6172df02bdb0e0fa1d00): [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L506)
- [`GetMatView`](../../symbols/ce.md#sym-ced99aa07d427eafc93574e0342f035e0eee0a4d): [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L505)
- [`GetMouseLocateX`](../../symbols/9e.md#sym-9ed2d75b3fdf4af14ce626fabeccc1492b03b94a): [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L521)
- [`GetMouseLocateY`](../../symbols/4b.md#sym-4bb7b7cde896c26e02a1d0a8e0225574d6f0b114): [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L521)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L265), [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L417)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L243), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L244), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L245)
- [`INIT`](../../symbols/bc.md#sym-bc46a4e0420d357db7bfbcb7b5fcbc613dc48c1b): [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L439)
- [`InitDeviceObjects`](../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L235), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L238), [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L250), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L420), [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L421), [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L428), [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L429)
- [`InvalidateDeviceObjects`](../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb): [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L564), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L565)
- [`LOADFILE`](../../symbols/9d.md#sym-9dc9a1b45ef46a69b316413d6cbaf56a004296dd): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L262)
- [`LoadCursor`](../../symbols/60.md#sym-608bede2fb1f8ec565fb9811a29bbb366d163ebe): [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L632)
- [`LoadDxFont`](../../symbols/44.md#sym-44fb7291c886ce4140dc447821acd11095b6d413): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L236), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L237)
- [`LoadText`](../../symbols/0a.md#sym-0ae4164fa8d22e64dd4ad4c095346352eb470177): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L243), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L244), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L245)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L265), [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L417)
- [`MsgGameJoin`](../../symbols/19.md#sym-19f9b1a1e80cf8603636f4e48ac9c9e25784e07c): [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L412)
- [`MsgProcess`](../../symbols/68.md#sym-6844d119ecb933e271afac4f8aa7003cf541e4d8): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L46), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L72), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L87)
- [`MsgProcessFrame`](../../symbols/7f.md#sym-7f15373be45588faa98a758d18e04b00eec65333): [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L413)
- [`OnActivate`](../../symbols/c7.md#sym-c74bdd4e80bbdb88b2b1ce6a0a1a508d8da3cd54): [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L593)
- [`OnActivateView`](../../symbols/58.md#sym-58de79ab4ce5bf0f7c8eb31ffef024e786b414ce): [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L610)
- [`OnInitialUpdate`](../../symbols/f4.md#sym-f4fd68d8c20167d7168f42ef98c9bb2db3829c56): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L167)
- [`OnSize`](../../symbols/db.md#sym-db64bbb6cc9609968df36da2bec2e445e6c0b66f): [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L615)
- [`OneTimeSceneInit`](../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L218), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L225)
- [`PROFILE_BEGIN`](../../symbols/57.md#sym-57d71e733c7c7836da620c88ac095c2db053dd1b): [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L449), [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L465)
- [`PROFILE_BLOCKEND`](../../symbols/27.md#sym-27c558e6d9182394f87223fb365da8da9ae2e91c): [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L183), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L201)
- [`PROFILE_BLOCKSTART`](../../symbols/a0.md#sym-a06f50a57fce5c441741efbd16315b48b1919888): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L175), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L193)
- [`PROFILE_DUMPOUTPUT`](../../symbols/0d.md#sym-0dab65f2c562107e7c5a74345cb14beaaf18b5f1): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L184), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L202)
- [`PROFILE_END`](../../symbols/38.md#sym-38fafed5c7c27602d635ba66f8d53941335a61da): [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L458), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L525)
- [`PROFILE_INIT`](../../symbols/10.md#sym-100880e94f199d65fe6541788993b65635220376): [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L442)
- [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2): [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L601)
- [`ReSizeWindow`](../../symbols/45.md#sym-45021ecaad17c227617247dab11f5167ca0dabb6): [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L619), [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L622)
- [`Render`](../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf): [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L476), [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L519), [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L521), [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L556)
- [`Render3DEnvironment`](../../symbols/e8.md#sym-e8fb894b2095e3420ec191512dedb7938d640087): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L197)
- [`RenderFogSB`](../../symbols/77.md#sym-7724db709173f51e5ab2514ebea70ee0a62c8c69): [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L468)
- [`RenderTex`](../../symbols/ce.md#sym-ce5fe84bb700da5eba6548a78ec71f2d5e21424e): [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L475)
- [`RenderText`](../../symbols/b8.md#sym-b8278da50860fd2311b6617b5a6a43098e659935): [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L520)
- [`RestoreDeviceObjects`](../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L253), [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L437), [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L438)
- [`SCHARSKILL`](../../symbols/f0.md#sym-f0d79a655d0c7bdee6ab1d2c3661fea3bd40b102): [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L378)
- [`SETUSERID`](../../symbols/e9.md#sym-e91b903f6cfb5154f3577d6fcdf88494feb780df): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L219)
- [`SUCCEEDED`](../../symbols/d4.md#sym-d47970f29acc534028ed965087f9a9f21ab1f270): [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L473)
- [`SetActive`](../../symbols/49.md#sym-494385b88c39f2c654dadb57eea92acf3e0978ba): [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L607), [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L608)
- [`SetCursor`](../../symbols/f2.md#sym-f25decfd013a6d0b3dba29a72244c591fe21b7f5): [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L599), [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L636)
- [`SetD3DApp`](../../symbols/6d.md#sym-6db15a6e2b9b1ff771154a92d625a4a149cb6ca8): [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L224)
- [`SetDefDirect`](../../symbols/bd.md#sym-bdf667c0ed61fd5c5158a0aa74943e639349e622): [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L426)
- [`SetDefault`](../../symbols/dd.md#sym-dde11f0bb814b08558247baebd5ea049cf1d3c89): [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L423)
- [`SetItemGenTime`](../../symbols/b6.md#sym-b6432c8fb6ec5c2109f266d770e5ff83e67931ab): [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L403)
- [`SetPath`](../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L242)
- [`SetProjectActiveON`](../../symbols/01.md#sym-0183d56674dabc98aa577e06b715d96b4ad9569a): [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L440), [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L441)
- [`SetTextureStageState`](../../symbols/2b.md#sym-2b384e972eeab90a8990a0922d87ee98325cc8bf): [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L518)
- [`SetTransform`](../../symbols/2c.md#sym-2c4e03e71c5b59c3ef8c75bfc7a638af92ff8e8b): [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L517)
- [`SetVertexShaderConstantF`](../../symbols/7c.md#sym-7c3a702f38dbfefb6ac4b1e4aa66e9eebeb0591a): [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L478), [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L479), [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L480), [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L482), [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L501), [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L502), [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L507), [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L512)
- [`StringCbVPrintf`](../../symbols/2d.md#sym-2d1077d265b0ab4b9c4b3d62f54e47ec71fceba1): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L136)
- [`StringCchCat`](../../symbols/c0.md#sym-c0169d3e9036cb48ca8c934864ada28cc91a99f7): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L241)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L240), [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L401)
- [`StringCchVPrintf`](../../symbols/f1.md#sym-f15ffe82878e85c968986362370a9afefad0f563): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L150)
- [`TEXT`](../../symbols/7d.md#sym-7d4e42ef9d04a046b5679f952cb0b6b5c498c73c): [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L536)
- [`ToListView`](../../symbols/20.md#sym-20b3a6daa790b0dbc2858f08bd439a5caf7dd59b): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L139), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L153)
- [`UpdateWeather`](../../symbols/c9.md#sym-c9837c36cf20c94b039632c4a7a3ac2d72c2e513): [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulatorView3D.cpp#L452)
