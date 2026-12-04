# UI migration: all control families, layouts, localization, desktop/mobile

Current source: RanSource/Lib_Engine/GUInterface/* (CUIControl, XML parser, UI message/focus/update/render queues) and RanSource/Lib_ClientUI/Interface/* (CInnerInterface/COuterInterface and specific screens). Assets: RanClient/RAN EP7/data/gui (41 XML+XMLList.ini), textures/gui and textures/gui/mini, login/lobby assets, text resources. [Client UI content reference](../codebase/content-reference/README.md) indexes 6,891 controls, 6,516 unique control IDs, 4,482 literal source matches, 2,770 textured controls and 2,353 text records. ID→handler mappings are **candidate links** until runtime-verified.

## Screen and feature ownership

| Original GUI feature families | Godot equivalents | Critical functional parity |
|---|---|---|
| LoginPage, SelectServer*, SelectCharacter*, CharacterCreate*, SecPass* | login/lobby scenes | server list, selectable channel, creation rules, secondary password |
| BasicInfoView, BasicLevelDisplay, MiniBarGauge, SimpleHP, UILeftTopGroup | compact HUD + accessible info cards | HP/MP/SP/buffs/level displayed from server |
| BasicSkillTray, QuickSkillSlot, PotionTray, ShotCutBox | configurable skill bar | drag-drop, cooldown, keybind/touch, item/skill refs |
| BasicChat*, Macro, SystemMessage, HeadChatDisplay | resizable chat/chat bubbles | channels, timestamps, moderation, IME |
| CharacterWindow*, CharacterInfo*, Inventory*, ItemSlot*, ItemPreview* | character/equipment/inventory | real item grid and source rectangle behavior |
| Quest*, ModernQuest*, LargeMap*, MiniMap*, Party*, MiniParty* | quest/map/party HUD | native IDs, world coords, party state |
| NPCShop*, Trade*, Market*, PrivateMarket*, ItemMix*, ItemTransfer*, Product*, ItemShop* | social/economy windows | server-confirmed price, item/trade state |
| PVPTyranny*, PVPSchoolWars*, PVPCaptureTheFlag*, CdmRanking* | competitive UI overlays | phase/timer/ranking state |
| Pet*, Vehicle*, PassengerIcon, AutoSystemWindow | pets, vehicle and automation control | status timers and confirmed actions |
| VideoOption*, AudioOption, KeySetting*, GamePlayOption* | desktop/mobile settings | real platform settings and saved config |
| NameDisplay*, DamageDisplay*, TargetInfo*, CrowTarget*, Modal*, notices | world-space overlays and notifications | focus, clipping and z-order |

This is a feature-family list, not a proof of one-to-one per-control conversion. The exact per-ID audit must enumerate **every** control from [UI_CONTROL_INDEX](../codebase/content-reference/UI_CONTROL_INDEX.md) and join XML records to source handlers, textures, text IDs and expected Godot components.

## UI conversion two-mode strategy

**Legacy-faithful import**: parse XMLList.ini (NOR/ENC), geometry, anchors, texture UV with the documented 0.25 offset, translation override, parent-child order, z-depth, fade, focus and event handlers; emit machine-readable control registry and optionally initial Godot Control .tscn skeletons.

**New modern system**: using the same ID/data-action layer, rebuild layouts with Godot Control/Container/Theme and a component library; ensure layout works on 16:9/21:9/4:3, high DPI, accessible font scaling and safe areas. Do not hardcode the original pixel coordinates as final mobile design.

## Input and responsive behavior

- Windows/Linux/macOS: keyboard remapping, mouse aim/camera orbit, drag/drop grid inventory, hover tooltips, moveable panels, optional gamepad.
- Android/iOS: joystick/move region, tap-to-target, action skill radial/slots, long-press item detail, scalable windows, touch hit targets, screen safe areas/notches, virtual keyboard & IME, network interruption/reconnect, background/resume.
- Common: locale-safe string and fonts, screen-reader semantics where feasible, reduced-motion toggle, contrast mode, focus order, tooltips, command escape, modal guards and server validation.
- Maintain legacy action IDs and packet requests when re-skinning. UI is not item/XP/currency authority; all mutations must be validated by server.

## Conversion test protocol

For each original control ID: XML file/line, parent, texture name/atlas UV, size, anchors, local/global, languages, C++ owner handler, input state, show/hide condition, Godot scene/node, behavior fixture, device tested, retirement equivalence proof. Missing matched source does not imply unused (dynamic IDs possible). Test modal interactions, tab order, drag/drop, cooldowns, error prompts, multi-language fallback and responsive breakpoints.

The existing documentation [USER_INTERFACE](../codebase/USER_INTERFACE.md) and [ENGINE_UI_MATH](../codebase/ENGINE_UI_MATH.md) are starting evidence, not the final 6,891-control validation.
