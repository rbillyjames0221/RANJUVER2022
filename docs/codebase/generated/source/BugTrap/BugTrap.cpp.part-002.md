# RanSource/BugTrap/BugTrap.cpp — part 2

[Back to file index](BugTrap.cpp.md)

- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1035) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1036) **return_statement** `return bResult;`


### BT_GetLogFlags — [L1043–1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1043-L1051)

`BUGTRAP_API DWORD APIENTRY BT_GetLogFlags(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1045) **call_expression** `EnterLogFunction(iHandle)`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1045) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1046) **if_statement** `if (! pLogFile)`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1046) **unary_expression** `! pLogFile`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1047) **return_statement** `return BTLF_NONE;`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1048) **call_expression** `pLogFile->GetLogFlags()`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1048) **init_declarator** `dwLogFlags = pLogFile->GetLogFlags()`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1049) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1050) **return_statement** `return dwLogFlags;`


### BT_SetLogFlags — [L1058–1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1058-L1066)

`BUGTRAP_API BOOL APIENTRY BT_SetLogFlags(INT_PTR iHandle, DWORD dwLogFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1060) **call_expression** `EnterLogFunction(iHandle)`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1060) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1061) **if_statement** `if (! pLogFile)`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1061) **unary_expression** `! pLogFile`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1062) **return_statement** `return FALSE;`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1063) **call_expression** `pLogFile->SetLogFlags(dwLogFlags)`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1063) **init_declarator** `bResult = pLogFile->SetLogFlags(dwLogFlags)`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1064) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1065) **return_statement** `return bResult;`


### BT_GetLogLevel — [L1072–1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1072-L1080)

`BUGTRAP_API BUGTRAP_LOGLEVEL APIENTRY BT_GetLogLevel(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1074) **call_expression** `EnterLogFunction(iHandle)`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1074) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1075) **if_statement** `if (! pLogFile)`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1075) **unary_expression** `! pLogFile`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1076) **return_statement** `return BTLL_NONE;`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1077) **call_expression** `pLogFile->GetLogLevel()`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1077) **init_declarator** `eLogLevel = pLogFile->GetLogLevel()`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1078) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1079) **return_statement** `return eLogLevel;`


### BT_SetLogLevel — [L1087–1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1087-L1095)

`BUGTRAP_API BOOL APIENTRY BT_SetLogLevel(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1089) **call_expression** `EnterLogFunction(iHandle)`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1089) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1090) **if_statement** `if (! pLogFile)`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1090) **unary_expression** `! pLogFile`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1091) **return_statement** `return FALSE;`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1092) **call_expression** `pLogFile->SetLogLevel(eLogLevel)`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1092) **init_declarator** `bResult = pLogFile->SetLogLevel(eLogLevel)`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1093) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1094) **return_statement** `return bResult;`


### BT_GetLogEchoMode — [L1101–1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1101-L1109)

`BUGTRAP_API DWORD APIENTRY BT_GetLogEchoMode(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1103) **call_expression** `EnterLogFunction(iHandle)`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1103) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1104) **if_statement** `if (! pLogFile)`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1104) **unary_expression** `! pLogFile`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1105) **return_statement** `return BTLE_NONE;`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1106) **call_expression** `pLogFile->GetLogEchoMode()`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1106) **init_declarator** `dwLogEchoMode = pLogFile->GetLogEchoMode()`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1107) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1108) **return_statement** `return dwLogEchoMode;`


### BT_SetLogEchoMode — [L1116–1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1116-L1124)

`BUGTRAP_API BOOL APIENTRY BT_SetLogEchoMode(INT_PTR iHandle, DWORD dwLogEchoMode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1118) **call_expression** `EnterLogFunction(iHandle)`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1118) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1119) **if_statement** `if (! pLogFile)`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1119) **unary_expression** `! pLogFile`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1120) **return_statement** `return FALSE;`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1121) **call_expression** `pLogFile->SetLogEchoMode(dwLogEchoMode)`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1121) **init_declarator** `bResult = pLogFile->SetLogEchoMode(dwLogEchoMode)`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1122) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1123) **return_statement** `return bResult;`


### BT_CallSehFilter — [L1126–1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1126-L1132)

`BUGTRAP_API void CDECL BT_CallSehFilter(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1129) **call_expression** `RaiseException(EXCEPTION_ACCESS_VIOLATION, 0, 0, NULL)`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1130) **call_expression** `BT_SehFilter(GetExceptionInformation())`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1130) **call_expression** `GetExceptionInformation()`


### BT_CallCppFilter — [L1134–1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1134-L1140)

`BUGTRAP_API void CDECL BT_CallCppFilter(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1137) **call_expression** `RaiseException(EXCEPTION_ACCESS_VIOLATION, 0, 0, NULL)`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1138) **call_expression** `BT_CppFilter(GetExceptionInformation())`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1138) **call_expression** `GetExceptionInformation()`


### BT_CallNetFilter — [L1142–1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1142-L1150)

`BUGTRAP_API void CDECL BT_CallNetFilter(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1146) **call_expression** `RaiseException(EXCEPTION_ACCESS_VIOLATION, 0, 0, NULL)`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1147) **call_expression** `BT_NetFilter(GetExceptionInformation())`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1147) **call_expression** `GetExceptionInformation()`


### BT_InsLogEntry — [L1158–1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1158-L1161)

`BUGTRAP_API BOOL APIENTRY BT_InsLogEntry(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1160) **call_expression** `WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_INSERT, pszEntry)`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1160) **return_statement** `return WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_INSERT, pszEntry);`


### BT_AppLogEntry — [L1169–1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1169-L1172)

`BUGTRAP_API BOOL APIENTRY BT_AppLogEntry(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1171) **call_expression** `WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_APPEND, pszEntry)`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1171) **return_statement** `return WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_APPEND, pszEntry);`


### BT_AppLogEntryF — [L1180–1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1180-L1187)

`BUGTRAP_API BOOL CDECL BT_AppLogEntryF(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszFormat, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1183) **call_expression** `va_start(argList, pszFormat)`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1184) **call_expression** `WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_APPEND, pszFormat, argList)`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1184) **init_declarator** `bResult = WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_APPEND, pszFormat, argList)`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1185) **call_expression** `va_end(argList)`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1186) **return_statement** `return bResult;`


### BT_AppLogEntryV — [L1196–1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1196-L1199)

`BUGTRAP_API BOOL APIENTRY BT_AppLogEntryV(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszFormat, va_list argList)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1198) **call_expression** `WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_APPEND, pszFormat, argList)`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1198) **return_statement** `return WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_APPEND, pszFormat, argList);`


### BT_InsLogEntryF — [L1207–1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1207-L1214)

`BUGTRAP_API BOOL CDECL BT_InsLogEntryF(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszFormat, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1210) **call_expression** `va_start(argList, pszFormat)`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1211) **call_expression** `WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_INSERT, pszFormat, argList)`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1211) **init_declarator** `bResult = WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_INSERT, pszFormat, argList)`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1212) **call_expression** `va_end(argList)`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1213) **return_statement** `return bResult;`


### BT_InsLogEntryV — [L1223–1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1223-L1226)

`BUGTRAP_API BOOL APIENTRY BT_InsLogEntryV(INT_PTR iHandle, BUGTRAP_LOGLEVEL eLogLevel, PCTSTR pszFormat, va_list argList)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1225) **call_expression** `WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_INSERT, pszFormat, argList)`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1225) **return_statement** `return WriteLogEntry(iHandle, eLogLevel, CLogFile::EM_INSERT, pszFormat, argList);`


### BT_ClearLog — [L1232–1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1232-L1241)

`BUGTRAP_API BOOL APIENTRY BT_ClearLog(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1234) **call_expression** `EnterLogFunction(iHandle)`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1234) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1235) **if_statement** `if (! pLogFile)`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1235) **unary_expression** `! pLogFile`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1236) **return_statement** `return FALSE;`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1238) **call_expression** `pLogFile->ClearEntries()`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1238) **init_declarator** `bResult = pLogFile->ClearEntries()`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1239) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1240) **return_statement** `return bResult;`


### BT_GetDumpType — [L1246–1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1246-L1249)

`BUGTRAP_API DWORD APIENTRY BT_GetDumpType(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1248) **return_statement** `return g_eDumpType;`


### BT_SetDumpType — [L1254–1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1254-L1257)

`BUGTRAP_API void APIENTRY BT_SetDumpType(DWORD dwDumpType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1256) **assignment_expression** `g_eDumpType = (MINIDUMP_TYPE)dwDumpType`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1256) **cast_expression** `(MINIDUMP_TYPE)dwDumpType`


### BT_GetActivityType — [L1262–1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1262-L1265)

`BUGTRAP_API BUGTRAP_ACTIVITY APIENTRY BT_GetActivityType(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1264) **return_statement** `return g_eActivityType;`


### BT_GetExitMode — [L1271–1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1271-L1274)

`BUGTRAP_API BUGTRAP_EXITMODE APIENTRY BT_GetExitMode(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1273) **return_statement** `return g_eExitMode;`


### BT_GetReportFormat — [L1279–1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1279-L1282)

`BUGTRAP_API BUGTRAP_REPORTFORMAT APIENTRY BT_GetReportFormat(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1281) **return_statement** `return g_eReportFormat;`


### BT_SetReportFormat — [L1287–1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1287-L1290)

`BUGTRAP_API void APIENTRY BT_SetReportFormat(BUGTRAP_REPORTFORMAT eReportFormat)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1289) **assignment_expression** `g_eReportFormat = eReportFormat`


### BT_SetActivityType — [L1295–1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1295-L1298)

`BUGTRAP_API void APIENTRY BT_SetActivityType(BUGTRAP_ACTIVITY eActivityType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1297) **assignment_expression** `g_eActivityType = eActivityType`


### BT_SetExitMode — [L1304–1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1304-L1307)

`BUGTRAP_API void APIENTRY BT_SetExitMode(BUGTRAP_EXITMODE eExitMode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1306) **assignment_expression** `g_eExitMode = eExitMode`


### BT_GetReportFilePath — [L1312–1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1312-L1317)

`BUGTRAP_API PCTSTR APIENTRY BT_GetReportFilePath(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1314) **binary_expression** `*g_szReportFilePath == _T("<string>")`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1314) **call_expression** `_T("<string>")`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1314) **if_statement** `if (*g_szReportFilePath == _T("<string>"))`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1315) **call_expression** `SetDefaultReportPath()`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1316) **return_statement** `return g_szReportFilePath;`


### BT_SetReportFilePath — [L1322–1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1322-L1328)

`BUGTRAP_API void APIENTRY BT_SetReportFilePath(PCTSTR pszReportFilePath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1324) **binary_expression** `pszReportFilePath && *pszReportFilePath`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1324) **if_statement** `if (pszReportFilePath && *pszReportFilePath)`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1325) **call_expression** `_tcscpy_s(g_szReportFilePath, countof(g_szReportFilePath), pszReportFilePath)`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1325) **call_expression** `countof(g_szReportFilePath)`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1327) **call_expression** `SetDefaultReportPath()`


### BT_GetMailProfile — [L1333–1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1333-L1336)

`BUGTRAP_API PCTSTR APIENTRY BT_GetMailProfile(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1335) **return_statement** `return g_szMailProfile;`


### BT_SetMailProfile — [L1342–1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1342-L1352)

`BUGTRAP_API void APIENTRY BT_SetMailProfile(PCTSTR pszMailProfile, PCTSTR pszMailPassword)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1344) **if_statement** `if (pszMailProfile)`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1345) **call_expression** `_tcscpy_s(g_szMailProfile, countof(g_szMailProfile), pszMailProfile)`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1345) **call_expression** `countof(g_szMailProfile)`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1347) **assignment_expression** `*g_szMailProfile = _T("<string>")`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1347) **call_expression** `_T("<string>")`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1348) **if_statement** `if (pszMailPassword)`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1349) **call_expression** `_tcscpy_s(g_szMailPassword, countof(g_szMailPassword), pszMailPassword)`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1349) **call_expression** `countof(g_szMailPassword)`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1351) **assignment_expression** `*g_szMailPassword = _T("<string>")`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1351) **call_expression** `_T("<string>")`


### BT_OpenLogFile — [L1359–1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1359-L1399)

`BUGTRAP_API INT_PTR APIENTRY BT_OpenLogFile(PCTSTR pszLogFileName, BUGTRAP_LOGFORMAT eLogFormat)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1362) **switch_statement** `switch (eLogFormat)`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1364) **case_statement** `case BTLF_TEXT`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1365) **assignment_expression** `pLogFile = new CTextLogFile()`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1365) **new_expression** `new CTextLogFile()`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1366) **break_statement** `break;`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1367) **case_statement** `case BTLF_XML`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1368) **assignment_expression** `pLogFile = new CXmlLogFile()`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1368) **new_expression** `new CXmlLogFile()`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1369) **break_statement** `break;`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1370) **case_statement** `case BTLF_STREAM`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1371) **assignment_expression** `pLogFile = new CLogStream()`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1371) **new_expression** `new CLogStream()`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1372) **break_statement** `break;`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1373) **case_statement** `default`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1374) **call_expression** `_ASSERT(FALSE)`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1375) **return_statement** `return NULL;`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1377) **init_declarator** `nCount = 0`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1378) **binary_expression** `pLogFile != NULL`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1378) **if_statement** `if (pLogFile != NULL)`
- [L1380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1380) **call_expression** `EnterLogFunction()`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1381) **call_expression** `pLogFile->SetLogFileName(pszLogFileName)`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1382) **assignment_expression** `pszLogFileName = pLogFile->GetLogFileName()`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1382) **call_expression** `pLogFile->GetLogFileName()`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1383) **call_expression** `CreateParentFolder(pszLogFileName)`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1383) **if_statement** `if (CreateParentFolder(pszLogFileName) && pLogFile->LoadEntries())`
- [L1383–1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1383-L1384) **binary_expression** `CreateParentFolder(pszLogFileName) && pLogFile->LoadEntries()`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1384) **call_expression** `pLogFile->LoadEntries()`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1386) **call_expression** `EnterCriticalSection(&g_csMutualLogAccess)`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1387) **call_expression** `g_arrLogFiles.AddItem(pLogFile)`
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1388) **assignment_expression** `nCount = g_arrLogFiles.GetCount()`
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1388) **call_expression** `g_arrLogFiles.GetCount()`
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1389) **call_expression** `LeaveCriticalSection(&g_csMutualLogAccess)`
- [L1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1391) **call_expression** `LeaveLogFunction()`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1393) **binary_expression** `nCount == 0`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1393) **if_statement** `if (nCount == 0)`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1395) **delete_expression** `delete pLogFile`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1396) **assignment_expression** `pLogFile = NULL`
- [L1398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1398) **return_statement** `return nCount;`


### BT_CloseLogFile — [L1405–1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1405-L1414)

`BUGTRAP_API BOOL APIENTRY BT_CloseLogFile(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1407) **call_expression** `BT_FlushLogFile(iHandle)`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1409) **call_expression** `EnterCriticalSection(&g_csMutualLogAccess)`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1410) **binary_expression** `iHandle <= (INT_PTR)g_arrLogFiles.GetCount()`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1410) **binary_expression** `iHandle >= 1`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1410) **binary_expression** `iHandle >= 1 && iHandle <= (INT_PTR)g_arrLogFiles.GetCount()`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1410) **call_expression** `g_arrLogFiles.GetCount()`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1410) **cast_expression** `(INT_PTR)g_arrLogFiles.GetCount()`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1410) **if_statement** `if (iHandle >= 1 && iHandle <= (INT_PTR)g_arrLogFiles.GetCount())`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1411) **binary_expression** `iHandle-1`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1411) **call_expression** `g_arrLogFiles.DeleteItem(iHandle-1)`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1412) **call_expression** `LeaveCriticalSection(&g_csMutualLogAccess)`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1413) **return_statement** `return TRUE;`


### BT_FlushLogFile — [L1420–1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1420-L1428)

`BUGTRAP_API BOOL APIENTRY BT_FlushLogFile(INT_PTR iHandle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1422) **call_expression** `EnterLogFunction(iHandle)`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1422) **init_declarator** `* pLogFile = EnterLogFunction(iHandle)`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1423) **if_statement** `if (! pLogFile)`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1423) **unary_expression** `! pLogFile`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1424) **return_statement** `return FALSE;`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1425) **call_expression** `pLogFile->SaveEntries(false)`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1425) **init_declarator** `bResult = pLogFile->SaveEntries(false)`
- [L1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1426) **call_expression** `LeaveLogFunction(pLogFile)`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1427) **return_statement** `return bResult;`


### BT_GetUserMessage — [L1433–1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1433-L1436)

`BUGTRAP_API PCTSTR APIENTRY BT_GetUserMessage(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1435) **return_statement** `return g_strUserMessage;`


### BT_SetUserMessage — [L1441–1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1441-L1444)

`BUGTRAP_API void APIENTRY BT_SetUserMessage(PCTSTR pszUserMessage)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1443) **assignment_expression** `g_strUserMessage = pszUserMessage`


### BT_SetUserMessageFromCode — [L1449–1472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1449-L1472)

`BUGTRAP_API void APIENTRY BT_SetUserMessageFromCode(DWORD dwErrorCode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1451) **init_declarator** `pszMessageBuffer = NULL`
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1452) **binary_expression** `FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS`
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1452) **binary_expression** `FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS \| FORMAT_MESSAGE_FROM_SYSTEM`
- [L1452–1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1452-L1454) **call_expression** `FormatMessage(FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS \| FORMAT_MESSAGE_FROM_SYSTEM, NULL, dwErrorCode, MAKELANGID(LANG_NEUTRAL, SUBLANG_NEUTRAL), (PTSTR)&pszMessageBuffer, 0, NULL)`
- [L1452–1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1452-L1454) **init_declarator** `dwNumChars = FormatMessage(FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS \| FORMAT_MESSAGE_FROM_SYSTEM, NULL, dwErrorCode, MAKELANGID(LANG_NEUTRAL, SUBLANG_NEUTRAL), (PTSTR)&pszMessageBuffer, 0, NULL)`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1453) **call_expression** `MAKELANGID(LANG_NEUTRAL, SUBLANG_NEUTRAL)`
- [L1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1454) **binary_expression** `(PTSTR)&pszMessageBuffer`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1455) **binary_expression** `32 + dwNumChars`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1455) **conditional_expression** `dwNumChars ? 32 + dwNumChars : 128`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1455) **init_declarator** `strTemp(dwNumChars ? 32 + dwNumChars : 128)`
- [L1457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1457) **call_expression** `_T("<string>")`
- [L1457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1457) **call_expression** `_stprintf_s(szErrorCode, countof(szErrorCode), _T("<string>"), dwErrorCode)`
- [L1457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1457) **call_expression** `countof(szErrorCode)`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1458) **binary_expression** `strTemp << szErrorCode`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1459) **if_statement** `if (pszMessageBuffer)`
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1461) **call_expression** `TrimSpaces(pszMessageBuffer)`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1462) **binary_expression** `strTemp << pszMessageBuffer`
- [L1463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1463) **call_expression** `LocalFree(pszMessageBuffer)`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1468) **call_expression** `LoadString(g_hInstance, IDS_UNDEFINED_ERROR, szErrorMessage, countof(szErrorMessage))`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1468) **call_expression** `countof(szErrorMessage)`
- [L1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1469) **binary_expression** `strTemp << szErrorMessage`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1471) **assignment_expression** `g_strUserMessage = strTemp`


### BT_ReadVersionInfo — [L1478–1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1478-L1540)

`BUGTRAP_API BOOL APIENTRY BT_ReadVersionInfo(HMODULE hModule)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1481) **binary_expression** `GetModuleFileName(hModule, szModuleFileName, countof(szModuleFileName)) == 0`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1481) **call_expression** `GetModuleFileName(hModule, szModuleFileName, countof(szModuleFileName))`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1481) **call_expression** `countof(szModuleFileName)`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1481) **if_statement** `if (GetModuleFileName(hModule, szModuleFileName, countof(szModuleFileName)) == 0)`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1482) **return_statement** `return FALSE;`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1484) **assignment_expression** `dwSize = GetFileVersionInfoSize(szModuleFileName, &dwHandle)`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1484) **call_expression** `GetFileVersionInfoSize(szModuleFileName, &dwHandle)`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1485) **binary_expression** `dwSize == 0`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1485) **if_statement** `if (dwSize == 0)`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1486) **return_statement** `return FALSE;`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1487) **init_declarator** `pVersionInfo = new BYTE[dwSize]`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1487) **new_expression** `new BYTE[dwSize]`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1488) **binary_expression** `pVersionInfo == NULL`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1488) **if_statement** `if (pVersionInfo == NULL)`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1489) **return_statement** `return FALSE;`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1490) **init_declarator** `bResult = FALSE`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1498) **call_expression** `GetFileVersionInfo(szModuleFileName, dwHandle, dwSize, pVersionInfo)`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1498) **if_statement** `if (GetFileVersionInfo(szModuleFileName, dwHandle, dwSize, pVersionInfo) && VerQueryValue(pVersionInfo, _T("<string>"), (void**)&pTranslation, &uTranslationLength))`
- [L1498–1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1498-L1499) **binary_expression** `GetFileVersionInfo(szModuleFileName, dwHandle, dwSize, pVersionInfo) && VerQueryValue(pVersionInfo, _T("<string>"), (void**)&pTranslation, &uTranslationLength)`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1499) **call_expression** `VerQueryValue(pVersionInfo, _T("<string>"), (void**)&pTranslation, &uTranslationLength)`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1499) **call_expression** `_T("<string>")`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1499) **cast_expression** `(void**)&pTranslation`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1501) **call_expression** `GetUserDefaultLangID()`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1501) **init_declarator** `lidDefault = GetUserDefaultLangID()`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1502) **binary_expression** `uTranslationLength / sizeof(LANGANDCODEPAGE)`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1502) **init_declarator** `iNumItems = uTranslationLength / sizeof(LANGANDCODEPAGE)`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1502) **sizeof_expression** `sizeof(LANGANDCODEPAGE)`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1503) **init_declarator** `iDefaultItem = MAXSIZE_T`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1503) **init_declarator** `iItemPos = 0`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1503) **init_declarator** `iNeutralItem = MAXSIZE_T`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1504) **binary_expression** `iItemPos < iNumItems`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1504) **while_statement** `while (iItemPos < iNumItems)`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1506) **binary_expression** `pTranslation[iItemPos].wLanguage == lidDefault`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1506) **if_statement** `if (pTranslation[iItemPos].wLanguage == lidDefault)`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1507) **assignment_expression** `iDefaultItem = iItemPos`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1508) **binary_expression** `pTranslation[iItemPos].wLanguage == MAKELANGID(LANG_NEUTRAL, LANG_NEUTRAL)`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1508) **call_expression** `MAKELANGID(LANG_NEUTRAL, LANG_NEUTRAL)`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1508) **if_statement** `if (pTranslation[iItemPos].wLanguage == MAKELANGID(LANG_NEUTRAL, LANG_NEUTRAL))`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1509) **assignment_expression** `iNeutralItem = iItemPos`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1510) **update_expression** `++iItemPos`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1512) **binary_expression** `iDefaultItem != MAXSIZE_T`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1512) **if_statement** `if (iDefaultItem != MAXSIZE_T)`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1513) **assignment_expression** `iItemPos = iDefaultItem`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1514) **binary_expression** `iNeutralItem != MAXSIZE_T`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1514) **if_statement** `if (iNeutralItem != MAXSIZE_T)`
- [L1515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1515) **assignment_expression** `iItemPos = iNeutralItem`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1516) **binary_expression** `iNumItems > 0`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1516) **if_statement** `if (iNumItems > 0)`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1517) **assignment_expression** `iItemPos = 0`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1519) **assignment_expression** `iItemPos = MAXSIZE_T`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1520) **binary_expression** `iItemPos != MAXSIZE_T`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1520) **if_statement** `if (iItemPos != MAXSIZE_T)`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1525) **call_expression** `_T("<string>")`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1525) **call_expression** `_stprintf_s(szSubBlock, countof(szSubBlock), _T("<string>"), pTranslation[iItemPos].wLanguage, pTranslation[iItemPos].wCodePage)`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1525) **call_expression** `countof(szSubBlock)`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1526) **call_expression** `VerQueryValue(pVersionInfo, szSubBlock, (void**)&pszValue, &uValueLength)`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1526) **cast_expression** `(void**)&pszValue`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1526) **if_statement** `if (VerQueryValue(pVersionInfo, szSubBlock, (void**)&pszValue, &uValueLength))`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1528) **assignment_expression** `bResult = TRUE`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1529) **call_expression** `BT_SetAppName(pszValue)`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1530) **call_expression** `_T("<string>")`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1530) **call_expression** `_stprintf_s(szSubBlock, countof(szSubBlock), _T("<string>"), pTranslation[iItemPos].wLanguage, pTranslation[iItemPos].wCodePage)`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1530) **call_expression** `countof(szSubBlock)`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1531) **call_expression** `VerQueryValue(pVersionInfo, szSubBlock, (void**)&pszValue, &uValueLength)`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1531) **cast_expression** `(void**)&pszValue`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1531) **if_statement** `if (VerQueryValue(pVersionInfo, szSubBlock, (void**)&pszValue, &uValueLength))`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1532) **call_expression** `BT_SetAppVersion(pszValue)`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1534) **call_expression** `BT_SetAppVersion(NULL)`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1538) **delete_expression** `delete[] pVersionInfo`
- [L1539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1539) **return_statement** `return bResult;`


### GetOriginalSUEF — [L1546–1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1546-L1556)

`static inline PFSetUnhandledExceptionFilter GetOriginalSUEF(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1549) **if_statement** `if (! g_bInDllMain)`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1549) **unary_expression** `! g_bInDllMain`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1550) **call_expression** `g_ModuleImportTable.GetOriginalProcAddress()`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1550) **return_statement** `return g_ModuleImportTable.GetOriginalProcAddress();`
- [L1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1552) **return_statement** `return &SetUnhandledExceptionFilter;`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1554) **call_expression** `g_ModuleImportTable.GetOriginalProcAddress()`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1554) **return_statement** `return g_ModuleImportTable.GetOriginalProcAddress();`


### OverrideSUEF — [L1562–1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1562-L1571)

`static inline void OverrideSUEF(HMODULE hModule)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1565) **binary_expression** `! g_bInDllMain && (g_dwFlags & BTF_INTERCEPTSUEF)`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1565) **binary_expression** `g_dwFlags & BTF_INTERCEPTSUEF`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1565) **if_statement** `if (! g_bInDllMain && (g_dwFlags & BTF_INTERCEPTSUEF))`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1565) **unary_expression** `! g_bInDllMain`
- [L1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1566) **call_expression** `g_ModuleImportTable.Override(hModule)`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1568) **binary_expression** `g_dwFlags & BTF_INTERCEPTSUEF`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1568) **if_statement** `if (g_dwFlags & BTF_INTERCEPTSUEF)`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1569) **call_expression** `g_ModuleImportTable.Override(hModule)`


### RestoreSUEF — [L1577–1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1577-L1585)

`static inline void RestoreSUEF(HMODULE hModule)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1580) **if_statement** `if (! g_bInDllMain)`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1580) **unary_expression** `! g_bInDllMain`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1581) **call_expression** `g_ModuleImportTable.Restore(hModule)`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1583) **call_expression** `g_ModuleImportTable.Restore(hModule)`


### InterceptSUEF — [L1592–1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1592-L1595)

`static void inline InterceptSUEF(HMODULE hModule, BOOL bOverride)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1594) **call_expression** `g_ModuleImportTable.Intercept(hModule, bOverride)`


### BT_InstallSehFilter — [L1600–1611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1600-L1611)

`BUGTRAP_API LPTOP_LEVEL_EXCEPTION_FILTER APIENTRY BT_InstallSehFilter(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1603) **call_expression** `GetOriginalSUEF()`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1603) **init_declarator** `pfnSetUnhandledExceptionFilter = GetOriginalSUEF()`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1604) **binary_expression** `pfnSetUnhandledExceptionFilter != NULL`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1604) **call_expression** `_ASSERTE(pfnSetUnhandledExceptionFilter != NULL)`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1605) **call_expression** `(*pfnSetUnhandledExceptionFilter)(BT_SehFilter)`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1605) **init_declarator** `pfnOldExceptionFilter = (*pfnSetUnhandledExceptionFilter)(BT_SehFilter)`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1606) **binary_expression** `pfnOldExceptionFilter != BT_SehFilter`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1606) **if_statement** `if (pfnOldExceptionFilter != BT_SehFilter)`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1607) **assignment_expression** `g_pfnOldExceptionFilter = pfnOldExceptionFilter`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1609) **call_expression** `OverrideSUEF(NULL)`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1610) **return_statement** `return g_pfnOldExceptionFilter;`


### BT_UninstallSehFilter — [L1613–1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1613-L1622)

`BUGTRAP_API void APIENTRY BT_UninstallSehFilter(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1616) **call_expression** `RestoreSUEF(NULL)`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1618) **call_expression** `GetOriginalSUEF()`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1618) **init_declarator** `pfnSetUnhandledExceptionFilter = GetOriginalSUEF()`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1619) **binary_expression** `pfnSetUnhandledExceptionFilter != NULL`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1619) **call_expression** `_ASSERTE(pfnSetUnhandledExceptionFilter != NULL)`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1620) **call_expression** `(*pfnSetUnhandledExceptionFilter)(g_pfnOldExceptionFilter)`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1621) **assignment_expression** `g_pfnOldExceptionFilter = NULL`


### BT_InterceptSUEF — [L1628–1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1628-L1631)

`BUGTRAP_API void BT_InterceptSUEF(HMODULE hModule, BOOL bOverride)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1630) **call_expression** `InterceptSUEF(hModule, bOverride)`


### GetDialogMessage — [L1637–1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1637-L1648)

`static CStrHolder* GetDialogMessage(BUGTRAP_DIALOGMESSAGE eDialogMessage)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1639) **switch_statement** `switch (eDialogMessage)`
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1641) **case_statement** `case BTDM_INTRO1`
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1642) **return_statement** `return &g_strFirstIntroMesage;`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1643) **case_statement** `case BTDM_INTRO2`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1644) **return_statement** `return &g_strSecondIntroMesage;`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1645) **case_statement** `default`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1646) **return_statement** `return NULL;`


### BT_GetDialogMessage — [L1654–1661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1654-L1661)

`BUGTRAP_API LPCTSTR APIENTRY BT_GetDialogMessage(BUGTRAP_DIALOGMESSAGE eDialogMessage)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1656) **call_expression** `GetDialogMessage(eDialogMessage)`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1656) **init_declarator** `* pstrDialogMessage = GetDialogMessage(eDialogMessage)`
- [L1657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1657) **binary_expression** `pstrDialogMessage == NULL`
- [L1657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1657) **binary_expression** `pstrDialogMessage == NULL \|\| pstrDialogMessage->IsEmpty()`
- [L1657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1657) **call_expression** `pstrDialogMessage->IsEmpty()`
- [L1657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1657) **if_statement** `if (pstrDialogMessage == NULL \|\| pstrDialogMessage->IsEmpty())`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1658) **return_statement** `return NULL;`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1660) **binary_expression** `(PCTSTR)*pstrDialogMessage`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1660) **return_statement** `return (PCTSTR)*pstrDialogMessage;`


### BT_SetDialogMessage — [L1667–1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1667-L1677)

`BUGTRAP_API void APIENTRY BT_SetDialogMessage(BUGTRAP_DIALOGMESSAGE eDialogMessage, LPCTSTR pszMessage)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1669) **call_expression** `GetDialogMessage(eDialogMessage)`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1669) **init_declarator** `* pstrDialogMessage = GetDialogMessage(eDialogMessage)`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1670) **binary_expression** `pstrDialogMessage != NULL`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1670) **if_statement** `if (pstrDialogMessage != NULL)`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1672) **binary_expression** `pszMessage && *pszMessage`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1672) **if_statement** `if (pszMessage && *pszMessage)`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1673) **assignment_expression** `*pstrDialogMessage = pszMessage`
- [L1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1675) **call_expression** `pstrDialogMessage->Free()`


### GetRootKey — [L1686–1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1686-L1730)

`static BOOL GetRootKey(PCTSTR pszRegKey, HKEY& hRootKey, PCTSTR& pszRootName, PCTSTR& pszRegPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1698–1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1698-L1710) **init_declarator** `arrRegKeySynonyms[] = { { HKEY_CLASSES_ROOT, _T("<string>"), _T("<string>") }, { HKEY_CLASSES_ROOT, _T("<string>"), _T("<string>") }, { HKEY_CURRENT_USER, _T("<string>"), _T("<string>") }, { HKEY_CURRENT_USER, _T("<string>"), _T("<string>") }, { HKEY_LOCAL_MACHINE, _T("<string>"), _T("<string>") }, { HKEY_LOCAL_MACHINE, _T("<string>"), _T("<string>") }, { HKEY_USERS, _T("<string>"), _T("<string>") }, { HKEY_USERS, _T("<string>"), _T("<string>") }, { HKEY_CURRENT_CONFIG, _T("<string>"), _T("<string>") }, { HKEY_CURRENT_CONFIG, _T("<string>"), _T("<string>") } }`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1700) **call_expression** `_T("<string>")`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1701) **call_expression** `_T("<string>")`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1702) **call_expression** `_T("<string>")`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1703) **call_expression** `_T("<string>")`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1704) **call_expression** `_T("<string>")`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1705) **call_expression** `_T("<string>")`
- [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1706) **call_expression** `_T("<string>")`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1707) **call_expression** `_T("<string>")`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1708) **call_expression** `_T("<string>")`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1709) **call_expression** `_T("<string>")`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1711) **binary_expression** `iItemNum < countof(arrRegKeySynonyms)`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1711) **call_expression** `countof(arrRegKeySynonyms)`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1711) **for_statement** `for (size_t iItemNum = 0; iItemNum < countof(arrRegKeySynonyms); ++iItemNum)`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1711) **init_declarator** `iItemNum = 0`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1711) **update_expression** `++iItemNum`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1713) **binary_expression** `arrRegKeySynonyms + iItemNum`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1713) **init_declarator** `* pRegKeySynonym = arrRegKeySynonyms + iItemNum`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1714) **init_declarator** `pszName = pRegKeySynonym->pszName`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1715) **call_expression** `_tcslen(pszName)`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1715) **init_declarator** `nNameLength = _tcslen(pszName)`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1716) **binary_expression** `_tcsnicmp(pszRegKey, pszName, nNameLength) == 0`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1716) **call_expression** `_tcsnicmp(pszRegKey, pszName, nNameLength)`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1716) **if_statement** `if (_tcsnicmp(pszRegKey, pszName, nNameLength) == 0)`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1718) **binary_expression** `pszRegKey[nNameLength] == _T("<string>")`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1718) **call_expression** `_T("<string>")`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1718) **if_statement** `if (pszRegKey[nNameLength] == _T("<string>"))`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1719) **assignment_expression** `pszRegPath = pszRegKey + nNameLength + 1`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1719) **binary_expression** `pszRegKey + nNameLength`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1719) **binary_expression** `pszRegKey + nNameLength + 1`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1720) **binary_expression** `pszRegKey[nNameLength] == _T("<string>")`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1720) **call_expression** `_T("<string>")`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1720) **if_statement** `if (pszRegKey[nNameLength] == _T("<string>"))`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1721) **assignment_expression** `pszRegPath = pszRegKey + nNameLength`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1721) **binary_expression** `pszRegKey + nNameLength`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1723) **continue_statement** `continue;`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1724) **assignment_expression** `hRootKey = pRegKeySynonym->hKey`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1725) **assignment_expression** `pszRootName = pRegKeySynonym->pszFullName`
- [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1726) **return_statement** `return TRUE;`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1729) **return_statement** `return FALSE;`


### FlushRegData — [L1773–1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1773-L1781)

`static void FlushRegData(REGEXPORT_DATA& rRegData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1775) **binary_expression** `rRegData.dwFileBufferPos > 0`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1775) **if_statement** `if (rRegData.dwFileBufferPos > 0)`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1778) **binary_expression** `rRegData.dwFileBufferPos * sizeof(TCHAR)`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1778) **call_expression** `WriteFile(rRegData.hFile, rRegData.arrFileBuffer, rRegData.dwFileBufferPos * sizeof(TCHAR), &dwNumWritten, NULL)`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1778) **sizeof_expression** `sizeof(TCHAR)`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1779) **assignment_expression** `rRegData.dwFileBufferPos = 0`


### WriteRegData — [L1792–1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1792-L1803)

`static DWORD WriteRegData(REGEXPORT_DATA& rRegData, const BYTE* pbData, DWORD dwDataSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1794) **init_declarator** `dwNumBytes = 0`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1795) **binary_expression** `dwDataSize > 0`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1795) **while_statement** `while (dwDataSize > 0)`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1797) **binary_expression** `rRegData.dwFileBufferPos >= countof(rRegData.arrFileBuffer)`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1797) **call_expression** `countof(rRegData.arrFileBuffer)`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1797) **if_statement** `if (rRegData.dwFileBufferPos >= countof(rRegData.arrFileBuffer))`
- [L1798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1798) **call_expression** `FlushRegData(rRegData)`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1799) **assignment_expression** `rRegData.arrFileBuffer[rRegData.dwFileBufferPos++] = pbData[dwNumBytes++]`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1799) **update_expression** `dwNumBytes++`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1799) **update_expression** `rRegData.dwFileBufferPos++`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1800) **update_expression** `--dwDataSize`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1802) **return_statement** `return dwNumBytes;`


### WriteRegData — [L1813–1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1813-L1824)

`static DWORD WriteRegData(REGEXPORT_DATA& rRegData, PCTSTR pszText)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1815) **init_declarator** `dwNumChars = 0`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1816) **while_statement** `while (*pszText)`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1818) **binary_expression** `rRegData.dwFileBufferPos >= countof(rRegData.arrFileBuffer)`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1818) **call_expression** `countof(rRegData.arrFileBuffer)`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1818) **if_statement** `if (rRegData.dwFileBufferPos >= countof(rRegData.arrFileBuffer))`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1819) **call_expression** `FlushRegData(rRegData)`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1820) **assignment_expression** `rRegData.arrFileBuffer[rRegData.dwFileBufferPos++] = *pszText++`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1820) **update_expression** `pszText++`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1820) **update_expression** `rRegData.dwFileBufferPos++`
- [L1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1821) **update_expression** `++dwNumChars`
- [L1823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1823) **return_statement** `return dwNumChars;`


### WriteRegData — [L1835–1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1835-L1870)

`static DWORD WriteRegData(REGEXPORT_DATA& rRegData, DWORD dwValueType, PBYTE pbValueData, DWORD dwValueSize, DWORD dwPosition)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1838) **binary_expression** `dwValueType != REG_NONE`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1838) **if_statement** `if (dwValueType != REG_NONE)`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1840) **call_expression** `_T("<string>")`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1840) **call_expression** `_stprintf_s(rRegData.szAuxiliaryBuffer, countof(rRegData.szAuxiliaryBuffer), _T("<string>"), dwValueType)`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1840) **call_expression** `countof(rRegData.szAuxiliaryBuffer)`
- [L1841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1841) **assignment_expression** `dwNumChars = WriteRegData(rRegData, rRegData.szAuxiliaryBuffer)`
- [L1841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1841) **call_expression** `WriteRegData(rRegData, rRegData.szAuxiliaryBuffer)`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1844) **assignment_expression** `dwNumChars = WriteRegData(rRegData, _T("<string>"))`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1844) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1844) **call_expression** `_T("<string>")`
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1845) **assignment_expression** `dwPosition += dwNumChars`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1846) **for_statement** `for (;;)`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1848) **binary_expression** `dwPosition <= 76`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1848) **binary_expression** `dwValueSize > 0`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1848) **binary_expression** `dwValueSize > 0 && dwPosition <= 76`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1848) **while_statement** `while (dwValueSize > 0 && dwPosition <= 76)`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1850) **binary_expression** `dwValueSize > 1`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1850) **if_statement** `if (dwValueSize > 1)`
- [L1851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1851) **call_expression** `_T("<string>")`
- [L1851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1851) **call_expression** `_stprintf_s(rRegData.szAuxiliaryBuffer, countof(rRegData.szAuxiliaryBuffer), _T("<string>"), *pbValueData)`
- [L1851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1851) **call_expression** `countof(rRegData.szAuxiliaryBuffer)`
- [L1853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1853) **call_expression** `_T("<string>")`
- [L1853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1853) **call_expression** `_stprintf_s(rRegData.szAuxiliaryBuffer, countof(rRegData.szAuxiliaryBuffer), _T("<string>"), *pbValueData)`
- [L1853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1853) **call_expression** `countof(rRegData.szAuxiliaryBuffer)`
- [L1854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1854) **call_expression** `WriteRegData(rRegData, rRegData.szAuxiliaryBuffer)`
- [L1854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1854) **init_declarator** `dwResult = WriteRegData(rRegData, rRegData.szAuxiliaryBuffer)`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1855) **assignment_expression** `dwNumChars += dwResult`
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1856) **assignment_expression** `dwPosition += dwResult`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1857) **update_expression** `++pbValueData`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1858) **update_expression** `--dwValueSize`
- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1860) **binary_expression** `dwValueSize > 0`
- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1860) **if_statement** `if (dwValueSize > 0)`
- [L1862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1862) **assignment_expression** `dwNumChars += WriteRegData(rRegData, _T("<string>"))`
- [L1862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1862) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L1862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1862) **call_expression** `_T("<string>")`
- [L1863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1863) **assignment_expression** `dwPosition = 2`
- [L1866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1866) **break_statement** `break;`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1868) **return_statement** `return dwNumChars;`


### WriteRegData — [L1879–1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1879-L1882)

`static inline DWORD WriteRegData(REGEXPORT_DATA& rRegData, DWORD dwValueType, DWORD dwPosition)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1881) **call_expression** `WriteRegData(rRegData, dwValueType, rRegData.pbValueBuffer, rRegData.dwValueSize, dwPosition)`
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1881) **return_statement** `return WriteRegData(rRegData, dwValueType, rRegData.pbValueBuffer, rRegData.dwValueSize, dwPosition);`


### ConvertRegBuffer — [L1891–1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1891-L1911)

`static BOOL ConvertRegBuffer(REGEXPORT_DATA& rRegData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1893) **call_expression** `MultiByteToWideChar(CP_ACP, 0, (PCSTR)rRegData.pbValueBuffer, rRegData.dwValueSize, NULL, 0)`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1893) **cast_expression** `(PCSTR)rRegData.pbValueBuffer`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1893) **init_declarator** `dwNewDataSize = MultiByteToWideChar(CP_ACP, 0, (PCSTR)rRegData.pbValueBuffer, rRegData.dwValueSize, NULL, 0)`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1894) **binary_expression** `dwNewDataSize * sizeof(WCHAR)`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1894) **init_declarator** `dwNewDataSize2 = dwNewDataSize * sizeof(WCHAR)`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1894) **sizeof_expression** `sizeof(WCHAR)`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1895) **binary_expression** `dwNewDataSize2 > rRegData.dwAuxiliaryBufferSize`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1895) **if_statement** `if (dwNewDataSize2 > rRegData.dwAuxiliaryBufferSize)`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1897) **call_expression** `malloc(dwNewDataSize2)`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1897) **cast_expression** `(PBYTE)malloc(dwNewDataSize2)`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1897) **init_declarator** `pbNewData = (PBYTE)malloc(dwNewDataSize2)`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1898) **binary_expression** `pbNewData != NULL`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1898) **if_statement** `if (pbNewData != NULL)`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1900) **binary_expression** `rRegData.pbAuxiliaryBuffer != NULL`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1900) **if_statement** `if (rRegData.pbAuxiliaryBuffer != NULL)`
- [L1901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1901) **call_expression** `free(rRegData.pbAuxiliaryBuffer)`
- [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1902) **assignment_expression** `rRegData.pbAuxiliaryBuffer = pbNewData`
- [L1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1903) **assignment_expression** `rRegData.dwAuxiliaryBufferSize = dwNewDataSize2`
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1906) **return_statement** `return FALSE;`
- [L1908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1908) **call_expression** `MultiByteToWideChar(CP_ACP, 0, (PCSTR)rRegData.pbValueBuffer, rRegData.dwValueSize, (PWSTR)rRegData.pbAuxiliaryBuffer, dwNewDataSize)`
- [L1908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1908) **cast_expression** `(PCSTR)rRegData.pbValueBuffer`
- [L1908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1908) **cast_expression** `(PWSTR)rRegData.pbAuxiliaryBuffer`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1909) **assignment_expression** `rRegData.dwAuxiliarySize = dwNewDataSize2`
- [L1910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1910) **return_statement** `return TRUE;`


### ExportRegValues — [L1920–1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1920-L1984)

`static void ExportRegValues(REGEXPORT_DATA& rRegData, HKEY hKey)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1922) **for_statement** `for (DWORD dwRegIndex = 0; ; ++dwRegIndex)`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1922) **init_declarator** `dwRegIndex = 0`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1922) **update_expression** `++dwRegIndex`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1925) **assignment_expression** `rRegData.dwNameSize = countof(rRegData.szName)`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1925) **call_expression** `countof(rRegData.szName)`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1926) **assignment_expression** `rRegData.dwValueSize = rRegData.dwValueBufferSize`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1927) **call_expression** `RegEnumValue(hKey, dwRegIndex, rRegData.szName, &rRegData.dwNameSize, NULL, &dwValueType, rRegData.pbValueBuffer, &rRegData.dwValueSize)`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1927) **init_declarator** `lResult = RegEnumValue(hKey, dwRegIndex, rRegData.szName, &rRegData.dwNameSize, NULL, &dwValueType, rRegData.pbValueBuffer, &rRegData.dwValueSize)`
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1928) **binary_expression** `lResult == ERROR_NO_MORE_ITEMS`
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1928) **if_statement** `if (lResult == ERROR_NO_MORE_ITEMS)`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1929) **break_statement** `break;`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1930) **binary_expression** `lResult == ERROR_MORE_DATA`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1930) **if_statement** `if (lResult == ERROR_MORE_DATA)`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1932) **binary_expression** `(rRegData.dwValueSize + 0x3FF) & ~0x3FF`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1932) **binary_expression** `rRegData.dwValueSize + 0x3FF`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1932) **init_declarator** `dwNewDataSize = (rRegData.dwValueSize + 0x3FF) & ~0x3FF`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1932) **unary_expression** `~0x3FF`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1933) **call_expression** `malloc(dwNewDataSize)`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1933) **cast_expression** `(PBYTE)malloc(dwNewDataSize)`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1933) **init_declarator** `pbNewData = (PBYTE)malloc(dwNewDataSize)`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1934) **binary_expression** `pbNewData != NULL`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1934) **if_statement** `if (pbNewData != NULL)`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1936) **call_expression** `free(rRegData.pbValueBuffer)`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1937) **assignment_expression** `rRegData.pbValueBuffer = pbNewData`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1938) **assignment_expression** `rRegData.dwValueBufferSize = dwNewDataSize`
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1941) **continue_statement** `continue;`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1942) **assignment_expression** `lResult = RegEnumValue(hKey, dwRegIndex, rRegData.szName, &rRegData.dwNameSize, NULL, &dwValueType, rRegData.pbValueBuffer, &rRegData.dwValueSize)`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1942) **call_expression** `RegEnumValue(hKey, dwRegIndex, rRegData.szName, &rRegData.dwNameSize, NULL, &dwValueType, rRegData.pbValueBuffer, &rRegData.dwValueSize)`
- [L1944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1944) **binary_expression** `lResult == ERROR_SUCCESS`
- [L1944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1944) **if_statement** `if (lResult == ERROR_SUCCESS)`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1946) **init_declarator** `dwNumChars = 0`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1947) **if_statement** `if (*rRegData.szName)`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1949) **assignment_expression** `dwNumChars += WriteRegData(rRegData, _T("<string>"))`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1949) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1949) **call_expression** `_T("<string>")`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1950) **assignment_expression** `dwNumChars += WriteRegData(rRegData, rRegData.szName)`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1950) **call_expression** `WriteRegData(rRegData, rRegData.szName)`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1951) **assignment_expression** `dwNumChars += WriteRegData(rRegData, _T("<string>"))`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1951) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1951) **call_expression** `_T("<string>")`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1954) **assignment_expression** `dwNumChars += WriteRegData(rRegData, _T("<string>"))`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1954) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1954) **call_expression** `_T("<string>")`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1955) **switch_statement** `switch (dwValueType)`
- [L1957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1957) **case_statement** `case REG_BINARY`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1958) **call_expression** `WriteRegData(rRegData, (DWORD)REG_NONE, dwNumChars)`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1958) **cast_expression** `(DWORD)REG_NONE`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1959) **break_statement** `break;`
- [L1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1960) **case_statement** `case REG_SZ`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1961) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1961) **call_expression** `_T("<string>")`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1962) **call_expression** `WriteRegData(rRegData, (PTSTR)rRegData.pbValueBuffer)`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1962) **cast_expression** `(PTSTR)rRegData.pbValueBuffer`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1963) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1963) **call_expression** `_T("<string>")`
- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1964) **break_statement** `break;`
- [L1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1965) **case_statement** `case REG_DWORD`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1966) **call_expression** `_T("<string>")`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1966) **call_expression** `_stprintf_s(rRegData.szAuxiliaryBuffer, countof(rRegData.szAuxiliaryBuffer), _T("<string>"), *(PDWORD)rRegData.pbValueBuffer)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1966) **call_expression** `countof(rRegData.szAuxiliaryBuffer)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1966) **cast_expression** `(PDWORD)rRegData.pbValueBuffer`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1967) **call_expression** `WriteRegData(rRegData, rRegData.szAuxiliaryBuffer)`
- [L1968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1968) **break_statement** `break;`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1969) **case_statement** `case REG_EXPAND_SZ`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1970) **case_statement** `case REG_MULTI_SZ`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1972) **call_expression** `WriteRegData(rRegData, dwValueType, dwNumChars)`
- [L1974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1974) **call_expression** `ConvertRegBuffer(rRegData)`
- [L1974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1974) **if_statement** `if (ConvertRegBuffer(rRegData))`
- [L1975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1975) **call_expression** `WriteRegData(rRegData, dwValueType, rRegData.pbAuxiliaryBuffer, rRegData.dwAuxiliarySize, dwNumChars)`
- [L1977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1977) **break_statement** `break;`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1978) **case_statement** `default`
- [L1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1979) **call_expression** `WriteRegData(rRegData, dwValueType, dwNumChars)`
- [L1981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1981) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L1981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1981) **call_expression** `_T("<string>")`


### ExportRegKeys — [L1995–2021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1995-L2021)

`static void ExportRegKeys(REGEXPORT_DATA& rRegData, HKEY hKey, DWORD dwRegPathLength)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1997) **binary_expression** `dwRegPathLength + 1`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1997) **binary_expression** `dwRegPathLength + 1 >= countof(rRegData.szRegPathBuffer)`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1997) **call_expression** `countof(rRegData.szRegPathBuffer)`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1997) **if_statement** `if (dwRegPathLength + 1 >= countof(rRegData.szRegPathBuffer))`
- [L1998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1998) **return_statement** `return;`
- [L1999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1999) **assignment_expression** `rRegData.szRegPathBuffer[dwRegPathLength] = _T("<string>")`
- [L1999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1999) **call_expression** `_T("<string>")`
- [L2000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2000) **update_expression** `++dwRegPathLength`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2001) **binary_expression** `rRegData.szRegPathBuffer + dwRegPathLength`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2001) **init_declarator** `pszRegPathEnd = rRegData.szRegPathBuffer + dwRegPathLength`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2002) **for_statement** `for (DWORD dwRegIndex = 0; ; ++dwRegIndex)`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2002) **init_declarator** `dwRegIndex = 0`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2002) **update_expression** `++dwRegIndex`
- [L2004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2004) **assignment_expression** `rRegData.dwNameSize = countof(rRegData.szName)`
- [L2004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2004) **call_expression** `countof(rRegData.szName)`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2005) **call_expression** `RegEnumKeyEx(hKey, dwRegIndex, rRegData.szName, &rRegData.dwNameSize, NULL, NULL, NULL, &rRegData.ftime)`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2005) **init_declarator** `lResult = RegEnumKeyEx(hKey, dwRegIndex, rRegData.szName, &rRegData.dwNameSize, NULL, NULL, NULL, &rRegData.ftime)`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2006) **binary_expression** `lResult == ERROR_NO_MORE_ITEMS`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2006) **if_statement** `if (lResult == ERROR_NO_MORE_ITEMS)`
- [L2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2007) **break_statement** `break;`
- [L2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2008) **binary_expression** `lResult == ERROR_SUCCESS`
- [L2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2008) **if_statement** `if (lResult == ERROR_SUCCESS)`
- [L2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2010) **binary_expression** `countof(rRegData.szRegPathBuffer) - dwRegPathLength`
- [L2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2010) **call_expression** `_tcscpy_s(pszRegPathEnd, countof(rRegData.szRegPathBuffer) - dwRegPathLength, rRegData.szName)`
- [L2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2010) **call_expression** `countof(rRegData.szRegPathBuffer)`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2012) **binary_expression** `RegOpenKeyEx(hKey, rRegData.szName, 0l, KEY_READ, &hNestedKey) == ERROR_SUCCESS`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2012) **call_expression** `RegOpenKeyEx(hKey, rRegData.szName, 0l, KEY_READ, &hNestedKey)`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2012) **if_statement** `if (RegOpenKeyEx(hKey, rRegData.szName, 0l, KEY_READ, &hNestedKey) == ERROR_SUCCESS)`
- [L2014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2014) **binary_expression** `dwRegPathLength + rRegData.dwNameSize`
- [L2014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2014) **call_expression** `ExportRegKey(rRegData, hNestedKey, dwRegPathLength + rRegData.dwNameSize)`
- [L2015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2015) **call_expression** `RegCloseKey(hNestedKey)`
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2019) **update_expression** `--dwRegPathLength`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2020) **assignment_expression** `rRegData.szRegPathBuffer[dwRegPathLength] = _T("<string>")`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2020) **call_expression** `_T("<string>")`


### ExportRegKey — [L2029–2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2029-L2039)

`static void ExportRegKey(REGEXPORT_DATA& rRegData, HKEY hKey, DWORD dwRegPathLength)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2031) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L2031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2031) **call_expression** `_T("<string>")`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2032) **call_expression** `WriteRegData(rRegData, rRegData.pszRootName)`
- [L2033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2033) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L2033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2033) **call_expression** `_T("<string>")`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2034) **call_expression** `WriteRegData(rRegData, rRegData.szRegPathBuffer)`
- [L2035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2035) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L2035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2035) **call_expression** `_T("<string>")`
- [L2036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2036) **call_expression** `ExportRegValues(rRegData, hKey)`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2037) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2037) **call_expression** `_T("<string>")`
- [L2038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2038) **call_expression** `ExportRegKeys(rRegData, hKey, dwRegPathLength)`


### WriteRegError — [L2047–2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2047-L2066)

`static void WriteRegError(REGEXPORT_DATA& rRegData, PCTSTR pszRegKey, LONG lResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2049) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2049) **call_expression** `_T("<string>")`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2050) **call_expression** `WriteRegData(rRegData, pszRegKey)`
- [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2051) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2051) **call_expression** `_T("<string>")`
- [L2052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2052) **call_expression** `_T("<string>")`
- [L2052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2052) **call_expression** `_stprintf_s(rRegData.szAuxiliaryBuffer, countof(rRegData.szAuxiliaryBuffer), _T("<string>"), lResult)`
- [L2052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2052) **call_expression** `countof(rRegData.szAuxiliaryBuffer)`
- [L2053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2053) **call_expression** `WriteRegData(rRegData, rRegData.szAuxiliaryBuffer)`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2054) **init_declarator** `pszMessageBuffer = NULL`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2055) **binary_expression** `FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2055) **binary_expression** `FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS \| FORMAT_MESSAGE_FROM_SYSTEM`
- [L2055–2057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2055-L2057) **call_expression** `FormatMessage(FORMAT_MESSAGE_ALLOCATE_BUFFER \| FORMAT_MESSAGE_IGNORE_INSERTS \| FORMAT_MESSAGE_FROM_SYSTEM, NULL, lResult, MAKELANGID(LANG_NEUTRAL, SUBLANG_NEUTRAL), (PTSTR)&pszMessageBuffer, 0, NULL)`
- [L2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2056) **call_expression** `MAKELANGID(LANG_NEUTRAL, SUBLANG_NEUTRAL)`
- [L2057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2057) **binary_expression** `(PTSTR)&pszMessageBuffer`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2058) **if_statement** `if (pszMessageBuffer)`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2060) **call_expression** `TrimSpaces(pszMessageBuffer)`
- [L2061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2061) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L2061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2061) **call_expression** `_T("<string>")`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2062) **call_expression** `WriteRegData(rRegData, pszMessageBuffer)`
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2063) **call_expression** `LocalFree(pszMessageBuffer)`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2065) **call_expression** `WriteRegData(rRegData, _T("<string>"))`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2065) **call_expression** `_T("<string>")`


### BT_ExportRegistryKey — [L2073–2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2073-L2129)

`BUGTRAP_API int APIENTRY BT_ExportRegistryKey(LPCTSTR pszRegFile, LPCTSTR pszRegKey)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2075) **init_declarator** `nResult = -1`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2079) **call_expression** `GetRootKey(pszRegKey, hRootKey, RegData.pszRootName, pszRegPath)`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2079) **if_statement** `if (GetRootKey(pszRegKey, hRootKey, RegData.pszRootName, pszRegPath))`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2082) **call_expression** `GetCompleteLogFileName(szRegFileName, pszRegFile, _T("<string>"))`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2082) **call_expression** `_T("<string>")`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2082) **if_statement** `if (GetCompleteLogFileName(szRegFileName, pszRegFile, _T("<string>")) && CreateParentFolder(szRegFileName))`
- [L2082–2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2082-L2083) **binary_expression** `GetCompleteLogFileName(szRegFileName, pszRegFile, _T("<string>")) && CreateParentFolder(szRegFileName)`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2083) **call_expression** `CreateParentFolder(szRegFileName)`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2085) **assignment_expression** `RegData.dwValueSize = 0`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2086) **assignment_expression** `RegData.dwFileBufferPos = 0`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2087) **assignment_expression** `RegData.dwValueBufferSize = 1024`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2088) **assignment_expression** `RegData.pbValueBuffer = (PBYTE)malloc(RegData.dwValueBufferSize)`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2088) **call_expression** `malloc(RegData.dwValueBufferSize)`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2088) **cast_expression** `(PBYTE)malloc(RegData.dwValueBufferSize)`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2089) **if_statement** `if (RegData.pbValueBuffer)`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2092) **assignment_expression** `RegData.pbAuxiliaryBuffer = NULL`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2093) **assignment_expression** `RegData.dwAuxiliarySize = 0`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2094) **assignment_expression** `RegData.dwAuxiliaryBufferSize = 0`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2096) **assignment_expression** `RegData.hFile = CreateFile(szRegFileName, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2096) **call_expression** `CreateFile(szRegFileName, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2097) **binary_expression** `RegData.hFile != INVALID_HANDLE_VALUE`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2097) **if_statement** `if (RegData.hFile != INVALID_HANDLE_VALUE)`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2100) **call_expression** `WriteRegData(RegData, g_arrUTF16LEPreamble, sizeof(g_arrUTF16LEPreamble))`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2100) **sizeof_expression** `sizeof(g_arrUTF16LEPreamble)`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2102) **call_expression** `WriteRegData(RegData, _T("<string>"))`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2102) **call_expression** `_T("<string>")`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2103) **call_expression** `_tcscpy_s(RegData.szRegPathBuffer, countof(RegData.szRegPathBuffer), pszRegPath)`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2103) **call_expression** `countof(RegData.szRegPathBuffer)`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2105) **call_expression** `RegOpenKeyEx(hRootKey, RegData.szRegPathBuffer, 0l, KEY_READ, &hKey)`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2105) **init_declarator** `lResult = RegOpenKeyEx(hRootKey, RegData.szRegPathBuffer, 0l, KEY_READ, &hKey)`
- [L2106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2106) **binary_expression** `lResult == ERROR_SUCCESS`
- [L2106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2106) **if_statement** `if (lResult == ERROR_SUCCESS)`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2108) **call_expression** `ExportRegKey(RegData, hKey, (DWORD)_tcslen(RegData.szRegPathBuffer))`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2108) **call_expression** `_tcslen(RegData.szRegPathBuffer)`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2108) **cast_expression** `(DWORD)_tcslen(RegData.szRegPathBuffer)`
- [L2109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2109) **call_expression** `RegCloseKey(hKey)`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2110) **assignment_expression** `nResult = +1`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2114) **call_expression** `WriteRegError(RegData, pszRegKey, lResult)`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2115) **assignment_expression** `nResult = 0`
- [L2117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2117) **call_expression** `FlushRegData(RegData)`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2118) **call_expression** `CloseHandle(RegData.hFile)`
- [L2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2120) **call_expression** `free(RegData.pbValueBuffer)`
- [L2122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2122) **if_statement** `if (RegData.pbAuxiliaryBuffer)`
- [L2123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2123) **call_expression** `free(RegData.pbAuxiliaryBuffer)`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2128) **return_statement** `return nResult;`


### InitSnapshot — [L2135–2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2135-L2148)

`static BOOL InitSnapshot(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2137) **binary_expression** `g_pExceptionPointers == NULL`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2137) **if_statement** `if (g_pExceptionPointers == NULL)`
- [L2141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2141) **call_expression** `InitSymEngine(params)`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2143) **call_expression** `ReadVersionInfo()`
- [L2144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2144) **return_statement** `return TRUE;`
- [L2147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2147) **return_statement** `return FALSE;`


### InitSnapshot — [L2155–2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2155-L2167)

`static BOOL InitSnapshot(PEXCEPTION_POINTERS pExceptionPointers)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2157) **binary_expression** `g_pExceptionPointers == NULL`
- [L2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2157) **call_expression** `_ASSERTE(g_pExceptionPointers == NULL)`
- [L2158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2158) **binary_expression** `g_pExceptionPointers != NULL`
- [L2158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2158) **if_statement** `if (g_pExceptionPointers != NULL)`
- [L2159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2159) **return_statement** `return FALSE;`
- [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2160) **assignment_expression** `g_pExceptionPointers = pExceptionPointers`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2163) **call_expression** `InitSymEngine(params)`
- [L2165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2165) **call_expression** `ReadVersionInfo()`
- [L2166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2166) **return_statement** `return TRUE;`


### BT_SaveSnapshot — [L2173–2183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2173-L2183)

`BUGTRAP_API BOOL APIENTRY BT_SaveSnapshot(PCTSTR pszFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2176) **call_expression** `InitSnapshot()`
- [L2176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2176) **init_declarator** `bFreeSymEngine = InitSnapshot()`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2178) **binary_expression** `g_pEnumProc != NULL`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2178) **binary_expression** `g_pSymEngine != NULL`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2178) **binary_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2178) **call_expression** `SaveReport(pszFileName)`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2178) **conditional_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL ? SaveReport(pszFileName) : FALSE`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2178) **init_declarator** `bResult = g_pSymEngine != NULL && g_pEnumProc != NULL ? SaveReport(pszFileName) : FALSE`
- [L2180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2180) **if_statement** `if (bFreeSymEngine)`
- [L2181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2181) **call_expression** `FreeSymEngine()`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2182) **return_statement** `return bResult;`


### BT_SaveSnapshotEx — [L2190–2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2190-L2201)

`BUGTRAP_API BOOL APIENTRY BT_SaveSnapshotEx(PEXCEPTION_POINTERS pExceptionPointers, PCTSTR pszFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2193) **call_expression** `InitSnapshot(pExceptionPointers)`
- [L2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2193) **if_statement** `if (! InitSnapshot(pExceptionPointers))`
- [L2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2193) **unary_expression** `! InitSnapshot(pExceptionPointers)`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2194) **return_statement** `return FALSE;`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2196) **binary_expression** `g_pEnumProc != NULL`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2196) **binary_expression** `g_pSymEngine != NULL`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2196) **binary_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2196) **call_expression** `SaveReport(pszFileName)`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2196) **conditional_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL ? SaveReport(pszFileName) : FALSE`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2196) **init_declarator** `bResult = g_pSymEngine != NULL && g_pEnumProc != NULL ? SaveReport(pszFileName) : FALSE`
- [L2198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2198) **call_expression** `FreeSymEngine()`
- [L2199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2199) **assignment_expression** `g_pExceptionPointers = NULL`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2200) **return_statement** `return bResult;`


### BT_MailSnapshot — [L2206–2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2206-L2216)

`BUGTRAP_API BOOL APIENTRY BT_MailSnapshot(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2209) **call_expression** `InitSnapshot()`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2209) **init_declarator** `bFreeSymEngine = InitSnapshot()`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2211) **binary_expression** `g_pEnumProc != NULL`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2211) **binary_expression** `g_pSymEngine != NULL`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2211) **binary_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2211) **call_expression** `MailReport()`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2211) **conditional_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL ? MailReport() : FALSE`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2211) **init_declarator** `bResult = g_pSymEngine != NULL && g_pEnumProc != NULL ? MailReport() : FALSE`
- [L2213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2213) **if_statement** `if (bFreeSymEngine)`
- [L2214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2214) **call_expression** `FreeSymEngine()`
- [L2215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2215) **return_statement** `return bResult;`


### BT_MailSnapshotEx — [L2222–2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2222-L2233)

`BUGTRAP_API BOOL APIENTRY BT_MailSnapshotEx(PEXCEPTION_POINTERS pExceptionPointers)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2225) **call_expression** `InitSnapshot(pExceptionPointers)`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2225) **if_statement** `if (! InitSnapshot(pExceptionPointers))`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2225) **unary_expression** `! InitSnapshot(pExceptionPointers)`
- [L2226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2226) **return_statement** `return FALSE;`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2228) **binary_expression** `g_pEnumProc != NULL`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2228) **binary_expression** `g_pSymEngine != NULL`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2228) **binary_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2228) **call_expression** `MailReport()`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2228) **conditional_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL ? MailReport() : FALSE`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2228) **init_declarator** `bResult = g_pSymEngine != NULL && g_pEnumProc != NULL ? MailReport() : FALSE`
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2230) **call_expression** `FreeSymEngine()`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2231) **assignment_expression** `g_pExceptionPointers = NULL`
- [L2232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2232) **return_statement** `return bResult;`


### BT_SendSnapshot — [L2238–2248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2238-L2248)

`BUGTRAP_API BOOL APIENTRY BT_SendSnapshot(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2241) **call_expression** `InitSnapshot()`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2241) **init_declarator** `bFreeSymEngine = InitSnapshot()`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2243) **binary_expression** `g_pEnumProc != NULL`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2243) **binary_expression** `g_pSymEngine != NULL`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2243) **binary_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2243) **call_expression** `SendReport()`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2243) **conditional_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL ? SendReport() : FALSE`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2243) **init_declarator** `bResult = g_pSymEngine != NULL && g_pEnumProc != NULL ? SendReport() : FALSE`
- [L2245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2245) **if_statement** `if (bFreeSymEngine)`
- [L2246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2246) **call_expression** `FreeSymEngine()`
- [L2247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2247) **return_statement** `return bResult;`


### BT_SendSnapshotEx — [L2254–2265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2254-L2265)

`BUGTRAP_API BOOL APIENTRY BT_SendSnapshotEx(PEXCEPTION_POINTERS pExceptionPointers)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2257) **call_expression** `InitSnapshot(pExceptionPointers)`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2257) **if_statement** `if (! InitSnapshot(pExceptionPointers))`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2257) **unary_expression** `! InitSnapshot(pExceptionPointers)`
- [L2258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2258) **return_statement** `return FALSE;`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2260) **binary_expression** `g_pEnumProc != NULL`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2260) **binary_expression** `g_pSymEngine != NULL`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2260) **binary_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2260) **call_expression** `SendReport()`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2260) **conditional_expression** `g_pSymEngine != NULL && g_pEnumProc != NULL ? SendReport() : FALSE`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2260) **init_declarator** `bResult = g_pSymEngine != NULL && g_pEnumProc != NULL ? SendReport() : FALSE`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2262) **call_expression** `FreeSymEngine()`
- [L2263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2263) **assignment_expression** `g_pExceptionPointers = NULL`
- [L2264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2264) **return_statement** `return bResult;`


### BT_GetModule — [L2270–2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2270-L2273)

`BUGTRAP_API HMODULE APIENTRY BT_GetModule()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2272) **return_statement** `return g_hModule;`


### BT_SetModule — [L2278–2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2278-L2281)

`BUGTRAP_API void APIENTRY BT_SetModule(HMODULE hModule)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L2280) **assignment_expression** `g_hModule = hModule`


## Global, member initializer and inline expression evidence
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L39) **init_declarator** `g_bInDllMain = FALSE`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L41) **init_declarator** `g_hLogRequestComplete = NULL`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L43) **init_declarator** `g_bLoggingEnabled = FALSE`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L45) **init_declarator** `g_dwNumLogRequests = 0`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L49) **init_declarator** `g_pfnOldExceptionFilter = NULL`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L53) **binary_expression** `defined _CRTDBG_MAP_ALLOC && defined _DEBUG`


## Call-name cross-reference candidates
- [`AddItem`](../../symbols/34.md#sym-34951baf1d6c0f88f534cfbff9e2ddfd724dd1de): [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L878), [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L895), [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1387)
- [`AdjustTokenPrivileges`](../../symbols/83.md#sym-830b32ba909a23c1e88545e2b1f4537cd5dc6f6f): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L81)
- [`AttachProcess`](../../symbols/ca.md#sym-ca5e458d7b20bcf03d8dd64e3409e4840cb62f5b): [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L545)
- [`BT_CppFilter`](../../symbols/06.md#sym-06e1efc8e47b0d28f6a0a3b37231369485bf6232): [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1138)
- [`BT_FlushLogFile`](../../symbols/bc.md#sym-bc0b4c34372355c5604859ee34dc92bbcb971bba): [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1407)
- [`BT_InstallSehFilter`](../../symbols/3e.md#sym-3e8686ec6cffaf782df0470870dac45bdf24dabb): [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L491)
- [`BT_NetFilter`](../../symbols/3a.md#sym-3a0782c1b44e69135c980a56966db4d9ec843654): [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1147)
- [`BT_ReadVersionInfo`](../../symbols/3e.md#sym-3ec89452284b33902afaa84f963e65a120108d84): [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L291)
- [`BT_SehFilter`](../../symbols/e8.md#sym-e857d5fa81d851d499b948026d11cc11d38e0620): [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1130)
- [`BT_SetAppName`](../../symbols/69.md#sym-69afbf4414c9e56e3367945334af6e0abf4fb9c4): [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1529)
- [`BT_SetAppVersion`](../../symbols/84.md#sym-84cd542b7873906b6e647a231f001864a1a47ec5): [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1532), [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1534)
- [`BT_SetSupportHost`](../../symbols/e2.md#sym-e224f139ad882c0c431568930910fc4442dc94e0): [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L746)
- [`BT_SetSupportPort`](../../symbols/17.md#sym-171a531712fee95157d3c5dbb71d71e4d3953dfb): [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L747)
- [`BT_UninstallSehFilter`](../../symbols/78.md#sym-78d00f5fb9fbcd38cd3cc9f5df51ce1812a9ec62): [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L505)
- [`CaptureObject`](../../symbols/37.md#sym-37e707b81202ff680a4da2f4e396a3e2b69aba72): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L185)
- [`CheckStackTrace`](../../symbols/b8.md#sym-b8de8c455bacdf9dcc016715f270b7ff1bacc60c): [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L311)
- [`Clear`](../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L236)
- [`ClearEntries`](../../symbols/90.md#sym-90e1f5e77af0940c900414e51d576c130930b4bd): [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L1238)
- [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp#L135)
