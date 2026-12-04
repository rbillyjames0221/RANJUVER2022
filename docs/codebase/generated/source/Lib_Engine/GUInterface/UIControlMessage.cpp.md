# RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp

Source: [RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp)

- Encoding: `utf-8-sig`; lines: 121
- Parsed function definitions: 20; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L2) `UIControlMessage.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/UIControlMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L6) `#endif`

## Function list
- [L8–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L8-L14) `DWORD MAKE_UIMSG ( WORD HIGHMSG, WORD LOWMSG )` → [`MAKE_UIMSG`](../../../symbols/5a.md#sym-5a4523d503512f90696f30bb411f5830d2ed3e30)
- [L16–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L16-L24) `DWORD MAKE_UIMSG ( BYTE HIGHMSG1, BYTE HIGHMSG2, BYTE LOWMSG1, BYTE LOWMSG2 )` → [`MAKE_UIMSG`](../../../symbols/5a.md#sym-5a4523d503512f90696f30bb411f5830d2ed3e30)
- [L26–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L26-L30) `BOOL CHECK_LB_DOWN_LIKE ( DWORD dwMsg )` → [`CHECK_LB_DOWN_LIKE`](../../../symbols/d3.md#sym-d3f20c27606c71ad65ce2576968067d41e76c4ee)
- [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L32-L36) `BOOL CHECK_LB_UP_LIKE ( DWORD dwMsg )` → [`CHECK_LB_UP_LIKE`](../../../symbols/70.md#sym-70b06af62ae505e6b25360569dabdcf3fb697a22)
- [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L38-L42) `BOOL CHECK_MB_DOWN_LIKE ( DWORD dwMsg )` → [`CHECK_MB_DOWN_LIKE`](../../../symbols/71.md#sym-71b2157e7270e33184d0792b0b81dc2549dae635)
- [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L44-L48) `BOOL CHECK_MB_UP_LIKE ( DWORD dwMsg )` → [`CHECK_MB_UP_LIKE`](../../../symbols/c4.md#sym-c4ae9d72f0d583435ac4bf47adc79c9addf163e8)
- [L50–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L50-L54) `BOOL CHECK_RB_DOWN_LIKE ( DWORD dwMsg )` → [`CHECK_RB_DOWN_LIKE`](../../../symbols/17.md#sym-17334b0b41b8da64ffb224162df7abe6f4123cb1)
- [L56–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L56-L60) `BOOL CHECK_RB_UP_LIKE ( DWORD dwMsg )` → [`CHECK_RB_UP_LIKE`](../../../symbols/87.md#sym-87bde28d5ccce6c04c97551409ffacca6c0310da)
- [L62–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L62-L65) `BOOL CHECK_MOUSE_IN ( DWORD dwMsg )` → [`CHECK_MOUSE_IN`](../../../symbols/98.md#sym-982dac5f4ade0db0f5b81298dfcf647eee5e560c)
- [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L67-L70) `BOOL CHECK_MODAL_ON ( DWORD dwMsg )` → [`CHECK_MODAL_ON`](../../../symbols/28.md#sym-2812f9a6fc6b295cdb1be524a5d6bdc23796b0bb)
- [L72–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L72-L75) `BOOL CHECK_FOCUSED ( DWORD dwMsg )` → [`CHECK_FOCUSED`](../../../symbols/22.md#sym-227132c03f7e18c5e5a41d8dd466d52d701bcb19)
- [L77–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L77-L80) `BOOL CHECK_KEYFOCUSED ( DWORD dwMsg )` → [`CHECK_KEYFOCUSED`](../../../symbols/04.md#sym-0445161c6d32d5ec757c420b7d64ae506705cc4f)
- [L82–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L82-L85) `BOOL CHECK_MOUSEIN_LBUPLIKE ( DWORD dwMsg )` → [`CHECK_MOUSEIN_LBUPLIKE`](../../../symbols/e6.md#sym-e6cb7dc7496b42f7e0130de473aa504532880837)
- [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L87-L90) `BOOL CHECK_MOUSE_IN_LBDOWNLIKE ( DWORD dwMsg )` → [`CHECK_MOUSE_IN_LBDOWNLIKE`](../../../symbols/ce.md#sym-ce633acd85e9938cedeb54f1fdd49832f9d806e3)
- [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L92-L95) `BOOL CHECK_MOUSEIN_MBUPLIKE ( DWORD dwMsg )` → [`CHECK_MOUSEIN_MBUPLIKE`](../../../symbols/d5.md#sym-d5f7664deedeb34fe8b641fb703db4e41cbd0f2b)
- [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L97-L100) `BOOL CHECK_MOUSE_IN_MBDOWNLIKE ( DWORD dwMsg )` → [`CHECK_MOUSE_IN_MBDOWNLIKE`](../../../symbols/f0.md#sym-f0b13f264177504b0692d504e29be5ad84f13bb8)
- [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L102-L105) `BOOL CHECK_MOUSEIN_RBUPLIKE ( DWORD dwMsg )` → [`CHECK_MOUSEIN_RBUPLIKE`](../../../symbols/f2.md#sym-f2f060df7dc13da71441ae103ad4f813d05b67d6)
- [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L107-L110) `BOOL CHECK_MOUSE_IN_RBDOWNLIKE ( DWORD dwMsg )` → [`CHECK_MOUSE_IN_RBDOWNLIKE`](../../../symbols/9b.md#sym-9b5935ccdb154143b1aa2afd65ab518e5ac607c3)
- [L112–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L112-L115) `BOOL CHECK_TOPARENT ( DWORD dwMsg )` → [`CHECK_TOPARENT`](../../../symbols/b9.md#sym-b9e8d17aac1a78f9d4525fa3f2eb90a95f796afb)
- [L117–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L117-L121) `DWORD CUT_LOW24BIT ( DWORD dwMsg )` → [`CUT_LOW24BIT`](../../../symbols/e2.md#sym-e257ea05c279fc513c97af1f2384e236757ebcf7)

### MAKE_UIMSG — [L8–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L8-L14)

`DWORD MAKE_UIMSG ( WORD HIGHMSG, WORD LOWMSG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L10) **binary_expression** `((HIGHMSG) & USHRT_MAX) << BIT_16`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L10) **binary_expression** `(HIGHMSG) & USHRT_MAX`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L10) **init_declarator** `HighMsg= ((HIGHMSG) & USHRT_MAX) << BIT_16`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L11) **binary_expression** `(LOWMSG) & USHRT_MAX`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L11) **init_declarator** `LowMsg = ((LOWMSG) & USHRT_MAX)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L13) **binary_expression** `HighMsg \| LowMsg`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L13) **call_expression** `DWORD(HighMsg \| LowMsg)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L13) **return_statement** `return DWORD(HighMsg \| LowMsg);`

### MAKE_UIMSG — [L16–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L16-L24)

`DWORD MAKE_UIMSG ( BYTE HIGHMSG1, BYTE HIGHMSG2, BYTE LOWMSG1, BYTE LOWMSG2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L18) **binary_expression** `((HIGHMSG1) & UCHAR_MAX) << BIT_24`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L18) **binary_expression** `(HIGHMSG1) & UCHAR_MAX`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L18) **init_declarator** `HighMsg1 = ((HIGHMSG1) & UCHAR_MAX) << BIT_24`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L19) **binary_expression** `((HIGHMSG2) & UCHAR_MAX) << BIT_16`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L19) **binary_expression** `(HIGHMSG2) & UCHAR_MAX`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L19) **init_declarator** `HighMsg2 = ((HIGHMSG2) & UCHAR_MAX) << BIT_16`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L20) **binary_expression** `((LOWMSG1) & UCHAR_MAX) << BIT_8`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L20) **binary_expression** `(LOWMSG1) & UCHAR_MAX`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L20) **init_declarator** `LowMsg1 = ((LOWMSG1) & UCHAR_MAX) << BIT_8`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L21) **binary_expression** `(LOWMSG2) & UCHAR_MAX`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L21) **init_declarator** `LowMsg2 = ((LOWMSG2) & UCHAR_MAX)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L23) **binary_expression** `HighMsg1 \| HighMsg2`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L23) **binary_expression** `HighMsg1 \| HighMsg2 \| LowMsg1`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L23) **binary_expression** `HighMsg1 \| HighMsg2 \| LowMsg1 \| LowMsg2`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L23) **call_expression** `DWORD(HighMsg1 \| HighMsg2 \| LowMsg1 \| LowMsg2)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L23) **return_statement** `return DWORD(HighMsg1 \| HighMsg2 \| LowMsg1 \| LowMsg2);`

### CHECK_LB_DOWN_LIKE — [L26–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L26-L30)

`BOOL CHECK_LB_DOWN_LIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L28) **binary_expression** `UIMSG_LB_DOWN \| UIMSG_LB_PRESEED`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L28) **init_declarator** `dwDownedMsg = UIMSG_LB_DOWN \| UIMSG_LB_PRESEED`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L29) **binary_expression** `dwMsg & dwDownedMsg`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L29) **conditional_expression** `(dwMsg & dwDownedMsg)?TRUE:FALSE`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L29) **return_statement** `return (dwMsg & dwDownedMsg)?TRUE:FALSE;`

### CHECK_LB_UP_LIKE — [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L32-L36)

`BOOL CHECK_LB_UP_LIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L34) **binary_expression** `UIMSG_LB_UP \| UIMSG_LB_DUP`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L34) **init_declarator** `dwUpMsg = UIMSG_LB_UP \| UIMSG_LB_DUP`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L35) **binary_expression** `dwMsg & dwUpMsg`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L35) **conditional_expression** `(dwMsg & dwUpMsg)?TRUE:FALSE`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L35) **return_statement** `return (dwMsg & dwUpMsg)?TRUE:FALSE;`

### CHECK_MB_DOWN_LIKE — [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L38-L42)

`BOOL CHECK_MB_DOWN_LIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L40) **binary_expression** `UIMSG_MB_DOWN \| UIMSG_MB_PRESSED`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L40) **binary_expression** `UIMSG_MB_DOWN \| UIMSG_MB_PRESSED \| UIMSG_MB_DRAG`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L40) **init_declarator** `dwDownedMsg = UIMSG_MB_DOWN \| UIMSG_MB_PRESSED \| UIMSG_MB_DRAG`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L41) **binary_expression** `dwMsg & dwDownedMsg`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L41) **conditional_expression** `(dwMsg & dwDownedMsg)?TRUE:FALSE`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L41) **return_statement** `return (dwMsg & dwDownedMsg)?TRUE:FALSE;`

### CHECK_MB_UP_LIKE — [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L44-L48)

`BOOL CHECK_MB_UP_LIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L46) **binary_expression** `UIMSG_MB_UP \| UIMSG_MB_DUP`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L46) **init_declarator** `dwUpMsg = UIMSG_MB_UP \| UIMSG_MB_DUP`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L47) **binary_expression** `dwMsg & dwUpMsg`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L47) **conditional_expression** `(dwMsg & dwUpMsg)?TRUE:FALSE`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L47) **return_statement** `return (dwMsg & dwUpMsg)?TRUE:FALSE;`

### CHECK_RB_DOWN_LIKE — [L50–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L50-L54)

`BOOL CHECK_RB_DOWN_LIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L52) **binary_expression** `UIMSG_RB_DOWN \| UIMSG_RB_PRESSED`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L52) **binary_expression** `UIMSG_RB_DOWN \| UIMSG_RB_PRESSED \| UIMSG_RB_DRAG`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L52) **init_declarator** `dwDownedMsg = UIMSG_RB_DOWN \| UIMSG_RB_PRESSED \| UIMSG_RB_DRAG`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L53) **binary_expression** `dwMsg & dwDownedMsg`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L53) **conditional_expression** `(dwMsg & dwDownedMsg)?TRUE:FALSE`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L53) **return_statement** `return (dwMsg & dwDownedMsg)?TRUE:FALSE;`

### CHECK_RB_UP_LIKE — [L56–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L56-L60)

`BOOL CHECK_RB_UP_LIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L58) **binary_expression** `UIMSG_RB_UP \| UIMSG_RB_DUP`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L58) **init_declarator** `dwUpMsg = UIMSG_RB_UP \| UIMSG_RB_DUP`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L59) **binary_expression** `dwMsg & dwUpMsg`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L59) **conditional_expression** `(dwMsg & dwUpMsg)?TRUE:FALSE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L59) **return_statement** `return (dwMsg & dwUpMsg)?TRUE:FALSE;`

### CHECK_MOUSE_IN — [L62–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L62-L65)

`BOOL CHECK_MOUSE_IN ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L64) **binary_expression** `dwMsg & UIMSG_MOUSEIN`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L64) **conditional_expression** `(dwMsg & UIMSG_MOUSEIN)?TRUE:FALSE`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L64) **return_statement** `return (dwMsg & UIMSG_MOUSEIN)?TRUE:FALSE;`

### CHECK_MODAL_ON — [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L67-L70)

`BOOL CHECK_MODAL_ON ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L69) **binary_expression** `dwMsg & UIMSG_MODAL_ON`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L69) **conditional_expression** `(dwMsg & UIMSG_MODAL_ON)?TRUE:FALSE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L69) **return_statement** `return (dwMsg & UIMSG_MODAL_ON)?TRUE:FALSE;`

### CHECK_FOCUSED — [L72–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L72-L75)

`BOOL CHECK_FOCUSED ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L74) **binary_expression** `dwMsg & UIMSG_FOCUSED`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L74) **conditional_expression** `(dwMsg & UIMSG_FOCUSED)?TRUE:FALSE`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L74) **return_statement** `return (dwMsg & UIMSG_FOCUSED)?TRUE:FALSE;`

### CHECK_KEYFOCUSED — [L77–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L77-L80)

`BOOL CHECK_KEYFOCUSED ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L79) **binary_expression** `dwMsg & UIMSG_KEY_FOCUSED`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L79) **conditional_expression** `(dwMsg & UIMSG_KEY_FOCUSED)?TRUE:FALSE`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L79) **return_statement** `return (dwMsg & UIMSG_KEY_FOCUSED)?TRUE:FALSE;`

### CHECK_MOUSEIN_LBUPLIKE — [L82–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L82-L85)

`BOOL CHECK_MOUSEIN_LBUPLIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L84) **binary_expression** `CHECK_MOUSE_IN ( dwMsg ) && CHECK_LB_UP_LIKE ( dwMsg )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L84) **call_expression** `CHECK_LB_UP_LIKE ( dwMsg )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L84) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L84) **return_statement** `return (CHECK_MOUSE_IN ( dwMsg ) && CHECK_LB_UP_LIKE ( dwMsg ));`

### CHECK_MOUSE_IN_LBDOWNLIKE — [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L87-L90)

`BOOL CHECK_MOUSE_IN_LBDOWNLIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L89) **binary_expression** `CHECK_MOUSE_IN ( dwMsg ) && CHECK_LB_DOWN_LIKE ( dwMsg )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L89) **call_expression** `CHECK_LB_DOWN_LIKE ( dwMsg )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L89) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L89) **return_statement** `return (CHECK_MOUSE_IN ( dwMsg ) && CHECK_LB_DOWN_LIKE ( dwMsg ));`

### CHECK_MOUSEIN_MBUPLIKE — [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L92-L95)

`BOOL CHECK_MOUSEIN_MBUPLIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L94) **binary_expression** `CHECK_MOUSE_IN ( dwMsg ) && CHECK_MB_UP_LIKE ( dwMsg )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L94) **call_expression** `CHECK_MB_UP_LIKE ( dwMsg )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L94) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L94) **return_statement** `return (CHECK_MOUSE_IN ( dwMsg ) && CHECK_MB_UP_LIKE ( dwMsg ));`

### CHECK_MOUSE_IN_MBDOWNLIKE — [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L97-L100)

`BOOL CHECK_MOUSE_IN_MBDOWNLIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L99) **binary_expression** `CHECK_MOUSE_IN ( dwMsg ) && CHECK_MB_DOWN_LIKE ( dwMsg )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L99) **call_expression** `CHECK_MB_DOWN_LIKE ( dwMsg )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L99) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L99) **return_statement** `return (CHECK_MOUSE_IN ( dwMsg ) && CHECK_MB_DOWN_LIKE ( dwMsg ));`

### CHECK_MOUSEIN_RBUPLIKE — [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L102-L105)

`BOOL CHECK_MOUSEIN_RBUPLIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L104) **binary_expression** `CHECK_MOUSE_IN ( dwMsg ) && CHECK_RB_UP_LIKE ( dwMsg )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L104) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L104) **call_expression** `CHECK_RB_UP_LIKE ( dwMsg )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L104) **return_statement** `return (CHECK_MOUSE_IN ( dwMsg ) && CHECK_RB_UP_LIKE ( dwMsg ));`

### CHECK_MOUSE_IN_RBDOWNLIKE — [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L107-L110)

`BOOL CHECK_MOUSE_IN_RBDOWNLIKE ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L109) **binary_expression** `CHECK_MOUSE_IN ( dwMsg ) && CHECK_RB_DOWN_LIKE ( dwMsg )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L109) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L109) **call_expression** `CHECK_RB_DOWN_LIKE ( dwMsg )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L109) **return_statement** `return (CHECK_MOUSE_IN ( dwMsg ) && CHECK_RB_DOWN_LIKE ( dwMsg ));`

### CHECK_TOPARENT — [L112–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L112-L115)

`BOOL CHECK_TOPARENT ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L114) **binary_expression** `dwMsg & UIMSG_TOTOPPARENT`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L114) **conditional_expression** `( dwMsg & UIMSG_TOTOPPARENT ) ? TRUE : FALSE`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L114) **return_statement** `return ( dwMsg & UIMSG_TOTOPPARENT ) ? TRUE : FALSE;`

### CUT_LOW24BIT — [L117–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L117-L121)

`DWORD CUT_LOW24BIT ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L119) **call_expression** `MAKE_UIMSG ( 0xFF, 0x80, 0x00, 0x01 )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L119) **init_declarator** `dwHIGH8BIT = MAKE_UIMSG ( 0xFF, 0x80, 0x00, 0x01 )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L120) **binary_expression** `dwHIGH8BIT & dwMsg`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L120) **return_statement** `return dwHIGH8BIT & dwMsg;`

## Call-name cross-reference candidates
- [`CHECK_LB_DOWN_LIKE`](../../../symbols/d3.md#sym-d3f20c27606c71ad65ce2576968067d41e76c4ee): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L89)
- [`CHECK_LB_UP_LIKE`](../../../symbols/70.md#sym-70b06af62ae505e6b25360569dabdcf3fb697a22): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L84)
- [`CHECK_MB_DOWN_LIKE`](../../../symbols/71.md#sym-71b2157e7270e33184d0792b0b81dc2549dae635): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L99)
- [`CHECK_MB_UP_LIKE`](../../../symbols/c4.md#sym-c4ae9d72f0d583435ac4bf47adc79c9addf163e8): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L94)
- [`CHECK_MOUSE_IN`](../../../symbols/98.md#sym-982dac5f4ade0db0f5b81298dfcf647eee5e560c): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L84), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L89), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L94), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L99), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L104), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L109)
- [`CHECK_RB_DOWN_LIKE`](../../../symbols/17.md#sym-17334b0b41b8da64ffb224162df7abe6f4123cb1): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L109)
- [`CHECK_RB_UP_LIKE`](../../../symbols/87.md#sym-87bde28d5ccce6c04c97551409ffacca6c0310da): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L104)
- [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L13), [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L23)
- [`MAKE_UIMSG`](../../../symbols/5a.md#sym-5a4523d503512f90696f30bb411f5830d2ed3e30): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp#L119)
