# RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h

Source: [RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h)

- Encoding: `cp949`; lines: 38
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L2) `UIWindowEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L5) **class_specifier** `CGarbageInventoryPage`
- [L10–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L10-L38) **class_specifier** `CGarbageInventoryWindow`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L15) **enumerator** `GARBAGEINVENTORY_MONEY_BUTTON = ET_CONTROL_NEXT`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L16) **enumerator** `GARBAGEINVENTORY_PAGE`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L20) **field_declaration** `CGarbageInventoryPage* m_pPage;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L21) **field_declaration** `CBasicTextBox* m_pMoneyTextBox;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L22) **field_declaration** `INT m_nONE_VIEW_SLOT;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L25) **declaration** `CGarbageInventoryWindow();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L26) **declaration** `virtual ~CGarbageInventoryWindow();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L29) **field_declaration** `VOID CreateSubControl();`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L32) **field_declaration** `virtual VOID Update( INT x, INT y, BYTE LB, BYTE MB, BYTE RB, INT nScroll, FLOAT fElapsedTime, BOOL bFirstControl );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L33) **field_declaration** `virtual VOID TranslateUIMessage( UIGUID ControlID, DWORD dwMsg );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L34) **field_declaration** `virtual HRESULT RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L37) **field_declaration** `VOID SetOneViewSlot( const INT& nONE_VIEW_SLOT );`

## Lexical fallback (review macro or parser coverage)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L15) `GARBAGEINVENTORY_MONEY_BUTTON = ET_CONTROL_NEXT,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L20) `CGarbageInventoryPage* m_pPage;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GarbageInventoryWindow.h#L21) `CBasicTextBox* m_pMoneyTextBox;`
