# RanSource/Lib_Client/DxLobyStageCreateChar.cpp

Source: [RanSource/Lib_Client/DxLobyStageCreateChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp)

- Encoding: `cp949`; lines: 220
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L1) `StdAfx.h` — relative-casefold: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L2) `./DxLobyStage.h` — relative-exact: [RanSource/Lib_Client/DxLobyStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStage.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L3) `DxGlobalStage.h` — relative-exact: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L5) `../Lib_ClientUI/Interface/OuterInterface.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/OuterInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L10) `#endif`

## Function list
- [L13–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L13-L43) `WORD DxLobyStage::ShiftCharClass ( EMSHIFT emShift, WORD wClassMax )` → [`ShiftCharClass`](../../symbols/94.md#sym-946e532692e62c207c0c12d66a764faa5603d4dd)
- [L45–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L45-L67) `void DxLobyStage::ShiftCharSchool ( EMSHIFT emShift )` → [`ShiftCharSchool`](../../symbols/d2.md#sym-d255e3d1c32737c6ab5a507150183f2dad7df4b7)
- [L69–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L69-L95) `void DxLobyStage::ShiftCharFace ( EMSHIFT emShift )` → [`ShiftCharFace`](../../symbols/1f.md#sym-1f2c449c81771144a2ba6a73e294344d1fa5091a)
- [L97–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L97-L129) `void DxLobyStage::ShiftCharHair ( EMSHIFT emShift )` → [`ShiftCharHair`](../../symbols/de.md#sym-debc9958238db62cd0d456bbabefdb14dfd27917)
- [L131–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L131-L148) `void DxLobyStage::SelCharClass ( WORD wIndex )` → [`SelCharClass`](../../symbols/f0.md#sym-f088aa292013039a0a5d4263138fab212c9d38f3)
- [L150–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L150-L162) `void DxLobyStage::SelCharSchool ( WORD wIndex )` → [`SelCharSchool`](../../symbols/fa.md#sym-fa232e18255176a52a484ddd38977d6d8f16b0e8)
- [L164–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L164-L199) `void DxLobyStage::SetStyleStep( bool bStyle )` → [`SetStyleStep`](../../symbols/e1.md#sym-e12bc6c14597b13f2bed0497a3ab62ec26a59b10)
- [L201–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L201-L220) `void DxLobyStage::RotateChar( bool bLeft )` → [`RotateChar`](../../symbols/c7.md#sym-c7068c46a0a59b0aee9d777c1eda7ec9f25da9b1)

### DxLobyStage::ShiftCharClass — [L13–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L13-L43)

`WORD DxLobyStage::ShiftCharClass ( EMSHIFT emShift, WORD wClassMax )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L17) **switch_statement** `switch ( emShift )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L19) **case_statement** `case EM_PREV`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L21) **cast_expression** `(WORD)m_sCharNewInfo.m_emIndex`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L21) **init_declarator** `wIndex = (WORD)m_sCharNewInfo.m_emIndex`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L22) **binary_expression** `(WORD)m_sCharNewInfo.m_emIndex > 0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L22) **cast_expression** `(WORD)m_sCharNewInfo.m_emIndex`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L22) **if_statement** `if ( (WORD)m_sCharNewInfo.m_emIndex > 0 )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L22) **update_expression** `wIndex--`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L23) **assignment_expression** `wIndex = wClassMax`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L24) **call_expression** `SelCharClass ( wIndex )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L26) **assignment_expression** `nRet = wIndex`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L28) **break_statement** `break;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L30) **case_statement** `case EM_NEXT`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L32) **cast_expression** `(WORD)m_sCharNewInfo.m_emIndex`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L32) **init_declarator** `wIndex = (WORD)m_sCharNewInfo.m_emIndex`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L33) **binary_expression** `(WORD)m_sCharNewInfo.m_emIndex < wClassMax`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L33) **cast_expression** `(WORD)m_sCharNewInfo.m_emIndex`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L33) **if_statement** `if ( (WORD)m_sCharNewInfo.m_emIndex < wClassMax )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L33) **update_expression** `wIndex++`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L34) **assignment_expression** `wIndex = 0`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L35) **call_expression** `SelCharClass ( wIndex )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L37) **assignment_expression** `nRet = wIndex`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L39) **break_statement** `break;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L42) **return_statement** `return nRet;`

### DxLobyStage::ShiftCharSchool — [L45–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L45-L67)

`void DxLobyStage::ShiftCharSchool ( EMSHIFT emShift )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L47) **switch_statement** `switch ( emShift )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L49) **case_statement** `case EM_PREV`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L51) **init_declarator** `wIndex = m_sCharNewInfo.m_wSchool`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L52) **binary_expression** `wIndex>0`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L52) **if_statement** `if ( wIndex>0 )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L52) **update_expression** `wIndex--`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L53) **assignment_expression** `wIndex = (GLCONST_CHAR::wSCHOOLNUM-1)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L53) **binary_expression** `GLCONST_CHAR::wSCHOOLNUM-1`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L54) **call_expression** `SelCharSchool ( wIndex )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L56) **break_statement** `break;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L58) **case_statement** `case EM_NEXT`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L60) **init_declarator** `wIndex = m_sCharNewInfo.m_wSchool`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L61) **binary_expression** `(WORD)wIndex < (GLCONST_CHAR::wSCHOOLNUM-1)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L61) **binary_expression** `GLCONST_CHAR::wSCHOOLNUM-1`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L61) **cast_expression** `(WORD)wIndex`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L61) **if_statement** `if ( (WORD)wIndex < (GLCONST_CHAR::wSCHOOLNUM-1) )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L61) **update_expression** `wIndex++`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L62) **assignment_expression** `wIndex = 0`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L63) **call_expression** `SelCharSchool ( wIndex )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L65) **break_statement** `break;`

### DxLobyStage::ShiftCharFace — [L69–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L69-L95)

`void DxLobyStage::ShiftCharFace ( EMSHIFT emShift )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L71) **init_declarator** `&sCONST = GLCONST_CHAR::cCONSTCLASS[m_sCharNewInfo.m_emIndex]`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L73) **switch_statement** `switch ( emShift )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L75) **case_statement** `case EM_PREV`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L77) **cast_expression** `(WORD)m_sCharNewInfo.m_wFace`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L77) **init_declarator** `wIndex = (WORD)m_sCharNewInfo.m_wFace`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L78) **binary_expression** `wIndex > 0`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L78) **if_statement** `if ( wIndex > 0 )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L78) **update_expression** `wIndex--`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L79) **assignment_expression** `wIndex = (WORD) (sCONST.dwHEADNUM_SELECT-1)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L79) **binary_expression** `sCONST.dwHEADNUM_SELECT-1`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L79) **call_expression** `(WORD) (sCONST.dwHEADNUM_SELECT-1)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L81) **call_expression** `SelCharFace ( wIndex )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L83) **break_statement** `break;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L85) **case_statement** `case EM_NEXT`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L87) **cast_expression** `(WORD)m_sCharNewInfo.m_wFace`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L87) **init_declarator** `wIndex = (WORD)m_sCharNewInfo.m_wFace`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L88) **binary_expression** `sCONST.dwHEADNUM_SELECT-1`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L88) **binary_expression** `wIndex < WORD(sCONST.dwHEADNUM_SELECT-1)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L88) **call_expression** `WORD(sCONST.dwHEADNUM_SELECT-1)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L88) **if_statement** `if ( wIndex < WORD(sCONST.dwHEADNUM_SELECT-1) )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L88) **update_expression** `wIndex++`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L89) **assignment_expression** `wIndex = 0`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L91) **call_expression** `SelCharFace ( wIndex )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L93) **break_statement** `break;`

### DxLobyStage::ShiftCharHair — [L97–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L97-L129)

`void DxLobyStage::ShiftCharHair ( EMSHIFT emShift )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L99) **init_declarator** `&sCONST = GLCONST_CHAR::cCONSTCLASS[m_sCharNewInfo.m_emIndex]`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L101) **switch_statement** `switch ( emShift )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L103) **case_statement** `case EM_PREV`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L105) **cast_expression** `(WORD)m_sCharNewInfo.m_wHair`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L105) **init_declarator** `wIndex = (WORD)m_sCharNewInfo.m_wHair`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L106) **binary_expression** `wIndex > 0`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L106) **if_statement** `if ( wIndex > 0 )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L106) **update_expression** `wIndex--`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L107) **assignment_expression** `wIndex = (WORD) (sCONST.dwHAIRNUM_SELECT-1)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L107) **binary_expression** `sCONST.dwHAIRNUM_SELECT-1`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L107) **call_expression** `(WORD) (sCONST.dwHAIRNUM_SELECT-1)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L109) **call_expression** `HAIRCOLOR::GetHairColor ( m_sCharNewInfo.m_emIndex, wIndex )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L109) **init_declarator** `wHairColor = HAIRCOLOR::GetHairColor ( m_sCharNewInfo.m_emIndex, wIndex )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L111) **call_expression** `SelCharHair ( wIndex )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L112) **call_expression** `SelCharHairColor ( wHairColor )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L114) **break_statement** `break;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L116) **case_statement** `case EM_NEXT`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L118) **cast_expression** `(WORD)m_sCharNewInfo.m_wHair`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L118) **init_declarator** `wIndex = (WORD)m_sCharNewInfo.m_wHair`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L119) **binary_expression** `sCONST.dwHAIRNUM_SELECT-1`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L119) **binary_expression** `wIndex < WORD(sCONST.dwHAIRNUM_SELECT-1)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L119) **call_expression** `WORD(sCONST.dwHAIRNUM_SELECT-1)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L119) **if_statement** `if ( wIndex < WORD(sCONST.dwHAIRNUM_SELECT-1) )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L119) **update_expression** `wIndex++`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L120) **assignment_expression** `wIndex = 0`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L122) **call_expression** `HAIRCOLOR::GetHairColor ( m_sCharNewInfo.m_emIndex, wIndex )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L122) **init_declarator** `wHairColor = HAIRCOLOR::GetHairColor ( m_sCharNewInfo.m_emIndex, wIndex )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L124) **call_expression** `SelCharHair ( wIndex )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L125) **call_expression** `SelCharHairColor ( wHairColor )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L127) **break_statement** `break;`

### DxLobyStage::SelCharClass — [L131–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L131-L148)

`void DxLobyStage::SelCharClass ( WORD wIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L136) **assignment_expression** `m_sCharNewInfo.m_emIndex = (EMCHARINDEX) wIndex`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L136) **cast_expression** `(EMCHARINDEX) wIndex`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L138) **assignment_expression** `m_sCharNewInfo.m_wHair = 0`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L139) **assignment_expression** `m_sCharNewInfo.m_wFace = 0`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L140) **assignment_expression** `m_sCharNewInfo.m_wHairColor = HAIRCOLOR::GetHairColor ( m_sCharNewInfo.m_emIndex, 0 )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L140) **call_expression** `HAIRCOLOR::GetHairColor ( m_sCharNewInfo.m_emIndex, 0 )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L143) **binary_expression** `m_sCharNewInfo.m_emIndex != GLCI_NUM_8CLASS`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L143) **if_statement** `if ( m_sCharNewInfo.m_emIndex != GLCI_NUM_8CLASS )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L144) **assignment_expression** `m_sCharNewInfo.m_wSex = (WORD)CharIndexToGender( m_sCharNewInfo.m_emIndex )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L144) **call_expression** `CharIndexToGender( m_sCharNewInfo.m_emIndex )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L144) **cast_expression** `(WORD)CharIndexToGender( m_sCharNewInfo.m_emIndex )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L147) **assignment_expression** `m_sCharNewInfo.m_fScaleRange = 1.0f`

### DxLobyStage::SelCharSchool — [L150–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L150-L162)

`void DxLobyStage::SelCharSchool ( WORD wIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L153) **binary_expression** `wIndex<GLCONST_CHAR::wSCHOOLNUM`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L153) **call_expression** `GASSERT(wIndex<GLCONST_CHAR::wSCHOOLNUM)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L154) **assignment_expression** `m_sCharNewInfo.m_wSchool = (WORD)wIndex`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L154) **cast_expression** `(WORD)wIndex`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L157) **call_expression** `SelCharClass( GLCI_NUM_8CLASS )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L159) **assignment_expression** `m_sCharNewInfo.m_wHair = 0`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L160) **assignment_expression** `m_sCharNewInfo.m_wFace = 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L161) **assignment_expression** `m_sCharNewInfo.m_fScaleRange = 1.0f`

### DxLobyStage::SetStyleStep — [L164–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L164-L199)

`void DxLobyStage::SetStyleStep( bool bStyle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L166) **assignment_expression** `m_bStyle = bStyle`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L168) **if_statement** `if ( m_bStyle )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L171) **assignment_expression** `sCharInfo.m_emClass = CharIndexToClass( m_sCharNewInfo.m_emIndex )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L171) **call_expression** `CharIndexToClass( m_sCharNewInfo.m_emIndex )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L172) **assignment_expression** `sCharInfo.m_wSchool = m_sCharNewInfo.m_wSchool`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L173) **assignment_expression** `sCharInfo.m_wHair = m_sCharNewInfo.m_wHair`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L174) **assignment_expression** `sCharInfo.m_wFace = m_sCharNewInfo.m_wFace`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L175) **assignment_expression** `sCharInfo.m_wHairColor = m_sCharNewInfo.m_wHairColor`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L176) **assignment_expression** `sCharInfo.m_fScaleRange = m_sCharNewInfo.m_fScaleRange`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L178) **call_expression** `GLCONST_CHAR::GET_CHAR_DATA2(m_sCharNewInfo.m_wSchool,m_sCharNewInfo.m_emIndex)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L178) **init_declarator** `& sCharData = GLCONST_CHAR::GET_CHAR_DATA2(m_sCharNewInfo.m_wSchool,m_sCharNewInfo.m_emIndex)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L180) **call_expression** `sCharInfo.m_PutOnItems[SLOT_UPPER].Assign( sCharData.m_PutOnItems[SLOT_UPPER] )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L181) **call_expression** `sCharInfo.m_PutOnItems[SLOT_LOWER].Assign( sCharData.m_PutOnItems[SLOT_LOWER] )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L182) **call_expression** `sCharInfo.m_PutOnItems[SLOT_FOOT].Assign( sCharData.m_PutOnItems[SLOT_FOOT] )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L183) **call_expression** `sCharInfo.m_PutOnItems[SLOT_HAND].Assign( sCharData.m_PutOnItems[SLOT_HAND] )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L184) **call_expression** `sCharInfo.m_PutOnItems[SLOT_RHAND].Assign( sCharData.m_PutOnItems[SLOT_RHAND] )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L185) **call_expression** `sCharInfo.m_PutOnItems[SLOT_LHAND].Assign( sCharData.m_PutOnItems[SLOT_LHAND] )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L186) **call_expression** `sCharInfo.m_PutOnItems[SLOT_RHAND_S].Assign( sCharData.m_PutOnItems[SLOT_RHAND_S] )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L187) **call_expression** `sCharInfo.m_PutOnItems[SLOT_LHAND_S].Assign( sCharData.m_PutOnItems[SLOT_LHAND_S] )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L189) **call_expression** `m_NewCharSham.SetCharInfo( sCharInfo, FALSE )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L191) **assignment_expression** `m_vDir = D3DXVECTOR3( 0.1f, 0.097f, 2.00f )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L191) **call_expression** `D3DXVECTOR3( 0.1f, 0.097f, 2.00f )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L193) **call_expression** `InitRenderSkip()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L197) **call_expression** `m_NewCharSham.ResetCharInfo()`

### DxLobyStage::RotateChar — [L201–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L201-L220)

`void DxLobyStage::RotateChar( bool bLeft )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L203) **if_statement** `if ( bLeft )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L205) **assignment_expression** `m_vDir.x += 0.1f`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L206) **assignment_expression** `m_vDir.z -= 0.05f`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L208) **assignment_expression** `m_vDir.x = 4.0f`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L208) **binary_expression** `m_vDir.x > 4.0f`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L208) **if_statement** `if ( m_vDir.x > 4.0f )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L209) **assignment_expression** `m_vDir.z = 0.5f`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L209) **binary_expression** `m_vDir.z < 0.5f`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L209) **if_statement** `if ( m_vDir.z < 0.5f )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L214) **assignment_expression** `m_vDir.x -= 0.1f`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L215) **assignment_expression** `m_vDir.z -= 0.05f`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L217) **assignment_expression** `m_vDir.x = -4.0f`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L217) **binary_expression** `m_vDir.x < -4.0f`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L217) **if_statement** `if ( m_vDir.x < -4.0f )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L218) **assignment_expression** `m_vDir.z = 0.5f`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L218) **binary_expression** `m_vDir.z < 0.5f`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L218) **if_statement** `if ( m_vDir.z < 0.5f )`

## Call-name cross-reference candidates
- [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L180), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L181), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L182), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L183), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L184), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L185), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L186), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L187)
- [`CharIndexToClass`](../../symbols/7a.md#sym-7a4e887d5d9c39e6a2207880420fb24ae4176305): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L171)
- [`CharIndexToGender`](../../symbols/80.md#sym-80585577189441c3938e7b3355ca3f23cd348053): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L144)
- [`D3DXVECTOR3`](../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L191)
- [`GASSERT`](../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L153)
- [`GET_CHAR_DATA2`](../../symbols/0b.md#sym-0bee4b34022ada922e81e40b4617d935e8b714f4): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L178)
- [`GetHairColor`](../../symbols/5c.md#sym-5c0362a58efb54716c54fc8bd56483a41f3ea648): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L109), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L122), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L140)
- [`InitRenderSkip`](../../symbols/5a.md#sym-5a976d65f2c695e0c90cb78af566eed6a0e193de): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L193)
- [`ResetCharInfo`](../../symbols/f6.md#sym-f63957cb22fa5240b0f1a757badf968da72aae44): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L197)
- [`SelCharClass`](../../symbols/f0.md#sym-f088aa292013039a0a5d4263138fab212c9d38f3): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L24), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L35), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L157)
- [`SelCharFace`](../../symbols/b9.md#sym-b932acde83fddd4eff0b6c2a57f20d22dcb3f3f3): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L81), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L91)
- [`SelCharHair`](../../symbols/2b.md#sym-2b116b180b99afb4df445003e420b8bd5b0e7480): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L111), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L124)
- [`SelCharHairColor`](../../symbols/55.md#sym-55fda8ec8cf941c15a5882938754258a04f85dd5): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L112), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L125)
- [`SelCharSchool`](../../symbols/fa.md#sym-fa232e18255176a52a484ddd38977d6d8f16b0e8): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L54), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L63)
- [`SetCharInfo`](../../symbols/37.md#sym-3797fc3b095534ad67c66039111d60acf6723c05): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L189)
- [`WORD`](../../symbols/98.md#sym-986b96d045e3b44c351b49c804df41703506da7c): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L79), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L88), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L107), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L119)

## Lexical fallback (review macro or parser coverage)
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L195) `else`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxLobyStageCreateChar.cpp#L212) `else`
