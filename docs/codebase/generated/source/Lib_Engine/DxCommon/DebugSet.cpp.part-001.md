# RanSource/Lib_Engine/DxCommon/DebugSet.cpp — part 1

[Back to file index](DebugSet.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L2) `shlobj.h` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L4) `list` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L5) `DxInputDevice.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L6) `DxFontMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L7) `../Common/SUBPATH.h` — relative-exact: [RanSource/Lib_Engine/Common/SUBPATH.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SUBPATH.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L9) `DebugSet.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DebugSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L10) `../Common/CList.h` — relative-exact: [RanSource/Lib_Engine/Common/CList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CList.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L11) `../Common/compbyte.h` — relative-casefold: [RanSource/Lib_Engine/Common/CompByte.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CompByte.h)


## Types, fields, declarations, enumerators and macros
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L14-L15) **preproc_def** `#define new DEBUG_NEW`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L19-L20) **preproc_def** `#define MAX_INFO (40)`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L20-L21) **preproc_def** `#define MAX_CHANNEL (8)`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L21-L22) **preproc_def** `#define MAX_STRLENGTH (256)`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L22-L23) **preproc_def** `#define LIST_CHANNEL (8)`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L23-L24) **preproc_def** `#define MAX_LISTPAGE (20) // 페이지 수, 1페이지는 MAX_INFO 라인을 출력하며,`
- [L26–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L26-L31) **enum_specifier** `EDEBUGSTATE`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L28) **enumerator** `EMPTY`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L29) **enumerator** `USING`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L30) **enumerator** `FIXLINE`
- [L33–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L33-L57) **struct_specifier** `INFO`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L35) **field_declaration** `char szInfo[MAX_INFO][MAX_STRLENGTH];`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L36) **field_declaration** `EDEBUGSTATE State[MAX_INFO];`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L37) **field_declaration** `float LeftTime[MAX_INFO];`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L38) **field_declaration** `float YPos[MAX_INFO];`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L39) **field_declaration** `int nCur;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L59) **declaration** `DWORD m_nChannel = 0;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L60) **declaration** `INFO m_Info[MAX_CHANNEL];`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L61) **declaration** `char m_szFullDir[MAX_PATH] = "<string>";`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L62) **declaration** `CD3DFontPar* m_pFont = NULL;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L64) **declaration** `CMList<INFO*> m_ListInfo;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L65) **declaration** `int m_CurNode = 1;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L66) **declaration** `bool m_bLogFileFinalOpen = false;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L68) **declaration** `bool m_bLogWrite(false);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L69) **declaration** `CTime m_LogTime;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L70) **declaration** `CString m_strLogFile;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L71) **declaration** `CString m_strLogName;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L72) **declaration** `CString m_strSTARTTIME;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L73) **declaration** `BOOL m_bSubjectName_ERROR = FALSE;`
- [L75–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L75-L87) **struct_specifier** `SPOSTEXT`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L77) **field_declaration** `float fX;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L78) **field_declaration** `float fY;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L79) **field_declaration** `std::string strText;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L89) **type_definition** `typedef std::list<SPOSTEXT> LISTPOSTEXT;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L90) **type_definition** `typedef std::list<SPOSTEXT>::iterator LISTPOSTEXT_ITER;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L92) **declaration** `LISTPOSTEXT m_listPosText;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L96) **declaration** `float DELAY_TIME = 30.0f;`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L742) **declaration** `bool s_bOn = false;`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L743) **declaration** `FILE* s_fp = NULL;`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L851) **declaration** `std::string strErrorVersion_LogFileName = "<string>";`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L852) **declaration** `std::string strErrorFile_LogFileName = "<string>";`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L853) **declaration** `std::string strErrorCode_LogFileName = "<string>";`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L855) **declaration** `BOOL m_bErrorVersion_MessageBox = TRUE;`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L856) **declaration** `BOOL m_bErrorVersion_WriteLog = TRUE;`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L858) **declaration** `BOOL m_bErrorFile_MessageBox = TRUE;`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L859) **declaration** `BOOL m_bErrorFile_WriteLog = TRUE;`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L860) **declaration** `BOOL m_bErrorFile_Remember = TRUE;`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L861) **declaration** `BOOL m_bErrorFile_ClipBoard = TRUE;`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L863) **declaration** `BOOL m_bErrorCode_MessageBox = TRUE;`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L864) **declaration** `BOOL m_bErrorCode_WriteLog = TRUE;`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L866) **declaration** `std::vector<std::string> m_vecErrorFile;`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1018) **declaration** `DWORD dwShi, dwSlo, dwEhi, dwElo;`


## Conditional compilation and directives
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L13) `#ifdef _DEBUG`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L14) `#define new DEBUG_NEW`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L15) `#endif`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L19) `#define MAX_INFO (40)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L20) `#define MAX_CHANNEL (8)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L21) `#define MAX_STRLENGTH (256)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L22) `#define LIST_CHANNEL (8)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L23) `#define MAX_LISTPAGE (20)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L237) `#ifdef _ON_DEBUGSET`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L413) `#endif`


## Function list
- [L41–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L41-L43) `INFO () : nCur(-1)` → [`INFO`](../../../symbols/9c.md#sym-9c9cf999829193894067bbd9e1484756ab736ac0)
- [L45–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L45-L56) `void Init ()` → [`Init`](../../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L81–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L81-L86) `SPOSTEXT ( float fx, float fy, std::string str ) : fX(fx), fY(fy), strText(str)` → [`SPOSTEXT`](../../../symbols/4a.md#sym-4a4f7e9f6bfc1dd1ae0adf83ceb044eaa4efbaf5)
- [L98–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L98-L159) `void FrameMove ( float fTime, float fETime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L161–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L161-L235) `void Render ()` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L238–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L238-L279) `void ToView ( const char *szFormat, ... )` → [`ToView`](../../../symbols/1b.md#sym-1b4a0a91bb71bc7079ba545a11d0ca97d8de9202)
- [L282–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L282-L301) `void ToView ( int line, const char *szFormat, ... )` → [`ToView`](../../../symbols/1b.md#sym-1b4a0a91bb71bc7079ba545a11d0ca97d8de9202)
- [L303–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L303-L324) `void ToView ( int nChannel, int line, const char *szFormat, ... )` → [`ToView`](../../../symbols/1b.md#sym-1b4a0a91bb71bc7079ba545a11d0ca97d8de9202)
- [L326–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L326-L400) `void ToListView ( const char *szFormat, ... )` → [`ToListView`](../../../symbols/20.md#sym-20b3a6daa790b0dbc2858f08bd439a5caf7dd59b)
- [L402–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L402-L412) `void ToPos ( float x, float y, const char *szFormat, ... )` → [`ToPos`](../../../symbols/df.md#sym-df96a97485d4e9ba3dfe3b045b466a1fe1c40513)
- [L415–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L415-L418) `void SetLogFileFinalOpen( bool bUse )` → [`SetLogFileFinalOpen`](../../../symbols/bd.md#sym-bd28eefc0d3eeab0cf3b33ad55f93ff061d257d8)
- [L420–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L420-L423) `void SetSubjectName_ERROR( BOOL bUse )` → [`SetSubjectName_ERROR`](../../../symbols/51.md#sym-51d6c3ce1743a15ebd7a0d77f880e1025cd3cee8)
- [L426–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L426-L450) `void ToFile ( const char *szFileName, const char *szFormat, ... )` → [`ToFile`](../../../symbols/b8.md#sym-b80047bcf5af0f86add00e5f6d26ef9e63edb5e6)
- [L452–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L452-L487) `void ToTracingFile ( const char *szAccountName, const char *szFormat, ... )` → [`ToTracingFile`](../../../symbols/d0.md#sym-d0f84812f9d6a04f9938c33aa9e890aacb213671)
- [L489–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L489-L498) `std::string GetCurTime ()` → [`GetCurTime`](../../../symbols/7e.md#sym-7e1eb71f5645e915832cb9c4605be21e22d55a7a)
- [L500–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L500-L525) `void ToFileWithTime ( const char* szFileName, const char* szFormat, ... )` → [`ToFileWithTime`](../../../symbols/de.md#sym-de5ef67fa2893f7e68205fc3774c29fb149f4ae4)
- [L527–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L527-L555) `void ToHackingFile( const char *szFormat, ... )` → [`ToHackingFile`](../../../symbols/77.md#sym-77a5d09fc1bcb2796f76d295b6e77505b8ed1483)
- [L557–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L557-L580) `void ToBillionUpdateFile( const char *szFormat, ... )` → [`ToBillionUpdateFile`](../../../symbols/bd.md#sym-bd0217a1c843ab570a4e2535d61d541e85786f4c)
- [L582–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L582-L624) `void ToLogFile ( const char *szFormat, ... )` → [`ToLogFile`](../../../symbols/d6.md#sym-d619bc04f4eb61ab12a650c79390c4fad340411a)
- [L626–636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L626-L636) `void ClearFile ( const char *szFileName )` → [`ClearFile`](../../../symbols/5a.md#sym-5a4a4385dd63b133f5d794f1ca1d263224f57789)
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L638) `const char* GetPath ()` → [`GetPath`](../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040)
- [L640–694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L640-L694) `HRESULT OneTimeSceneInit ( const char *szAppPath, bool bLogFileFinalOpen )` → [`OneTimeSceneInit`](../../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L696–705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L696-L705) `HRESULT InitDeviceObjects ( CD3DFontPar* pFont )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L707–739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L707-L739) `HRESULT FinalCleanup()` → [`FinalCleanup`](../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L745–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L745-L778) `void TempOnOff( bool bOn, const char* szFileName )` → [`TempOnOff`](../../../symbols/07.md#sym-07f986c23f2d1c6e4c49b60684b282ff1b8ec8ac)
- [L780–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L780-L793) `void TempToFile( const char* szFormat, ... )` → [`TempToFile`](../../../symbols/4f.md#sym-4f291f3ac09d634a965f5882c2f82963d06e555e)
- [L797–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L797-L807) `void MsgBoxAfx( const char *szFormat, ... )` → [`MsgBoxAfx`](../../../symbols/81.md#sym-8195674aacc257e02430726b84a78cec96d1694a)
- [L811–821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L811-L821) `void MsgBox( const char *szFormat, ... )` → [`MsgBox`](../../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86)
- [L825–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L825-L835) `void MsgBox( HWND hWnd, const char *szFormat, ... )` → [`MsgBox`](../../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86)
- [L839–849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L839-L849) `int MsgBoxYesNo( HWND hWnd, const char *szFormat, ... )` → [`MsgBoxYesNo`](../../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688)
- [L868–875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L868-L875) `void SetErrorParam_Version( BOOL bMessageBox, BOOL bWriteLog, std::string strLogFileName )` → [`SetErrorParam_Version`](../../../symbols/3a.md#sym-3af996973a8d1159ff161392090ab702c5024bdc)
- [L877–886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L877-L886) `void SetErrorParam_File( BOOL bMessageBox, BOOL bWriteLog, BOOL bRemember, BOOL bClipBoard, std::string strLogFileName )` → [`SetErrorParam_File`](../../../symbols/33.md#sym-3305e877a61949263eef4c09b12c5cf4473dad2e)
- [L888–895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L888-L895) `void SetErrorParam_Code( BOOL bMessageBox, BOOL bWriteLog, std::string strLogFileName )` → [`SetErrorParam_Code`](../../../symbols/78.md#sym-78d379ce7c9cba630ab449caa220a38e75f68211)
- [L897–910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L897-L910) `void ErrorVersion( const char* szFunction, const char* szFile, DWORD dwVer )` → [`ErrorVersion`](../../../symbols/15.md#sym-157a072f2d141087c44411d14c255a9c73c223c7)
- [L912–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L912-L924) `void ErrorVersion( const char* szFunction, DWORD dwVer )` → [`ErrorVersion`](../../../symbols/15.md#sym-157a072f2d141087c44411d14c255a9c73c223c7)
- [L926–989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L926-L989) `void ErrorFile( const char* szFunction, const char* szFile )` → [`ErrorFile`](../../../symbols/c2.md#sym-c2022d5d53bfa1d13e4526a07fed855014e06621)
- [L991–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L991-L1010) `void ErrorCode( const char* szFunction, const char *szErrorFormat, ... )` → [`ErrorCode`](../../../symbols/bd.md#sym-bdbc1c9c25a0a7c5f434f520add951e71c7d0e37)


### INFO — [L41–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L41-L43)

`INFO () : nCur(-1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### Init — [L45–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L45-L56)

`void Init ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L47) **binary_expression** `sizeof(char)*MAX_INFO`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L47) **binary_expression** `sizeof(char)*MAX_INFO*MAX_STRLENGTH`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L47) **call_expression** `memset ( szInfo, 0, sizeof(char)*MAX_INFO*MAX_STRLENGTH )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L47) **sizeof_expression** `sizeof(char)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L48) **binary_expression** `sizeof(float)*MAX_INFO`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L48) **call_expression** `memset ( LeftTime, 0, sizeof(float)*MAX_INFO )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L48) **sizeof_expression** `sizeof(float)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L50) **init_declarator** `ypos = 55.0f`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L51) **assignment_expression** `ypos += 15.f`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L51) **binary_expression** `i < MAX_INFO`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L51) **for_statement** `for ( int i = 0; i < MAX_INFO; i++, ypos += 15.f )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L51) **init_declarator** `i = 0`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L51) **update_expression** `i++`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L53) **assignment_expression** `YPos[i] = ypos`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L54) **assignment_expression** `State[i] = EMPTY`


### SPOSTEXT — [L81–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L81-L86)

`SPOSTEXT ( float fx, float fy, std::string str ) : fX(fx), fY(fy), strText(str)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### FrameMove — [L98–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L98-L159)

`void FrameMove ( float fTime, float fETime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L101) **call_expression** `DxInputDevice::GetInstance()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L101) **init_declarator** `&IDev = DxInputDevice::GetInstance()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L102) **binary_expression** `IDev.GetKeyState(DIK_LCONTROL)&DXKEY_PRESSED`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L102) **call_expression** `IDev.GetKeyState(DIK_LCONTROL)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L102) **if_statement** `if ( IDev.GetKeyState(DIK_LCONTROL)&DXKEY_PRESSED )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L104) **binary_expression** `nKey<=DIK_0`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L104) **for_statement** `for ( int nKey=DIK_1; nKey<=DIK_0; nKey++ )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L104) **init_declarator** `nKey=DIK_1`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L104) **update_expression** `nKey++`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L106) **assignment_expression** `m_nChannel = nKey - DIK_1`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L106) **binary_expression** `IDev.GetKeyState(nKey)&DXKEY_UP`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L106) **binary_expression** `nKey - DIK_1`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L106) **call_expression** `IDev.GetKeyState(nKey)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L106) **if_statement** `if (IDev.GetKeyState(nKey)&DXKEY_UP )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L110) **binary_expression** `m_nChannel == LIST_CHANNEL`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L110) **if_statement** `if ( m_nChannel == LIST_CHANNEL ) // 리스트 리포팅 컨트롤`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L112) **binary_expression** `IDev.GetKeyState(DIK_LCONTROL)&DXKEY_PRESSED`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L112) **call_expression** `IDev.GetKeyState(DIK_LCONTROL)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L112) **if_statement** `if ( IDev.GetKeyState(DIK_LCONTROL)&DXKEY_PRESSED )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L114) **binary_expression** `IDev.GetKeyState(DIK_PGUP)&DXKEY_UP`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L114) **call_expression** `IDev.GetKeyState(DIK_PGUP)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L114) **if_statement** `if (IDev.GetKeyState(DIK_PGUP)&DXKEY_UP )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L116) **binary_expression** `1 < m_CurNode`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L116) **if_statement** `if ( 1 < m_CurNode )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L118) **call_expression** `m_ListInfo.IsEnd()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L118) **if_statement** `if ( !m_ListInfo.IsEnd() )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L118) **unary_expression** `!m_ListInfo.IsEnd()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L120) **call_expression** `m_ListInfo.GoPrev ()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L121) **update_expression** `m_CurNode--`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L125) **binary_expression** `IDev.GetKeyState(DIK_PGDN)&DXKEY_UP`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L125) **call_expression** `IDev.GetKeyState(DIK_PGDN)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L125) **if_statement** `if (IDev.GetKeyState(DIK_PGDN)&DXKEY_UP )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L127) **binary_expression** `m_CurNode < int(m_ListInfo.GetAmount())`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L127) **call_expression** `int(m_ListInfo.GetAmount())`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L127) **call_expression** `m_ListInfo.GetAmount()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L127) **if_statement** `if ( m_CurNode < int(m_ListInfo.GetAmount()) )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L129) **call_expression** `m_ListInfo.IsEnd()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L129) **if_statement** `if ( !m_ListInfo.IsEnd() )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L129) **unary_expression** `!m_ListInfo.IsEnd()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L131) **call_expression** `m_ListInfo.GoNext ()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L132) **update_expression** `m_CurNode++`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L136) **binary_expression** `IDev.GetKeyState(DIK_HOME)&DXKEY_UP`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L136) **call_expression** `IDev.GetKeyState(DIK_HOME)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L136) **if_statement** `if (IDev.GetKeyState(DIK_HOME)&DXKEY_UP )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L138) **call_expression** `m_ListInfo.SetHead ()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L139) **assignment_expression** `m_CurNode = 1`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L141) **binary_expression** `IDev.GetKeyState(DIK_END)&DXKEY_UP`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L141) **call_expression** `IDev.GetKeyState(DIK_END)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L141) **if_statement** `if (IDev.GetKeyState(DIK_END)&DXKEY_UP )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L143) **call_expression** `m_ListInfo.SetTail ()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L144) **assignment_expression** `m_CurNode = m_ListInfo.GetAmount ()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L144) **call_expression** `m_ListInfo.GetAmount ()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L150) **binary_expression** `i<MAX_INFO`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L150) **for_statement** `for ( int i=0; i<MAX_INFO; ++i )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L150) **init_declarator** `i=0`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L150) **update_expression** `++i`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L152) **binary_expression** `j<MAX_CHANNEL`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L152) **for_statement** `for ( int j=0; j<MAX_CHANNEL; ++j )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L152) **init_declarator** `j=0`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L152) **update_expression** `++j`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L154) **assignment_expression** `m_Info[j].LeftTime[i] -= fETime`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L154) **binary_expression** `m_Info[j].LeftTime[i] > 0.0f`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L154) **if_statement** `if ( m_Info[j].LeftTime[i] > 0.0f )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L155) **assignment_expression** `m_Info[j].State[i] = EMPTY`


### Render — [L161–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L161-L235)

`void Render ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L163) **if_statement** `if ( !m_pFont )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L163) **return_statement** `return;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L163) **unary_expression** `!m_pFont`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L167) **call_expression** `m_listPosText.begin()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L167) **init_declarator** `iter = m_listPosText.begin()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L168) **call_expression** `m_listPosText.end()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L168) **init_declarator** `iter_end = m_listPosText.end()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L170) **binary_expression** `iter!=iter_end`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L170) **for_statement** `for ( ; iter!=iter_end; iter++ )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L170) **update_expression** `iter++`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L171) **call_expression** `(*iter).strText.c_str()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L171) **call_expression** `D3DCOLOR_ARGB(255,255,255,255)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L171) **call_expression** `const_cast<char*>((*iter).strText.c_str())`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L171) **call_expression** `m_pFont->DrawText ( (*iter).fX, (*iter).fY, D3DCOLOR_ARGB(255,255,255,255), const_cast<char*>((*iter).strText.c_str()) )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L173) **call_expression** `m_listPosText.clear()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L177) **init_declarator** `XPos = 2.f`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L179) **binary_expression** `m_nChannel == LIST_CHANNEL`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L179) **if_statement** `if ( m_nChannel == LIST_CHANNEL ) // 리스트 리포팅 렌더`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L181) **init_declarator** `szChannel[128] = "<string>"`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L182) **call_expression** `StringCchPrintf( szChannel, 128, "<string>", m_CurNode, m_ListInfo.GetAmount () )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L182) **call_expression** `m_ListInfo.GetAmount ()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L183) **call_expression** `D3DCOLOR_ARGB(255,255,255,255)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L183) **call_expression** `m_pFont->DrawText ( XPos, 40.0f, D3DCOLOR_ARGB(255,255,255,255), szChannel )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L185) **init_declarator** `* pInfo = NULL`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L186) **call_expression** `m_ListInfo.GetCurrent ( pInfo )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L187) **if_statement** `if ( pInfo )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L189) **assignment_expression** `fontColor = D3DCOLOR_ARGB(255,255,255,255)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L189) **call_expression** `D3DCOLOR_ARGB(255,255,255,255)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L191) **binary_expression** `i < MAX_INFO`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L191) **for_statement** `for( int i = 0; i < MAX_INFO; i++ )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L191) **init_declarator** `i = 0`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L191) **update_expression** `i++`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L192) **call_expression** `m_pFont->DrawText ( XPos, pInfo->YPos[i], fontColor, pInfo->szInfo[i] )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L197) **init_declarator** `szChannel[128] = "<string>"`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L198) **call_expression** `StringCchPrintf( szChannel, 128, "<string>", m_nChannel )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L199) **call_expression** `D3DCOLOR_ARGB(255,255,255,255)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L199) **call_expression** `m_pFont->DrawText ( XPos, 40.0f, D3DCOLOR_ARGB(255,255,255,255), szChannel )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L201) **binary_expression** `i < MAX_INFO`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L201) **for_statement** `for( int i = 0; i < MAX_INFO; i++ )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L201) **init_declarator** `i = 0`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L201) **update_expression** `i++`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L203) **init_declarator** `&info = m_Info[m_nChannel]`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L207) **if_statement** `if ( info.State[i] )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L210) **binary_expression** `info.State[i] == FIXLINE`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L210) **if_statement** `if ( info.State[i] == FIXLINE )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L212) **assignment_expression** `fontColor = D3DCOLOR_ARGB(255,165,235,255)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L212) **call_expression** `D3DCOLOR_ARGB(255,165,235,255)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L217) **binary_expression** `info.nCur == i`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L217) **if_statement** `if ( info.nCur == i )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L219) **binary_expression** `255.0f * ( info.LeftTime[i] / DELAY_TIME )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L219) **binary_expression** `info.LeftTime[i] / DELAY_TIME`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L219) **call_expression** `DWORD(255.0f * ( info.LeftTime[i] / DELAY_TIME ))`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L219) **init_declarator** `Alpha = DWORD(255.0f * ( info.LeftTime[i] / DELAY_TIME ))`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L220) **assignment_expression** `fontColor = D3DCOLOR_ARGB(Alpha,255,199,172)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L220) **call_expression** `D3DCOLOR_ARGB(Alpha,255,199,172)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L227) **binary_expression** `255.0f * ( info.LeftTime[i] / DELAY_TIME )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L227) **binary_expression** `info.LeftTime[i] / DELAY_TIME`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L227) **call_expression** `DWORD(255.0f * ( info.LeftTime[i] / DELAY_TIME ))`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L227) **init_declarator** `Alpha = DWORD(255.0f * ( info.LeftTime[i] / DELAY_TIME ))`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L228) **assignment_expression** `fontColor = D3DCOLOR_ARGB(Alpha,255,255,255)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L228) **call_expression** `D3DCOLOR_ARGB(Alpha,255,255,255)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L231) **call_expression** `m_pFont->DrawText ( XPos, info.YPos[i], fontColor, info.szInfo[i] )`


### ToView — [L238–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L238-L279)

`void ToView ( const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L241) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L243) **call_expression** `va_start(argList, szFormat)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L244) **call_expression** `StringCbVPrintf ( szBuffer, MAX_STRLENGTH, szFormat, argList )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L245) **call_expression** `va_end(argList)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L248) **assignment_expression** `m_Info[0].nCur = ( m_Info[0].nCur + 1 ) % MAX_INFO`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L248) **binary_expression** `( m_Info[0].nCur + 1 ) % MAX_INFO`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L248) **binary_expression** `m_Info[0].nCur + 1`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L252) **binary_expression** `m_Info[0].State[m_Info[0].nCur] != EMPTY`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L252) **for_statement** `for ( int FullCount = 0; m_Info[0].State[m_Info[0].nCur] != EMPTY; FullCount++ )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L252) **init_declarator** `FullCount = 0`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L252) **update_expression** `FullCount++`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L256) **binary_expression** `FullCount == MAX_INFO`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L256) **if_statement** `if ( FullCount == MAX_INFO )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L261) **binary_expression** `m_Info[0].State[m_Info[0].nCur] == FIXLINE`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L261) **for_statement** `for ( ; m_Info[0].State[m_Info[0].nCur] == FIXLINE; )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L263) **assignment_expression** `m_Info[0].nCur = ( m_Info[0].nCur + 1 ) % MAX_INFO`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L263) **binary_expression** `( m_Info[0].nCur + 1 ) % MAX_INFO`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L263) **binary_expression** `m_Info[0].nCur + 1`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L265) **break_statement** `break;`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L267) **assignment_expression** `m_Info[0].nCur = ( m_Info[0].nCur + 1 ) % MAX_INFO`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L267) **binary_expression** `( m_Info[0].nCur + 1 ) % MAX_INFO`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L267) **binary_expression** `m_Info[0].nCur + 1`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L271) **init_declarator** `szLine[12] = "<string>"`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L272) **call_expression** `StringCchPrintf( szLine, 12, "<string>", m_Info[0].nCur )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L274) **call_expression** `StringCchCopy( m_Info[0].szInfo[m_Info[0].nCur], MAX_STRLENGTH, szLine )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L275) **call_expression** `StringCchCat( m_Info[0].szInfo[m_Info[0].nCur], MAX_STRLENGTH, szBuffer )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L277) **assignment_expression** `m_Info[0].LeftTime[m_Info[0].nCur] = DELAY_TIME`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L278) **assignment_expression** `m_Info[0].State[m_Info[0].nCur] = USING`


### ToView — [L282–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L282-L301)

`void ToView ( int line, const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L285) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L287) **call_expression** `va_start(argList, szFormat)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L288) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L289) **call_expression** `va_end(argList)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L291) **assignment_expression** `line %= MAX_INFO`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L293) **init_declarator** `szLine[12] = "<string>"`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L294) **call_expression** `StringCchPrintf( szLine, 12, "<string>", line )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L296) **call_expression** `StringCchCopy ( m_Info[0].szInfo[line], MAX_STRLENGTH, szLine )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L297) **call_expression** `StringCchCat( m_Info[0].szInfo[line], MAX_STRLENGTH, szBuffer )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L299) **assignment_expression** `m_Info[0].LeftTime[line] = DELAY_TIME`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L300) **assignment_expression** `m_Info[0].State[line] = FIXLINE`


### ToView — [L303–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L303-L324)

`void ToView ( int nChannel, int line, const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L305) **binary_expression** `nChannel<MAX_CHANNEL`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L305) **binary_expression** `nChannel<MAX_CHANNEL && "<string>"`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L305) **call_expression** `GASSERT ( nChannel<MAX_CHANNEL && "<string>" )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L308) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L310) **call_expression** `va_start(argList, szFormat)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L311) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L312) **call_expression** `va_end(argList)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L314) **assignment_expression** `line %= MAX_INFO`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L316) **init_declarator** `szLine[12] = "<string>"`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L317) **call_expression** `StringCchPrintf( szLine, 12, "<string>", line )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L319) **call_expression** `StringCchCopy( m_Info[nChannel].szInfo[line], MAX_STRLENGTH, szLine )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L320) **call_expression** `StringCchCat( m_Info[nChannel].szInfo[line], MAX_STRLENGTH, szBuffer )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L322) **assignment_expression** `m_Info[nChannel].LeftTime[line] = DELAY_TIME`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L323) **assignment_expression** `m_Info[nChannel].State[line] = FIXLINE`


### ToListView — [L326–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L326-L400)

`void ToListView ( const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L329) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L331) **call_expression** `va_start(argList, szFormat)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L332) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L333) **call_expression** `va_end(argList)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L335) **init_declarator** `* pInfo = NULL`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L336) **call_expression** `m_ListInfo.GetTail ( pInfo )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L338) **if_statement** `if ( pInfo )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L341) **assignment_expression** `pInfo->nCur = pInfo->nCur + 1`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L341) **binary_expression** `pInfo->nCur + 1`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L343) **binary_expression** `pInfo->nCur == MAX_INFO`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L343) **if_statement** `if ( pInfo->nCur == MAX_INFO ) // 노드가 꽉 찬경우`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L345) **init_declarator** `bTail = FALSE`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L346) **binary_expression** `m_CurNode == m_ListInfo.GetAmount ()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L346) **call_expression** `m_ListInfo.GetAmount ()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L346) **if_statement** `if ( m_CurNode == m_ListInfo.GetAmount () )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L348) **assignment_expression** `bTail = TRUE`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L353) **binary_expression** `MAX_LISTPAGE == m_ListInfo.GetAmount ()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L353) **call_expression** `m_ListInfo.GetAmount ()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L353) **if_statement** `if ( MAX_LISTPAGE == m_ListInfo.GetAmount () )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L356) **call_expression** `m_ListInfo.GoNext ()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L359) **init_declarator** `* pHeadInfo = NULL`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L360) **call_expression** `m_ListInfo.GetHead ( pHeadInfo )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L361) **call_expression** `SAFE_DELETE ( pHeadInfo )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L362) **call_expression** `m_ListInfo.DelHead ()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L364) **call_expression** `m_ListInfo.GetAmount ()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L364) **if_statement** `if ( !m_ListInfo.GetAmount () )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L364) **unary_expression** `!m_ListInfo.GetAmount ()`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L369) **assignment_expression** `m_CurNode = 0`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L373) **init_declarator** `* pNewInfo = new INFO`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L373) **new_expression** `new INFO`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L374) **call_expression** `pNewInfo->Init ()`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L376) **call_expression** `m_ListInfo.AddTail ( pNewInfo )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L377) **call_expression** `m_ListInfo.GetTail ( pInfo )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L380) **if_statement** `if ( bTail )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L382) **call_expression** `m_ListInfo.SetTail ()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L383) **assignment_expression** `m_CurNode = m_ListInfo.GetAmount ()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L383) **call_expression** `m_ListInfo.GetAmount ()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L386) **assignment_expression** `pInfo->nCur = 0`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L390) **init_declarator** `szLine[16] = "<string>"`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L391) **init_declarator** `nLine = 0`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L392) **call_expression** `StringCchPrintf( szLine, 16, "<string>", nLine++ )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L392) **update_expression** `nLine++`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L394) **call_expression** `StringCchCopy( pInfo->szInfo[pInfo->nCur], MAX_STRLENGTH, szLine )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L395) **call_expression** `StringCchCat( pInfo->szInfo[pInfo->nCur], MAX_STRLENGTH, szBuffer )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L397) **assignment_expression** `pInfo->LeftTime[pInfo->nCur] = DELAY_TIME`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L398) **assignment_expression** `pInfo->State[pInfo->nCur] = FIXLINE`


### ToPos — [L402–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L402-L412)

`void ToPos ( float x, float y, const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L405) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L407) **call_expression** `va_start(argList, szFormat)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L408) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L409) **call_expression** `va_end(argList)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L411) **call_expression** `SPOSTEXT(x,y,szBuffer)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L411) **call_expression** `m_listPosText.push_back ( SPOSTEXT(x,y,szBuffer) )`


### SetLogFileFinalOpen — [L415–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L415-L418)

`void SetLogFileFinalOpen( bool bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L417) **assignment_expression** `m_bLogFileFinalOpen = bUse`


### SetSubjectName_ERROR — [L420–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L420-L423)

`void SetSubjectName_ERROR( BOOL bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L422) **assignment_expression** `m_bSubjectName_ERROR = bUse`


### ToFile — [L426–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L426-L450)

`void ToFile ( const char *szFileName, const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L429) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L431) **call_expression** `va_start(argList, szFormat)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L432) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L433) **call_expression** `va_end(argList)`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L438) **init_declarator** `szFullPathFileName[256] = "<string>"`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L440) **call_expression** `StringCchCopy( szFullPathFileName, 256, m_szFullDir )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L441) **call_expression** `StringCchCat( szFullPathFileName, 256, szFileName )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L444) **assignment_expression** `fp = fopen ( szFullPathFileName, "<string>" )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L444) **call_expression** `fopen ( szFullPathFileName, "<string>" )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L445) **if_statement** `if ( fp )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L447) **call_expression** `fprintf ( fp, "<string>", szBuffer )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L448) **call_expression** `fclose(fp)`


### ToTracingFile — [L452–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L452-L487)

`void ToTracingFile ( const char *szAccountName, const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L455) **binary_expression** `MAX_STRLENGTH+20`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L455) **init_declarator** `szBuffer[MAX_STRLENGTH+20] = "<string>"`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L456) **init_declarator** `szTempBuf[MAX_STRLENGTH] = "<string>"`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L457) **init_declarator** `szFileName[MAX_STRLENGTH] = "<string>"`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L462) **call_expression** `va_start(argList, szFormat)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L463) **call_expression** `StringCbVPrintf(szTempBuf, MAX_STRLENGTH, szFormat, argList)`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L464) **call_expression** `va_end(argList)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L466) **call_expression** `_strdate( date )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L467) **call_expression** `_strtime( time )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L469) **call_expression** `GetCurTime()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L469) **call_expression** `GetCurTime().c_str()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L469) **call_expression** `sprintf( szBuffer, "<string>", GetCurTime().c_str(), szTempBuf )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L474) **init_declarator** `szFullPathFileName[256] = "<string>"`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L475) **call_expression** `sprintf( szFileName, "<string>", szAccountName )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L477) **call_expression** `StringCchCopy( szFullPathFileName, 256, m_szFullDir )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L478) **call_expression** `StringCchCat( szFullPathFileName, 256, szFileName )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L481) **assignment_expression** `fp = fopen ( szFullPathFileName, "<string>" )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L481) **call_expression** `fopen ( szFullPathFileName, "<string>" )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L482) **if_statement** `if ( fp )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L484) **call_expression** `fprintf ( fp, "<string>", szBuffer )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L485) **call_expression** `fclose(fp)`


### GetCurTime — [L489–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L489-L498)

`std::string GetCurTime ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L491) **call_expression** `CTime::GetCurrentTime()`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L491) **init_declarator** `Time = CTime::GetCurrentTime()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L494) **call_expression** `Time.GetDay()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L494) **call_expression** `Time.GetMonth()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L494) **call_expression** `Time.GetYear()`
- [L494–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L494-L495) **call_expression** `strTime.Format ( "<string>", Time.GetYear(), Time.GetMonth(), Time.GetDay(), Time.GetHour(), Time.GetMinute(), Time.GetSecond() )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L495) **call_expression** `Time.GetHour()`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L495) **call_expression** `Time.GetMinute()`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L495) **call_expression** `Time.GetSecond()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L497) **call_expression** `strTime.GetString()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L497) **return_statement** `return strTime.GetString();`


### ToFileWithTime — [L500–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L500-L525)

`void ToFileWithTime ( const char* szFileName, const char* szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L503) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L505) **call_expression** `va_start(argList, szFormat)`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L506) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L507) **call_expression** `va_end(argList)`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L512) **init_declarator** `szFullPathFileName[256] = "<string>"`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L514) **call_expression** `StringCchCopy( szFullPathFileName, 256, m_szFullDir )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L515) **call_expression** `StringCchCat( szFullPathFileName, 256, szFileName )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L518) **assignment_expression** `fp = fopen ( szFullPathFileName, "<string>" )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L518) **call_expression** `fopen ( szFullPathFileName, "<string>" )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L519) **if_statement** `if ( fp )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L521) **call_expression** `GetCurTime ()`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L521) **init_declarator** `strTIME = GetCurTime ()`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L522) **call_expression** `fprintf ( fp, "<string>", strTIME.c_str(), szBuffer )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L522) **call_expression** `strTIME.c_str()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L523) **call_expression** `fclose(fp)`


### ToHackingFile — [L527–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L527-L555)

`void ToHackingFile( const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L530) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L531) **init_declarator** `szFullPathFileName[MAX_STRLENGTH] = "<string>"`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L533) **call_expression** `va_start(argList, szFormat)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L534) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L535) **call_expression** `va_end(argList)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L537) **call_expression** `StringCchCopy( szFullPathFileName, MAX_STRLENGTH, m_szFullDir )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L538) **call_expression** `StringCchCat( szFullPathFileName, MAX_STRLENGTH, "<string>" )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L541) **init_declarator** `bFirst = FALSE`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L542) **call_expression** `fopen( szFullPathFileName, "<string>" )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L542) **if_statement** `if( !fopen( szFullPathFileName, "<string>" ) )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L542) **unary_expression** `!fopen( szFullPathFileName, "<string>" )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L543) **assignment_expression** `bFirst = TRUE`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L544) **assignment_expression** `fp = fopen ( szFullPathFileName, "<string>" )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L544) **call_expression** `fopen ( szFullPathFileName, "<string>" )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L545) **if_statement** `if ( fp )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L547) **call_expression** `GetCurTime()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L547) **init_declarator** `strTIME = GetCurTime()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L549) **if_statement** `if( bFirst )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L550) **call_expression** `fprintf( fp, "<string>" )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L551) **call_expression** `fprintf ( fp, "<string>", strTIME.c_str(), szBuffer )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L551) **call_expression** `strTIME.c_str()`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L553) **call_expression** `fclose(fp)`


### ToBillionUpdateFile — [L557–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L557-L580)

`void ToBillionUpdateFile( const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L560) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L561) **init_declarator** `szFullPathFileName[MAX_STRLENGTH] = "<string>"`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L563) **call_expression** `va_start(argList, szFormat)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L564) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L565) **call_expression** `va_end(argList)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L567) **call_expression** `StringCchCopy( szFullPathFileName, MAX_STRLENGTH, m_szFullDir )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L568) **call_expression** `StringCchCat( szFullPathFileName, MAX_STRLENGTH, "<string>" )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L571) **assignment_expression** `fp = fopen ( szFullPathFileName, "<string>" )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L571) **call_expression** `fopen ( szFullPathFileName, "<string>" )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L572) **if_statement** `if ( fp )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L574) **call_expression** `GetCurTime()`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L574) **init_declarator** `strTIME = GetCurTime()`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L576) **call_expression** `fprintf ( fp, "<string>", strTIME.c_str(), szBuffer )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L576) **call_expression** `strTIME.c_str()`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L578) **call_expression** `fclose(fp)`


### ToLogFile — [L582–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L582-L624)

`void ToLogFile ( const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L584) **binary_expression** `!m_strLogFile.IsEmpty()&&"<string>"`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L584) **call_expression** `GASSERT(!m_strLogFile.IsEmpty()&&"<string>")`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L584) **call_expression** `m_strLogFile.IsEmpty()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L584) **unary_expression** `!m_strLogFile.IsEmpty()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L587) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L589) **call_expression** `va_start(argList, szFormat)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L590) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L591) **call_expression** `va_end(argList)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L594) **assignment_expression** `fp = fopen ( m_strLogFile.GetString(), "<string>" )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L594) **call_expression** `fopen ( m_strLogFile.GetString(), "<string>" )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L594) **call_expression** `m_strLogFile.GetString()`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L595) **if_statement** `if ( fp )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L597) **if_statement** `if ( !m_bLogWrite )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L597) **unary_expression** `!m_bLogWrite`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L599) **if_statement** `if( m_bSubjectName_ERROR )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L601) **call_expression** `fprintf ( fp, "<string>" )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L602) **call_expression** `fprintf ( fp, "<string>" )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L603) **call_expression** `fprintf ( fp, "<string>" )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L607) **call_expression** `fprintf ( fp, "<string>" )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L608) **call_expression** `fprintf ( fp, "<string>" )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L609) **call_expression** `fprintf ( fp, "<string>" )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L612) **call_expression** `fprintf ( fp, "<string>" )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L613) **call_expression** `fprintf ( fp, "<string>", m_strSTARTTIME.GetString() )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L613) **call_expression** `m_strSTARTTIME.GetString()`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L615) **assignment_expression** `m_bLogWrite = true`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L618) **call_expression** `GetCurTime()`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L618) **init_declarator** `strTIME = GetCurTime()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L620) **call_expression** `fprintf ( fp, "<string>", strTIME.c_str(), szBuffer )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L620) **call_expression** `strTIME.c_str()`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L622) **call_expression** `fclose(fp)`


### ClearFile — [L626–636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L626-L636)

`void ClearFile ( const char *szFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L630) **init_declarator** `szFullPathFileName[256] = "<string>"`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L632) **call_expression** `StringCchCopy( szFullPathFileName, 256, m_szFullDir )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L633) **call_expression** `StringCchCat( szFullPathFileName, 256, szFileName )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L635) **call_expression** `DeleteFile ( szFullPathFileName )`


### GetPath — [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L638)

`const char* GetPath ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L638) **return_statement** `return m_szFullDir;`


### OneTimeSceneInit — [L640–694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L640-L694)

`HRESULT OneTimeSceneInit ( const char *szAppPath, bool bLogFileFinalOpen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L642) **call_expression** `FinalCleanup()`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L644) **init_declarator** `szFullPath[MAX_PATH] = {0}`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L645) **call_expression** `StringCchCopy( szFullPath, MAX_PATH, szAppPath )`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L646) **call_expression** `StringCchCat( szFullPath, MAX_PATH, SUBPATH::SAVE_ROOT )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L647) **call_expression** `CreateDirectory ( szFullPath, NULL )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L649) **call_expression** `StringCchCopy( m_szFullDir, MAX_PATH, szAppPath )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L650) **call_expression** `StringCchCat( m_szFullDir, MAX_PATH, SUBPATH::DEBUGINFO_ROOT )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L651) **call_expression** `CreateDirectory ( m_szFullDir, NULL )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L653) **assignment_expression** `m_bLogFileFinalOpen = bLogFileFinalOpen`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L655) **binary_expression** `i<MAX_CHANNEL`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L655) **call_expression** `m_Info[i].Init()`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L655) **for_statement** `for ( int i=0; i<MAX_CHANNEL; i++ )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L655) **init_declarator** `i=0`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L655) **update_expression** `i++`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L657) **assignment_expression** `m_pFont = NULL`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L660) **init_declarator** `* pNewInfo = new INFO`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L660) **new_expression** `new INFO`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L661) **call_expression** `pNewInfo->Init ()`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L662) **call_expression** `m_ListInfo.AddTail ( pNewInfo )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L663) **call_expression** `m_ListInfo.SetTail ()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L665) **assignment_expression** `m_strSTARTTIME = GetCurTime().c_str()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L665) **call_expression** `GetCurTime()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L665) **call_expression** `GetCurTime().c_str()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L678) **call_expression** `CTime::GetCurrentTime()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L678) **init_declarator** `cCurTime = CTime::GetCurrentTime()`
- [L681–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L681-L686) **call_expression** `strFileName.Format( "<string>", cCurTime.GetYear(), cCurTime.GetMonth(), cCurTime.GetDay(), cCurTime.GetHour(), cCurTime.GetMinute() )`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L682) **call_expression** `cCurTime.GetYear()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L683) **call_expression** `cCurTime.GetMonth()`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L684) **call_expression** `cCurTime.GetDay()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L685) **call_expression** `cCurTime.GetHour()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L686) **call_expression** `cCurTime.GetMinute()`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L688) **assignment_expression** `m_strLogName = strFileName`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L689) **call_expression** `m_strLogFile.Format ( "<string>", m_szFullDir, m_strLogName )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L691) **assignment_expression** `m_bLogWrite = false`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L693) **return_statement** `return S_OK;`


### InitDeviceObjects — [L696–705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L696-L705)

`HRESULT InitDeviceObjects ( CD3DFontPar* pFont )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L698) **if_statement** `if ( !pFont )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L698) **return_statement** `return E_FAIL;`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L698) **unary_expression** `!pFont`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L702) **assignment_expression** `m_pFont = pFont`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L704) **return_statement** `return S_OK;`


### FinalCleanup — [L707–739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L707-L739)

`HRESULT FinalCleanup()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L709) **call_expression** `m_ListInfo.SetHead ()`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L710) **call_expression** `m_ListInfo.IsEnd ()`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L710) **unary_expression** `!m_ListInfo.IsEnd ()`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L710) **while_statement** `while ( !m_ListInfo.IsEnd () )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L713) **call_expression** `m_ListInfo.GetCurrent ( pInfo )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L715) **call_expression** `SAFE_DELETE ( pInfo )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L716) **call_expression** `m_ListInfo.GoNext ()`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L718) **call_expression** `m_ListInfo.RemoveAll ()`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L720) **binary_expression** `m_bLogWrite && m_bLogFileFinalOpen`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L720) **if_statement** `if ( m_bLogWrite && m_bLogFileFinalOpen )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L723) **call_expression** `strPROCESS.Format ( "<string>", m_strLogName )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L726) **call_expression** `memset ( &si, 0, sizeof ( STARTUPINFO ) )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L726) **sizeof_expression** `sizeof ( STARTUPINFO )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L727) **assignment_expression** `si.cb = sizeof ( STARTUPINFO )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L727) **sizeof_expression** `sizeof ( STARTUPINFO )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L728) **assignment_expression** `si.dwFlags = 0`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L731) **assignment_expression** `pi.hProcess = NULL`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L732) **assignment_expression** `pi.hThread = NULL`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L733) **call_expression** `CreateProcess ( NULL, strPROCESS.GetBuffer(), NULL, NULL, FALSE, 0, NULL, m_szFullDir, &si, &pi )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L733) **call_expression** `strPROCESS.GetBuffer()`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L734) **call_expression** `CloseHandle( pi.hProcess )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L735) **call_expression** `CloseHandle( pi.hThread )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L738) **return_statement** `return S_OK;`


### TempOnOff — [L745–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L745-L778)

`void TempOnOff( bool bOn, const char* szFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L747) **assignment_expression** `s_bOn = bOn`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L748) **if_statement** `if( s_bOn )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L750) **if_statement** `if( s_fp )`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L752) **call_expression** `fprintf( s_fp, "<string>" )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L753) **call_expression** `fclose( s_fp )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L754) **assignment_expression** `s_fp = NULL`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L758) **call_expression** `SHGetSpecialFolderPath( NULL, szFullPath, CSIDL_PERSONAL, FALSE )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L759) **call_expression** `StringCchCat( szFullPath, MAX_PATH, SUBPATH::SAVE_ROOT )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L760) **call_expression** `StringCchCat( szFullPath, MAX_PATH, szFileName )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L762) **assignment_expression** `s_fp = fopen( szFullPath, "<string>" )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L762) **call_expression** `fopen( szFullPath, "<string>" )`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L764) **if_statement** `if( s_fp )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L765) **call_expression** `fprintf( s_fp, "<string>" )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L767) **assignment_expression** `s_bOn = false`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L771) **if_statement** `if( s_fp )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L773) **call_expression** `fprintf( s_fp, "<string>" )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L774) **call_expression** `fclose( s_fp )`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L775) **assignment_expression** `s_fp = NULL`


### TempToFile — [L780–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L780-L793)

`void TempToFile( const char* szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L782) **binary_expression** `!s_bOn \|\| !s_fp`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L782) **if_statement** `if( !s_bOn \|\| !s_fp )`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L782) **unary_expression** `!s_bOn`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L782) **unary_expression** `!s_fp`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L783) **return_statement** `return;`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L786) **init_declarator** `szBuffer[ MAX_STRLENGTH ] = "<string>"`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L788) **call_expression** `va_start( argList, szFormat )`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L789) **call_expression** `StringCbVPrintf( szBuffer, MAX_STRLENGTH, szFormat, argList )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L790) **call_expression** `va_end( argList )`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L792) **call_expression** `fprintf( s_fp, "<string>", szBuffer )`


### MsgBoxAfx — [L797–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L797-L807)

`void MsgBoxAfx( const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L800) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L802) **call_expression** `va_start(argList, szFormat)`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L803) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L804) **call_expression** `va_end(argList)`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L806) **call_expression** `AfxMessageBox( szBuffer, MB_OK )`


### MsgBox — [L811–821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L811-L821)

`void MsgBox( const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L814) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L816) **call_expression** `va_start(argList, szFormat)`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L817) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L818) **call_expression** `va_end(argList)`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L820) **binary_expression** `MB_OK \| MB_TOPMOST`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L820) **call_expression** `MessageBox( NULL, szBuffer, "<string>", MB_OK \| MB_TOPMOST )`


### MsgBox — [L825–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L825-L835)

`void MsgBox( HWND hWnd, const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L828) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L830) **call_expression** `va_start(argList, szFormat)`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L831) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList )`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L832) **call_expression** `va_end(argList)`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L834) **binary_expression** `MB_OK \| MB_TOPMOST`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L834) **call_expression** `MessageBox( hWnd, szBuffer, "<string>", MB_OK \| MB_TOPMOST )`


### MsgBoxYesNo — [L839–849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L839-L849)

`int MsgBoxYesNo( HWND hWnd, const char *szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L842) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L844) **call_expression** `va_start(argList, szFormat)`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L845) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList )`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L846) **call_expression** `va_end(argList)`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L848) **binary_expression** `MB_YESNO \| MB_TOPMOST`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L848) **call_expression** `MessageBox( hWnd, szBuffer, "<string>", MB_YESNO \| MB_TOPMOST )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L848) **return_statement** `return MessageBox( hWnd, szBuffer, "<string>", MB_YESNO \| MB_TOPMOST );`


### SetErrorParam_Version — [L868–875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L868-L875)

`void SetErrorParam_Version( BOOL bMessageBox, BOOL bWriteLog, std::string strLogFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L870) **assignment_expression** `m_bErrorVersion_MessageBox = bMessageBox`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L871) **assignment_expression** `m_bErrorVersion_WriteLog = bWriteLog`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L873) **call_expression** `strLogFileName.empty()`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L873) **if_statement** `if ( !strLogFileName.empty() )`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L873) **unary_expression** `!strLogFileName.empty()`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L874) **assignment_expression** `strErrorVersion_LogFileName = strLogFileName.c_str()`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L874) **call_expression** `strLogFileName.c_str()`


### SetErrorParam_File — [L877–886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L877-L886)

`void SetErrorParam_File( BOOL bMessageBox, BOOL bWriteLog, BOOL bRemember, BOOL bClipBoard, std::string strLogFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L879) **assignment_expression** `m_bErrorFile_MessageBox = bMessageBox`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L880) **assignment_expression** `m_bErrorFile_WriteLog = bWriteLog`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L881) **assignment_expression** `m_bErrorFile_Remember = bRemember`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L882) **assignment_expression** `m_bErrorFile_ClipBoard = bClipBoard`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L884) **call_expression** `strLogFileName.empty()`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L884) **if_statement** `if ( !strLogFileName.empty() )`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L884) **unary_expression** `!strLogFileName.empty()`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L885) **assignment_expression** `strErrorFile_LogFileName = strLogFileName.c_str()`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L885) **call_expression** `strLogFileName.c_str()`


### SetErrorParam_Code — [L888–895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L888-L895)

`void SetErrorParam_Code( BOOL bMessageBox, BOOL bWriteLog, std::string strLogFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L890) **assignment_expression** `m_bErrorCode_MessageBox = bMessageBox`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L891) **assignment_expression** `m_bErrorCode_WriteLog = bWriteLog`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L893) **call_expression** `strLogFileName.empty()`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L893) **if_statement** `if ( !strLogFileName.empty() )`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L893) **unary_expression** `!strLogFileName.empty()`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L894) **assignment_expression** `strErrorCode_LogFileName = strLogFileName.c_str()`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L894) **call_expression** `strLogFileName.c_str()`


### ErrorVersion — [L897–910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L897-L910)

`void ErrorVersion( const char* szFunction, const char* szFile, DWORD dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L899) **if_statement** `if ( !szFunction )`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L899) **return_statement** `return;`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L899) **unary_expression** `!szFunction`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L900) **if_statement** `if ( !szFile )`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L900) **return_statement** `return;`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L900) **unary_expression** `!szFile`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L903) **call_expression** `GetCurTime()`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L903) **call_expression** `GetCurTime().c_str()`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L903) **call_expression** `sprintf( szTempChar, "<string>", GetCurTime().c_str(), szFunction, szFile, dwVer, dwVer )`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L905) **if_statement** `if ( m_bErrorVersion_MessageBox )`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L906) **call_expression** `MessageBox( NULL, szTempChar, "<string>", MB_OK )`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L908) **if_statement** `if ( m_bErrorVersion_WriteLog )`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L909) **call_expression** `ToFile( strErrorVersion_LogFileName.c_str(), "<string>", szTempChar )`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L909) **call_expression** `strErrorVersion_LogFileName.c_str()`


### ErrorVersion — [L912–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L912-L924)

`void ErrorVersion( const char* szFunction, DWORD dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L914) **if_statement** `if ( !szFunction )`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L914) **return_statement** `return;`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L914) **unary_expression** `!szFunction`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L917) **call_expression** `GetCurTime()`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L917) **call_expression** `GetCurTime().c_str()`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L917) **call_expression** `sprintf( szTempChar, "<string>", GetCurTime().c_str(), szFunction, dwVer, dwVer )`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L919) **if_statement** `if ( m_bErrorVersion_MessageBox )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L920) **call_expression** `MessageBox( NULL, szTempChar, "<string>", MB_OK )`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L922) **if_statement** `if ( m_bErrorVersion_WriteLog )`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L923) **call_expression** `ToFile( strErrorVersion_LogFileName.c_str(), "<string>", szTempChar )`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L923) **call_expression** `strErrorVersion_LogFileName.c_str()`


### ErrorFile — [L926–989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L926-L989)

`void ErrorFile( const char* szFunction, const char* szFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L928) **if_statement** `if ( !szFunction )`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L928) **return_statement** `return;`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L928) **unary_expression** `!szFunction`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L929) **if_statement** `if ( !szFile )`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L929) **return_statement** `return;`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L929) **unary_expression** `!szFile`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L932) **binary_expression** `std::string("<string>")==szFile`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L932) **call_expression** `std::string("<string>")`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L932) **if_statement** `if ( std::string("<string>")==szFile )`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L932) **return_statement** `return;`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L933) **binary_expression** `std::string("<string>")==szFile`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L933) **call_expression** `std::string("<string>")`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L933) **if_statement** `if ( std::string("<string>")==szFile )`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L933) **return_statement** `return;`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L934) **binary_expression** `std::string("<string>")==szFile`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L934) **call_expression** `std::string("<string>")`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L934) **if_statement** `if ( std::string("<string>")==szFile )`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L934) **return_statement** `return;`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L937) **init_declarator** `_strFileName = szFile`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L938) **binary_expression** `_strFileName.find_last_of("<string>") == std::string::npos`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L938) **call_expression** `_strFileName.find_last_of("<string>")`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L938) **if_statement** `if(_strFileName.find_last_of("<string>") == std::string::npos)`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L939) **return_statement** `return;`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L941) **init_declarator** `bFIND = FALSE`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L943) **if_statement** `if ( m_bErrorFile_Remember )`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L945) **call_expression** `m_vecErrorFile.size()`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L945) **init_declarator** `size = m_vecErrorFile.size()`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L946) **binary_expression** `n<size`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L946) **for_statement** `for ( size_t n=0; n<size; ++n )`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L946) **init_declarator** `n=0`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L946) **update_expression** `++n`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L948) **init_declarator** `str = m_vecErrorFile[n]`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L950) **binary_expression** `strcmp( szFile, str.c_str() ) == 0`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L950) **call_expression** `str.c_str()`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L950) **call_expression** `strcmp( szFile, str.c_str() )`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L950) **if_statement** `if ( strcmp( szFile, str.c_str() ) == 0 )`
- [L952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L952) **assignment_expression** `bFIND = true`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L953) **break_statement** `break;`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L958) **if_statement** `if ( !bFIND )`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L958) **unary_expression** `!bFIND`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L961) **call_expression** `GetCurTime()`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L961) **call_expression** `GetCurTime().c_str()`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L961) **call_expression** `sprintf( szTempChar, "<string>", GetCurTime().c_str(), szFunction, szFile )`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L963) **if_statement** `if ( m_bErrorFile_MessageBox )`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L964) **call_expression** `MessageBox( NULL, szTempChar, "<string>", MB_OK )`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L966) **if_statement** `if ( m_bErrorFile_WriteLog )`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L967) **call_expression** `ToFile( strErrorFile_LogFileName.c_str(), "<string>", szTempChar )`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L967) **call_expression** `strErrorFile_LogFileName.c_str()`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L969) **if_statement** `if ( m_bErrorFile_Remember )`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L970) **call_expression** `m_vecErrorFile.push_back( szFile )`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L972) **if_statement** `if ( m_bErrorFile_ClipBoard )`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L974) **call_expression** `OpenClipboard( NULL )`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L974) **if_statement** `if(OpenClipboard( NULL ))`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L979) **call_expression** `EmptyClipboard()`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L980) **assignment_expression** `clipbuffer = GlobalAlloc(GMEM_DDESHARE, strlen( szFile )+1)`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L980) **binary_expression** `strlen( szFile )+1`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L980) **call_expression** `GlobalAlloc(GMEM_DDESHARE, strlen( szFile )+1)`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L980) **call_expression** `strlen( szFile )`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L981) **assignment_expression** `buffer = (char*)GlobalLock(clipbuffer)`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L981) **call_expression** `GlobalLock(clipbuffer)`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L981) **cast_expression** `(char*)GlobalLock(clipbuffer)`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L982) **call_expression** `strcpy(buffer, szFile)`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L983) **call_expression** `GlobalUnlock(clipbuffer)`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L984) **call_expression** `SetClipboardData(CF_TEXT,clipbuffer)`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L985) **call_expression** `CloseClipboard()`


### ErrorCode — [L991–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L991-L1010)

`void ErrorCode( const char* szFunction, const char *szErrorFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L993) **if_statement** `if ( !szFunction )`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L993) **return_statement** `return;`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L993) **unary_expression** `!szFunction`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L996) **init_declarator** `szBuffer[MAX_STRLENGTH] = "<string>"`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L998) **call_expression** `va_start(argList, szErrorFormat)`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L999) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szErrorFormat, argList )`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1000) **call_expression** `va_end(argList)`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1003) **call_expression** `GetCurTime()`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1003) **call_expression** `GetCurTime().c_str()`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1003) **call_expression** `sprintf( szTempChar, "<string>", GetCurTime().c_str(), szFunction, szBuffer )`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1005) **if_statement** `if ( m_bErrorCode_MessageBox )`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1006) **call_expression** `MessageBox( NULL, szTempChar, "<string>", MB_OK )`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1008) **if_statement** `if ( m_bErrorCode_WriteLog )`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1009) **call_expression** `ToFile( strErrorCode_LogFileName.c_str(), "<string>", szTempChar )`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L1009) **call_expression** `strErrorCode_LogFileName.c_str()`


## Global, member initializer and inline expression evidence
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L59) **init_declarator** `m_nChannel = 0`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L61) **init_declarator** `m_szFullDir[MAX_PATH] = "<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L62) **init_declarator** `* m_pFont = NULL`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L65) **init_declarator** `m_CurNode = 1`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L66) **init_declarator** `m_bLogFileFinalOpen = false`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L68) **init_declarator** `m_bLogWrite(false)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L73) **init_declarator** `m_bSubjectName_ERROR = FALSE`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L96) **init_declarator** `DELAY_TIME = 30.0f`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L742) **init_declarator** `s_bOn = false`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L743) **init_declarator** `* s_fp = NULL`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L851) **init_declarator** `strErrorVersion_LogFileName = "<string>"`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L852) **init_declarator** `strErrorFile_LogFileName = "<string>"`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L853) **init_declarator** `strErrorCode_LogFileName = "<string>"`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L855) **init_declarator** `m_bErrorVersion_MessageBox = TRUE`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L856) **init_declarator** `m_bErrorVersion_WriteLog = TRUE`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L858) **init_declarator** `m_bErrorFile_MessageBox = TRUE`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L859) **init_declarator** `m_bErrorFile_WriteLog = TRUE`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L860) **init_declarator** `m_bErrorFile_Remember = TRUE`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L861) **init_declarator** `m_bErrorFile_ClipBoard = TRUE`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L863) **init_declarator** `m_bErrorCode_MessageBox = TRUE`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L864) **init_declarator** `m_bErrorCode_WriteLog = TRUE`


## Call-name cross-reference candidates
- [`AddTail`](../../../symbols/65.md#sym-65c607b575c53ef6bc81f657652ea10afea71558): [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L376), [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L662)
- [`AfxMessageBox`](../../../symbols/d9.md#sym-d972b91c14e79e141ce8490c09cf38511864650b): [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L806)
- [`CloseClipboard`](../../../symbols/7a.md#sym-7a2fb38e8a98a761556499b228109a53fec44674): [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L985)
- [`CloseHandle`](../../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L734), [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L735)
- [`CreateDirectory`](../../../symbols/4a.md#sym-4ab60e363cf671cc14898741e871e19d7489e1f6): [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L647), [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L651)
- [`CreateProcess`](../../../symbols/d8.md#sym-d87c0b36b43c81178bf82f05421a7974783ce7e0): [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L733)
- [`D3DCOLOR_ARGB`](../../../symbols/07.md#sym-071b1627084a8bf38d0598ae54f8db3d8e3ac176): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L171), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L183), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L189), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L199), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L212), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L220), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L228)
- [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L219), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L227)
- [`DelHead`](../../../symbols/bf.md#sym-bf845c6d4f653691587c70bfb1c7cd1692d848b6): [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L362)
- [`DeleteFile`](../../../symbols/14.md#sym-149a30b4c4fbf691fd43ffc73478be22980b04cb): [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp#L635)
