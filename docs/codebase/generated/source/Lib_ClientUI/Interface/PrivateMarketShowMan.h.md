# RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h

Source: [RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h)

- Encoding: `cp949`; lines: 58
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L2) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L4) `GLCrowRenList.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowRenList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowRenList.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L5) `CMemPool.h` — basename-candidate: [RanSource/Lib_Engine/Common/CMemPool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CMemPool.h)

## Types, fields, declarations, enumerators and macros
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L9) **declaration** `const DWORD UIMSG_MOUSEIN_MARKET_ADVERTISE_LBDNUP = UIMSG_USER5;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L12) **class_specifier** `CPrivateMarketShow`
- [L13–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L13-L58) **class_specifier** `CPrivateMarketShowMan`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L18) **enumerator** `BASE_CONTROLID = NO_ID + 1`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L19) **enumerator** `BASE_CONTROLID_END = BASE_CONTROLID + 5000`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L23) **type_definition** `typedef std::map<DWORD,CPrivateMarketShow*> PRIVATE_MARKET_SHOW_MAP;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L24) **type_definition** `typedef PRIVATE_MARKET_SHOW_MAP::iterator PRIVATE_MARKET_SHOW_MAP_ITER;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L26) **type_definition** `typedef CMemPool<CPrivateMarketShow> PRIVATE_MARKET_POOL;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L29) **declaration** `CPrivateMarketShowMan ();`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L30) **declaration** `virtual ~CPrivateMarketShowMan ();`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L33) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L34) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L35) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L36) **field_declaration** `virtual void RemoveAll();`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L39) **field_declaration** `void ADD_MARKET ( const CROWREN &sDISP );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L40) **field_declaration** `void DEL_MARKET ( DWORD dwGaeaID );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L41) **field_declaration** `void UPDATE_MARKET ( const CROWREN &sDISP );`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L43) **field_declaration** `void UPDATE_MARKET_POS ( CPrivateMarketShow* pVarTextBox, const CROWREN& sDISP );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L44) **field_declaration** `bool IS_VISIBLE_NAME ( const CROWREN& sDISP, D3DXVECTOR3 & vScreen );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L46) **field_declaration** `CPrivateMarketShow* MAKE_PRIVATEMARKET();`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L49) **field_declaration** `bool DeleteControl ( UIGUID ControlID, int refactoring );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L52) **field_declaration** `UIGUID m_CONTROL_NEWID;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L53) **field_declaration** `bool m_bFIRST_TOUCH;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L55) **field_declaration** `PRIVATE_MARKET_SHOW_MAP m_mapPrivateMarketShow;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L56) **field_declaration** `PRIVATE_MARKET_POOL m_PrivateMarketPool;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L57) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`

## Global, member initializer and inline expression evidence
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L9) **init_declarator** `UIMSG_MOUSEIN_MARKET_ADVERTISE_LBDNUP = UIMSG_USER5`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L18) **binary_expression** `NO_ID + 1`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L19) **binary_expression** `BASE_CONTROLID + 5000`

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L23) `typedef std::map<DWORD,CPrivateMarketShow*> PRIVATE_MARKET_SHOW_MAP;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L43) `void UPDATE_MARKET_POS ( CPrivateMarketShow* pVarTextBox, const CROWREN& sDISP );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/PrivateMarketShowMan.h#L46) `CPrivateMarketShow* MAKE_PRIVATEMARKET();`
