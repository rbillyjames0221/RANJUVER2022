# User interface architecture

## Layers

- `Lib_Engine/GUInterface`: CUIControl, control containers/groups, parent/local/global geometry, focus, update and render queues, messages, basic buttons, cursor, text utilities, XML parsing (RanXML, RanXMLParser, tinyxml), InterfaceCfg and InterfaceCfgXml.
- `Lib_ClientUI/Interface`: reusable Basic* widgets; CInnerInterface in-world screen; COuterInterface out-of-game/lobby; feature windows, HUD, notices and modal messages.
- `Lib_Client/DxGameStage.cpp:327–400,402–489`: updates CInnerInterface before GLGaeaClient and renders it after world/postprocess/projectiles. F12 toggles its use. Lobby stage is DxLobyStage.
- `RanClient/RAN EP7/data/gui`: XMLList.ini plus 41 XML files at the snapshot; layout definitions and texture references. Texture assets are in data/textures/gui and textures/gui (including mini).
- `Lib_Engine/TextTexture`, DxFontMan, D3DFontX and UI text utilities support font/text rendering. `GameTextLoader` and `GLStringTable` support text resources.

## Actual methods to inspect

`GUInterface/UIControl.cpp:40–305`: GetTopParent, SetVisibleSingle, SetVertexPos, SetGlobalPos, Create/CreateSub/CreateEx/CreateSubEx, SetTexturePos, SetDiffuse, SetTextureName, SetLocalPos, SetFade, IsFading and SetTransparentOption. UIControlUpdate and UIControlMessage separate interaction updates and message handling. UIMan/UIManBasic, UIMessageQueue, UIRenderQueue and UIFocusContainer own orchestration; see implementation pages for resolved includes and references.

`InnerInterface.cpp:198` ResetControl; 432 OneTimeSceneInit; 459 FrameMove; 620/711 shortcut update before/after; 1186 UpdateStatus; 1437 MoveBasicInfoWindow; 1556 UpdatePotionTrayPosition; 1620 ItemShopVisible; 1724 PreviewItem; 1749/1773 pet/vehicle status; 1982 NPC exchange; 1992 product window; 2005 student record; 2025 equipment lock; 2045+ PvP notices and rankings. Related message and simple/modal implementations are InnerInterfaceMsg/InnerInterfaceModalMsg/InnerInterfaceSimple and OuterInterface equivalents.

## Feature navigation

| Area | Key source families |
|---|---|
| Login, selection, creation | LoginPage, SelectServerPage*, SelectServerChannel, SelectCharacter*, CharacterCreate*, SecPass* |
| HUD | BasicInfoView, BasicLevelDisplay, BasicMiniBarGauge, BasicProgressBar, SimpleHP, UILeftTopGroup, BasicGameMenu |
| Action bar | BasicSkillTray, BasicQuickSkillSlot*, SkillTrayTab, BasicPotionTray, BasicQuickPotionSlot*, ShotCutBox |
| Chat/social | BasicChat*, ChatMacroWindow, SystemMessage*, HeadChatDisplay*, FriendWindow*, Note windows |
| Character/inventory | CharacterWindow*, CharacterInfoView*, Inventory*, ItemSlot*, ItemImage, ItemPreview*, ItemRebuild |
| Quest/map/party | Quest*, ModernQuest*, LargeMapWindow*, MiniMap*, Party*, MiniParty* |
| Shopping/trade/craft | NPCShop*, Trade*, Market*, PrivateMarket*, ItemMix*, ItemTransfer*, Product*, ItemShop* |
| Competitive mode | PVPTyranny*, PVPSchoolWars*, PVPCaptureTheFlag*, CdmRanking*, Competition* |
| Settings | VideoOption*, AudioOption, KeySettingWindow, GamePlayOption*, BasicHWOptionWindow |
| Pet/vehicle/auto | Pet*, Vehicle*, PassengerIcon, AutoSystemWindow |
| Overlays and notices | NameDisplay*, DamageDisplay*, TargetInfo*, CrowTargetInfo*, ModalWindow, CountMsg, ExtraNotice |

All widget files, including nested folders, are in the inventory. The UI is not an independent game authority: follow CInnerInterface/GLCharacter request calls → protocol → server validation → feedback and state updates. For a new UI, preserve control IDs, focus, modal behavior, keyboard/mouse routing, coordinate scaling, texture UV and tooltip dependencies. The XML structural and source-reference indexes are intended to help map individual control identifiers without asserting unresolved matches.
