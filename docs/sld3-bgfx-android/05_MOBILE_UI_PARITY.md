# Android mobile-first UI, input and full original-screen equivalence
## What exists
- Original runtime UI: `RanSource/Lib_Engine/GUInterface/{UIControl,UIMan,UIFocusContainer,UIMessageQueue,UIRenderQueue,InterfaceCfgXml,ListXML,RanXML...}`; game windows `RanSource/Lib_ClientUI/Interface`; `CInnerInterface` for world and `COuterInterface` for lobby; world stage renders UI after postprocessing.
- Client UI layout: `RanClient/RAN EP7/data/gui` (41 XML layouts + XMLList.ini), texture atlases `textures/gui`, `textures/gui/mini`, lobby/log_in sprites, and text tables. Existing decoder indexed **6,891 controls / 6,516 unique IDs**; source ID-to-handler links still need runtime evidence. Index: [UI_CONTROL_INDEX](../codebase/content-reference/UI_CONTROL_INDEX.md). Never delete IDs purely because a desktop control is offscreen.

## Architectural approach
Use **native C++ UI scene/control layer with SDL3 input and bgfx UI passes**; optionally integrate **RmlUi** or another mobile-tested GUI backend **only after** verifying Unicode/IME/touch/virtualization/atlas and licensing parity. Do not mix SDL3 GPU renderer and bgfx accidentally competing for the same surface. Every original control ID maps to `(screen, widget, events, backend request, response, keyboard action, accessibility label, touch mapping)`. Separate server-driven view-models from rendering and pointer handlers.

## Complete screen inventory by behavior
| Required UI areas (not exhaustive by widget count) | Original source families to link | Mobile pattern |
|---|---|---|
| login, update, announcements, server/channel select, character create/select/delete, secondary pass | `LoginPage*, SelectServer*, SelectCharacter*, CharacterCreate*, SecPass*` | single-column forms, secure keyboard, large touch targets |
| HUD HP/MP/SP, level/EXP, avatar/pet/vehicle, target, combat state, buffs and booster | `BasicInfoView*, BasicMiniBarGauge*, BasicLevelDisplay*, SimpleHP*, Pet*, Vehicle*, TargetInfo*, BonusTime*` | top-left adaptive HUD, top-right minimap/status |
| movement, camera, attack, skill hotbar, consumables, emotes | `BasicSkillTray*, BasicPotionTray*, ShotCutBox*, KeySetting*` | left virtual stick, right action rings + contextual action |
| inventory, outfit, stats, skills, upgrade and item tooltips | `Inventory*, CharacterWindow*, ItemSlot*, ItemImage*, ItemPreview*, Skill*` | bottom sheet + two-column tablet detail; press-and-hold tooltip |
| world/quest/minimap, gates, objectives, party | `Quest*, ModernQuest*, MiniMap*, LargeMapWindow*, Party*` | minimap tap-expand, collapsible quest/party cards |
| chat, whispers, friend, notes, guild/club, mail | `BasicChat*, ChatMacro*, FriendWindow*, Note*, Club*` | chat drawer, IME/emoji/notifications, anti-spam |
| NPC shop, trading, item mix/transfer, market, item shop | `NPCShop*, Trade*, Market*, PrivateMarket*, ItemMix*, ItemShop*, Product*` | explicit confirmations, price/slot visibility, no auto-commit |
| PvP/competitive, ranking, countdown, notices | `PVPTyranny*, PVPSchoolWars*, PVPCaptureTheFlag*, CdmRanking*, Competition*` | adaptive scoreboard and top-edge toast |
| activity, attendance, quest events, calendar, taxi/bus, pet, vehicle, auto | `Activity*, Attendance*, Calendar*, Bus*, Taxi*, Pet*, Vehicle*, AutoSystemWindow*` | contextual sheet accessible without mouse |
| settings: audio/video/graphics/layout/keys, help, accessibility and quit | `AudioOption*, VideoOption*, BasicHWOption*, GamePlayOption*, KeySettingWindow*` | tabs grouped by UX category, saved per device |
| dialogs/modal warnings, item locks, account/security, reconnect and patcher | `ModalWindow*, ExtraNotice*, SystemMessage*, EquipmentLock*, CInnerInterface*` | focus trap, readable actions, safe retry/undo |

**Every .cpp/.h and nested directory** beneath `Lib_ClientUI/Interface` gets a parity record. The table groups features, not a claim there are only these screens. Generate missing controls from [inventory](../codebase/inventory/RanSource/Lib_ClientUI/README.md) and handler call scan.

## Proposed HUD for 16:9/20:9 phone and tablets
~~~text
┌ portrait safe/notch inset ──────────────────────────────────┐
│ [Avatar LV HP MP SP]         [Buffs/booster] [Minimap +]    │
│ [Quest  ▾]                                              │
│ [Party  ▾]                           [target / actions]   │
│                                                          │
│ [virtual stick]             [attack] [skills 1..4]       │
│                      [more skills row / gestures]         │
│ [Chat ▴]          [Potion] [Menu] [Inventory] [Character] │
└ gesture/navigation inset ──────────────────────────────────┘
~~~
Landscape default for full MMO world until portrait usability is independently tested; phone ratio, foldable/tablet, minimum UI scaling and orientation lock are product decisions. Critical controls anchored to **safe area**, not raw device corners.

## Input and accessibility matrix
| Input | Required behavior |
|---|---|
| one finger left | virtual joystick with adjustable deadzone, speed intent; never mouse-click world while dragging stick |
| one finger right | camera pan/rotate with configurable sensitivity and independent selection mode |
| tap world | target/interact based on original pick/alpha semantics; confirm reachable target |
| long press | item/tooltips/context; cannot accidentally purchase/sell/drop |
| drag | inventory move/swap and scroll; modal focus/finger capture; server-confirmed mutation |
| two finger pinch | camera/map zoom only when enabled; prevent unwanted gestures over panels |
| skill tap/hold | target preview, cast/cancel, cooldown and server feedback; button accessible with thumb |
| external controller | SDL3 gamepad remap, vibration when allowed, radial focus navigation |
| Bluetooth mouse/keyboard | original shortcuts, ESC/chat/focus, scroll, IME/composition, clipboard |
| Android back, suspend, keyboard resize | modal/pop navigation; preserve input focus; suspend network safely |
| accessibility | adjustable font/contrast, scalable HUD/targets, readable labels, color-independent critical state, haptics optional |

Use density-independent coordinates and physical-pixel renderer projection. Touch target baseline **48dp+ recommended**, adjustable; viewport resize/IME layouts use measured available rectangle. Support localization fallback and Unicode composition. Avoid the old direct 0.25 pixel atlas UV rule blindly: source `InterfaceCfgXml.cpp` uses `u0=(x+0.25)/Sx, v0=(y+0.25)/Sy`, with new shader texture sampling and UI atlas bleeds tested separately.

## Per-ID parity registry
`legacy_xml_path | control_id | parent/hierarchy | language override | original_rect/atlas/UV | original_cpp_class:handler:line | old event/action | new screen/widget | desktop keyboard | phone gesture | controller binding | outbound packet/server validation | response/error | focus/IME | accessibility | visual_fixture | interaction_fixture | status`.

Discovery: `data/gui/XMLList.ini` normal/encoded assets, language Common/exact overrides, extracted UI controls, full CInner/COuterInterface message handlers, `UIControlUpdate` and nested widget source. Verification: screenshots with baseline aspect → multiple mobile aspect/large-text, event sequence fixtures, keyboard/gamepad/touch and server acknowledgements. A port of a static screenshot without working UI actions is **not** parity.
