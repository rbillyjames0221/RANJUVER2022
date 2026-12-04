# RanSource/Lib_ClientUI/Interface/OuterInterface.h

Source: [RanSource/Lib_ClientUI/Interface/OuterInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h)

- Encoding: `cp949`; lines: 229
- Parsed function definitions: 38; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L2) `../Lib_Engine/GUInterface/UIMan.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIMan.h)

## Types, fields, declarations, enumerators and macros
- [L6–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L6-L31) **enum_specifier** `ET_UIGUID_OUTER`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L8) **enumerator** `SELECT_SERVER_PAGE = NO_ID + 1`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L9) **enumerator** `SELECT_CHINA_AREA_PAGE`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L10) **enumerator** `COPYRIGHT`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L11) **enumerator** `CHINA_TITLE`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L12) **enumerator** `LOGIN_PAGE`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L13) **enumerator** `PASS_KEYBOARD`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L14) **enumerator** `SELECT_CHARACTER_PAGE`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L15) **enumerator** `CHARACTER_CREATE_PAGE`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L16) **enumerator** `CHARACTER_CREATE_INFO`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L17) **enumerator** `CHARACTER_CREATE_ROTATE`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L18) **enumerator** `MODAL_WINDOW_OUTER`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L19) **enumerator** `OUTER_UP_IMAGE`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L20) **enumerator** `OUTER_DN_IMAGE`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L21) **enumerator** `FULLSCREEN_OUTER`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L22) **enumerator** `FULLSCREEN_OUTER_DUMMY`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L23) **enumerator** `WAIT_DISPLAY`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L24) **enumerator** `SECPASS_SETPAGE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L25) **enumerator** `SECPASS_CHECKPAGE`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L26) **enumerator** `MESSAGE_WINDOW`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L27) **enumerator** `MESSAGE_WINDOW_DUMMY`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L28) **enumerator** `LOGIN_MARK`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L29) **enumerator** `LOBBY_TITLE`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L30) **enumerator** `REGISTER_PAGE`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L36) **enumerator** `OUTER_MODAL_CLOSEGAME = NO_ID + 1`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L37) **enumerator** `OUTER_MODAL_WAITSERVERINFO`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L38) **enumerator** `OUTER_MODAL_RECONNECT`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L39) **enumerator** `OUTER_MODAL_WAITCONFIRM`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L40) **enumerator** `OUTER_MODAL_CREATEFAILED`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L41) **enumerator** `OUTER_MODAL_ALREADYCONNECT`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L42) **enumerator** `OUTER_MODAL_NON_PK_CHANNEL`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L43) **enumerator** `OUTER_MODAL_CONNECTCLOSED`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L44) **enumerator** `OUTER_MODAL_LOGOUT`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L45) **enumerator** `OUTER_MODAL_SECONDPASSWORD`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L46) **enumerator** `OUTER_MODAL_CREATESUCCEED`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L47) **enumerator** `OUTER_MODAL_GENERAL_LOGINFAIL`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L48) **enumerator** `OUTER_MODAL_NAME_ERROR`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L49) **enumerator** `OUTER_MODAL_LOGIN_WAIT_DAUM`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L50) **enumerator** `OUTER_MODAL_LOGIN_WAIT_DAUM_AFTER_KEYRECEIVED`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L51) **enumerator** `OUTER_MODAL_LOGIN_WAIT_DAUM_SERVERFULL`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L52) **enumerator** `OUTER_MODAL_CHARACTERSTAGE_GAME_JOIN_WAIT`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L53) **enumerator** `OUTER_MODAL_CHARACTERSTAGE_GAME_JOIN_FAIL`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L54) **enumerator** `OUTER_MODAL_THAI_CHECK_STRING_ERROR`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L57) **class_specifier** `CModalWindow`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L58) **class_specifier** `CSelectServerPage`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L59) **class_specifier** `CLoginPage`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L60) **class_specifier** `CPassKeyboard`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L61) **class_specifier** `CSelectCharacterPage`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L62) **class_specifier** `CWaitDialogue`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L63) **class_specifier** `DxLobyStage`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L64) **class_specifier** `CSecPassSetPage`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L65) **class_specifier** `CSecPassCheckPage`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L66) **class_specifier** `CMessageWindow`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L67) **class_specifier** `CCharacterCreatePage`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L68) **class_specifier** `CCharacterCreateInfo`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L69) **class_specifier** `CCharacterCreateRotate`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L70) **class_specifier** `CLobbyTitle`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L71) **class_specifier** `CRegisterPage`
- [L73–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L73-L229) **class_specifier** `COuterInterface`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L75) **field_declaration** `static const float fLIST_LINE_INTERVAL;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L78) **field_declaration** `BOOL m_bOnTheInterface;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L79) **field_declaration** `bool m_bBlockProgramFound;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L80) **field_declaration** `float m_fWaitTime;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L81) **field_declaration** `BOOL m_bUseWaitTime;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L82) **field_declaration** `USHORT m_uChaRemain;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L83) **field_declaration** `INT m_nChaRemainExtremeM;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L84) **field_declaration** `INT m_nChaRemainExtremeW;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L85) **field_declaration** `int m_nServerGroup;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L86) **field_declaration** `int m_nServerChannel;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L87) **field_declaration** `bool m_bCHANNEL;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L88) **field_declaration** `BOOL m_bLoginCancel;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L90) **field_declaration** `LONG m_lResolutionBack;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L92) **field_declaration** `UIGUID m_uidMoalCallWindow;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L93) **field_declaration** `CString m_strDaumGID;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L96) **field_declaration** `CModalWindow* m_pModalWindow;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L97) **field_declaration** `CSelectServerPage* m_pSelectServerPage;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L98) **field_declaration** `CLoginPage* m_pLoginPage;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L99) **field_declaration** `CSecPassSetPage* m_pSecPassSetPage;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L100) **field_declaration** `CSecPassCheckPage* m_pSecPassCheckPage;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L101) **field_declaration** `CMessageWindow* m_pMessageWindow;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L102) **field_declaration** `CPassKeyboard* m_pPassKeyboard;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L103) **field_declaration** `CSelectCharacterPage* m_pSelectCharacterPage;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L104) **field_declaration** `CUIControl* m_pFullScreenButton;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L105) **field_declaration** `CUIControl* m_pFullScreenButtonDummy;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L106) **field_declaration** `CUIControl* m_pUpImage;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L107) **field_declaration** `CUIControl* m_pDownImage;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L108) **field_declaration** `CUIControl* m_pMessageWindowDummy;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L109) **field_declaration** `CUIControl* m_pLoginMark;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L110) **field_declaration** `CCharacterCreatePage* m_pCharacterCreatePage;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L111) **field_declaration** `CCharacterCreateInfo* m_pCharacterCreateInfo;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L112) **field_declaration** `CCharacterCreateRotate* m_pCharacterCreateRotate;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L113) **field_declaration** `CLobbyTitle* m_pLobbyTitle;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L114) **field_declaration** `CRegisterPage* m_pRegisterPage;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L116) **field_declaration** `CWaitDialogue* m_pWaitDisplay;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L117) **field_declaration** `DxLobyStage* m_pDxLobyStage;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L119) **field_declaration** `void ResetControl();`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L122) **declaration** `COuterInterface ();`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L123) **declaration** `virtual ~COuterInterface ();`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L126) **field_declaration** `UIGUID GetRenderStage ();`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L129) **field_declaration** `virtual HRESULT OneTimeSceneInit();`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L130) **field_declaration** `virtual HRESULT FrameMove( LPDIRECT3DDEVICEQ pd3dDevice, float fTime, float fElapsedTime );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L131) **field_declaration** `virtual void TranslateUIMessage( UIGUID ControlID, DWORD dwMsg );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L132) **field_declaration** `virtual HRESULT FinalCleanup();`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L133) **field_declaration** `virtual HRESULT DeleteDeviceObjects();`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L140) **field_declaration** `void START_WAIT_TIME ( float fTime );`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L151) **field_declaration** `void UPDATE_WAIT_TIME ( float fElapsedTime );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L152) **field_declaration** `void ModalMsgProcess ( UIGUID nCallerID, DWORD dwMsg );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L153) **field_declaration** `void CloseAllWindow ();`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L156) **field_declaration** `void MsgProcess ( LPVOID pBuffer );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L174) **field_declaration** `void RunMMOSpeed();`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L176) **field_declaration** `const char* MakeString ( const char* szFormat, ... );`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L181) **field_declaration** `void WAITSERVER_DIALOGUE_OPEN ( const CString& strMessage, const int nAction, const float fTimer );`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L182) **field_declaration** `void WAITSERVER_DIALOGUE_CLOSE();`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L184) **field_declaration** `void ToSelectServerPage ( UIGUID cID );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L185) **field_declaration** `void ToLoginPage ( UIGUID cID );`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L186) **field_declaration** `void ToSecPassPage ( UIGUID cID, int nCheckFlag );`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L187) **field_declaration** `void ToChinaAreaPage ( UIGUID cID );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L188) **field_declaration** `void ToSelectCharacterPage ( UIGUID cID );`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L189) **field_declaration** `void ToCreateCharacterPage ( UIGUID cID );`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L190) **field_declaration** `void ToRegisterPage( UIGUID cID );`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L192) **field_declaration** `void OpenMessageWindow ( UIGUID cID, BOOL bOpen );`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L194) **field_declaration** `void DeleteCharacter ();`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L213) **field_declaration** `void SetConnectServerInfo ( const int nServerGroup, const int nServerChannel );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L214) **field_declaration** `void GetConnectServerInfo ( int& nServerGroup, int& nServerChannel );`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L221) **field_declaration** `void CreateCharacterSetUseCancel( BOOL bSet );`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L222) **field_declaration** `void SetLobbyTitle( int nCID );`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L225) **field_declaration** `BOOL LoadClientVersion ( int& nPatchVer, int& nGameVer );`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L228) **field_declaration** `static COuterInterface& GetInstance();`

## Function list
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L136) `void SetOnTheInterface ()` → [`SetOnTheInterface`](../../../symbols/8f.md#sym-8f06457fa9f09e293479a5597f228024a6c5a504)
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L137) `BOOL IsOnTheInterface ()` → [`IsOnTheInterface`](../../../symbols/b9.md#sym-b90328d21d2677c558de65d7eaa341dbd1f86b3c)
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L138) `void ResetOnTheInterface ()` → [`ResetOnTheInterface`](../../../symbols/b3.md#sym-b366c14effa504d61d6934a1b29f4040f143a7b5)
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L141) `float GET_WAIT_TIME()` → [`GET_WAIT_TIME`](../../../symbols/9c.md#sym-9c0f341cb68606b9c446b0f44079e8a9ce4212bb)
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L143) `void SetCancelToLogin()` → [`SetCancelToLogin`](../../../symbols/cf.md#sym-cf76a7ca1d33cb3e853eb4c3785541a5d885f864)
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L144) `void ResetCancelToLogin()` → [`ResetCancelToLogin`](../../../symbols/86.md#sym-8658b14f3b3e083342876dc562e8627b60adb28b)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L145) `BOOL IsLoginCancel()` → [`IsLoginCancel`](../../../symbols/6e.md#sym-6e7071ca1e334c3e82dff236d34ef862550e2c3f)
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L147) `void SetModalCallWindowID( UIGUID uID )` → [`SetModalCallWindowID`](../../../symbols/e6.md#sym-e62108ef75d8429f96d1296ab76aad8a1f500c71)
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L148) `UIGUID GetModalCallWindowID()` → [`GetModalCallWindowID`](../../../symbols/b8.md#sym-b87933f93af187d64810af8887f7103fa7b64aca)
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L158) `void SetDaumGID( const CString & strDaumGID )` → [`SetDaumGID`](../../../symbols/4a.md#sym-4abf4f3c56ecebe0bd4fb991307fbf9f2f814d71)
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L159) `const TCHAR * GetDaumGID() const` → [`GetDaumGID`](../../../symbols/32.md#sym-3270e51535cafc33422e54b292212872e56c0169)
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L161) `void SetCharRemain( const USHORT uChaRemain )` → [`SetCharRemain`](../../../symbols/65.md#sym-6516218b763b0240819f92711bd0d12f536e6250)
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L162) `const USHORT GetCharRemain() const` → [`GetCharRemain`](../../../symbols/3a.md#sym-3ae1ec1563ae83781861e95f60e0cf6eef5508d5)
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L164) `void SetCharRemainExM( const INT nChaRemain )` → [`SetCharRemainExM`](../../../symbols/e5.md#sym-e53f95a87727b52426278b6448753d5d778042d5)
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L165) `const INT GetCharRemainExM() const` → [`GetCharRemainExM`](../../../symbols/16.md#sym-16c26fd6590a73fca87a5120b26bd6ba62569978)
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L167) `void SetCharRemainExW( const INT nChaRemain )` → [`SetCharRemainExW`](../../../symbols/39.md#sym-39574199138dd6d3b3a6f3085736a89924fcbda0)
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L168) `const INT GetCharRemainExW() const` → [`GetCharRemainExW`](../../../symbols/4f.md#sym-4f075c407aaf3e4e714371b5cb0e04133893307d)
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L170) `BOOL IsCreateExtream()` → [`IsCreateExtream`](../../../symbols/f5.md#sym-f50004d23d4cf5fc150550cd6b3495bc9b6e7a3e)
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L178) `void SetBlockProgramFound ( bool bFOUND )` → [`SetBlockProgramFound`](../../../symbols/be.md#sym-befcb895a8b35fb34a0d77687626cbdce851041b)
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L179) `bool IsBlockProgramFound ()` → [`IsBlockProgramFound`](../../../symbols/ba.md#sym-bab64baa60af015a98678de0c9830952e3f3afd4)
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L196) `bool IsCHANNEL()` → [`IsCHANNEL`](../../../symbols/a9.md#sym-a99a7dbf3d3f0a2b25ec27f729cbfde8e22d2fc5)
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L198) `CModalWindow* GetModalWindow ()` → [`GetModalWindow`](../../../symbols/a1.md#sym-a1a141fd4d76982489b150f736206a1a80ddccc1)
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L199) `CSelectServerPage* GetSelectServerPage ()` → [`GetSelectServerPage`](../../../symbols/c7.md#sym-c724f5a73ac33300e8286323f077f13786f2bf64)
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L200) `CLoginPage* GetLoginPage ()` → [`GetLoginPage`](../../../symbols/c3.md#sym-c3dbd0a5ed7b511b6cf8d6bfb0cf1266e72b013b)
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L201) `CSecPassSetPage* GetSecPassSetPage ()` → [`GetSecPassSetPage`](../../../symbols/53.md#sym-538dd857102da9209461008a44c30c8d7879d062)
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L202) `CSecPassCheckPage* GetSecPassCheckPage ()` → [`GetSecPassCheckPage`](../../../symbols/de.md#sym-de2622a637e314dadb2672137bfc888a80229c0d)
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L203) `CPassKeyboard* GetPassKeyboard()` → [`GetPassKeyboard`](../../../symbols/1f.md#sym-1fdd0c67f51e58b53c7980c4b07f294262d2494d)
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L204) `CSelectCharacterPage* GetSelectCharacterPage ()` → [`GetSelectCharacterPage`](../../../symbols/28.md#sym-282d65d7fe1a656bf63a94286385fb4273a329b0)
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L205) `CUIControl* GetUpImage()` → [`GetUpImage`](../../../symbols/a8.md#sym-a85b18375b74d712c3c5fc8de032bb378109ff90)
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L206) `CUIControl* GetDownImage()` → [`GetDownImage`](../../../symbols/2d.md#sym-2d0f55cdb6d760b1a21a59a2eeb04a4018bf4cdd)
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L207) `CCharacterCreatePage* GetCharacterCreatePage()` → [`GetCharacterCreatePage`](../../../symbols/9e.md#sym-9e793222e7533c5dc7b75247766d3cc379247717)
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L208) `CCharacterCreateInfo* GetCharacterCreateInfo()` → [`GetCharacterCreateInfo`](../../../symbols/6e.md#sym-6e18928dc5a95b2feb6182ad7e03ca339b759d61)
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L209) `CCharacterCreateRotate* GetCharacterCreateRotate()` → [`GetCharacterCreateRotate`](../../../symbols/bf.md#sym-bf1b5c0b46dd726faed31ec1878dd5520106d9b2)
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L210) `CLobbyTitle* GetLobbyTitle()` → [`GetLobbyTitle`](../../../symbols/ad.md#sym-ad4c71501f1e09c85d6c9c0fd89c563ff9e2825e)
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L211) `CRegisterPage* GetRegisterPage()` → [`GetRegisterPage`](../../../symbols/f1.md#sym-f1e6a3c71f998910766fc72a1afdde969863eb27)
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L216) `void SetLobyStage( DxLobyStage * pLobyStage )` → [`SetLobyStage`](../../../symbols/5f.md#sym-5fde05f9c2472e8d4a1899b4111b1741fcd492c8)
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L218) `void SetResolutionBack( long lResolution )` → [`SetResolutionBack`](../../../symbols/b5.md#sym-b59e3635a5495f5950ff3962a31f464b6a7cee69)
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L219) `long GetResolutionBack()` → [`GetResolutionBack`](../../../symbols/c2.md#sym-c2c0aa5a569c6ace6e7f34db7e5c9fa1da6c0006)

### SetOnTheInterface — [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L136)

`void SetOnTheInterface ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L136) **assignment_expression** `m_bOnTheInterface = TRUE`

### IsOnTheInterface — [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L137)

`BOOL IsOnTheInterface ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L137) **return_statement** `return m_bOnTheInterface;`

### ResetOnTheInterface — [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L138)

`void ResetOnTheInterface ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L138) **assignment_expression** `m_bOnTheInterface = FALSE`

### GET_WAIT_TIME — [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L141)

`float GET_WAIT_TIME()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L141) **return_statement** `return m_fWaitTime;`

### SetCancelToLogin — [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L143)

`void SetCancelToLogin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L143) **assignment_expression** `m_bLoginCancel = TRUE`

### ResetCancelToLogin — [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L144)

`void ResetCancelToLogin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L144) **assignment_expression** `m_bLoginCancel = FALSE`

### IsLoginCancel — [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L145)

`BOOL IsLoginCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L145) **return_statement** `return m_bLoginCancel;`

### SetModalCallWindowID — [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L147)

`void SetModalCallWindowID( UIGUID uID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L147) **assignment_expression** `m_uidMoalCallWindow = uID`

### GetModalCallWindowID — [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L148)

`UIGUID GetModalCallWindowID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L148) **return_statement** `return m_uidMoalCallWindow;`

### SetDaumGID — [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L158)

`void SetDaumGID( const CString & strDaumGID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L158) **assignment_expression** `m_strDaumGID = strDaumGID`

### GetDaumGID — [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L159)

`const TCHAR * GetDaumGID() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L159) **call_expression** `m_strDaumGID.GetString()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L159) **return_statement** `return m_strDaumGID.GetString();`

### SetCharRemain — [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L161)

`void SetCharRemain( const USHORT uChaRemain )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L161) **assignment_expression** `m_uChaRemain = uChaRemain`

### GetCharRemain — [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L162)

`const USHORT GetCharRemain() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L162) **return_statement** `return m_uChaRemain;`

### SetCharRemainExM — [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L164)

`void SetCharRemainExM( const INT nChaRemain )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L164) **assignment_expression** `m_nChaRemainExtremeM = nChaRemain`

### GetCharRemainExM — [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L165)

`const INT GetCharRemainExM() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L165) **return_statement** `return m_nChaRemainExtremeM;`

### SetCharRemainExW — [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L167)

`void SetCharRemainExW( const INT nChaRemain )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L167) **assignment_expression** `m_nChaRemainExtremeW = nChaRemain`

### GetCharRemainExW — [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L168)

`const INT GetCharRemainExW() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L168) **return_statement** `return m_nChaRemainExtremeW;`

### IsCreateExtream — [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L170)

`BOOL IsCreateExtream()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L170) **binary_expression** `m_nChaRemainExtremeM>0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L170) **binary_expression** `m_nChaRemainExtremeM>0 \|\| m_nChaRemainExtremeW>0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L170) **binary_expression** `m_nChaRemainExtremeW>0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L170) **return_statement** `return (m_nChaRemainExtremeM>0 \|\| m_nChaRemainExtremeW>0);`

### SetBlockProgramFound — [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L178)

`void SetBlockProgramFound ( bool bFOUND )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L178) **assignment_expression** `m_bBlockProgramFound = bFOUND`

### IsBlockProgramFound — [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L179)

`bool IsBlockProgramFound ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L179) **return_statement** `return m_bBlockProgramFound;`

### IsCHANNEL — [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L196)

`bool IsCHANNEL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L196) **return_statement** `return m_bCHANNEL;`

### GetModalWindow — [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L198)

`CModalWindow* GetModalWindow ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L198) **return_statement** `return m_pModalWindow;`

### GetSelectServerPage — [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L199)

`CSelectServerPage* GetSelectServerPage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L199) **return_statement** `return m_pSelectServerPage;`

### GetLoginPage — [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L200)

`CLoginPage* GetLoginPage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L200) **return_statement** `return m_pLoginPage;`

### GetSecPassSetPage — [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L201)

`CSecPassSetPage* GetSecPassSetPage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L201) **return_statement** `return m_pSecPassSetPage;`

### GetSecPassCheckPage — [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L202)

`CSecPassCheckPage* GetSecPassCheckPage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L202) **return_statement** `return m_pSecPassCheckPage;`

### GetPassKeyboard — [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L203)

`CPassKeyboard* GetPassKeyboard()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L203) **return_statement** `return m_pPassKeyboard;`

### GetSelectCharacterPage — [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L204)

`CSelectCharacterPage* GetSelectCharacterPage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L204) **return_statement** `return m_pSelectCharacterPage;`

### GetUpImage — [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L205)

`CUIControl* GetUpImage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L205) **return_statement** `return m_pUpImage;`

### GetDownImage — [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L206)

`CUIControl* GetDownImage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L206) **return_statement** `return m_pDownImage;`

### GetCharacterCreatePage — [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L207)

`CCharacterCreatePage* GetCharacterCreatePage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L207) **return_statement** `return m_pCharacterCreatePage;`

### GetCharacterCreateInfo — [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L208)

`CCharacterCreateInfo* GetCharacterCreateInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L208) **return_statement** `return m_pCharacterCreateInfo;`

### GetCharacterCreateRotate — [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L209)

`CCharacterCreateRotate* GetCharacterCreateRotate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L209) **return_statement** `return m_pCharacterCreateRotate;`

### GetLobbyTitle — [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L210)

`CLobbyTitle* GetLobbyTitle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L210) **return_statement** `return m_pLobbyTitle;`

### GetRegisterPage — [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L211)

`CRegisterPage* GetRegisterPage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L211) **return_statement** `return m_pRegisterPage;`

### SetLobyStage — [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L216)

`void SetLobyStage( DxLobyStage * pLobyStage )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L216) **assignment_expression** `m_pDxLobyStage = pLobyStage`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L216) **call_expression** `GASSERT( pLobyStage )`

### SetResolutionBack — [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L218)

`void SetResolutionBack( long lResolution )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L218) **assignment_expression** `m_lResolutionBack = lResolution`

### GetResolutionBack — [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L219)

`long GetResolutionBack()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L219) **return_statement** `return m_lResolutionBack;`

## Global, member initializer and inline expression evidence
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L8) **binary_expression** `NO_ID + 1`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L36) **binary_expression** `NO_ID + 1`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L216)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L159)

## Lexical fallback (review macro or parser coverage)
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L96) `CModalWindow* m_pModalWindow;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L97) `CSelectServerPage* m_pSelectServerPage;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L98) `CLoginPage* m_pLoginPage;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L99) `CSecPassSetPage* m_pSecPassSetPage;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L100) `CSecPassCheckPage* m_pSecPassCheckPage;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L101) `CMessageWindow* m_pMessageWindow;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L102) `CPassKeyboard* m_pPassKeyboard;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L103) `CSelectCharacterPage* m_pSelectCharacterPage;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L104) `CUIControl* m_pFullScreenButton;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L105) `CUIControl* m_pFullScreenButtonDummy;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L106) `CUIControl* m_pUpImage;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L107) `CUIControl* m_pDownImage;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L108) `CUIControl* m_pMessageWindowDummy;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L109) `CUIControl* m_pLoginMark;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L110) `CCharacterCreatePage* m_pCharacterCreatePage;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L111) `CCharacterCreateInfo* m_pCharacterCreateInfo;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L112) `CCharacterCreateRotate* m_pCharacterCreateRotate;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L113) `CLobbyTitle* m_pLobbyTitle;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L114) `CRegisterPage* m_pRegisterPage;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L116) `CWaitDialogue* m_pWaitDisplay;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L117) `DxLobyStage* m_pDxLobyStage;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h#L176) `const char* MakeString ( const char* szFormat, ... );`
