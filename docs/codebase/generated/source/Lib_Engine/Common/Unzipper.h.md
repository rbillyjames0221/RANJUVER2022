# RanSource/Lib_Engine/Common/Unzipper.h

Source: [RanSource/Lib_Engine/Common/Unzipper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h)

- Encoding: `cp949`; lines: 107
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L19) `../Lib_ZLib/unzip.h` — basename-candidate: [RanSource/Lib_ZLib/unzip.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L21) `map` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L23) **type_definition** `typedef unz_file_pos UNZ_FILE_POS;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L25) **type_definition** `typedef std::map< std::string, UNZ_FILE_POS > MAPZIPPOS;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L26) **type_definition** `typedef MAPZIPPOS::iterator MAPZIPPOS_ITER;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L27) **type_definition** `typedef MAPZIPPOS::const_iterator MAPZIPPOS_CITER;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L29) **declaration** `const UINT MAX_COMMENT = 255;`
- [L32–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L32-L54) **struct_specifier** `UZ_FileInfo`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L34) **field_declaration** `char szFileName[MAX_PATH + 1];`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L35) **field_declaration** `char szComment[MAX_COMMENT + 1];`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L37) **field_declaration** `DWORD dwVersion;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L38) **field_declaration** `DWORD dwVersionNeeded;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L39) **field_declaration** `DWORD dwFlags;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L40) **field_declaration** `DWORD dwCompressionMethod;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L41) **field_declaration** `DWORD dwDosDate;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L42) **field_declaration** `DWORD dwCRC;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L43) **field_declaration** `DWORD dwCompressedSize;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L44) **field_declaration** `DWORD dwUncompressedSize;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L45) **field_declaration** `DWORD dwInternalAttrib;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L46) **field_declaration** `DWORD dwExternalAttrib;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L47) **field_declaration** `bool bFolder;`
- [L56–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L56-L107) **class_specifier** `CUnzipper`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L59) **declaration** `CUnzipper(LPCTSTR szFileName = NULL);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L60) **declaration** `virtual ~CUnzipper();`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L63) **field_declaration** `BOOL Unzip(LPCTSTR szFileName, LPCTSTR szFolder = NULL, BOOL bIgnoreFilePath = FALSE);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L66) **field_declaration** `BOOL Unzip(BOOL bIgnoreFilePath = FALSE);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L67) **field_declaration** `BOOL UnzipTo(LPCTSTR szFolder, BOOL bIgnoreFilePath = FALSE);`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L70) **field_declaration** `BOOL OpenZip(LPCTSTR szFileName);`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L71) **field_declaration** `BOOL CloseZip();`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L72) **field_declaration** `BOOL SetOutputFolder(LPCTSTR szFolder);`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L75) **field_declaration** `int GetFileCount();`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L76) **field_declaration** `BOOL GetFileInfo(int nFile, UZ_FileInfo& info);`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L77) **field_declaration** `BOOL UnzipFile(int nFile, LPCTSTR szFolder = NULL, BOOL bIgnoreFilePath = FALSE);`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L80) **field_declaration** `BOOL GotoFirstFile(LPCTSTR szExt = NULL);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L81) **field_declaration** `BOOL GotoNextFile(LPCTSTR szExt = NULL);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L82) **field_declaration** `BOOL GetFileInfo(UZ_FileInfo& info);`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L83) **field_declaration** `BOOL UnzipFile(LPCTSTR szFolder = NULL, BOOL bIgnoreFilePath = FALSE);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L86) **field_declaration** `BOOL GotoFile(LPCTSTR szFileName, BOOL bIgnoreFilePath = TRUE);`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L87) **field_declaration** `BOOL GotoFile(int nFile);`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L90) **field_declaration** `UINT UnzipToMemory( LPCTSTR szZipFileName, LPCTSTR szFileName, PBYTE &cBuffer );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L91) **field_declaration** `BOOL IsEncrypted( DWORD dwFlags );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L94) **field_declaration** `static MAPZIPPOS m_mapZipPos;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L95) **field_declaration** `static BOOL LOADFILE_RCC( std::string strZipName );`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L97) **field_declaration** `BOOL GOTOFILEPOS( std::string strFileName );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L100) **field_declaration** `void* m_uzFile;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L101) **field_declaration** `char m_szOutputFolder[MAX_PATH + 1];`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L104) **field_declaration** `BOOL CreateFolder(LPCTSTR szFolder);`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L105) **field_declaration** `BOOL CreateFilePath(LPCTSTR szFilePath);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L106) **field_declaration** `BOOL SetFileModTime(LPCTSTR szFilePath, DWORD dwDosDate);`

## Function list
- [L49–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L49-L53) `UZ_FileInfo()` → [`UZ_FileInfo`](../../../symbols/fb.md#sym-fb199555e54b144cc68d4a3f09662cc1a7476045)

### UZ_FileInfo — [L49–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L49-L53)

`UZ_FileInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L51) **binary_expression** `MAX_PATH+1`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L51) **binary_expression** `sizeof(char)*(MAX_PATH+1)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L51) **call_expression** `memset( szFileName, 0, sizeof(char)*(MAX_PATH+1) )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L51) **sizeof_expression** `sizeof(char)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L52) **binary_expression** `MAX_COMMENT+1`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L52) **binary_expression** `sizeof(char)*(MAX_COMMENT+1)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L52) **call_expression** `memset( szComment, 0, sizeof(char)*(MAX_COMMENT+1) )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L52) **sizeof_expression** `sizeof(char)`

## Global, member initializer and inline expression evidence
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L29) **init_declarator** `MAX_COMMENT = 255`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L34) **binary_expression** `MAX_PATH + 1`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L35) **binary_expression** `MAX_COMMENT + 1`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L101) **binary_expression** `MAX_PATH + 1`

## Call-name cross-reference candidates
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L52)

## Lexical fallback (review macro or parser coverage)
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L59) `CUnzipper(LPCTSTR szFileName = NULL);`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L63) `BOOL Unzip(LPCTSTR szFileName, LPCTSTR szFolder = NULL, BOOL bIgnoreFilePath = FALSE);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L66) `BOOL Unzip(BOOL bIgnoreFilePath = FALSE);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L67) `BOOL UnzipTo(LPCTSTR szFolder, BOOL bIgnoreFilePath = FALSE);`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L77) `BOOL UnzipFile(int nFile, LPCTSTR szFolder = NULL, BOOL bIgnoreFilePath = FALSE);`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L80) `BOOL GotoFirstFile(LPCTSTR szExt = NULL);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L81) `BOOL GotoNextFile(LPCTSTR szExt = NULL);`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L83) `BOOL UnzipFile(LPCTSTR szFolder = NULL, BOOL bIgnoreFilePath = FALSE);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L86) `BOOL GotoFile(LPCTSTR szFileName, BOOL bIgnoreFilePath = TRUE);`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h#L100) `void* m_uzFile;`
