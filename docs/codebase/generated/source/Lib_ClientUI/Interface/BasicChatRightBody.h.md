# RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h

Source: [RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h)

- Encoding: `cp949`; lines: 326
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L2) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L4) `./UIEditBox.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIEditBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIEditBox.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L5) `../Lib_Client/G-Logic/GLItem.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L8) `../Lib_Client/G-Logic/GLItemLink.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h)

## Types, fields, declarations, enumerators and macros
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L10) **declaration** `const int CHAT_NO = 0x0000;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L11) **declaration** `const int CHAT_NORMAL = 0x0001;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L12) **declaration** `const int CHAT_PRIVATE = 0x0002;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L13) **declaration** `const int CHAT_PARTY = 0x0004;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L14) **declaration** `const int CHAT_GUILD = 0x0008;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L15) **declaration** `const int CHAT_TOALL = 0x0010;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L16) **declaration** `const int CHAT_ALLIANCE = 0x0020;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L17) **declaration** `const int CHAT_SYSTEM = 0x0100;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L18) **declaration** `const int CHAT_REGIONAL = 0x1000;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L19) **declaration** `const int CHAT_ALL = CHAT_TOALL\|CHAT_SYSTEM\|CHAT_NORMAL\|CHAT_PRIVATE\|CHAT_PARTY\|CHAT_GUILD\|CHAT_ALLIANCE\|CHAT_REGIONAL;`
- [L21–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L21-L25) **struct_specifier** `SRecordChatMsg`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L23) **field_declaration** `CTime recordTime;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L24) **field_declaration** `CString strChatMsg;`
- [L28–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L28-L32) **struct_specifier** `SCHATLOG`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L30) **field_declaration** `CString strChat;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L31) **field_declaration** `SITEMLINK sItemLink;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L35) **class_specifier** `CBasicTextBoxEx`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L36) **class_specifier** `CBasicScrollBarEx`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L37) **class_specifier** `CUIEditBox`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L38) **class_specifier** `CBasicButton`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L39) **class_specifier** `CSystemMessageDisplay`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L40) **class_specifier** `CBasicTextButton`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L44) **declaration** `const DWORD UIMSG_MOUSEIN_RIGHTBODY = UIMSG_USER1;`
- [L47–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L47-L326) **class_specifier** `CBasicChatRightBody`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L49) **field_declaration** `static const int nLIMITCHAR;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L50) **field_declaration** `static const int nSTARTLINE;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L51) **field_declaration** `static const int nLIMITLINE;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L52) **field_declaration** `static const D3DCOLOR dwCLICKCOLOR;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L54) **field_declaration** `static const CString BLANK_SYMBOL;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L55) **field_declaration** `static const CString PRIVATE_SYMBOL;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L56) **field_declaration** `static const CString PARTY_SYMBOL;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L57) **field_declaration** `static const CString TOALL_SYMBOL;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L58) **field_declaration** `static const CString GUILD_SYMBOL;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L59) **field_declaration** `static const CString ALLIANCE_SYMBOL;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L60) **field_declaration** `static const CString SYSTEM_SYMBOL;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L61) **field_declaration** `static const CString REGIONAL_SYMBOL;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L66) **enumerator** `CHAT_EDITBOX = NO_ID + 1`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L67) **enumerator** `CHAT_NATIVE_BUTTON`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L68) **enumerator** `CHAT_ENGLISH_BUTTON`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L70) **enumerator** `CHAT_CHANNEL_TOTAL`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L71) **enumerator** `CHAT_CHANNEL_PRIVATE`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L72) **enumerator** `CHAT_CHANNEL_PARTY`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L73) **enumerator** `CHAT_CHANNEL_CLUB`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L74) **enumerator** `CHAT_CHANNEL_ALLIANCE`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L75) **enumerator** `CHAT_CHANNEL_SYSTEM`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L76) **enumerator** `CHAT_CHANNEL_REGIONAL`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L78) **enumerator** `CHAT_TEXTBOX_ALL`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L79) **enumerator** `CHAT_TEXTBOX_PARTY`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L80) **enumerator** `CHAT_TEXTBOX_CLUB`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L81) **enumerator** `CHAT_TEXTBOX_ALLIANCE`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L82) **enumerator** `CHAT_TEXTBOX_PRIVATE`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L83) **enumerator** `CHAT_TEXTBOX_SYSTEM`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L84) **enumerator** `CHAT_TEXTBOX_REGIONAL`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L90) **enumerator** `OUT_OF_RANGE = -1`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L94) **field_declaration** `CUIControl* m_pEditBoxBack;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L95) **field_declaration** `CUIEditBox* m_pEditBox;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L99) **field_declaration** `CBasicTextBoxEx* m_pTextBox_ALL;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L100) **field_declaration** `CBasicScrollBarEx* m_pScrollBar_ALL;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L102) **field_declaration** `CBasicTextBoxEx* m_pTextBox_PARTY;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L103) **field_declaration** `CBasicScrollBarEx* m_pScrollBar_PARTY;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L105) **field_declaration** `CBasicTextBoxEx* m_pTextBox_CLUB;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L106) **field_declaration** `CBasicScrollBarEx* m_pScrollBar_CLUB;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L108) **field_declaration** `CBasicTextBoxEx* m_pTextBox_ALLIANCE;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L109) **field_declaration** `CBasicScrollBarEx* m_pScrollBar_ALLIANCE;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L111) **field_declaration** `CBasicTextBoxEx* m_pTextBox_PRIVATE;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L112) **field_declaration** `CBasicScrollBarEx* m_pScrollBar_PRIVATE;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L114) **field_declaration** `CBasicTextBoxEx* m_pTextBox_SYSTEM;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L115) **field_declaration** `CBasicScrollBarEx* m_pScrollBar_SYSTEM;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L117) **field_declaration** `CUIControl* m_pScrollBarDummy;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L119) **field_declaration** `CBasicButton* m_pNativeButton;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L120) **field_declaration** `CBasicButton* m_pEnglishButton;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L122) **field_declaration** `CBasicTextButton* m_pChatTotalButton;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L123) **field_declaration** `CBasicTextButton* m_pChatPrivateButton;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L124) **field_declaration** `CBasicTextButton* m_pChatPartyButton;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L125) **field_declaration** `CBasicTextButton* m_pChatClubButton;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L126) **field_declaration** `CBasicTextButton* m_pChatAllianceButton;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L127) **field_declaration** `CBasicTextButton* m_pChatSystemButton;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L130) **field_declaration** `CBasicTextBoxEx* m_pTextBox_REGIONAL;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L131) **field_declaration** `CBasicScrollBarEx* m_pScrollBar_REGIONAL;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L132) **field_declaration** `CBasicTextButton* m_pChatRegionalButton;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L135) **field_declaration** `SITEMLINK m_sItemLink;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L138) **declaration** `CBasicChatRightBody ();`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L139) **declaration** `virtual ~CBasicChatRightBody ();`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L142) **field_declaration** `void CreateSubControl ( CD3DFontPar* pFont );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L146) **field_declaration** `void AddStringToNORMAL ( CString strTemp, D3DCOLOR dwColor, SITEMLINK* pItemLink );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L148) **field_declaration** `void SAVE_CHATLOG( CString strTemp, WORD wType );`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L149) **field_declaration** `void RECORD_CHAT( const CString strChatMsg, WORD wType );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L153) **field_declaration** `void AddChat ( const CString& strName, const CString& strMsg, const WORD& wType, SITEMLINK* pItemLink );`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L156) **field_declaration** `void AddStringToChatEx ( CString strTemp, WORD wType, SITEMLINK* pItemLink );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L159) **field_declaration** `void AddStringToSystemMessage ( CString strTemp, D3DCOLOR dwColor, SITEMLINK* pItemLink );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L162) **field_declaration** `void AddItemLink( SITEMCUSTOM* pItemCustom );`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L164) **field_declaration** `void AddChatMacro(CString strMsg);`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L165) **field_declaration** `void ChatLog( bool bChatLog, int nChatLogType );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L166) **field_declaration** `CString GET_RECORD_CHAT();`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L169) **field_declaration** `CBasicTextBoxEx* CreateTextBoxEx ( CD3DFontPar* pFont, UIGUID uID );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L170) **field_declaration** `CBasicScrollBarEx* CreateScrollBarEx ( const int& nTotalLine, const int& nVisibleLine );`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L171) **field_declaration** `CBasicTextButton* CreateTextButton ( char* szButton, UIGUID ControlID, char* szText );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L174) **field_declaration** `void ADD_FRIEND ( const CString& strName );`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L175) **field_declaration** `void DEL_FRIEND ( const CString& strName );`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L176) **field_declaration** `void ADD_FRIEND_LIST ();`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L181) **field_declaration** `void ADD_CHATLOG ( const CString& strChat, SITEMLINK sItemLink );`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L184) **field_declaration** `void BEGIN_NORMAL_CHAT ( const CString& strMessage = "<string>" );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L185) **field_declaration** `void BEGIN_PRIVATE_CHAT ( const CString& strName = "<string>", const CString strMessage = "<string>" );`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L186) **field_declaration** `void BEGIN_PARTY_CHAT ( const CString& strMessage = "<string>" );`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L187) **field_declaration** `void BEGIN_TOALL_CHAT ( const CString& strMessage = "<string>" );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L188) **field_declaration** `void BEGIN_GUILD_CHAT ( const CString& strMessage = "<string>" );`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L189) **field_declaration** `void BEGIN_ALLIANCE_CHAT ( const CString& strMessage = "<string>" );`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L190) **field_declaration** `void BEGIN_REGIONAL_CHAT ( const CString& strMessage = "<string>" );`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L196) **field_declaration** `void EDIT_BEGIN ( const CString& strMessage = "<string>" );`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L197) **field_declaration** `void EDIT_END ();`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L198) **field_declaration** `void EDIT_CLEAR();`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L200) **field_declaration** `void KEEP_LAST_STATE ();`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L203) **field_declaration** `void SELECT_CHAT_PAGE ();`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L204) **field_declaration** `void UPDATE_CHAT_PAGE ( const BOOL& bFirstControl );`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L205) **field_declaration** `void UPDATE_CHAT_PAGE_TEXTBOX ( CBasicTextBoxEx* pTextBox, CBasicScrollBarEx* pScrollBar );`
- [L208–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L208-L209) **field_declaration** `void ADD_CHAT_PAGE_TEXTBOX ( const CString& strTemp, const D3DCOLOR& dwColor, CBasicTextBoxEx* pTextBox, CBasicScrollBarEx* pScrollBar, SITEMLINK* pItemLink );`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L212) **field_declaration** `bool SEND_CHAT_MESSAGE ();`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L213) **field_declaration** `bool SEND_CHAT_MESSAGE ( const CString& strOrigin );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L214) **field_declaration** `bool SEND_COMMON_MESSAGE ( const CString& strOrigin );`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L215) **field_declaration** `bool SEND_PRIVATE_MESSAGE( const CString& strOrigin );`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L216) **field_declaration** `bool SEND_PARTY_MESSAGE ( const CString& strOrigin );`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L217) **field_declaration** `bool SEND_TOALL_MESSAGE ( const CString& strOrigin );`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L218) **field_declaration** `bool SEND_GUILD_MESSAGE ( const CString& strOrigin );`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L219) **field_declaration** `bool SEND_ALLIANCE_MESSAGE ( const CString& strOrigin );`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L220) **field_declaration** `bool SEND_REGIONAL_MESSAGE ( const CString& strOrigin );`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L223) **field_declaration** `void ChangePrivateName ();`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L224) **field_declaration** `void ChangeLastChat ();`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L225) **field_declaration** `void ChangeChatType ();`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L227) **field_declaration** `void UPDATE_SHORTKEY ();`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L229) **field_declaration** `void UPDATE_CHATTYPE_STATE ( const int nCHATTYPE_BACK );`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L231) **field_declaration** `bool IS_FRIEND ( CString strName );`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L232) **field_declaration** `CString GET_ONLINE_FRIEND ( CString strName );`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L235) **field_declaration** `void ShowSelfMessageOnHead ( const CString& strOrigin );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L238) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L239) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L240) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L249) **field_declaration** `void CLASSIFY_CHATTYPE ();`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L255) **field_declaration** `void SetVisibleChatButton( BOOL bVisible );`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L259) **field_declaration** `void CheckItemLink( CString strText );`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L260) **field_declaration** `void CheckItemLink( CString strText, SITEMLINK sItemLink );`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L261) **field_declaration** `void CheckPreviewItemLink( CString strText, SITEMLINK sItemLink );`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L264) **field_declaration** `void CheckBoxContentsItemLink( CString strText, SITEMLINK sItemLink );`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L267) **type_definition** `typedef std::list<CString> NAMELIST;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L268) **type_definition** `typedef NAMELIST::iterator NAMELIST_ITER;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L271) **type_definition** `typedef std::list<SCHATLOG> NORMAL_CHAT_LOG;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L272) **type_definition** `typedef NORMAL_CHAT_LOG::iterator NORMAL_CHAT_LOG_ITER;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L274) **type_definition** `typedef std::vector<SRecordChatMsg> RECORD_CHAT_LOG;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L275) **type_definition** `typedef RECORD_CHAT_LOG::iterator RECORD_CHAT_LOG_ITER;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L278) **field_declaration** `static const FLOAT fLIMIT_TIME;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L279) **field_declaration** `static const FLOAT fINTERVAL_INPUT;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L280) **field_declaration** `static const INT nCOUNT_INPUT;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L281) **field_declaration** `FLOAT m_fLifeTime;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L282) **field_declaration** `INT m_nInputCount;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L283) **field_declaration** `INT m_nTimeCount;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L284) **field_declaration** `CString m_strLastMsg;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L285) **field_declaration** `BOOL m_bPapering;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L287) **field_declaration** `RECORD_CHAT_LOG m_vecRecordChatMsg;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L291) **field_declaration** `VOID DecreaseTime( float fElapsedTime );`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L292) **field_declaration** `BOOL IsPapering( const CString& strOrigin );`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L293) **field_declaration** `BOOL IsThaiCheck( const CString& strOrigin );`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L294) **field_declaration** `BOOL IsVnCheck( const CString& strOrigin );`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L298) **field_declaration** `NORMAL_CHAT_LOG m_ChatLog;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L299) **field_declaration** `int m_ChatPos;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L300) **field_declaration** `int m_ChatCountBack;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L302) **field_declaration** `NAMELIST m_NameList;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L303) **field_declaration** `int m_NamePos;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L304) **field_declaration** `int m_NameCountBack;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L306) **field_declaration** `CString m_strChatBack;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L308) **field_declaration** `int m_nFRIENDSIZE_BACK;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L310) **field_declaration** `bool m_bFREEZE;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L311) **field_declaration** `bool m_bMINIMUM_SIZE_TEXT;`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L312) **field_declaration** `bool m_bMINIMUM_SIZE_SCROLL;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L314) **field_declaration** `int m_nCHATTYPE;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L316) **field_declaration** `WORD m_wDisplayState;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L317) **field_declaration** `WORD m_wDISPLAYTYPE;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L319) **field_declaration** `bool m_bChatLog;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L320) **field_declaration** `int m_nChatLogType;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L323) **field_declaration** `bool m_bIgnoreState;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L324) **field_declaration** `HMODULE m_hCheckStrDLL;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L325) **declaration** `BOOL (_stdcall *m_pCheckString)(CString);`

## Function list
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L193) `bool IsEDIT_BEGIN ()` → [`IsEDIT_BEGIN`](../../../symbols/5b.md#sym-5bdced77013941c732db551326ec3fcee0e328a9)
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L243) `void SetChatFlagState( WORD wChatFlag )` → [`SetChatFlagState`](../../../symbols/3c.md#sym-3c7d502386a581908a7611a511666321ff27b786)
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L244) `WORD GetChatFlagState()` → [`GetChatFlagState`](../../../symbols/81.md#sym-81e5fd52ed39e86b6c5500187e9c86a6617c6b4b)
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L245) `void AddChatFlagState( WORD wChatFlag )` → [`AddChatFlagState`](../../../symbols/39.md#sym-397c7aab279e6f8662bf914d4d17194dd78775d5)
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L247) `void SetIgnoreState ( bool bIgnoreState )` → [`SetIgnoreState`](../../../symbols/c6.md#sym-c6b738bc0465532b0882f797a0b3a8d58c4589e6)
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L250) `int GetCHATTYPE()` → [`GetCHATTYPE`](../../../symbols/b9.md#sym-b917bf02ba876a604f37f45da28bfe0b5a10f80a)
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L251) `int GetDISPLAYTYPE()` → [`GetDISPLAYTYPE`](../../../symbols/e6.md#sym-e6d8d41b8862f55636ab5f614d0e538f260da9c4)
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L253) `void SetFreezeControl( bool bFreeze )` → [`SetFreezeControl`](../../../symbols/f5.md#sym-f506baa67f8755e3e77569d05e78ef7e5d84144e)
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L289) `VOID SetLifeTime( float fTime )` → [`SetLifeTime`](../../../symbols/58.md#sym-58bb726647333f09c7e61329d4caa46f240724d0)
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L290) `FLOAT GetLifeTime()` → [`GetLifeTime`](../../../symbols/6a.md#sym-6a5ba88313f23a4dc253ed0d63d14fcb5247ae58)

### IsEDIT_BEGIN — [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L193)

`bool IsEDIT_BEGIN ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L193) **call_expression** `m_pEditBox->IsBegin()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L193) **return_statement** `return m_pEditBox->IsBegin();`

### SetChatFlagState — [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L243)

`void SetChatFlagState( WORD wChatFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L243) **assignment_expression** `m_wDisplayState = wChatFlag`

### GetChatFlagState — [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L244)

`WORD GetChatFlagState()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L244) **return_statement** `return m_wDisplayState;`

### AddChatFlagState — [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L245)

`void AddChatFlagState( WORD wChatFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L245) **assignment_expression** `m_wDisplayState \|= wChatFlag`

### SetIgnoreState — [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L247)

`void SetIgnoreState ( bool bIgnoreState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L247) **assignment_expression** `m_bIgnoreState = bIgnoreState`

### GetCHATTYPE — [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L250)

`int GetCHATTYPE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L250) **return_statement** `return m_nCHATTYPE;`

### GetDISPLAYTYPE — [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L251)

`int GetDISPLAYTYPE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L251) **return_statement** `return m_wDISPLAYTYPE;`

### SetFreezeControl — [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L253)

`void SetFreezeControl( bool bFreeze )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L253) **assignment_expression** `m_bFREEZE = bFreeze`

### SetLifeTime — [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L289)

`VOID SetLifeTime( float fTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L289) **assignment_expression** `m_fLifeTime = fTime`

### GetLifeTime — [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L290)

`FLOAT GetLifeTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L290) **return_statement** `return m_fLifeTime;`

## Global, member initializer and inline expression evidence
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L10) **init_declarator** `CHAT_NO = 0x0000`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L11) **init_declarator** `CHAT_NORMAL = 0x0001`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L12) **init_declarator** `CHAT_PRIVATE = 0x0002`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L13) **init_declarator** `CHAT_PARTY = 0x0004`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L14) **init_declarator** `CHAT_GUILD = 0x0008`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L15) **init_declarator** `CHAT_TOALL = 0x0010`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L16) **init_declarator** `CHAT_ALLIANCE = 0x0020`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L17) **init_declarator** `CHAT_SYSTEM = 0x0100`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L18) **init_declarator** `CHAT_REGIONAL = 0x1000`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L19) **binary_expression** `CHAT_TOALL\|CHAT_SYSTEM`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L19) **binary_expression** `CHAT_TOALL\|CHAT_SYSTEM\|CHAT_NORMAL`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L19) **binary_expression** `CHAT_TOALL\|CHAT_SYSTEM\|CHAT_NORMAL\|CHAT_PRIVATE`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L19) **binary_expression** `CHAT_TOALL\|CHAT_SYSTEM\|CHAT_NORMAL\|CHAT_PRIVATE\|CHAT_PARTY`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L19) **binary_expression** `CHAT_TOALL\|CHAT_SYSTEM\|CHAT_NORMAL\|CHAT_PRIVATE\|CHAT_PARTY\|CHAT_GUILD`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L19) **binary_expression** `CHAT_TOALL\|CHAT_SYSTEM\|CHAT_NORMAL\|CHAT_PRIVATE\|CHAT_PARTY\|CHAT_GUILD\|CHAT_ALLIANCE`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L19) **binary_expression** `CHAT_TOALL\|CHAT_SYSTEM\|CHAT_NORMAL\|CHAT_PRIVATE\|CHAT_PARTY\|CHAT_GUILD\|CHAT_ALLIANCE\|CHAT_REGIONAL`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L19) **init_declarator** `CHAT_ALL = CHAT_TOALL\|CHAT_SYSTEM\|CHAT_NORMAL\|CHAT_PRIVATE\|CHAT_PARTY\|CHAT_GUILD\|CHAT_ALLIANCE\|CHAT_REGIONAL`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L44) **init_declarator** `UIMSG_MOUSEIN_RIGHTBODY = UIMSG_USER1`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L66) **binary_expression** `NO_ID + 1`

## Call-name cross-reference candidates
- [`IsBegin`](../../../symbols/a8.md#sym-a84e14cbb02a8fb8beb83487711b683054f084ef): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L193)

## Lexical fallback (review macro or parser coverage)
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L90) `OUT_OF_RANGE = -1,`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L94) `CUIControl* m_pEditBoxBack;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L95) `CUIEditBox* m_pEditBox;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L99) `CBasicTextBoxEx* m_pTextBox_ALL;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L100) `CBasicScrollBarEx* m_pScrollBar_ALL;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L102) `CBasicTextBoxEx* m_pTextBox_PARTY;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L103) `CBasicScrollBarEx* m_pScrollBar_PARTY;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L105) `CBasicTextBoxEx* m_pTextBox_CLUB;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L106) `CBasicScrollBarEx* m_pScrollBar_CLUB;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L108) `CBasicTextBoxEx* m_pTextBox_ALLIANCE;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L109) `CBasicScrollBarEx* m_pScrollBar_ALLIANCE;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L111) `CBasicTextBoxEx* m_pTextBox_PRIVATE;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L112) `CBasicScrollBarEx* m_pScrollBar_PRIVATE;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L114) `CBasicTextBoxEx* m_pTextBox_SYSTEM;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L115) `CBasicScrollBarEx* m_pScrollBar_SYSTEM;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L117) `CUIControl* m_pScrollBarDummy;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L119) `CBasicButton* m_pNativeButton;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L120) `CBasicButton* m_pEnglishButton;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L122) `CBasicTextButton* m_pChatTotalButton;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L123) `CBasicTextButton* m_pChatPrivateButton;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L124) `CBasicTextButton* m_pChatPartyButton;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L125) `CBasicTextButton* m_pChatClubButton;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L126) `CBasicTextButton* m_pChatAllianceButton;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L127) `CBasicTextButton* m_pChatSystemButton;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L130) `CBasicTextBoxEx* m_pTextBox_REGIONAL;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L131) `CBasicScrollBarEx* m_pScrollBar_REGIONAL;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L132) `CBasicTextButton* m_pChatRegionalButton;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L142) `void CreateSubControl ( CD3DFontPar* pFont );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L146) `void AddStringToNORMAL ( CString strTemp, D3DCOLOR dwColor, SITEMLINK* pItemLink );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L153) `void AddChat ( const CString& strName, const CString& strMsg, const WORD& wType, SITEMLINK* pItemLink );`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L156) `void AddStringToChatEx ( CString strTemp, WORD wType, SITEMLINK* pItemLink );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L159) `void AddStringToSystemMessage ( CString strTemp, D3DCOLOR dwColor, SITEMLINK* pItemLink );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L162) `void AddItemLink( SITEMCUSTOM* pItemCustom );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L169) `CBasicTextBoxEx* CreateTextBoxEx ( CD3DFontPar* pFont, UIGUID uID );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L170) `CBasicScrollBarEx* CreateScrollBarEx ( const int& nTotalLine, const int& nVisibleLine );`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L171) `CBasicTextButton* CreateTextButton ( char* szButton, UIGUID ControlID, char* szText );`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L184) `void BEGIN_NORMAL_CHAT ( const CString& strMessage = "<string>" );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L185) `void BEGIN_PRIVATE_CHAT ( const CString& strName = "<string>", const CString strMessage = "<string>" );`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L186) `void BEGIN_PARTY_CHAT ( const CString& strMessage = "<string>" );`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L187) `void BEGIN_TOALL_CHAT ( const CString& strMessage = "<string>" );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L188) `void BEGIN_GUILD_CHAT ( const CString& strMessage = "<string>" );`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L189) `void BEGIN_ALLIANCE_CHAT ( const CString& strMessage = "<string>" );`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L190) `void BEGIN_REGIONAL_CHAT ( const CString& strMessage = "<string>" );`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L196) `void EDIT_BEGIN ( const CString& strMessage = "<string>" );`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L205) `void UPDATE_CHAT_PAGE_TEXTBOX ( CBasicTextBoxEx* pTextBox, CBasicScrollBarEx* pScrollBar );`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L208) `void ADD_CHAT_PAGE_TEXTBOX ( const CString& strTemp, const D3DCOLOR& dwColor, CBasicTextBoxEx* pTextBox, CBasicScrollBarEx* pScrollBar,`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L209) `SITEMLINK* pItemLink );`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicChatRightBody.h#L325) `BOOL (_stdcall *m_pCheckString)(CString);`
