# RanSource/Lib_Network/s_CDbAction.h

Source: [RanSource/Lib_Network/s_CDbAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h)

- Encoding: `cp949`; lines: 1044
- Parsed function definitions: 55; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L7) `queue` — external/unresolved
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L9) `s_NetGlobal.h` — relative-exact: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L11) `s_CLock.h` — relative-exact: [RanSource/Lib_Network/s_CLock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLock.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L12) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L13) `s_CServer.h` — relative-exact: [RanSource/Lib_Network/s_CServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L14) `s_CWhiteRock.h` — relative-exact: [RanSource/Lib_Network/s_CWhiteRock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L2-L3) **preproc_def** `#define S_DBACTION_H_`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L17) **class_specifier** `CDbExecuter`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L18) **class_specifier** `CDbmanager`
- [L20–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L20-L45) **class_specifier** `CDbAction`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L40) **field_declaration** `DWORD m_dwClient;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L41) **field_declaration** `CString m_strUserIP;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L42) **field_declaration** `USHORT m_uPort;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L44) **field_declaration** `GLDBMan* m_pDbManager;`
- [L50–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L50-L70) **class_specifier** `CDbExecuter`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L53) **field_declaration** `static CDbExecuter* GetInstance();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L54) **field_declaration** `static void ReleaseInstance();`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L57) **declaration** `CDbExecuter();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L58) **declaration** `CDbExecuter(CServer* pServer);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L62) **field_declaration** `std::queue<CDbAction*> m_vJob;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L63) **field_declaration** `CServer* m_pServer;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L66) **field_declaration** `void SetServer(CServer* pServer);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L67) **field_declaration** `void AddJob(CDbAction* t);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L68) **field_declaration** `void ExecuteJob();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L69) **field_declaration** `void ExecuteJobLast();`
- [L72–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L72-L92) **class_specifier** `CLogDbExecuter`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L75) **field_declaration** `static CLogDbExecuter* GetInstance();`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L76) **field_declaration** `static void ReleaseInstance();`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L79) **declaration** `CLogDbExecuter();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L80) **declaration** `CLogDbExecuter(CServer* pServer);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L84) **field_declaration** `std::queue<CDbAction*> m_vJob;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L85) **field_declaration** `CServer* m_pServer;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L88) **field_declaration** `void SetServer(CServer* pServer);`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L89) **field_declaration** `void AddJob(CDbAction* t);`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L90) **field_declaration** `void ExecuteJob();`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L91) **field_declaration** `void ExecuteJobLast();`
- [L94–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L94-L114) **class_specifier** `CUserDbExecuter`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L97) **field_declaration** `static CUserDbExecuter* GetInstance();`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L98) **field_declaration** `static void ReleaseInstance();`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L101) **declaration** `CUserDbExecuter();`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L102) **declaration** `CUserDbExecuter(CServer* pServer);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L106) **field_declaration** `std::queue<CDbAction*> m_vJob;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L107) **field_declaration** `CServer* m_pServer;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L110) **field_declaration** `void SetServer(CServer* pServer);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L111) **field_declaration** `void AddJob(CDbAction* t);`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L112) **field_declaration** `void ExecuteJob();`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L113) **field_declaration** `void ExecuteJobLast();`
- [L116–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L116-L136) **class_specifier** `CWebDbExecuter`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L119) **field_declaration** `static CWebDbExecuter* GetInstance();`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L120) **field_declaration** `static void ReleaseInstance();`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L123) **declaration** `CWebDbExecuter();`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L124) **declaration** `CWebDbExecuter(CServer* pServer);`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L128) **field_declaration** `std::queue<CDbAction*> m_vJob;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L129) **field_declaration** `CServer* m_pServer;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L132) **field_declaration** `void SetServer(CServer* pServer);`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L133) **field_declaration** `void AddJob(CDbAction* t);`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L134) **field_declaration** `void ExecuteJob();`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L135) **field_declaration** `void ExecuteJobLast();`
- [L141–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L141-L153) **class_specifier** `CAddLogServerState`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L144) **declaration** `CAddLogServerState(int nSGNum, int nSvrNum, int nUserNum, int nUserMax);`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L146) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L149) **field_declaration** `int m_nSGNum;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L150) **field_declaration** `int m_nSvrNum;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L151) **field_declaration** `int m_nUserNum;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L152) **field_declaration** `int m_nUserMax;`
- [L157–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L157-L166) **class_specifier** `CUserChaNumDecrease`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L160) **declaration** `CUserChaNumDecrease(int nUserNum);`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L162) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L165) **field_declaration** `int m_nUserNum;`
- [L170–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L170-L179) **class_specifier** `CAgentUserChaNumDecrease`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L173) **declaration** `CAgentUserChaNumDecrease(int nUserNum);`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L175) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L178) **field_declaration** `int m_nUserNum;`
- [L183–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L183-L192) **class_specifier** `CUserTestChaNumDecrease`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L186) **declaration** `CUserTestChaNumDecrease(int nUserNum);`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L188) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L191) **field_declaration** `int m_nUserNum;`
- [L196–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L196-L205) **class_specifier** `CAgentUserTestChaNumDecrease`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L199) **declaration** `CAgentUserTestChaNumDecrease(int nUserNum);`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L201) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L204) **field_declaration** `int m_nUserNum;`
- [L209–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L209-L218) **class_specifier** `CUserChaNumIncrease`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L212) **declaration** `CUserChaNumIncrease(int nUserNum);`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L214) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L217) **field_declaration** `int m_nUserNum;`
- [L222–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L222-L231) **class_specifier** `CAgentUserChaNumIncrease`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L225) **declaration** `CAgentUserChaNumIncrease(int nUserNum);`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L227) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L230) **field_declaration** `int m_nUserNum;`
- [L236–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L236-L245) **class_specifier** `CUserTestChaNumIncrease`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L239) **declaration** `CUserTestChaNumIncrease(int nUserNum);`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L241) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L244) **field_declaration** `int m_nUserNum;`
- [L249–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L249-L258) **class_specifier** `CAgentUserTestChaNumIncrease`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L252) **declaration** `CAgentUserTestChaNumIncrease(int nUserNum);`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L254) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L257) **field_declaration** `int m_nUserNum;`
- [L260–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L260-L270) **class_specifier** `CUserUpdateCha`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L263) **declaration** `CUserUpdateCha(int nUserNum, const char* szCharName);`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L265) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L268) **field_declaration** `int m_nUserNum;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L269) **field_declaration** `CString m_strCharName;`
- [L275–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L275-L296) **class_specifier** `CAgentJapnaWRLogin`
- [L278–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L278-L285) **declaration** `CAgentJapnaWRLogin( const char* szUserID, const char* szPassword, const char* szIP, int nServerGroup, int nServerNum, DWORD dwClientNum );`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L287) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L290) **field_declaration** `CString m_strUserID;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L291) **field_declaration** `CString m_strPassword;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L292) **field_declaration** `CString m_strIP;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L293) **field_declaration** `int m_nServerGroup;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L294) **field_declaration** `int m_nServerNum;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L295) **field_declaration** `DWORD m_dwClientNum;`
- [L300–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L300-L311) **class_specifier** `CAgentJapnaWRLogout`
- [L303–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L303-L305) **declaration** `CAgentJapnaWRLogout( const char* szUserUUID );`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L307) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L310) **field_declaration** `CString m_strUserUUID;`
- [L314–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L314-L323) **class_specifier** `CUserLogoutSimple`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L317) **declaration** `CUserLogoutSimple(CString strUserID);`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L319) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L322) **field_declaration** `CString m_strUserID;`
- [L325–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L325-L334) **class_specifier** `CUserLogoutSimple2`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L328) **declaration** `CUserLogoutSimple2(int nUserNum);`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L330) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L333) **field_declaration** `int m_nUserNum;`
- [L336–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L336-L359) **class_specifier** `CUserLogout`
- [L339–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L339-L346) **declaration** `CUserLogout(const char* szUserID, int nUserNum, int nGameTime, int nChaNum, int nSvrGrp, int nSvrNum, int nTotalGameTime, int nOfflineTime );`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L348) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L351) **field_declaration** `CString m_strUserID;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L352) **field_declaration** `int m_nUserNum;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L353) **field_declaration** `int m_nGameTime;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L354) **field_declaration** `int m_nChaNum;`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L355) **field_declaration** `int m_nSvrGrp;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L356) **field_declaration** `int m_nSvrNum;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L357) **field_declaration** `int m_nTotalGameTime;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L358) **field_declaration** `int m_nOfflineTime;`
- [L366–392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L366-L392) **class_specifier** `CAgentUserCheck`
- [L369–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L369-L379) **declaration** `CAgentUserCheck( const TCHAR* szUserID, // ID const TCHAR* szPasswd, // PWD const TCHAR* szUserIP, // IP const TCHAR* szRandomPasswd, // Random password int nRandomNum, // 랜덤패스워드 번호 int nSvrGrp, // 서버그룹 int nSvrNum, // 서버번호 DWORD dwClient, DWORD dwClientNum, DWORD dwServiceProvider );`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L381) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L384) **field_declaration** `CString m_strUserID;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L385) **field_declaration** `CString m_strPasswd;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L386) **field_declaration** `CString m_strRandomPasswd;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L387) **field_declaration** `int m_nSvrGrp;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L388) **field_declaration** `int m_nSvrNum;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L389) **field_declaration** `int m_nRandomNum;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L390) **field_declaration** `DWORD m_dwClientNum;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L391) **field_declaration** `DWORD m_dwServiceProvider;`
- [L399–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L399-L418) **class_specifier** `CAgentThaiUserCheck`
- [L402–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L402-L408) **declaration** `CAgentThaiUserCheck (const char* szUserID, // ID const char* szPasswd, // PWD const char* szUserIP, // IP int nSvrGrp, // 서버그룹 int nSvrNum, // 서버번호 DWORD dwClient, DWORD dwClientNum);`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L410) **field_declaration** `virtual int Execute (CServer* pServer);`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L413) **field_declaration** `CString m_strUserID;`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L414) **field_declaration** `CString m_strPasswd;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L415) **field_declaration** `int m_nSvrGrp;`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L416) **field_declaration** `int m_nSvrNum;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L417) **field_declaration** `DWORD m_dwClientNum;`
- [L420–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L420-L439) **class_specifier** `CAgentDaumUserCheck`
- [L423–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L423-L429) **declaration** `CAgentDaumUserCheck( const TCHAR* szUUID, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum );`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L431) **field_declaration** `virtual int Execute( CServer* pServer );`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L434) **field_declaration** `CString m_strUUID;`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L435) **field_declaration** `CString m_strUserIP;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L436) **field_declaration** `int m_nSvrGrp;`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L437) **field_declaration** `int m_nSvrNum;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L438) **field_declaration** `DWORD m_dwClientNum;`
- [L452–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L452-L471) **class_specifier** `CAgentTerraUserCheck`
- [L455–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L455-L461) **declaration** `CAgentTerraUserCheck( const TCHAR* szDecodedTID, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum );`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L463) **field_declaration** `virtual int Execute( CServer* pServer );`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L466) **field_declaration** `CString m_strDecodedTID;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L467) **field_declaration** `CString m_strUserIP;`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L468) **field_declaration** `int m_nSvrGrp;`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L469) **field_declaration** `int m_nSvrNum;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L470) **field_declaration** `DWORD m_dwClientNum;`
- [L483–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L483-L502) **class_specifier** `CAgentGspUserCheck`
- [L486–492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L486-L492) **declaration** `CAgentGspUserCheck( const TCHAR* szUUID, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum );`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L494) **field_declaration** `virtual int Execute( CServer* pServer );`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L497) **field_declaration** `CString m_strUUID;`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L498) **field_declaration** `CString m_strUserIP;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L499) **field_declaration** `int m_nSvrGrp;`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L500) **field_declaration** `int m_nSvrNum;`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L501) **field_declaration** `DWORD m_dwClientNum;`
- [L507–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L507-L525) **class_specifier** `CAgentExciteUserCheck`
- [L510–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L510-L515) **declaration** `CAgentExciteUserCheck(const char* szUserID, const char* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum);`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L517) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L520) **field_declaration** `CString m_strUserID;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L521) **field_declaration** `CString m_strUserIP;`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L522) **field_declaration** `int m_nSvrGrp;`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L523) **field_declaration** `int m_nSvrNum;`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L524) **field_declaration** `DWORD m_dwClientNum;`
- [L530–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L530-L550) **class_specifier** `CAgentJapanUserCheck`
- [L533–539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L533-L539) **declaration** `CAgentJapanUserCheck(const char* szUserID, const char* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum, int nUserNum);`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L541) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L544) **field_declaration** `CString m_strUserID;`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L545) **field_declaration** `CString m_strUserIP;`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L546) **field_declaration** `int m_nSvrGrp;`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L547) **field_declaration** `int m_nSvrNum;`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L548) **field_declaration** `int m_nUserNum;`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L549) **field_declaration** `DWORD m_dwClientNum;`
- [L557–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L557-L579) **class_specifier** `CAgentGsUserCheck`
- [L560–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L560-L568) **declaration** `CAgentGsUserCheck( const TCHAR* szUserID, // ID const TCHAR* szPasswd, // PWD const TCHAR* szUserIP, // IP int nSvrGrp, // 서버그룹 int nSvrNum, // 서버번호 DWORD dwClient, DWORD dwClientNum, DWORD dwServiceProvider );`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L570) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L573) **field_declaration** `CString m_strUserID;`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L574) **field_declaration** `CString m_strPasswd;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L575) **field_declaration** `int m_nSvrGrp;`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L576) **field_declaration** `int m_nSvrNum;`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L577) **field_declaration** `DWORD m_dwClientNum;`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L578) **field_declaration** `DWORD m_dwServiceProvider;`
- [L589–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L589-L606) **class_specifier** `CAgentDaumPassCheck`
- [L592–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L592-L597) **declaration** `CAgentDaumPassCheck( const TCHAR* szDaumGID, const TCHAR* szUserPass, int nCheckFlag, DWORD dwClient, DWORD dwClientNum );`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L599) **field_declaration** `virtual int Execute( CServer* pServer );`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L602) **field_declaration** `CString m_strDaumGID;`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L603) **field_declaration** `CString m_strUserPass;`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L604) **field_declaration** `int m_nCheckFlag;`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L605) **field_declaration** `DWORD m_dwClientNum;`
- [L617–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L617-L634) **class_specifier** `CAgentTerraPassCheck`
- [L620–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L620-L625) **declaration** `CAgentTerraPassCheck( const TCHAR* szTLoginName, const TCHAR* szUserPass, int nCheckFlag, DWORD dwClient, DWORD dwClientNum );`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L627) **field_declaration** `virtual int Execute( CServer* pServer );`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L630) **field_declaration** `CString m_strTLoginName;`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L631) **field_declaration** `CString m_strUserPass;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L632) **field_declaration** `int m_nCheckFlag;`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L633) **field_declaration** `DWORD m_dwClientNum;`
- [L645–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L645-L664) **class_specifier** `CAgentExcitePassCheck`
- [L648–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L648-L654) **declaration** `CAgentExcitePassCheck( const TCHAR* szExciteUserID, const TCHAR* szExciteUserID2, const TCHAR* szUserPass, int nCheckFlag, DWORD dwClient, DWORD dwClientNum );`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L656) **field_declaration** `virtual int Execute( CServer* pServer );`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L659) **field_declaration** `CString m_strExciteUserID;`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L660) **field_declaration** `CString m_strExciteUserID2;`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L661) **field_declaration** `CString m_strUserPass;`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L662) **field_declaration** `int m_nCheckFlag;`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L663) **field_declaration** `DWORD m_dwClientNum;`
- [L668–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L668-L678) **class_specifier** `CUserLogoutSvr`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L671) **declaration** `CUserLogoutSvr(int nSvrGrp, int nSvrNum);`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L673) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L676) **field_declaration** `int m_nSvrGrp;`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L677) **field_declaration** `int m_nSvrNum;`
- [L685–715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L685-L715) **class_specifier** `CCreateNewCharacter`
- [L688–700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L688-L700) **declaration** `CCreateNewCharacter(int nIndex, // 캐릭터 인덱스 DWORD dwUserNum, // 사용자번호 DWORD dwSvrGrp, // 서버그룹번호 CString strChaName, // 캐릭터이름 WORD wSchool, // 캐릭터학교 WORD wHair, // 캐릭터 머리모양 WORD wFace, // 캐릭터 얼굴모양 WORD wHairColor, // 헤어 컬러 WORD wSex, // 성별 float fScaleRange, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L702) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L705) **field_declaration** `int m_nIndex;`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L706) **field_declaration** `DWORD m_dwUserNum;`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L707) **field_declaration** `DWORD m_dwSvrGrp;`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L708) **field_declaration** `CString m_strChaName;`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L709) **field_declaration** `WORD m_wSchool;`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L710) **field_declaration** `WORD m_wHair;`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L711) **field_declaration** `WORD m_wFace;`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L712) **field_declaration** `WORD m_wHairColor;`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L713) **field_declaration** `WORD m_wSex;`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L714) **field_declaration** `float m_fScaleRange;`
- [L718–734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L718-L734) **class_specifier** `CDelCharacter`
- [L721–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L721-L726) **declaration** `CDelCharacter(int nUserNum, int nChaNum, const char* szPass2, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L728) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L731) **field_declaration** `int m_nUserNum;`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L732) **field_declaration** `int m_nChaNum;`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L733) **field_declaration** `CString m_strPass2;`
- [L738–747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L738-L747) **class_specifier** `CSetCharacterOnline`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L741) **declaration** `CSetCharacterOnline(int nChaNum);`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L743) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L746) **field_declaration** `int m_nChaNum;`
- [L751–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L751-L760) **class_specifier** `CSetCharacterOffline`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L754) **declaration** `CSetCharacterOffline(int nChaNum);`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L756) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L759) **field_declaration** `int m_nChaNum;`
- [L765–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L765-L775) **class_specifier** `CDaumDelCharacter`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L768) **declaration** `CDaumDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L770) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L773) **field_declaration** `int m_nUserNum;`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L774) **field_declaration** `int m_nChaNum;`
- [L780–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L780-L790) **class_specifier** `CTerraDelCharacter`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L783) **declaration** `CTerraDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L785) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L788) **field_declaration** `int m_nUserNum;`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L789) **field_declaration** `int m_nChaNum;`
- [L795–810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L795-L810) **class_specifier** `CGspDelCharacter`
- [L798–803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L798-L803) **declaration** `CGspDelCharacter( int nUserNum, int nChaNum, DWORD dwClient, const TCHAR* szUserIP, USHORT uPort=0 );`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L805) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L808) **field_declaration** `int m_nUserNum;`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L809) **field_declaration** `int m_nChaNum;`
- [L815–825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L815-L825) **class_specifier** `CExciteDelCharacter`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L818) **declaration** `CExciteDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L820) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L823) **field_declaration** `int m_nUserNum;`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L824) **field_declaration** `int m_nChaNum;`
- [L830–840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L830-L840) **class_specifier** `CJapanDelCharacter`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L833) **declaration** `CJapanDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L835) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L838) **field_declaration** `int m_nUserNum;`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L839) **field_declaration** `int m_nChaNum;`
- [L842–858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L842-L858) **class_specifier** `CGsDelCharacter`
- [L845–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L845-L850) **declaration** `CGsDelCharacter(int nUserNum, int nChaNum, const char* szPass2, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L852) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L855) **field_declaration** `int m_nUserNum;`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L856) **field_declaration** `int m_nChaNum;`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L857) **field_declaration** `CString m_strPass2;`
- [L860–871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L860-L871) **class_specifier** `CGetChaBAInfo`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L863) **declaration** `CGetChaBAInfo(int nUserNum, int nSvrGrp, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L865) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L868) **field_declaration** `int m_nUserNum;`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L869) **field_declaration** `int m_nSvrGrp;`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L870) **field_declaration** `NET_CHA_BBA_INFO m_msg;`
- [L873–884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L873-L884) **class_specifier** `CGetChaBInfo`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L876) **declaration** `CGetChaBInfo(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L878) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L881) **field_declaration** `int m_nUserNum;`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L882) **field_declaration** `int m_nChaNum;`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L883) **field_declaration** `GLMSG::SNETLOBBY_CHARINFO m_msg;`
- [L886–903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L886-L903) **class_specifier** `CGetChaInfoAndJoin`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L889) **field_declaration** `DWORD m_dwClientID;`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L890) **field_declaration** `GLCHARAG_DATA m_cCharAgData;`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L891) **field_declaration** `__time64_t m_tPremiumDate;`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L892) **field_declaration** `__time64_t m_tChatBlock;`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L895) **field_declaration** `void Init ( DWORD dwClientID, DWORD dwUserID, DWORD dwUserLvl, __time64_t tPREMIUM, __time64_t tCHATBLOCK, DWORD dwServerID, DWORD dwCharID );`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L896) **field_declaration** `virtual int Execute ( CServer* pServer );`
- [L910–920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L910-L920) **class_specifier** `CUserBlock`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L913) **declaration** `CUserBlock( int nUserNum, int nDay );`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L915) **field_declaration** `virtual int Execute( CServer* pServer );`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L918) **field_declaration** `int m_nUserNum;`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L919) **field_declaration** `int m_nDay;`
- [L922–931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L922-L931) **class_specifier** `CUserBlockDate`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L925) **declaration** `CUserBlockDate( int nUserNum, __time64_t tBlockTime );`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L927) **field_declaration** `virtual int Execute( CServer* pServer );`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L929) **field_declaration** `int m_nUserNum;`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L930) **field_declaration** `__time64_t m_Date;`
- [L933–949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L933-L949) **class_specifier** `CLogLottery`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L936) **field_declaration** `CString m_strLottery;`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L937) **field_declaration** `CString m_strUserUID;`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L938) **field_declaration** `int m_nUserNum;`
- [L941–946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L941-L946) **declaration** `CLogLottery(CString strLottery, CString strUserUID, int nUserNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L948) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L953–963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L953-L963) **class_specifier** `CLogPungPungWrite`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L956) **field_declaration** `CString m_strUserUID;`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L957) **field_declaration** `int m_nUserNum;`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L958) **field_declaration** `int m_nPrize;`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L960) **declaration** `CLogPungPungWrite(CString strUserUID, int nUserNum, int nPrize, CString strIP);`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L962) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L965–973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L965-L973) **class_specifier** `CLogPungPungCheck`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L968) **field_declaration** `int m_nUserNum;`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L970) **declaration** `CLogPungPungCheck(int nUserNum, DWORD dwClient, CString strIP, USHORT uPort);`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L972) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L978–1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L978-L1011) **class_specifier** `CGetChaInfoAndJoinField`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L981) **field_declaration** `DWORD m_dwClientID;`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L982) **field_declaration** `SCHARDATA2 m_cCharData;`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L985) **field_declaration** `__time64_t m_tPremiumDate;`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L986) **field_declaration** `__time64_t m_tChatBlock;`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L988) **field_declaration** `GLMSG::SNETJOIN2FIELDSERVER::SINFO m_sINFO;`
- [L993–1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L993-L1001) **field_declaration** `void Init( DWORD dwClientID, DWORD dwUserID, const char* szUID, DWORD dwUserLvl, __time64_t tPREMIUM, __time64_t tCHATBLOCK, DWORD dwServerID, DWORD dwCharID, GLMSG::SNETJOIN2FIELDSERVER::SINFO sINFO );`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1004) **field_declaration** `virtual int Execute ( CServer* pServer );`
- [L1014–1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1014-L1042) **class_specifier** `CAgentUserRegister`
- [L1017–1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1017-L1028) **declaration** `CAgentUserRegister( const TCHAR* szUser, const TCHAR* szPass, const TCHAR* szPass2, const TCHAR* szSA, const TCHAR* szMail, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum );`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1030) **field_declaration** `virtual int Execute(CServer* pServer);`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1033) **field_declaration** `char m_szUser[USR_ID_LENGTH];`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1034) **field_declaration** `char m_szPass[USR_PASS_LENGTH];`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1035) **field_declaration** `char m_szPass2[USR_PASS_LENGTH];`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1036) **field_declaration** `char m_szSA[USR_PASS_LENGTH];`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1037) **field_declaration** `char m_szMail[USR_INFOMAIL_LENGTH];`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1039) **field_declaration** `int m_nSvrGrp;`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1040) **field_declaration** `int m_nSvrNum;`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1041) **field_declaration** `DWORD m_dwClientNum;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1) `#ifndef S_DBACTION_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L2) `#define S_DBACTION_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L6) `#endif`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1044) `#endif`

## Function list
- [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L23-L28) `CDbAction( DWORD dwClient = -1, USHORT m_uPort = 0, GLDBMan* m_pDbManager = NULL ) : m_dwClient( dwClient ) , m_uPort( m_uPort ) , m_pDbManager( m_pDbManager )` → [`CDbAction`](../../symbols/86.md#sym-862a2f61694b042efce06643cc8be559f13a05d0)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L30) `virtual ~CDbAction()` → [`~CDbAction`](../../symbols/fd.md#sym-fd978d6bd4c15f9cd9ed9010e8fcf576d7ce6ed2)
- [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L32-L35) `void SetDbManager ( GLDBMan *pDbMan )` → [`SetDbManager`](../../symbols/11.md#sym-11d7a0453865a604061121676a402fa2da172a58)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L37) `virtual int Execute(CServer* m_pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L59) `virtual ~CDbExecuter()` → [`~CDbExecuter`](../../symbols/da.md#sym-da90fc98d26905c4e7b0743ad99d7c3a0529dc07)
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L81) `virtual ~CLogDbExecuter()` → [`~CLogDbExecuter`](../../symbols/0c.md#sym-0c76de2a9fa689a0b469813f649030ec3d5974ce)
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L103) `virtual ~CUserDbExecuter()` → [`~CUserDbExecuter`](../../symbols/2a.md#sym-2a030ae9fe7642f4611c0232a2a056d81bc43335)
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L125) `virtual ~CWebDbExecuter()` → [`~CWebDbExecuter`](../../symbols/bc.md#sym-bc8cae6ae00bd67dce21aa13d18f9c96de534524)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L145) `virtual ~CAddLogServerState()` → [`~CAddLogServerState`](../../symbols/1d.md#sym-1d3e18891455debe942abbf9cd5d158e68c07454)
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L161) `virtual ~CUserChaNumDecrease()` → [`~CUserChaNumDecrease`](../../symbols/62.md#sym-6293ab5937263ac002f573bdc8c680b43dca2a1e)
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L174) `virtual ~CAgentUserChaNumDecrease()` → [`~CAgentUserChaNumDecrease`](../../symbols/7e.md#sym-7e89d2eedb64c55a6b9b2db1a5b2669afe65e4d2)
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L187) `virtual ~CUserTestChaNumDecrease()` → [`~CUserTestChaNumDecrease`](../../symbols/d7.md#sym-d71b1464dc2fde35703d785cacd815a141dfeff6)
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L200) `virtual ~CAgentUserTestChaNumDecrease()` → [`~CAgentUserTestChaNumDecrease`](../../symbols/06.md#sym-06f00d189db071ed5491387efe6ace698a013b04)
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L213) `virtual ~CUserChaNumIncrease()` → [`~CUserChaNumIncrease`](../../symbols/e4.md#sym-e410f0b8026af142a393cc852ab2ee07ed93fb53)
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L226) `virtual ~CAgentUserChaNumIncrease()` → [`~CAgentUserChaNumIncrease`](../../symbols/2b.md#sym-2b2b2bc2515f3800b783653e40036372a71eecee)
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L240) `virtual ~CUserTestChaNumIncrease()` → [`~CUserTestChaNumIncrease`](../../symbols/f8.md#sym-f8d4b96d0e61fdc7cf9b0f3a2c7f62dd8b393f64)
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L253) `virtual ~CAgentUserTestChaNumIncrease()` → [`~CAgentUserTestChaNumIncrease`](../../symbols/0c.md#sym-0cd745ceff8bbf334bd9b78c607cf585150f74b4)
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L264) `virtual ~CUserUpdateCha()` → [`~CUserUpdateCha`](../../symbols/67.md#sym-678cb1161d3e1789fcc838e966042880ffe594f1)
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L286) `virtual ~CAgentJapnaWRLogin()` → [`~CAgentJapnaWRLogin`](../../symbols/aa.md#sym-aadea5478b7d41a10d50ee28d623dcf722ce76e1)
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L306) `virtual ~CAgentJapnaWRLogout()` → [`~CAgentJapnaWRLogout`](../../symbols/21.md#sym-21289a7b0a52bba344d8a8b8dfd2948799a36517)
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L318) `virtual ~CUserLogoutSimple()` → [`~CUserLogoutSimple`](../../symbols/b8.md#sym-b8a2f291e41960b2b691330e588ad64f802581a5)
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L329) `virtual ~CUserLogoutSimple2()` → [`~CUserLogoutSimple2`](../../symbols/9a.md#sym-9ae9f7674947db0696c3bbc2794c6fb94bc82bcb)
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L347) `virtual ~CUserLogout()` → [`~CUserLogout`](../../symbols/2e.md#sym-2eea779b6f73be4743f4e1d46d4d17a29ffc9616)
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L380) `virtual ~CAgentUserCheck()` → [`~CAgentUserCheck`](../../symbols/05.md#sym-058cadf2b862a97bd984016f54b346dc2bd9c0a3)
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L409) `virtual ~CAgentThaiUserCheck ()` → [`~CAgentThaiUserCheck`](../../symbols/0f.md#sym-0f96a0cea8cd09459090b72f8f640215f4760396)
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L430) `virtual ~CAgentDaumUserCheck()` → [`~CAgentDaumUserCheck`](../../symbols/b0.md#sym-b0753676cbf00d89d4c76ea10713cd0a8a903395)
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L462) `virtual ~CAgentTerraUserCheck()` → [`~CAgentTerraUserCheck`](../../symbols/0b.md#sym-0bcda3f4089b20a83fdafeaf717a17d3bbcf0b50)
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L493) `virtual ~CAgentGspUserCheck()` → [`~CAgentGspUserCheck`](../../symbols/f1.md#sym-f19c69d0a0f2e7bb57b8f4a4a3b1bae2e8cea258)
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L516) `virtual ~CAgentExciteUserCheck()` → [`~CAgentExciteUserCheck`](../../symbols/1d.md#sym-1daf7b89d96c9400b0d7b4a3ff464e280857cdfd)
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L540) `virtual ~CAgentJapanUserCheck()` → [`~CAgentJapanUserCheck`](../../symbols/1c.md#sym-1cb982efb7f02e6cd380e70f9d4ea1a8de77faf3)
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L569) `virtual ~CAgentGsUserCheck()` → [`~CAgentGsUserCheck`](../../symbols/09.md#sym-0906077690ebd52e90b2dbbcd831ee8900e98f7f)
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L598) `virtual ~CAgentDaumPassCheck()` → [`~CAgentDaumPassCheck`](../../symbols/cd.md#sym-cdc0a3d056ea9f8bb60a42f796b02e73c5e43d23)
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L626) `virtual ~CAgentTerraPassCheck()` → [`~CAgentTerraPassCheck`](../../symbols/3d.md#sym-3d8e33465066bfefa3b9e94ee576b5acee8e6170)
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L655) `virtual ~CAgentExcitePassCheck()` → [`~CAgentExcitePassCheck`](../../symbols/cf.md#sym-cf8807d7e922debb5bcd3ce9da0e952a025f3157)
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L672) `virtual ~CUserLogoutSvr()` → [`~CUserLogoutSvr`](../../symbols/ba.md#sym-ba3fca4ff5df1aac9e90c684e676e7c731176987)
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L701) `virtual ~CCreateNewCharacter()` → [`~CCreateNewCharacter`](../../symbols/57.md#sym-57a15da82061a7adbba7e272a62d0f26dd7aac52)
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L727) `virtual ~CDelCharacter()` → [`~CDelCharacter`](../../symbols/fc.md#sym-fc87a4180e7f7c5fa6ad6b3227ed6d838937b35c)
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L742) `virtual ~CSetCharacterOnline()` → [`~CSetCharacterOnline`](../../symbols/d9.md#sym-d9c976b28dd263f41ddeac308179c8d48c92fd7f)
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L755) `virtual ~CSetCharacterOffline()` → [`~CSetCharacterOffline`](../../symbols/d3.md#sym-d39489863c7703041012dbf5cd7a669f990e2357)
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L769) `virtual ~CDaumDelCharacter()` → [`~CDaumDelCharacter`](../../symbols/bf.md#sym-bf3441bb4b86a4c93ba5c151c073053bfea21fbf)
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L784) `virtual ~CTerraDelCharacter()` → [`~CTerraDelCharacter`](../../symbols/ae.md#sym-ae075d09e21e6d962124a874cc9e85bc135ecb92)
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L804) `virtual ~CGspDelCharacter()` → [`~CGspDelCharacter`](../../symbols/9f.md#sym-9fc47f9ab4ee7aeebb3c7c8877952ed305172526)
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L819) `virtual ~CExciteDelCharacter()` → [`~CExciteDelCharacter`](../../symbols/4e.md#sym-4e9add227c4d252a69e881da015b3a47e14d5a4f)
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L834) `virtual ~CJapanDelCharacter()` → [`~CJapanDelCharacter`](../../symbols/e2.md#sym-e2ea3abfab0ce520a354d2ea84cfd61609b4f32f)
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L851) `virtual ~CGsDelCharacter()` → [`~CGsDelCharacter`](../../symbols/83.md#sym-830a864fd075fa7947253a035d1b19dde23528f0)
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L864) `virtual ~CGetChaBAInfo()` → [`~CGetChaBAInfo`](../../symbols/da.md#sym-da598efe9f5992b065efb0dea6f778d644526a2d)
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L877) `virtual ~CGetChaBInfo()` → [`~CGetChaBInfo`](../../symbols/e9.md#sym-e9cce09e427b14de409d2a20ceb98a18af491f2b)
- [L899–902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L899-L902) `CGetChaInfoAndJoin () : m_dwClientID(UINT_MAX)` → [`CGetChaInfoAndJoin`](../../symbols/8d.md#sym-8dbe7211b3e84e75ba4997025823eec88bd6832e)
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L914) `virtual ~CUserBlock()` → [`~CUserBlock`](../../symbols/b8.md#sym-b8cc8e96f410a8505d0d386fa91021b3878a6791)
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L926) `virtual ~CUserBlockDate()` → [`~CUserBlockDate`](../../symbols/50.md#sym-506c1d1740afebff9aff83c4b1ddcf6040c13644)
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L947) `virtual ~CLogLottery()` → [`~CLogLottery`](../../symbols/14.md#sym-1457fb5f18723da8dcf17849ad11cc64c26b04f0)
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L961) `virtual ~CLogPungPungWrite()` → [`~CLogPungPungWrite`](../../symbols/2f.md#sym-2f8a0aa9d8da8900db2572d5ce1c7549d663bf96)
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L971) `virtual ~CLogPungPungCheck()` → [`~CLogPungPungCheck`](../../symbols/e2.md#sym-e2d404a6c36cdce04f195f53c26bc09ad5128f86)
- [L1007–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1007-L1010) `CGetChaInfoAndJoinField () : m_dwClientID(UINT_MAX)` → [`CGetChaInfoAndJoinField`](../../symbols/50.md#sym-50708d1524f14ff7eb890469da61d0cd1e6ef6a8)
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1029) `virtual ~CAgentUserRegister()` → [`~CAgentUserRegister`](../../symbols/f1.md#sym-f1e6dd10e12efe27fdeefed4dfa89227b92af766)

### CDbAction — [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L23-L28)

`CDbAction( DWORD dwClient = -1, USHORT m_uPort = 0, GLDBMan* m_pDbManager = NULL ) : m_dwClient( dwClient ) , m_uPort( m_uPort ) , m_pDbManager( m_pDbManager )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CDbAction — [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L30)

`virtual ~CDbAction()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SetDbManager — [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L32-L35)

`void SetDbManager ( GLDBMan *pDbMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L34) **assignment_expression** `m_pDbManager = (GLDBMan*) pDbMan`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L34) **cast_expression** `(GLDBMan*) pDbMan`

### Execute — [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L37)

`virtual int Execute(CServer* m_pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L37) **return_statement** `return 0;`

### ~CDbExecuter — [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L59)

`virtual ~CDbExecuter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CLogDbExecuter — [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L81)

`virtual ~CLogDbExecuter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserDbExecuter — [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L103)

`virtual ~CUserDbExecuter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CWebDbExecuter — [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L125)

`virtual ~CWebDbExecuter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAddLogServerState — [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L145)

`virtual ~CAddLogServerState()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserChaNumDecrease — [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L161)

`virtual ~CUserChaNumDecrease()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentUserChaNumDecrease — [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L174)

`virtual ~CAgentUserChaNumDecrease()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserTestChaNumDecrease — [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L187)

`virtual ~CUserTestChaNumDecrease()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentUserTestChaNumDecrease — [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L200)

`virtual ~CAgentUserTestChaNumDecrease()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserChaNumIncrease — [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L213)

`virtual ~CUserChaNumIncrease()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentUserChaNumIncrease — [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L226)

`virtual ~CAgentUserChaNumIncrease()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserTestChaNumIncrease — [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L240)

`virtual ~CUserTestChaNumIncrease()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentUserTestChaNumIncrease — [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L253)

`virtual ~CAgentUserTestChaNumIncrease()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserUpdateCha — [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L264)

`virtual ~CUserUpdateCha()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentJapnaWRLogin — [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L286)

`virtual ~CAgentJapnaWRLogin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentJapnaWRLogout — [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L306)

`virtual ~CAgentJapnaWRLogout()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserLogoutSimple — [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L318)

`virtual ~CUserLogoutSimple()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserLogoutSimple2 — [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L329)

`virtual ~CUserLogoutSimple2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserLogout — [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L347)

`virtual ~CUserLogout()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentUserCheck — [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L380)

`virtual ~CAgentUserCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentThaiUserCheck — [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L409)

`virtual ~CAgentThaiUserCheck ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentDaumUserCheck — [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L430)

`virtual ~CAgentDaumUserCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentTerraUserCheck — [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L462)

`virtual ~CAgentTerraUserCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentGspUserCheck — [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L493)

`virtual ~CAgentGspUserCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentExciteUserCheck — [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L516)

`virtual ~CAgentExciteUserCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentJapanUserCheck — [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L540)

`virtual ~CAgentJapanUserCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentGsUserCheck — [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L569)

`virtual ~CAgentGsUserCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentDaumPassCheck — [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L598)

`virtual ~CAgentDaumPassCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentTerraPassCheck — [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L626)

`virtual ~CAgentTerraPassCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentExcitePassCheck — [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L655)

`virtual ~CAgentExcitePassCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserLogoutSvr — [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L672)

`virtual ~CUserLogoutSvr()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CCreateNewCharacter — [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L701)

`virtual ~CCreateNewCharacter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CDelCharacter — [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L727)

`virtual ~CDelCharacter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CSetCharacterOnline — [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L742)

`virtual ~CSetCharacterOnline()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CSetCharacterOffline — [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L755)

`virtual ~CSetCharacterOffline()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CDaumDelCharacter — [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L769)

`virtual ~CDaumDelCharacter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CTerraDelCharacter — [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L784)

`virtual ~CTerraDelCharacter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CGspDelCharacter — [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L804)

`virtual ~CGspDelCharacter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CExciteDelCharacter — [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L819)

`virtual ~CExciteDelCharacter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CJapanDelCharacter — [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L834)

`virtual ~CJapanDelCharacter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CGsDelCharacter — [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L851)

`virtual ~CGsDelCharacter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CGetChaBAInfo — [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L864)

`virtual ~CGetChaBAInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CGetChaBInfo — [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L877)

`virtual ~CGetChaBInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CGetChaInfoAndJoin — [L899–902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L899-L902)

`CGetChaInfoAndJoin () : m_dwClientID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserBlock — [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L914)

`virtual ~CUserBlock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CUserBlockDate — [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L926)

`virtual ~CUserBlockDate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CLogLottery — [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L947)

`virtual ~CLogLottery()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CLogPungPungWrite — [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L961)

`virtual ~CLogPungPungWrite()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CLogPungPungCheck — [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L971)

`virtual ~CLogPungPungCheck()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CGetChaInfoAndJoinField — [L1007–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1007-L1010)

`CGetChaInfoAndJoinField () : m_dwClientID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~CAgentUserRegister — [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1029)

`virtual ~CAgentUserRegister()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L4) **binary_expression** `_MSC_VER > 1000`

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L23) `CDbAction( DWORD dwClient = -1, USHORT m_uPort = 0, GLDBMan* m_pDbManager = NULL )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L32) `void SetDbManager ( GLDBMan *pDbMan )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L44) `GLDBMan* m_pDbManager;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L53) `static CDbExecuter* GetInstance();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L58) `CDbExecuter(CServer* pServer);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L62) `std::queue<CDbAction*> m_vJob;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L63) `CServer* m_pServer;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L66) `void SetServer(CServer* pServer);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L67) `void AddJob(CDbAction* t);`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L75) `static CLogDbExecuter* GetInstance();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L80) `CLogDbExecuter(CServer* pServer);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L84) `std::queue<CDbAction*> m_vJob;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L85) `CServer* m_pServer;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L88) `void SetServer(CServer* pServer);`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L89) `void AddJob(CDbAction* t);`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L97) `static CUserDbExecuter* GetInstance();`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L102) `CUserDbExecuter(CServer* pServer);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L106) `std::queue<CDbAction*> m_vJob;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L107) `CServer* m_pServer;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L110) `void SetServer(CServer* pServer);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L111) `void AddJob(CDbAction* t);`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L119) `static CWebDbExecuter* GetInstance();`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L124) `CWebDbExecuter(CServer* pServer);`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L128) `std::queue<CDbAction*> m_vJob;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L129) `CServer* m_pServer;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L132) `void SetServer(CServer* pServer);`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L133) `void AddJob(CDbAction* t);`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L146) `virtual int Execute(CServer* pServer);`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L162) `virtual int Execute(CServer* pServer);`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L175) `virtual int Execute(CServer* pServer);`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L188) `virtual int Execute(CServer* pServer);`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L201) `virtual int Execute(CServer* pServer);`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L214) `virtual int Execute(CServer* pServer);`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L227) `virtual int Execute(CServer* pServer);`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L241) `virtual int Execute(CServer* pServer);`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L254) `virtual int Execute(CServer* pServer);`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L263) `CUserUpdateCha(int nUserNum, const char* szCharName);`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L265) `virtual int Execute(CServer* pServer);`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L279) `const char* szUserID,`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L280) `const char* szPassword,`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L281) `const char* szIP,`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L287) `virtual int Execute(CServer* pServer);`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L304) `const char* szUserUUID`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L307) `virtual int Execute(CServer* pServer);`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L319) `virtual int Execute(CServer* pServer);`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L330) `virtual int Execute(CServer* pServer);`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L339) `CUserLogout(const char* szUserID,`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L348) `virtual int Execute(CServer* pServer);`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L370) `const TCHAR* szUserID,`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L371) `const TCHAR* szPasswd,`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L372) `const TCHAR* szUserIP,`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L373) `const TCHAR* szRandomPasswd,`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L381) `virtual int Execute(CServer* pServer);`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L402) `CAgentThaiUserCheck (const char* szUserID,`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L403) `const char* szPasswd,`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L404) `const char* szUserIP,`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L410) `virtual int Execute (CServer* pServer);`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L424) `const TCHAR* szUUID,`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L425) `const TCHAR* szUserIP,`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L431) `virtual int Execute( CServer* pServer );`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L456) `const TCHAR* szDecodedTID,`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L457) `const TCHAR* szUserIP,`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L463) `virtual int Execute( CServer* pServer );`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L487) `const TCHAR* szUUID,`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L488) `const TCHAR* szUserIP,`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L494) `virtual int Execute( CServer* pServer );`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L510) `CAgentExciteUserCheck(const char* szUserID,`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L511) `const char* szUserIP,`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L517) `virtual int Execute(CServer* pServer);`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L533) `CAgentJapanUserCheck(const char* szUserID,`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L534) `const char* szUserIP,`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L541) `virtual int Execute(CServer* pServer);`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L561) `const TCHAR* szUserID,`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L562) `const TCHAR* szPasswd,`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L563) `const TCHAR* szUserIP,`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L570) `virtual int Execute(CServer* pServer);`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L593) `const TCHAR* szDaumGID,`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L594) `const TCHAR* szUserPass,`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L599) `virtual int Execute( CServer* pServer );`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L621) `const TCHAR* szTLoginName,`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L622) `const TCHAR* szUserPass,`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L627) `virtual int Execute( CServer* pServer );`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L649) `const TCHAR* szExciteUserID,`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L650) `const TCHAR* szExciteUserID2,`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L651) `const TCHAR* szUserPass,`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L656) `virtual int Execute( CServer* pServer );`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L673) `virtual int Execute(CServer* pServer);`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L699) `const char* szUserIP,`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L702) `virtual int Execute(CServer* pServer);`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L723) `const char* szPass2,`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L725) `const char* szUserIP,`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L728) `virtual int Execute(CServer* pServer);`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L743) `virtual int Execute(CServer* pServer);`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L756) `virtual int Execute(CServer* pServer);`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L768) `CDaumDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L770) `virtual int Execute(CServer* pServer);`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L783) `CTerraDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L785) `virtual int Execute(CServer* pServer);`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L802) `const TCHAR* szUserIP,`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L805) `virtual int Execute(CServer* pServer);`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L818) `CExciteDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L820) `virtual int Execute(CServer* pServer);`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L833) `CJapanDelCharacter(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L835) `virtual int Execute(CServer* pServer);`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L847) `const char* szPass2,`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L849) `const char* szUserIP,`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L852) `virtual int Execute(CServer* pServer);`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L863) `CGetChaBAInfo(int nUserNum, int nSvrGrp, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L865) `virtual int Execute(CServer* pServer);`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L876) `CGetChaBInfo(int nUserNum, int nChaNum, DWORD dwClient, const char* szUserIP, USHORT uPort=0);`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L878) `virtual int Execute(CServer* pServer);`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L896) `virtual int Execute ( CServer* pServer );`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L915) `virtual int Execute( CServer* pServer );`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L927) `virtual int Execute( CServer* pServer );`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L945) `const char* szUserIP,`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L948) `virtual int Execute(CServer* pServer);`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L962) `virtual int Execute(CServer* pServer);`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L972) `virtual int Execute(CServer* pServer);`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L995) `const char* szUID,`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1004) `virtual int Execute ( CServer* pServer );`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1018) `const TCHAR* szUser,`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1019) `const TCHAR* szPass,`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1020) `const TCHAR* szPass2,`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1021) `const TCHAR* szSA,`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1022) `const TCHAR* szMail,`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1023) `const TCHAR* szUserIP,`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h#L1030) `virtual int Execute(CServer* pServer);`
