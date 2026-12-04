# RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h

Source: [RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h)

- Encoding: `utf-8-sig`; lines: 85
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L10) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

## Types, fields, declarations, enumerators and macros
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L13) **class_specifier** `CBasicTextBox`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L14) **class_specifier** `CBasicScrollBarEx`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L15) **class_specifier** `CBasicTextButton`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L16) **class_specifier** `CItemSlot`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L18) **declaration** `const DWORD UIMSG_INFO_PROG_BUTTON_GIVEUP = UIMSG_USER4;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L19) **declaration** `const DWORD UIMSG_INFO_PROG_BUTTON_COMPLETE = UIMSG_USER5;`
- [L21–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L21-L85) **class_specifier** `CModernQuestInfoProg`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L28) **enumerator** `MODERN_QUEST_WINDOW_PROG_INFO_DESC_SCROLL = NO_ID + 1`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L29) **enumerator** `MODERN_QUEST_WINDOW_PROG_INFO_DETAIL_SCROLL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L30) **enumerator** `MODERN_QUEST_WINDOW_PROG_INFO_STEP_SCROLL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L31) **enumerator** `MODERN_QUEST_WINDOW_PROG_INFO_QUEST_ITEM_SLOT`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L33) **enumerator** `MODERN_QUEST_WINDOW_PROG_INFO_REWARD_SCROLL`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L34) **enumerator** `MODERN_QUEST_WINDOW_PROG_INFO_REWARD_ITEM_SLOT`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L36) **enumerator** `MODERN_QUEST_WINDOW_PROG_BUTTON_GIVEUP`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L37) **enumerator** `MODERN_QUEST_WINDOW_PROG_BUTTON_COMPLETE`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L42) **declaration** `CModernQuestInfoProg ();`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L43) **declaration** `virtual ~CModernQuestInfoProg ();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L46) **field_declaration** `void CreateSubControl ();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L49) **field_declaration** `CBasicTextBox* m_pTextTitle;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L51) **field_declaration** `CBasicTextBox* m_pTextDescTitle;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L52) **field_declaration** `CBasicTextBox* m_pTextDescInfo;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L53) **field_declaration** `CBasicScrollBarEx* m_pScrollDesc;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L55) **field_declaration** `CBasicTextBox* m_pTextDetailTitle;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L56) **field_declaration** `CBasicTextBox* m_pTextDetailInfo;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L57) **field_declaration** `CBasicScrollBarEx* m_pScrollDetail;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L59) **field_declaration** `CBasicTextBox* m_pTextStepInfo;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L60) **field_declaration** `CBasicScrollBarEx* m_pScrollStep;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L63) **field_declaration** `CBasicTextBox* m_pTextQuestItemTitle;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L64) **field_declaration** `CItemSlot* m_pItemSlotQuestItem;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L66) **field_declaration** `CBasicTextBox* m_pTextRewardTitle;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L67) **field_declaration** `CBasicTextBox* m_pTextRewardInfo;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L68) **field_declaration** `CBasicScrollBarEx* m_pScrollReward;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L69) **field_declaration** `CItemSlot* m_pItemSlotReward;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L71) **field_declaration** `CBasicTextButton* m_pButtonGiveUp;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L72) **field_declaration** `CBasicTextButton* m_pButtonComplete;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L75) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L76) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L77) **field_declaration** `virtual void SetVisibleSingle ( BOOL bVisible );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L80) **field_declaration** `DWORD m_dwQuestID;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L82) **field_declaration** `void DataReset();`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L83) **field_declaration** `void DataSet( DWORD dwQuestID );`

## Function list
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L81) `DWORD GetQuestID()` → [`GetQuestID`](../../../symbols/d2.md#sym-d2d36dbacea7a1abd76bea904f7227d133df71f0)

### GetQuestID — [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L81)

`DWORD GetQuestID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L81) **return_statement** `return m_dwQuestID;`

## Global, member initializer and inline expression evidence
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L18) **init_declarator** `UIMSG_INFO_PROG_BUTTON_GIVEUP = UIMSG_USER4`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L19) **init_declarator** `UIMSG_INFO_PROG_BUTTON_COMPLETE = UIMSG_USER5`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L28) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L49) `CBasicTextBox* m_pTextTitle;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L51) `CBasicTextBox* m_pTextDescTitle;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L52) `CBasicTextBox* m_pTextDescInfo;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L53) `CBasicScrollBarEx* m_pScrollDesc;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L55) `CBasicTextBox* m_pTextDetailTitle;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L56) `CBasicTextBox* m_pTextDetailInfo;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L57) `CBasicScrollBarEx* m_pScrollDetail;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L59) `CBasicTextBox* m_pTextStepInfo;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L60) `CBasicScrollBarEx* m_pScrollStep;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L63) `CBasicTextBox* m_pTextQuestItemTitle;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L64) `CItemSlot* m_pItemSlotQuestItem;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L66) `CBasicTextBox* m_pTextRewardTitle;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L67) `CBasicTextBox* m_pTextRewardInfo;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L68) `CBasicScrollBarEx* m_pScrollReward;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L69) `CItemSlot* m_pItemSlotReward;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L71) `CBasicTextButton* m_pButtonGiveUp;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModernQuestInfoProg.h#L72) `CBasicTextButton* m_pButtonComplete;`
