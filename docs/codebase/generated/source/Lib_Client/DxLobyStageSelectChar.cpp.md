# RanSource/Lib_Client/DxLobyStageSelectChar.cpp

Source: [RanSource/Lib_Client/DxLobyStageSelectChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp)

- Encoding: `cp949`; lines: 212
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L1) `StdAfx.h` — relative-casefold: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L2) `./DxLobyStage.h` — relative-exact: [RanSource/Lib_Client/DxLobyStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L3) `DxGlobalStage.h` — relative-exact: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L5) `../Lib_Engine/DxCommon/DxInputDevice.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L10) `#endif`

## Function list
- [L12–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L12-L55) `void DxLobyStage::DelChar ( int nCharID )` → [`DelChar`](../../symbols/ab.md#sym-ab21f958c0eface17036d644a90b5904d6ce6368)
- [L57–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L57-L66) `BOOL DxLobyStage::ShiftRightChar()` → [`ShiftRightChar`](../../symbols/94.md#sym-9434bdf874508a823911b5c4d5d8f1012f23650d)
- [L68–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L68-L77) `BOOL DxLobyStage::ShiftLeftChar()` → [`ShiftLeftChar`](../../symbols/f2.md#sym-f2331da3e323ac5c6e98f2f69a87500ee09f3289)
- [L79–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L79-L88) `void DxLobyStage::ShiftCharInfo()` → [`ShiftCharInfo`](../../symbols/a5.md#sym-a522f7fe92c2cbf31e51f2714275a25954c6c50b)
- [L90–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L90-L140) `void DxLobyStage::ShiftChar( float fElapsedTime )` → [`ShiftChar`](../../symbols/3e.md#sym-3e2af0b67b2ccc1a496f541ef5085e3dc83b6bc0)
- [L142–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L142-L212) `void DxLobyStage::SelectChar( DWORD dwCharID )` → [`SelectChar`](../../symbols/c4.md#sym-c48197076b270c6e375c0da6574a126667ed39f9)

### DxLobyStage::DelChar — [L12–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L12-L55)

`void DxLobyStage::DelChar ( int nCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L15) **init_declarator** `nIndex = -1`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L16) **binary_expression** `i<m_nChaSNum`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L16) **for_statement** `for ( int i=0; i<m_nChaSNum; i++ )`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L16) **init_declarator** `i=0`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L16) **update_expression** `i++`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L18) **assignment_expression** `nIndex = i`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L18) **binary_expression** `m_nChaIDs[i]== nCharID`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L18) **if_statement** `if ( m_nChaIDs[i]== nCharID )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L20) **binary_expression** `nIndex == -1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L20) **if_statement** `if ( nIndex == -1 )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L20) **return_statement** `return;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L23) **assignment_expression** `m_dwCharSelect = MAX_SELECTCHAR`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L26) **binary_expression** `i<m_nChaSNum`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L26) **binary_expression** `nIndex+1`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L26) **for_statement** `for (int i=nIndex+1; i<m_nChaSNum; i++ )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L26) **init_declarator** `i=nIndex+1`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L26) **update_expression** `i++`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L28) **assignment_expression** `m_nChaIDs[i-1] = m_nChaIDs[i]`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L28) **binary_expression** `i-1`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L29) **assignment_expression** `m_CharInfo[i-1] = m_CharInfo[i]`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L29) **binary_expression** `i-1`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L31) **update_expression** `m_nChaSNum--`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L34) **binary_expression** `i<MAX_SELECTCHAR`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L34) **for_statement** `for( int i=0; i<MAX_SELECTCHAR; i++ )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L34) **init_declarator** `i=0`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L34) **update_expression** `i++`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L36) **call_expression** `m_CharSham[i].ResetCharInfo ()`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L37) **call_expression** `m_CharSham[i].SetSelect ( FALSE )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L39) **call_expression** `InitRenderSkip()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L42) **binary_expression** `m_nCharStart >= m_nChaSNum`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L42) **if_statement** `if( m_nCharStart >= m_nChaSNum )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L44) **call_expression** `ShiftLBDown()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L45) **return_statement** `return;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L48) **binary_expression** `i<m_nChaSNum`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L48) **for_statement** `for( int i=m_nCharStart, j=0; i<m_nChaSNum; i++, j++ )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L48) **init_declarator** `i=m_nCharStart`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L48) **init_declarator** `j=0`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L48) **update_expression** `i++`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L48) **update_expression** `j++`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L50) **binary_expression** `j >= MAX_SELECTCHAR`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L50) **if_statement** `if( j >= MAX_SELECTCHAR )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L51) **break_statement** `break;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L53) **call_expression** `m_CharSham[j].SetCharInfo( m_CharInfo[i], FALSE )`

### DxLobyStage::ShiftRightChar — [L57–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L57-L66)

`BOOL DxLobyStage::ShiftRightChar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L59) **binary_expression** `(m_nCharStart+MAX_SELECTCHAR) < m_nChaSNum`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L59) **binary_expression** `m_nCharStart+MAX_SELECTCHAR`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L59) **if_statement** `if( (m_nCharStart+MAX_SELECTCHAR) < m_nChaSNum )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L61) **assignment_expression** `m_nCharStart += MAX_SELECTCHAR`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L62) **return_statement** `return TRUE;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L65) **return_statement** `return FALSE;`

### DxLobyStage::ShiftLeftChar — [L68–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L68-L77)

`BOOL DxLobyStage::ShiftLeftChar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L70) **binary_expression** `(m_nCharStart-MAX_SELECTCHAR) >= 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L70) **binary_expression** `m_nCharStart-MAX_SELECTCHAR`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L70) **if_statement** `if( (m_nCharStart-MAX_SELECTCHAR) >= 0 )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L72) **assignment_expression** `m_nCharStart -= MAX_SELECTCHAR`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L73) **return_statement** `return TRUE;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L76) **return_statement** `return FALSE;`

### DxLobyStage::ShiftCharInfo — [L79–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L79-L88)

`void DxLobyStage::ShiftCharInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L81) **binary_expression** `i<m_nChaSNum`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L81) **for_statement** `for ( int i=m_nCharStart, j=0; i<m_nChaSNum; i++, j++ )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L81) **init_declarator** `i=m_nCharStart`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L81) **init_declarator** `j=0`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L81) **update_expression** `i++`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L81) **update_expression** `j++`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L83) **binary_expression** `j >= MAX_SELECTCHAR`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L83) **if_statement** `if( j >= MAX_SELECTCHAR )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L84) **break_statement** `break;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L86) **call_expression** `m_CharSham[j].SetCharInfo( m_CharInfo[i], FALSE )`

### DxLobyStage::ShiftChar — [L90–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L90-L140)

`void DxLobyStage::ShiftChar( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L92) **call_expression** `DxInputDevice::GetInstance()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L92) **init_declarator** `&dxInputDev = DxInputDevice::GetInstance()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L94) **if_statement** `if( !m_bShiftButton )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L94) **unary_expression** `!m_bShiftButton`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L96) **binary_expression** `(dxInputDev.GetKeyState( DIK_LEFT )&DXKEY_DOWN) \|\| m_bShiftLBDown`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L96) **binary_expression** `dxInputDev.GetKeyState( DIK_LEFT )&DXKEY_DOWN`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L96) **call_expression** `dxInputDev.GetKeyState( DIK_LEFT )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L96) **if_statement** `if( (dxInputDev.GetKeyState( DIK_LEFT )&DXKEY_DOWN) \|\| m_bShiftLBDown )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L98) **call_expression** `ShiftLeftChar()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L98) **if_statement** `if( ShiftLeftChar() )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L100) **assignment_expression** `m_bShiftButton = TRUE`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L103) **binary_expression** `(dxInputDev.GetKeyState( DIK_RIGHT )&DXKEY_DOWN) \|\| m_bShiftRBDown`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L103) **binary_expression** `dxInputDev.GetKeyState( DIK_RIGHT )&DXKEY_DOWN`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L103) **call_expression** `dxInputDev.GetKeyState( DIK_RIGHT )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L103) **if_statement** `if( (dxInputDev.GetKeyState( DIK_RIGHT )&DXKEY_DOWN) \|\| m_bShiftRBDown )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L105) **call_expression** `ShiftRightChar()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L105) **if_statement** `if( ShiftRightChar() )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L107) **assignment_expression** `m_bShiftButton = TRUE`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L111) **if_statement** `if( m_bShiftButton )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L114) **assignment_expression** `m_dwCharSelect = MAX_SELECTCHAR`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L116) **binary_expression** `i<MAX_SELECTCHAR`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L116) **for_statement** `for ( int i=0; i<MAX_SELECTCHAR; i++ )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L116) **init_declarator** `i=0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L116) **update_expression** `i++`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L118) **call_expression** `m_CharSham[i].ResetCharInfo ()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L119) **call_expression** `m_CharSham[i].SetSelect ( FALSE )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L121) **call_expression** `InitRenderSkip()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L126) **if_statement** `if( m_bShiftButton )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L128) **assignment_expression** `m_fShiftTime += fElapsedTime`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L130) **binary_expression** `m_fShiftTime > 0.5f`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L130) **if_statement** `if( m_fShiftTime > 0.5f )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L132) **call_expression** `ShiftCharInfo()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L134) **assignment_expression** `m_fShiftTime = 0`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L135) **assignment_expression** `m_bShiftButton = FALSE`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L136) **assignment_expression** `m_bShiftLBDown = FALSE`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L137) **assignment_expression** `m_bShiftRBDown = FALSE`

### DxLobyStage::SelectChar — [L142–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L142-L212)

`void DxLobyStage::SelectChar( DWORD dwCharID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L146) **call_expression** `GetSelectCharInfo()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L146) **init_declarator** `* pCharInfo = GetSelectCharInfo()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L147) **binary_expression** `pCharInfo && pCharInfo->m_dwCharID != 0`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L147) **binary_expression** `pCharInfo->m_dwCharID != 0`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L147) **if_statement** `if ( pCharInfo && pCharInfo->m_dwCharID != 0 && pCharInfo->m_dwCharID == dwCharID )`
- [L147–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L147-L148) **binary_expression** `pCharInfo && pCharInfo->m_dwCharID != 0 && pCharInfo->m_dwCharID == dwCharID`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L148) **binary_expression** `pCharInfo->m_dwCharID == dwCharID`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L149) **return_statement** `return;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L152) **init_declarator** `dwSelectedNum = MAX_SERVERCHAR`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L153) **binary_expression** `i<m_nChaSNum`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L153) **for_statement** `for( int i=0; i<m_nChaSNum; ++ i )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L153) **init_declarator** `i=0`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L153) **update_expression** `++ i`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L155) **binary_expression** `m_CharInfo[i].m_dwCharID == 0`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L155) **continue_statement** `continue;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L155) **if_statement** `if ( m_CharInfo[i].m_dwCharID == 0 )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L156) **binary_expression** `m_CharInfo[i].m_dwCharID == dwCharID`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L156) **if_statement** `if ( m_CharInfo[i].m_dwCharID == dwCharID )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L157) **assignment_expression** `dwSelectedNum = i`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L160) **binary_expression** `dwSelectedNum >= MAX_SERVERCHAR`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L160) **if_statement** `if ( dwSelectedNum >= MAX_SERVERCHAR )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L160) **return_statement** `return;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L162) **init_declarator** `dwPage = MAX_SERVERCHAR`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L163) **binary_expression** `dwSelectedNum == 0`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L163) **binary_expression** `dwSelectedNum == 0 \|\| dwSelectedNum == 1`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L163) **binary_expression** `dwSelectedNum == 0 \|\| dwSelectedNum == 1 \|\| dwSelectedNum == 2`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L163) **binary_expression** `dwSelectedNum == 1`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L163) **binary_expression** `dwSelectedNum == 2`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L163) **if_statement** `if ( dwSelectedNum == 0 \|\| dwSelectedNum == 1 \|\| dwSelectedNum == 2 )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L164) **assignment_expression** `dwPage = 0`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L165) **binary_expression** `dwSelectedNum == 3`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L165) **binary_expression** `dwSelectedNum == 3 \|\| dwSelectedNum == 4`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L165) **binary_expression** `dwSelectedNum == 3 \|\| dwSelectedNum == 4 \|\| dwSelectedNum == 5`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L165) **binary_expression** `dwSelectedNum == 4`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L165) **binary_expression** `dwSelectedNum == 5`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L165) **if_statement** `if ( dwSelectedNum == 3 \|\| dwSelectedNum == 4 \|\| dwSelectedNum == 5 )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L166) **assignment_expression** `dwPage = 1`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L167) **binary_expression** `dwSelectedNum == 6`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L167) **binary_expression** `dwSelectedNum == 6 \|\| dwSelectedNum == 7`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L167) **binary_expression** `dwSelectedNum == 6 \|\| dwSelectedNum == 7 \|\| dwSelectedNum == 8`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L167) **binary_expression** `dwSelectedNum == 7`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L167) **binary_expression** `dwSelectedNum == 8`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L167) **if_statement** `if ( dwSelectedNum == 6 \|\| dwSelectedNum == 7 \|\| dwSelectedNum == 8 )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L168) **assignment_expression** `dwPage = 2`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L169) **binary_expression** `dwSelectedNum == 10`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L169) **binary_expression** `dwSelectedNum == 11`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L169) **binary_expression** `dwSelectedNum == 9`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L169) **binary_expression** `dwSelectedNum == 9 \|\| dwSelectedNum == 10`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L169) **binary_expression** `dwSelectedNum == 9 \|\| dwSelectedNum == 10 \|\| dwSelectedNum == 11`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L169) **if_statement** `if ( dwSelectedNum == 9 \|\| dwSelectedNum == 10 \|\| dwSelectedNum == 11 )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L170) **assignment_expression** `dwPage = 3`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L171) **binary_expression** `dwSelectedNum == 12`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L171) **binary_expression** `dwSelectedNum == 12 \|\| dwSelectedNum == 13`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L171) **binary_expression** `dwSelectedNum == 12 \|\| dwSelectedNum == 13 \|\| dwSelectedNum == 14`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L171) **binary_expression** `dwSelectedNum == 13`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L171) **binary_expression** `dwSelectedNum == 14`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L171) **if_statement** `if ( dwSelectedNum == 12 \|\| dwSelectedNum == 13 \|\| dwSelectedNum == 14 )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L172) **assignment_expression** `dwPage = 4`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L173) **binary_expression** `dwSelectedNum == 15`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L173) **if_statement** `if ( dwSelectedNum == 15 )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L174) **assignment_expression** `dwPage = 5`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L177) **binary_expression** `dwPage >= MAX_SERVERCHAR`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L177) **if_statement** `if ( dwPage >= MAX_SERVERCHAR )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L177) **return_statement** `return;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L179) **binary_expression** `(int)dwPage * MAX_SELECTCHAR`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L179) **cast_expression** `(int)dwPage`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L179) **init_declarator** `nCharStart = (int)dwPage * MAX_SELECTCHAR`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L180) **binary_expression** `nCharStart < 0`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L180) **binary_expression** `nCharStart < 0 \|\| nCharStart >= MAX_SERVERCHAR`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L180) **binary_expression** `nCharStart >= MAX_SERVERCHAR`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L180) **if_statement** `if ( nCharStart < 0 \|\| nCharStart >= MAX_SERVERCHAR )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L180) **return_statement** `return;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L182) **binary_expression** `(DWORD)dwSelectedNum - nCharStart`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L182) **cast_expression** `(DWORD)dwSelectedNum`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L182) **init_declarator** `dwCharSelect = (DWORD)dwSelectedNum - nCharStart`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L184) **binary_expression** `dwCharSelect >= MAX_SELECTCHAR`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L184) **if_statement** `if ( dwCharSelect >= MAX_SELECTCHAR )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L184) **return_statement** `return;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L185) **binary_expression** `(dwCharSelect+nCharStart) >= MAX_SERVERCHAR`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L185) **binary_expression** `dwCharSelect+nCharStart`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L185) **if_statement** `if ( (dwCharSelect+nCharStart) >= MAX_SERVERCHAR )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L185) **return_statement** `return;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L187) **binary_expression** `nCharStart != m_nCharStart`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L187) **if_statement** `if ( nCharStart != m_nCharStart )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L189) **assignment_expression** `m_nCharStart = nCharStart`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L191) **assignment_expression** `m_dwCharSelect = MAX_SELECTCHAR`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L192) **binary_expression** `i<MAX_SELECTCHAR`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L192) **for_statement** `for ( int i=0; i<MAX_SELECTCHAR; i++ )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L192) **init_declarator** `i=0`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L192) **update_expression** `i++`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L194) **call_expression** `m_CharSham[i].ResetCharInfo ()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L195) **call_expression** `m_CharSham[i].SetSelect ( FALSE )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L196) **call_expression** `InitRenderSkip()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L199) **assignment_expression** `m_bShiftButton = TRUE`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L202) **binary_expression** `dwCharSelect+m_nCharStart`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L202) **call_expression** `DxGlobalStage::GetInstance()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L202) **call_expression** `DxGlobalStage::GetInstance().GetGameStage()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L202) **call_expression** `DxGlobalStage::GetInstance().GetGameStage()->SetSelectChar ( &m_CharInfo[dwCharSelect+m_nCharStart] )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L204) **binary_expression** `m_dwCharSelect != dwCharSelect`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L204) **if_statement** `if( m_dwCharSelect != dwCharSelect )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L206) **assignment_expression** `m_dwCharSelect = dwCharSelect`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L208) **binary_expression** `i<MAX_SELECTCHAR`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L208) **for_statement** `for ( int i=0; i<MAX_SELECTCHAR; i++ )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L208) **init_declarator** `i=0`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L208) **update_expression** `i++`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L209) **call_expression** `m_CharSham[i].SetSelect ( FALSE, TRUE )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L210) **call_expression** `m_CharSham[m_dwCharSelect].SetSelect ( TRUE )`

## Call-name cross-reference candidates
- [`GetGameStage`](../../symbols/f7.md#sym-f7a6ac059ad852e67deffee8632a2ee5d4070a2c): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L202)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L92), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L202)
- [`GetKeyState`](../../symbols/af.md#sym-afb4640b4553159c47717d099e0a97901f2a985c): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L96), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L103)
- [`GetSelectCharInfo`](../../symbols/23.md#sym-2378ef04ae0b1135077d08976c5815288500b49a): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L146)
- [`InitRenderSkip`](../../symbols/5a.md#sym-5a976d65f2c695e0c90cb78af566eed6a0e193de): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L39), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L121), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L196)
- [`ResetCharInfo`](../../symbols/f6.md#sym-f63957cb22fa5240b0f1a757badf968da72aae44): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L36), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L118), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L194)
- [`SetCharInfo`](../../symbols/37.md#sym-3797fc3b095534ad67c66039111d60acf6723c05): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L53), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L86)
- [`SetSelect`](../../symbols/a5.md#sym-a56030f0af019dd635b8310d17af15c7a342fbda): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L37), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L119), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L195), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L209), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L210)
- [`SetSelectChar`](../../symbols/fc.md#sym-fc8bf9fca4a0a185d3f45b4d8d15d25f51b8720a): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L202)
- [`ShiftCharInfo`](../../symbols/a5.md#sym-a522f7fe92c2cbf31e51f2714275a25954c6c50b): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L132)
- [`ShiftLBDown`](../../symbols/56.md#sym-56c49283d6b375251cfc3359c6016e9bc641db97): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L44)
- [`ShiftLeftChar`](../../symbols/f2.md#sym-f2331da3e323ac5c6e98f2f69a87500ee09f3289): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L98)
- [`ShiftRightChar`](../../symbols/94.md#sym-9434bdf874508a823911b5c4d5d8f1012f23650d): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageSelectChar.cpp#L105)
