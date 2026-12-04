# RanSource/Lib_Engine/Common/DXInputString.h

Source: [RanSource/Lib_Engine/Common/DXInputString.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h)

- Encoding: `cp949`; lines: 87
- Parsed function definitions: 14; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L21) `Imm.h` — external/unresolved
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L23) `string` — external/unresolved
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L24) `IMEEdit.h` — relative-exact: [RanSource/Lib_Engine/Common/IMEEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.h)

## Types, fields, declarations, enumerators and macros
- [L26–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L26-L34) **enum_specifier** `EMLANGFLAG`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L28) **enumerator** `EMLANGFLAG_DEFAULT = 0`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L29) **enumerator** `EMLANGFLAG_CHN_TRA = 1`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L30) **enumerator** `EMLANGFLAG_JP = 2`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L31) **enumerator** `EMLANGFLAG_KR = 3`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L32) **enumerator** `EMLANGFLAG_CHN_SIM = 4`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L33) **enumerator** `EMLANGFLAG_TH = 5`
- [L36–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L36-L87) **class_specifier** `DXInputString`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L39) **field_declaration** `static BOOL m_bCaratMove;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L42) **field_declaration** `BOOL m_bOn;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L43) **field_declaration** `std::string m_strString;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L45) **field_declaration** `CWnd* m_pParentWnd;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L46) **field_declaration** `CIMEEdit m_editIME;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L49) **declaration** `DXInputString ();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L51) **field_declaration** `void Create ( CWnd *_pWnd, CRect &rtPosition );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L52) **field_declaration** `void Move ( CRect &rtPosition );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L55) **field_declaration** `BOOL OnInput ();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L56) **field_declaration** `BOOL OffInput ();`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L57) **field_declaration** `BOOL IsOn ();`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L86) **field_declaration** `static DXInputString& GetInstance();`

## Function list
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L60) `bool CheckEnterKeyDown ()` → [`CheckEnterKeyDown`](../../../symbols/3e.md#sym-3e88fd8b4548506ef3b37fc2e0843cd718cd1dd4)
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L61) `bool CheckComposition ()` → [`CheckComposition`](../../../symbols/86.md#sym-86a0b750c752a9302ef74b774402ba004285d794)
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L62) `bool CheckWideCaret ()` → [`CheckWideCaret`](../../../symbols/b7.md#sym-b777a579293a83b509ba8a3b64894ef11a58e187)
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L65) `int GetLanguage ()` → [`GetLanguage`](../../../symbols/cd.md#sym-cd479ce054357238254be76dd97c7480e47b3642)
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L67) `void ConverseNativeToEng()` → [`ConverseNativeToEng`](../../../symbols/1b.md#sym-1b9fce8a40534b7a60ddab8160247a31f800f5e0)
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L68) `void ConverseEngToNative()` → [`ConverseEngToNative`](../../../symbols/cc.md#sym-ccb4fb8078c13634ac58f47dfbe44fc3b3d8f548)
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L69) `void ConverseFullToHalf()` → [`ConverseFullToHalf`](../../../symbols/1f.md#sym-1f4ab3cd0b74e5f324611d86cf41d56e009a922a)
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L71) `BOOL IsNativeMode ()` → [`IsNativeMode`](../../../symbols/d4.md#sym-d443256e4ae12a57c27caf8de3d73493e3d5d9f7)
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L74) `const char* GetString ()` → [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b)
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L75) `void SetString ( const char* pStr = NULL )` → [`SetString`](../../../symbols/38.md#sym-38ec0243cd3f6ffe52311bb9475d8d7a27d0c2d8)
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L78) `int GetInsertPos()` → [`GetInsertPos`](../../../symbols/2e.md#sym-2ee118848a6a0037d2988b39ed3e9426c1953b84)
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L79) `int SetInsertPos( int xPos )` → [`SetInsertPos`](../../../symbols/72.md#sym-726b26db218e757b6446dbdde94a7de214df3a37)
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L82) `void DisableKeyInput()` → [`DisableKeyInput`](../../../symbols/4e.md#sym-4ea6a666bc78c380919122ed98321fe7d040eace)
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L83) `void UsableKeyInput()` → [`UsableKeyInput`](../../../symbols/13.md#sym-134bffe06f028de93b532c65066095862e39c1c1)

### CheckEnterKeyDown — [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L60)

`bool CheckEnterKeyDown ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L60) **call_expression** `m_editIME.CheckEnterKeyDown()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L60) **return_statement** `return m_editIME.CheckEnterKeyDown();`

### CheckComposition — [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L61)

`bool CheckComposition ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L61) **call_expression** `m_editIME.CheckComposition()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L61) **return_statement** `return m_editIME.CheckComposition();`

### CheckWideCaret — [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L62)

`bool CheckWideCaret ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L62) **call_expression** `m_editIME.CheckWideCaret()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L62) **return_statement** `return m_editIME.CheckWideCaret();`

### GetLanguage — [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L65)

`int GetLanguage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L65) **call_expression** `m_editIME.GetLanguage()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L65) **return_statement** `return m_editIME.GetLanguage();`

### ConverseNativeToEng — [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L67)

`void ConverseNativeToEng()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L67) **call_expression** `m_editIME.ConverseNativeToEng()`

### ConverseEngToNative — [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L68)

`void ConverseEngToNative()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L68) **call_expression** `m_editIME.ConverseEngToNative()`

### ConverseFullToHalf — [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L69)

`void ConverseFullToHalf()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L69) **call_expression** `m_editIME.ConverseFullToHalf()`

### IsNativeMode — [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L71)

`BOOL IsNativeMode ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L71) **call_expression** `m_editIME.IsNativeMode()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L71) **return_statement** `return m_editIME.IsNativeMode();`

### GetString — [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L74)

`const char* GetString ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L74) **call_expression** `m_editIME.GetString()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L74) **return_statement** `return m_editIME.GetString();`

### SetString — [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L75)

`void SetString ( const char* pStr = NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L75) **call_expression** `m_editIME.SetString( pStr )`

### GetInsertPos — [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L78)

`int GetInsertPos()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L78) **call_expression** `m_editIME.GetInsertPos()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L78) **return_statement** `return m_editIME.GetInsertPos();`

### SetInsertPos — [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L79)

`int SetInsertPos( int xPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L79) **call_expression** `m_editIME.SetInsertPos( xPos )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L79) **return_statement** `return m_editIME.SetInsertPos( xPos );`

### DisableKeyInput — [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L82)

`void DisableKeyInput()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L82) **call_expression** `m_editIME.DisableKeyInput()`

### UsableKeyInput — [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L83)

`void UsableKeyInput()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L83) **call_expression** `m_editIME.UsableKeyInput()`

## Call-name cross-reference candidates
- [`CheckComposition`](../../../symbols/86.md#sym-86a0b750c752a9302ef74b774402ba004285d794): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L61)
- [`CheckEnterKeyDown`](../../../symbols/3e.md#sym-3e88fd8b4548506ef3b37fc2e0843cd718cd1dd4): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L60)
- [`CheckWideCaret`](../../../symbols/b7.md#sym-b777a579293a83b509ba8a3b64894ef11a58e187): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L62)
- [`ConverseEngToNative`](../../../symbols/cc.md#sym-ccb4fb8078c13634ac58f47dfbe44fc3b3d8f548): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L68)
- [`ConverseFullToHalf`](../../../symbols/1f.md#sym-1f4ab3cd0b74e5f324611d86cf41d56e009a922a): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L69)
- [`ConverseNativeToEng`](../../../symbols/1b.md#sym-1b9fce8a40534b7a60ddab8160247a31f800f5e0): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L67)
- [`DisableKeyInput`](../../../symbols/4e.md#sym-4ea6a666bc78c380919122ed98321fe7d040eace): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L82)
- [`GetInsertPos`](../../../symbols/2e.md#sym-2ee118848a6a0037d2988b39ed3e9426c1953b84): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L78)
- [`GetLanguage`](../../../symbols/cd.md#sym-cd479ce054357238254be76dd97c7480e47b3642): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L65)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L74)
- [`IsNativeMode`](../../../symbols/d4.md#sym-d443256e4ae12a57c27caf8de3d73493e3d5d9f7): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L71)
- [`SetInsertPos`](../../../symbols/72.md#sym-726b26db218e757b6446dbdde94a7de214df3a37): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L79)
- [`SetString`](../../../symbols/38.md#sym-38ec0243cd3f6ffe52311bb9475d8d7a27d0c2d8): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L75)
- [`UsableKeyInput`](../../../symbols/13.md#sym-134bffe06f028de93b532c65066095862e39c1c1): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L83)

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L28) `EMLANGFLAG_DEFAULT = 0,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L29) `EMLANGFLAG_CHN_TRA = 1,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L30) `EMLANGFLAG_JP = 2,`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L31) `EMLANGFLAG_KR = 3,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L32) `EMLANGFLAG_CHN_SIM = 4,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L33) `EMLANGFLAG_TH = 5`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L45) `CWnd* m_pParentWnd;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h#L51) `void Create ( CWnd *_pWnd, CRect &rtPosition );`
