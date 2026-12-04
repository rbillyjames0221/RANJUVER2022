# RanSource/Lib_Engine/Common/StringUtils.cpp

Source: [RanSource/Lib_Engine/Common/StringUtils.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp)

- Encoding: `cp949`; lines: 407
- Parsed function definitions: 24; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L7) `./StringUtils.h` — relative-exact: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L8) `./CharSet.h` — relative-casefold: [RanSource/Lib_Engine/Common/charset.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/charset.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L16) **type_definition** `typedef std::vector<char> VEC_STR;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L17) **declaration** `VEC_STR g_Separator;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L38) **declaration** `const int ERR_POS = -1;`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L12) `#endif`

## Function list
- [L19–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L19-L31) `void RegisterSeparator ( CString strSeparator )` → [`RegisterSeparator`](../../../symbols/4c.md#sym-4c09598415b1e47b07f44527a18d382d7024e957)
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L33-L36) `void ClearSeparator ()` → [`ClearSeparator`](../../../symbols/a5.md#sym-a5694eaa5fa314a654b9215724a4a9f083638e59)
- [L40–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L40-L56) `inline char* lower_bound ( char *pFirst, DWORD dwCount, char cFIND )` → [`lower_bound`](../../../symbols/77.md#sym-778eb1d612bf2c4695573c455a0559344dab138d)
- [L58–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L58-L62) `inline bool binary_search ( char *pFirst, DWORD dwCount, char cFIND )` → [`binary_search`](../../../symbols/54.md#sym-5472423d8cd42c02110fed895795fea6bd5e979a)
- [L64–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L64-L78) `inline BOOL IsSeparator ( const char *_szBuffer, int _nLength, int &_nSepLength )` → [`IsSeparator`](../../../symbols/83.md#sym-83e3966d8cbe3b9b4856694e79dd3767d00c1c8f)
- [L80–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L80-L134) `BOOL StringSeparate ( CString &Str, CStringArray &StrArray )` → [`StringSeparate`](../../../symbols/46.md#sym-468af8bdbf531a43ff214acc4d36bc7cc4b8ef69)
- [L136–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L136-L154) `BOOL ChangeExt ( const char* _szSrc, CString &strDes, const char* szDesExt )` → [`ChangeExt`](../../../symbols/b6.md#sym-b627b24778c52e2fea1f04d424cd430c3221b20b)
- [L156–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L156-L176) `BOOL ChangeExt ( const char* _szSrc, const char* szSrcExt, CString &strDes, const char* szDesExt )` → [`ChangeExt`](../../../symbols/b6.md#sym-b627b24778c52e2fea1f04d424cd430c3221b20b)
- [L178–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L178-L192) `VOID OutputStrCsv( std::fstream &SFile, std::string &Str )` → [`OutputStrCsv`](../../../symbols/67.md#sym-67e6787e587d59a04a585fbc669e99617114c166)
- [L194–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L194-L207) `VOID InputStrCsv( CString &Src, std::string &Dest )` → [`InputStrCsv`](../../../symbols/d8.md#sym-d82969b758b33c7b859aeff4df90b22905138170)
- [L209–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L209-L217) `BOOL CheckString( const CString & strChk )` → [`CheckString`](../../../symbols/b9.md#sym-b9ecb8993ba52412afab2e4e656eedf01b61c930)
- [L219–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L219-L223) `bool isCharacter(const char Character)` → [`isCharacter`](../../../symbols/2c.md#sym-2cec519c03a98504efce3749b5b5d9175d848b2c)
- [L224–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L224-L228) `bool isNumber(const char Character)` → [`isNumber`](../../../symbols/a2.md#sym-a29f978ce5fa274f0e8c9a70d36631a63af8f00d)
- [L229–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L229-L256) `bool isValidEmailAddress(const char * EmailAddress)` → [`isValidEmailAddress`](../../../symbols/d7.md#sym-d75246f5854a0bc6246ff779ef3f62ece25b90bf)
- [L258–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L258-L278) `BOOL CheckVietnamString( const CString & strChk )` → [`CheckVietnamString`](../../../symbols/b1.md#sym-b1ade994d0bc2d93df674ac2eba49cb2c9c12cb7)
- [L279–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L279-L290) `BOOL CheckCharSunjo( const TCHAR chText )` → [`CheckCharSunjo`](../../../symbols/78.md#sym-783012398f07d38602eebb3bb4f62e64ab964f80)
- [L292–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L292-L306) `BOOL CheckCharMoum( const TCHAR chText )` → [`CheckCharMoum`](../../../symbols/e7.md#sym-e75776cef365361ef688ef9a352486fe70a52f34)
- [L308–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L308-L316) `BOOL CheckString_Special( const CString & strChk )` → [`CheckString_Special`](../../../symbols/11.md#sym-110364f88795c9b57e2f5929029468edf4c49da1)
- [L318–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L318-L326) `BOOL CheckString_Special2( const CString & strChk )` → [`CheckString_Special2`](../../../symbols/69.md#sym-69c30a6835ebf6a7ec1dfc6ad2553387f1192682)
- [L328–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L328-L336) `BOOL CheckString_Letter( const CString & strChk )` → [`CheckString_Letter`](../../../symbols/00.md#sym-00596dab3bb7e66089591547c4a84fa20d14ef47)
- [L339–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L339-L343) `void CSEPARATOR::Register ( char cSEP )` → [`Register`](../../../symbols/d6.md#sym-d672995a14650d0e018026b64f297663d8c71c8d)
- [L345–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L345-L348) `void CSEPARATOR::Clear ()` → [`Clear`](../../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d)
- [L350–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L350-L353) `inline bool CSEPARATOR::IsSeparator ( char cVALUE )` → [`IsSeparator`](../../../symbols/83.md#sym-83e3966d8cbe3b9b4856694e79dd3767d00c1c8f)
- [L355–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L355-L407) `bool CSEPARATOR::DoSeparate ( const std::string strSource, std::vector<std::string> &strArray )` → [`DoSeparate`](../../../symbols/f9.md#sym-f9af6802d367278c1d2639b989ba5f754d097b63)

### RegisterSeparator — [L19–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L19-L31)

`void RegisterSeparator ( CString strSeparator )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L21) **call_expression** `strSeparator.IsEmpty()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L21) **if_statement** `if ( strSeparator.IsEmpty() )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L21) **return_statement** `return;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L23) **binary_expression** `strSeparator.GetLength() > 1`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L23) **call_expression** `strSeparator.GetLength()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L23) **if_statement** `if ( strSeparator.GetLength() > 1 )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L25) **call_expression** `MessageBox ( NULL, "<string>", strSeparator, MB_OK )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L26) **return_statement** `return;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L29) **call_expression** `g_Separator.push_back ( strSeparator.GetAt(0) )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L29) **call_expression** `strSeparator.GetAt(0)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L30) **call_expression** `g_Separator.begin()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L30) **call_expression** `g_Separator.end()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L30) **call_expression** `std::sort ( g_Separator.begin(), g_Separator.end() )`

### ClearSeparator — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L33-L36)

`void ClearSeparator ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L35) **call_expression** `g_Separator.clear()`

### lower_bound — [L40–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L40-L56)

`inline char* lower_bound ( char *pFirst, DWORD dwCount, char cFIND )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L42) **binary_expression** `0 < dwCount`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L42) **for_statement** `for (; 0 < dwCount; )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L45) **binary_expression** `dwCount / 2`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L45) **init_declarator** `dwCount2 = dwCount / 2`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L46) **init_declarator** `*pMiddle = pFirst`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L47) **assignment_expression** `pMiddle += dwCount2`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L49) **binary_expression** `*pMiddle < cFIND`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L49) **if_statement** `if ( *pMiddle < cFIND )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L50) **assignment_expression** `dwCount -= dwCount2 + 1`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L50) **assignment_expression** `pFirst = ++pMiddle`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L50) **binary_expression** `dwCount2 + 1`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L50) **update_expression** `++pMiddle`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L52) **assignment_expression** `dwCount = dwCount2`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L55) **return_statement** `return (pFirst);`

### binary_search — [L58–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L58-L62)

`inline bool binary_search ( char *pFirst, DWORD dwCount, char cFIND )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L60) **call_expression** `lower_bound ( pFirst, dwCount, cFIND )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L60) **init_declarator** `*pFound = lower_bound ( pFirst, dwCount, cFIND )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L61) **binary_expression** `cFIND < *pFound`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L61) **binary_expression** `pFirst+dwCount`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L61) **binary_expression** `pFound!=(pFirst+dwCount)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L61) **binary_expression** `pFound!=(pFirst+dwCount) && !(cFIND < *pFound)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L61) **return_statement** `return (pFound!=(pFirst+dwCount) && !(cFIND < *pFound));`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L61) **unary_expression** `!(cFIND < *pFound)`

### IsSeparator — [L64–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L64-L78)

`inline BOOL IsSeparator ( const char *_szBuffer, int _nLength, int &_nSepLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L66) **assignment_expression** `_nSepLength = ERR_POS`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L67) **binary_expression** `_szBuffer==NULL`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L67) **binary_expression** `_szBuffer==NULL \|\| _szBuffer[0]==NULL`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L67) **binary_expression** `_szBuffer[0]==NULL`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L67) **if_statement** `if ( _szBuffer==NULL \|\| _szBuffer[0]==NULL )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L67) **return_statement** `return FALSE;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L69) **call_expression** `binary_search ( &g_Separator[0], (DWORD)g_Separator.size(), _szBuffer[0] )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L69) **call_expression** `g_Separator.size()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L69) **cast_expression** `(DWORD)g_Separator.size()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L69) **init_declarator** `bFOUND = binary_search ( &g_Separator[0], (DWORD)g_Separator.size(), _szBuffer[0] )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L70) **if_statement** `if ( bFOUND )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L72) **assignment_expression** `_nSepLength = 1`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L73) **return_statement** `return TRUE;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L76) **assignment_expression** `_nSepLength = 0`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L77) **return_statement** `return FALSE;`

### StringSeparate — [L80–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L80-L134)

`BOOL StringSeparate ( CString &Str, CStringArray &StrArray )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L82) **call_expression** `StrArray.RemoveAll ()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L85) **call_expression** `Str.GetLength()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L85) **init_declarator** `nLength = Str.GetLength()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L86) **call_expression** `Str.GetString()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L86) **init_declarator** `szBuffer = Str.GetString()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L88) **binary_expression** `i<nLength`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L88) **for_statement** `for ( int i=0; i<nLength; )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L88) **init_declarator** `i=0`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L90) **init_declarator** `cAt = szBuffer[i]`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L92) **call_expression** `CHARSET::IsLeadChar(cAt)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L92) **if_statement** `if ( CHARSET::IsLeadChar(cAt) )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L94) **assignment_expression** `StrTemp += cAt`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L95) **update_expression** `i++`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L97) **binary_expression** `i<nLength`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L97) **if_statement** `if ( i<nLength )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L99) **assignment_expression** `StrTemp += szBuffer[i]`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L100) **update_expression** `i++`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L103) **continue_statement** `continue;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L106) **init_declarator** `nSepLength = ERR_POS`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L107) **binary_expression** `nLength-i`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L107) **binary_expression** `szBuffer+i`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L107) **call_expression** `IsSeparator ( szBuffer+i, nLength-i, nSepLength )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L107) **if_statement** `if ( IsSeparator ( szBuffer+i, nLength-i, nSepLength ) )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L109) **binary_expression** `nSepLength == ERR_POS`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L109) **if_statement** `if ( nSepLength == ERR_POS )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L109) **return_statement** `return FALSE;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L111) **assignment_expression** `i += nSepLength`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L114) **binary_expression** `StrTemp.GetLength() > 0`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L114) **call_expression** `StrTemp.GetLength()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L114) **if_statement** `if ( StrTemp.GetLength() > 0 )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L116) **call_expression** `StrArray.Add ( StrTemp )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L117) **assignment_expression** `StrTemp = "<string>"`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L122) **assignment_expression** `StrTemp += cAt`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L123) **update_expression** `i++`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L128) **binary_expression** `StrTemp.GetLength() > 0`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L128) **call_expression** `StrTemp.GetLength()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L128) **if_statement** `if ( StrTemp.GetLength() > 0 )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L130) **call_expression** `StrArray.Add ( StrTemp )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L133) **return_statement** `return FALSE;`

### ChangeExt — [L136–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L136-L154)

`BOOL ChangeExt ( const char* _szSrc, CString &strDes, const char* szDesExt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L138) **init_declarator** `szSrcTemp[MAX_PATH] = "<string>"`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L139) **call_expression** `StringCchCopy( szSrcTemp, MAX_PATH, _szSrc )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L141) **call_expression** `_strlwr ( szSrcTemp )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L142) **call_expression** `strrchr(szSrcTemp,"<string>")`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L142) **init_declarator** `* strExtension = strrchr(szSrcTemp,"<string>")`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L143) **if_statement** `if ( !strExtension )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L143) **return_statement** `return FALSE;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L143) **unary_expression** `!strExtension`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L145) **binary_expression** `strExtension - szSrcTemp`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L145) **cast_expression** `(int)(strExtension - szSrcTemp)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L145) **init_declarator** `nLength = (int)(strExtension - szSrcTemp)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L147) **binary_expression** `i<nLength`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L147) **for_statement** `for ( int i=0; i<nLength; i++ )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L147) **init_declarator** `i=0`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L147) **update_expression** `i++`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L149) **assignment_expression** `strDes += szSrcTemp[i]`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L151) **assignment_expression** `strDes += szDesExt`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L153) **return_statement** `return TRUE;`

### ChangeExt — [L156–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L156-L176)

`BOOL ChangeExt ( const char* _szSrc, const char* szSrcExt, CString &strDes, const char* szDesExt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L158) **init_declarator** `szSrcTemp[MAX_PATH] = "<string>"`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L159) **call_expression** `StringCchCopy( szSrcTemp, MAX_PATH, _szSrc )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L161) **call_expression** `_strlwr ( szSrcTemp )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L162) **call_expression** `strrchr(szSrcTemp,"<string>")`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L162) **init_declarator** `* strExtension = strrchr(szSrcTemp,"<string>")`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L163) **if_statement** `if ( !strExtension )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L163) **return_statement** `return FALSE;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L163) **unary_expression** `!strExtension`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L164) **call_expression** `_stricmp(strExtension,szSrcExt)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L164) **if_statement** `if ( _stricmp(strExtension,szSrcExt) )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L164) **return_statement** `return FALSE;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L166) **binary_expression** `strExtension - szSrcTemp`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L166) **cast_expression** `(int)(strExtension - szSrcTemp)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L166) **init_declarator** `nLength = (int)(strExtension - szSrcTemp)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L168) **binary_expression** `i<nLength`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L168) **for_statement** `for ( int i=0; i<nLength; i++ )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L168) **init_declarator** `i=0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L168) **update_expression** `i++`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L170) **assignment_expression** `strDes += szSrcTemp[i]`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L173) **assignment_expression** `strDes += szDesExt`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L175) **return_statement** `return TRUE;`

### OutputStrCsv — [L178–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L178-L192)

`VOID OutputStrCsv( std::fstream &SFile, std::string &Str )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L181) **call_expression** `Str.empty()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L181) **if_statement** `if( Str.empty() )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L183) **binary_expression** `SFile << "<string>"`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L183) **binary_expression** `SFile << "<string>" << "<string>"`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L184) **return_statement** `return;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L188) **binary_expression** `ci != Str.end()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L188) **call_expression** `Str.begin()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L188) **call_expression** `Str.end()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L188) **for_statement** `for( std::string::iterator ci = Str.begin(); ci != Str.end(); ++ci )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L188) **init_declarator** `ci = Str.begin()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L188) **update_expression** `++ci`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L189) **binary_expression** `( *ci ) == "<string>"`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L189) **if_statement** `if( ( *ci ) == "<string>" )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L190) **assignment_expression** `*ci = "<string>"`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L191) **binary_expression** `SFile << Str`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L191) **binary_expression** `SFile << Str << "<string>"`

### InputStrCsv — [L194–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L194-L207)

`VOID InputStrCsv( CString &Src, std::string &Dest )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L196) **call_expression** `Dest.clear()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L199) **binary_expression** `CString::StringLength( Src ) == 0`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L199) **call_expression** `CString::StringLength( Src )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L199) **if_statement** `if( CString::StringLength( Src ) == 0 )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L200) **return_statement** `return;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L201) **binary_expression** `CString::StringLength( Src ) < 2`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L201) **binary_expression** `Src.GetAt( 0 ) == "<string>"`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L201) **binary_expression** `Src.GetAt( 0 ) == "<string>" && CString::StringLength( Src ) < 2`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L201) **call_expression** `CString::StringLength( Src )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L201) **call_expression** `Src.GetAt( 0 )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L201) **if_statement** `if( Src.GetAt( 0 ) == "<string>" && CString::StringLength( Src ) < 2 )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L202) **return_statement** `return;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L205) **call_expression** `Src.Replace( "<string>", "<string>" )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L206) **assignment_expression** `Dest = Src`

### CheckString — [L209–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L209-L217)

`BOOL CheckString( const CString & strChk )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L211) **binary_expression** `strChk.FindOneOf("<string>") != -1`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L211) **call_expression** `strChk.FindOneOf("<string>")`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L211) **if_statement** `if( strChk.FindOneOf("<string>") != -1 )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L213) **return_statement** `return TRUE;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L216) **return_statement** `return FALSE;`

### isCharacter — [L219–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L219-L223)

`bool isCharacter(const char Character)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L221) **binary_expression** `(Character >= "<string>" && Character <= "<string>") \|\| (Character >= "<string>" && Character <= "<string>")`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L221) **binary_expression** `Character <= "<string>"`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L221) **binary_expression** `Character >= "<string>"`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L221) **binary_expression** `Character >= "<string>" && Character <= "<string>"`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L221) **return_statement** `return ( (Character >= "<string>" && Character <= "<string>") \|\| (Character >= "<string>" && Character <= "<string>"));`

### isNumber — [L224–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L224-L228)

`bool isNumber(const char Character)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L226) **binary_expression** `Character <= "<string>"`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L226) **binary_expression** `Character >= "<string>"`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L226) **binary_expression** `Character >= "<string>" && Character <= "<string>"`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L226) **return_statement** `return ( Character >= "<string>" && Character <= "<string>");`

### isValidEmailAddress — [L229–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L229-L256)

`bool isValidEmailAddress(const char * EmailAddress)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L232) **call_expression** `strChk.Format("<string>",EmailAddress)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L233) **binary_expression** `strChk.FindOneOf("<string>") != -1`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L233) **call_expression** `strChk.FindOneOf("<string>")`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L233) **if_statement** `if( strChk.FindOneOf("<string>") != -1 )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L235) **return_statement** `return FALSE;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L237) **if_statement** `if(!EmailAddress) // If cannot read the Email Address...`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L237) **unary_expression** `!EmailAddress`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L238) **return_statement** `return 0;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L239) **call_expression** `isCharacter(EmailAddress[0])`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L239) **if_statement** `if(!isCharacter(EmailAddress[0])) // If the First character is not A-Z, a-z`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L239) **unary_expression** `!isCharacter(EmailAddress[0])`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L240) **return_statement** `return 0;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L241) **init_declarator** `AtOffset = -1`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L242) **init_declarator** `DotOffset = -1`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L243) **call_expression** `strlen(EmailAddress)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L243) **init_declarator** `Length = strlen(EmailAddress)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L244) **binary_expression** `i < Length`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L244) **for_statement** `for(unsigned int i = 0; i < Length; i++)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L244) **init_declarator** `i = 0`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L244) **update_expression** `i++`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L246) **binary_expression** `EmailAddress[i] == "<string>"`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L246) **if_statement** `if(EmailAddress[i] == "<string>") // If one of the characters is @, store it's position in AtOffset`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L247) **assignment_expression** `AtOffset = (int)i`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L247) **cast_expression** `(int)i`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L248) **binary_expression** `EmailAddress[i] == "<string>"`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L248) **if_statement** `if(EmailAddress[i] == "<string>") // Same, but with the dot`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L249) **assignment_expression** `DotOffset = (int)i`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L249) **cast_expression** `(int)i`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L251) **binary_expression** `AtOffset == -1`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L251) **binary_expression** `AtOffset == -1 \|\| DotOffset == -1`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L251) **binary_expression** `DotOffset == -1`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L251) **if_statement** `if(AtOffset == -1 \|\| DotOffset == -1) // If cannot find a Dot or a @`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L252) **return_statement** `return 0;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L253) **binary_expression** `AtOffset > DotOffset`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L253) **if_statement** `if(AtOffset > DotOffset) // If the @ is after the Dot`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L254) **return_statement** `return 0;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L255) **binary_expression** `(int)Length-1`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L255) **binary_expression** `DotOffset >= ((int)Length-1)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L255) **cast_expression** `(int)Length`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L255) **return_statement** `return !(DotOffset >= ((int)Length-1));`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L255) **unary_expression** `!(DotOffset >= ((int)Length-1))`

### CheckVietnamString — [L258–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L258-L278)

`BOOL CheckVietnamString( const CString & strChk )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L260) **init_declarator** `size = 0`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L261) **init_declarator** `chBefore = "<string>"`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L262) **assignment_expression** `size = strChk.GetLength()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L262) **call_expression** `strChk.GetLength()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L264) **init_declarator** `strText[MAX_PATH] = {0}`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L265) **call_expression** `_tcscpy( strText, strChk )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L267) **binary_expression** `i < size`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L267) **for_statement** `for ( int i = 0; i < size; ++i )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L267) **init_declarator** `i = 0`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L267) **update_expression** `++i`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L269) **binary_expression** `CheckCharSunjo(strText[i]) && !CheckCharMoum(chBefore)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L269) **call_expression** `CheckCharMoum(chBefore)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L269) **call_expression** `CheckCharSunjo(strText[i])`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L269) **if_statement** `if ( CheckCharSunjo(strText[i]) && !CheckCharMoum(chBefore) )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L269) **unary_expression** `!CheckCharMoum(chBefore)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L271) **return_statement** `return TRUE;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L274) **assignment_expression** `chBefore = strText[i]`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L277) **return_statement** `return FALSE;`

### CheckCharSunjo — [L279–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L279-L290)

`BOOL CheckCharSunjo( const TCHAR chText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L281) **init_declarator** `nSungjo = 5`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L282) **init_declarator** `szSungjo[nSungjo] = { 0xcc, 0xd2, 0xde, 0xec, 0xf2 }`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L284) **binary_expression** `i< nSungjo`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L284) **for_statement** `for ( int i = 0; i< nSungjo; ++i )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L284) **init_declarator** `i = 0`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L284) **update_expression** `++i`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L286) **binary_expression** `chText == szSungjo[i]`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L286) **if_statement** `if ( chText == szSungjo[i] )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L287) **return_statement** `return TRUE;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L289) **return_statement** `return FALSE;`

### CheckCharMoum — [L292–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L292-L306)

`BOOL CheckCharMoum( const TCHAR chText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L294) **init_declarator** `nMoum = 24`
- [L296–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L296-L298) **init_declarator** `szMoum[nMoum] = { 0x41, 0x61, 0xc3, 0xe3, 0xc2, 0xe2, 0x45, 0x65, 0xca, 0xea, 0x49, 0x69, 0x4f, 0x6f, 0xd4, 0xf4, 0xd5, 0xf5, 0x55, 0x75, 0xdd, 0xfd, 0x59, 0x79 }`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L300) **binary_expression** `i< nMoum`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L300) **for_statement** `for ( int i = 0; i< nMoum; ++i )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L300) **init_declarator** `i = 0`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L300) **update_expression** `++i`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L302) **binary_expression** `chText == szMoum[i]`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L302) **if_statement** `if ( chText == szMoum[i] )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L303) **return_statement** `return TRUE;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L305) **return_statement** `return FALSE;`

### CheckString_Special — [L308–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L308-L316)

`BOOL CheckString_Special( const CString & strChk )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L310) **binary_expression** `strChk.FindOneOf("<string>") != -1`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L310) **call_expression** `strChk.FindOneOf("<string>")`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L310) **if_statement** `if( strChk.FindOneOf("<string>") != -1 )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L312) **return_statement** `return TRUE;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L315) **return_statement** `return FALSE;`

### CheckString_Special2 — [L318–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L318-L326)

`BOOL CheckString_Special2( const CString & strChk )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L320) **binary_expression** `strChk.FindOneOf("<string>") != -1`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L320) **call_expression** `strChk.FindOneOf("<string>")`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L320) **if_statement** `if( strChk.FindOneOf("<string>") != -1 )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L322) **return_statement** `return TRUE;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L325) **return_statement** `return FALSE;`

### CheckString_Letter — [L328–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L328-L336)

`BOOL CheckString_Letter( const CString & strChk )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L330) **binary_expression** `strChk.FindOneOf("<string>") != -1`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L330) **call_expression** `strChk.FindOneOf("<string>")`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L330) **if_statement** `if( strChk.FindOneOf("<string>") != -1 )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L332) **return_statement** `return TRUE;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L335) **return_statement** `return FALSE;`

### CSEPARATOR::Register — [L339–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L339-L343)

`void CSEPARATOR::Register ( char cSEP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L341) **call_expression** `m_Separator.push_back ( cSEP )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L342) **call_expression** `m_Separator.begin()`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L342) **call_expression** `m_Separator.end()`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L342) **call_expression** `std::sort ( m_Separator.begin(), m_Separator.end() )`

### CSEPARATOR::Clear — [L345–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L345-L348)

`void CSEPARATOR::Clear ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L347) **call_expression** `m_Separator.clear()`

### CSEPARATOR::IsSeparator — [L350–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L350-L353)

`inline bool CSEPARATOR::IsSeparator ( char cVALUE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L352) **call_expression** `STRUTIL::binary_search ( &m_Separator[0], (DWORD)m_Separator.size(), cVALUE )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L352) **call_expression** `m_Separator.size()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L352) **cast_expression** `(DWORD)m_Separator.size()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L352) **return_statement** `return STRUTIL::binary_search ( &m_Separator[0], (DWORD)m_Separator.size(), cVALUE );`

### CSEPARATOR::DoSeparate — [L355–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L355-L407)

`bool CSEPARATOR::DoSeparate ( const std::string strSource, std::vector<std::string> &strArray )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L357) **call_expression** `strArray.clear()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L359) **call_expression** `strSource.size()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L359) **call_expression** `strtemp.reserve ( strSource.size() )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L362) **call_expression** `strSource.length()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L362) **cast_expression** `(int)strSource.length()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L362) **init_declarator** `nLength = (int)strSource.length()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L363) **call_expression** `strSource.c_str()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L363) **init_declarator** `* szSOURCE = strSource.c_str()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L365) **binary_expression** `i<nLength`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L365) **for_statement** `for ( int i=0; i<nLength; )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L365) **init_declarator** `i=0`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L367) **init_declarator** `cVAL = szSOURCE[i]`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L369) **call_expression** `CHARSET::IsLeadChar(cVAL)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L369) **if_statement** `if ( CHARSET::IsLeadChar(cVAL) )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L371) **assignment_expression** `strtemp += cVAL`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L372) **update_expression** `++i`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L374) **binary_expression** `i<nLength`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L374) **if_statement** `if ( i<nLength )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L376) **assignment_expression** `strtemp += szSOURCE[i]`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L377) **update_expression** `++i`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L380) **continue_statement** `continue;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L383) **call_expression** `IsSeparator(cVAL)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L383) **if_statement** `if ( !IsSeparator(cVAL) )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L383) **unary_expression** `!IsSeparator(cVAL)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L385) **assignment_expression** `strtemp += cVAL`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L386) **update_expression** `++i`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L387) **continue_statement** `continue;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L390) **update_expression** `++i`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L393) **call_expression** `strtemp.empty()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L393) **if_statement** `if ( !strtemp.empty() )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L393) **unary_expression** `!strtemp.empty()`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L395) **call_expression** `strArray.push_back ( strtemp )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L396) **assignment_expression** `strtemp = "<string>"`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L401) **call_expression** `strtemp.empty()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L401) **if_statement** `if ( !strtemp.empty() )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L401) **unary_expression** `!strtemp.empty()`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L403) **call_expression** `strArray.push_back ( strtemp )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L406) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L38) **init_declarator** `ERR_POS = -1`

## Call-name cross-reference candidates
- [`Add`](../../../symbols/61.md#sym-61cc55aa0453184734c3fa0b621eda6fa874bd83): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L116), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L130)
- [`CheckCharMoum`](../../../symbols/e7.md#sym-e75776cef365361ef688ef9a352486fe70a52f34): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L269)
- [`CheckCharSunjo`](../../../symbols/78.md#sym-783012398f07d38602eebb3bb4f62e64ab964f80): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L269)
- [`FindOneOf`](../../../symbols/67.md#sym-6723d36b177fcfb3ea617983929d2379a45966ba): [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L211), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L233), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L310), [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L320), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L330)
- [`Format`](../../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L232)
- [`GetAt`](../../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L29), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L201)
- [`GetLength`](../../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L23), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L85), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L114), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L128), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L262)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L86)
- [`IsEmpty`](../../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L21)
- [`IsLeadChar`](../../../symbols/23.md#sym-23612f25cd9d34837ce0230e2ced10a6b9fcef82): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L92), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L369)
- [`IsSeparator`](../../../symbols/83.md#sym-83e3966d8cbe3b9b4856694e79dd3767d00c1c8f): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L107), [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L383)
- [`MessageBox`](../../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L25)
- [`RemoveAll`](../../../symbols/09.md#sym-09b81c3e50114384e489a7eec0867b66ab171497): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L82)
- [`Replace`](../../../symbols/a7.md#sym-a7cf7b25a703b308887c7f1d100c4326ef20ac46): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L205)
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L139), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L159)
- [`StringLength`](../../../symbols/74.md#sym-747a6d9f79ce26bfcb75595cb97a96bf75d5f237): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L199), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L201)
- [`_stricmp`](../../../symbols/7f.md#sym-7f635a97e4377d2a9b625d0daa9c5ca9eedc91db): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L164)
- [`_strlwr`](../../../symbols/a5.md#sym-a59e802de6da411ca9f9641cb6c0845e673096b7): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L141), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L161)
- [`_tcscpy`](../../../symbols/5f.md#sym-5fa71536d517bcefdcb02c1fdf23f89dc912d81a): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L265)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L30), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L188), [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L342)
- [`binary_search`](../../../symbols/54.md#sym-5472423d8cd42c02110fed895795fea6bd5e979a): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L69), [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L352)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L363)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L35), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L196), [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L347), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L357)
- [`empty`](../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L181), [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L393), [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L401)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L30), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L188), [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L342)
- [`isCharacter`](../../../symbols/2c.md#sym-2cec519c03a98504efce3749b5b5d9175d848b2c): [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L239)
- [`length`](../../../symbols/3d.md#sym-3d54973f528b01019a58a52d34d518405a01b891): [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L362)
- [`lower_bound`](../../../symbols/77.md#sym-778eb1d612bf2c4695573c455a0559344dab138d): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L60)
- [`push_back`](../../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L29), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L341), [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L395), [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L403)
- [`reserve`](../../../symbols/5b.md#sym-5bac43c0231290341c42a3cef48b789922d02b35): [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L359)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L69), [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L352), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L359)
- [`sort`](../../../symbols/98.md#sym-98c4b8f6e2d770a0f2b54233669d65ff6eddc472): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L30), [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L342)
- [`strlen`](../../../symbols/6c.md#sym-6c19df52f4536474beeb594b4c186a34750bfbba): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L243)
- [`strrchr`](../../../symbols/74.md#sym-74020e4c7b38368e509a4c70eab2f0f4ffddf86f): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L142), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L162)

## Lexical fallback (review macro or parser coverage)
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L40) `inline char* lower_bound ( char *pFirst, DWORD dwCount, char cFIND )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L51) `else`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L58) `inline bool binary_search ( char *pFirst, DWORD dwCount, char cFIND )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L64) `inline BOOL IsSeparator ( const char *_szBuffer, int _nLength, int &_nSepLength )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L120) `else`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L136) `BOOL ChangeExt ( const char* _szSrc, CString &strDes, const char* szDesExt )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L156) `BOOL ChangeExt ( const char* _szSrc, const char* szSrcExt, CString &strDes, const char* szDesExt )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp#L229) `bool isValidEmailAddress(const char * EmailAddress)`
