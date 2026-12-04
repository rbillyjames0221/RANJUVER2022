# RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h

Source: [RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h)

- Encoding: `utf-8-sig`; lines: 60
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L2) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L4) `GLPVPTyrannyData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLPVPTyrannyData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyData.h)

## Types, fields, declarations, enumerators and macros
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L6) **class_specifier** `CBasicTextBox`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L8) **declaration** `const DWORD UIMSG_PVPTYRANNY_TOWER_CAPTURE_LBDUP = UIMSG_USER1;`
- [L10–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L10-L60) **class_specifier** `CPVPTyrannyTowerCapture`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L15) **enumerator** `TOWER_STATUS_BOX1 = NO_ID + 1`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L16) **enumerator** `TOWER_STATUS_BOX2`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L21) **enumerator** `TOWER_STATUS_TYPES = TYRANNY_TOWER_SIZE+1`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L25) **declaration** `CPVPTyrannyTowerCapture ();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L26) **declaration** `virtual ~CPVPTyrannyTowerCapture ();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L29) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L30) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L33) **field_declaration** `void CheckMouseState();`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L34) **field_declaration** `void CreateSubControl ();`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L37) **field_declaration** `BOOL m_bCHECK_MOUSE_STATE;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L38) **field_declaration** `BOOL m_bFirstGap;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L39) **field_declaration** `D3DXVECTOR2 m_vGap;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L40) **field_declaration** `int m_nPosX;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L41) **field_declaration** `int m_nPosY;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L42) **field_declaration** `float m_fUpdateTime;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L45) **field_declaration** `CBasicTextBox* m_pTextTower0;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L46) **field_declaration** `CBasicTextBox* m_pTextTower1;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L47) **field_declaration** `CBasicTextBox* m_pTextTower2;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L49) **field_declaration** `CUIControl* m_pStatusTower0[TOWER_STATUS_TYPES];`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L50) **field_declaration** `CUIControl* m_pStatusTower1[TOWER_STATUS_TYPES];`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L51) **field_declaration** `CUIControl* m_pStatusTower2[TOWER_STATUS_TYPES];`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L53) **field_declaration** `CBasicTextBox* m_pTextStatus;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L54) **field_declaration** `CBasicTextBox* m_pTextTimer;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L55) **field_declaration** `CUIControl* m_pStatusWinner[TOWER_STATUS_TYPES];`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L58) **field_declaration** `void UpdateInfo();`

## Global, member initializer and inline expression evidence
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L8) **init_declarator** `UIMSG_PVPTYRANNY_TOWER_CAPTURE_LBDUP = UIMSG_USER1`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L15) **binary_expression** `NO_ID + 1`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L21) **binary_expression** `TYRANNY_TOWER_SIZE+1`

## Lexical fallback (review macro or parser coverage)
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L45) `CBasicTextBox* m_pTextTower0;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L46) `CBasicTextBox* m_pTextTower1;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L47) `CBasicTextBox* m_pTextTower2;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L49) `CUIControl* m_pStatusTower0[TOWER_STATUS_TYPES];`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L50) `CUIControl* m_pStatusTower1[TOWER_STATUS_TYPES];`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L51) `CUIControl* m_pStatusTower2[TOWER_STATUS_TYPES];`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L53) `CBasicTextBox* m_pTextStatus;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L54) `CBasicTextBox* m_pTextTimer;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PVPTyrannyTowerCapture.h#L55) `CUIControl* m_pStatusWinner[TOWER_STATUS_TYPES];`
