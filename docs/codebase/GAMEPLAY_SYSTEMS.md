# Gameplay subsystem map

Source paths are under RanSource/Lib_Client/G-Logic unless noted. This is a navigation and change-impact map: the named family is a starting point, not an assertion that every UI message directly calls the listed file.

| Feature | Shared data/rules | Client / authority / coordination | UI and data connection |
|---|---|---|---|
| Characters, attributes, progression | GLCharData*, GLCharDefine, GLogixExPC, GLogicEx, GLogicData* | GLCharacter*, GLChar*, GLCharAG* | CharacterCreate*, CharacterWindow*, CharacterInfoView*, classconst/charset, default.charclass |
| Movement and map transition | GLLevel*, GLMap*, GLLandMark, GLMaterial | GLLandMan*, GLGaeaClient/Server, GLCharacter, GLChar | MiniMap, LargeMapWindow, MapMoveDisplay, TaxiWindow; WLD/LEV/MMP |
| Skills and buffs | GLSkill*, GLFactData/Effect, GLStrikeSelector | GLCharacterSkill*, GLCharSkillMsg, GLCrowSkill*, GLSummonSkill | SkillPage, SkillWindow, SkillTray*, SkillTime*, SystemBuffTimeDisplay |
| Inventory and equipment | GLInventory, GLItem*, SITEM/SITEMCUSTOM structures | GLCharInvenMsg*, GLCharacterMsg, GLCharStorageMsg | Inventory*, ItemSlot*, ItemPreview, ItemRebuild, ItemBank, Storage |
| Crafting, exchange, upgrade | GLItemMix*, GLItemGrinding, GLItemRandomOption, GLItemRVCard | GLCharInvenMsg*, GLCharMsg, GLCrowDataItemExchange | ItemMix*, Rebuild*, NPCItemExchange*, EditGenItem/EditorItemMix |
| NPCs and monsters | GLCrowData*, GLCrowGenerateReward, GLCrowReAction, GLCrowSkill*, NpcTalk/ | GLCrow, GLCrowClient, land managers | DialogueWindow, NPCShopWindow, CrowTargetInfo; crowsale/npcshop/npcex/ntk |
| Economy and trades | GLMoney, GLTrade, GLPrivateMarket, GLProductDefine | GLTradeClient, GLCharPMarketMsg, GLCharMsg, DB actions | Trade*, PrivateMarket*, Market*, Product*, ItemShop* |
| Quests and dialogue | GLQuest*, GLQuestGenItem, GLQuestMan, GLQuestStep | GLCharQuest*, GLCharacterQuestMsg | Quest*, ModernQuest*, QuestHelper; .qst/.ntk |
| Party | GLParty*, GLPartyFieldMan | GLPartyClient, GLPartyField, GLPartyMan, GLCharEx | PartyWindow, MiniPartyWindow, PartyBuffInfo |
| Guild/club and alliances | GLClubMan, GLClubDeathMatch | GLCharAGClub, GLCharClubMsg, GLCharacterClub*/Alliance* | Club*, CdmRanking*, Conft* |
| PK and school rivalry | GLFreePK, GLSchoolFreePK, GLogixExPC | GLChar, GLCharacter, GLGaea* | PKCombo*, PKRankNotification*, TargetInfo* |
| Tyranny PvP | GLPVPTyranny* | Agent*, Field*, Client* variants, tower and ranking components | PVPTyranny* |
| School wars | GLPVPSchoolWars* | Agent*, Field*, Client*, map move/register/ranking | PVPSchoolWars* |
| Capture the flag | GLPVPCaptureTheFlag* | Agent*, Field*, Client*, flags/map move/register/ranking | PVPCaptureTheFlag* |
| Pets and summons | GLPet*, GLSummon*, GLAnyPet, GLAnySummon* | GLPetClient/Field, GLSummonClient/Field, message/request handlers | PetWindow*, PetSkill*, PetStatus*, PetRebirthDialogue |
| Vehicles/passengers | GLVEHICLE, GLPassenger/, GLItemVehicle | GLChar, GLCharacter, booster state and passenger logic | VehicleWindow*, VehicleBoosterDisplay, PassengerIcon, Bike/CarColor |
| Bus and taxi | GLBus*, GLTaxi* | GLGaea/GLCharacter/GLChar message paths | BusWindow, TaxiWindow, bus INI and taxi editor |
| Activities and attendance | GLActivity*, GLCharActivity, GLCharDataActivity | GLChar / GLCharacter message paths | ActivityPage*, StudentRecordWindow, AttendanceBookWindow |
| Auto features | GLAutoLevel*, GLAutoSystem/ | Character/field rule integration | AutoSystemWindow/AutoFollowPage, AutoPotionPage, AutoSkillPage |
| Social / mail | GLFriendClient, GLNote, GLDescriptionFile, Emoticon | GLChar/GLCharacter*, network DB friend and log modules | FriendWindow*, ReceiveNoteWindow, WriteNoteWindow, chat controls |
| World events / rules | GLEventProc, GLMobSchedule*, GLAGLandMan, GLARoundSlot, GLGuidance | GLAgentServer*, GLGaeaServer*, field timers | Calendar, event/competition notices, configured tables |

UI families live in RanSource/Lib_ClientUI/Interface. DB action bridges are in RanSource/Lib_Client/DbActionLogic* and RanSource/Lib_Network/s_CDbAction*, s_COdbc*. Character logic spans header definitions, shared calculation implementation, request/response handlers and data loaders.

## Feature addition checklist

1. Identify persistent record format, native IDs and version constants.
2. Find authoritative mutation in GLChar/GLGaeaServer or GLAgentServer, validation, resource consumption, limits and concurrency constraints.
3. Trace message structs, dispatch, feedback, client mirror, UI control and localization.
4. Trace database save/load, disconnect/reconnect, map migration and server restarts.
5. Update authoring tools and data version compatibility if necessary. Test deterministic math and failed/duplicate/out-of-range requests before deploying.
