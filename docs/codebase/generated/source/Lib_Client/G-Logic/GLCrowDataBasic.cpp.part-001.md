# RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp — part 1

[Back to file index](GLCrowDataBasic.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L2) `GLCrowDataBasic.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrowDataBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.h)


## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L6) `#endif`


## Function list
- [L8–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L8-L38) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_100 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L40–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L40-L70) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_101 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L72–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L72-L104) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_102 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L106–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L106-L138) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_103 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L140–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L140-L175) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_104 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L177–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L177-L212) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_105 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L214–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L214-L249) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_106 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L251–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L251-L286) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_108 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L288–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L288-L325) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_109 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L327–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L327-L356) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_110 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L358–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L358-L388) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_113 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L390–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L390-L424) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_116 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L426–464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L426-L464) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_117 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L466–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L466-L498) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_200 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L500–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L500-L534) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_201 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L536–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L536-L570) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_202 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L572–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L572-L610) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_203 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L612–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L612-L652) `SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_204 &sCrowBasic )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L654–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L654-L720) `VOID SCROWBASIC::SaveCsvHead ( std::fstream &SFile )` → [`SaveCsvHead`](../../../symbols/61.md#sym-61ab3da7172f326a54a5796388770f01171904e2)
- [L722–799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L722-L799) `VOID SCROWBASIC::SaveCsv ( std::fstream &SFile )` → [`SaveCsv`](../../../symbols/fd.md#sym-fd85fb1a93f52935d501e7edcf39c6fdf002c413)
- [L801–869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L801-L869) `VOID SCROWBASIC::LoadCsv ( CStringArray &StrArray, int& iCsvCur )` → [`LoadCsv`](../../../symbols/b6.md#sym-b654741134c77c808f2ee430f96e6784b3257961)


### SCROWBASIC::operator = — [L8–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L8-L38)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_100 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L10) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L11) **call_expression** `StringCbCopy ( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L12) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L13) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L14) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L16) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L18) **assignment_expression** `m_dwHP = sCrowBasic.m_wHP`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L19) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L20) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L23) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L24) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L25) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L27) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L28) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L30) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L31) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L33) **assignment_expression** `m_bOverlapAttack = FALSE`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L35) **call_expression** `m_sResist.Assign ( sCrowBasic.m_sResist )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L37) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L40–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L40-L70)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_101 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L42) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L43) **call_expression** `StringCbCopy ( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L44) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L45) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L46) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L48) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L50) **assignment_expression** `m_dwHP = sCrowBasic.m_wHP`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L51) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L52) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L55) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L56) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L57) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L59) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L60) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L62) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L63) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L65) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L67) **assignment_expression** `m_bOverlapAttack = FALSE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L69) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L72–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L72-L104)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_102 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L74) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L75) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L76) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L77) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L78) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L80) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L82) **assignment_expression** `m_dwHP = sCrowBasic.m_wHP`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L83) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L84) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L87) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L88) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L89) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L91) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L92) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L94) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L95) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L97) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L99) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_wBonusExp`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L101) **assignment_expression** `m_bOverlapAttack = FALSE`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L103) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L106–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L106-L138)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_103 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L108) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L109) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L110) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L111) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L112) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L114) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L116) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L117) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L118) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L121) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L122) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L123) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L125) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L126) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L128) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L129) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L131) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L133) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_wBonusExp`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L135) **assignment_expression** `m_bOverlapAttack = FALSE`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L137) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L140–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L140-L175)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_104 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L142) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L143) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L144) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L145) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L146) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L149) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L151) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L153) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L154) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L155) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L158) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L159) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L160) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L162) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L163) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L165) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L166) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L168) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L170) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_wBonusExp`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L172) **assignment_expression** `m_bOverlapAttack = FALSE`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L174) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L177–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L177-L212)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_105 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L179) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L180) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L181) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L182) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L183) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L186) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L188) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L190) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L191) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L192) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L195) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L196) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L197) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L199) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L200) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L202) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L203) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L205) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L207) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_wBonusExp`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L209) **assignment_expression** `m_bOverlapAttack = FALSE`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L211) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L214–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L214-L249)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_106 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L216) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L217) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L218) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L219) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L220) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L223) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L225) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L227) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L228) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L229) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L232) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L233) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L234) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L236) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L237) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L239) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L240) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L242) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L244) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_wBonusExp`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L246) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L248) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L251–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L251-L286)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_108 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L253) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L254) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L255) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L256) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L257) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L260) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L262) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L264) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L265) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L266) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L269) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L270) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L271) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L273) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L274) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L276) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L277) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L279) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L281) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_wBonusExp`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L283) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L285) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L288–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L288-L325)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_109 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L290) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L291) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L292) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L293) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L294) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L297) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L299) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L301) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L302) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L303) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L306) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L307) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L308) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L310) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L311) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L313) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L314) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L316) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L318) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L320) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L322) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L324) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L327–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L327-L356)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_110 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L329) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L330) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L331) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L332) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L333) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L334) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L335) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L336) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L337) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L338) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L339) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L340) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L341) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L342) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L343) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L344) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L345) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L346) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L347) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L348) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L349) **assignment_expression** `m_wGatherTimeLow = sCrowBasic.m_wGatherTimeLow`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L350) **assignment_expression** `m_wGatherTimeHigh = sCrowBasic.m_wGatherTimeHigh`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L351) **assignment_expression** `m_fGatherRate = sCrowBasic.m_fGatherRate`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L352) **assignment_expression** `m_wGatherAnimation = sCrowBasic.m_wGatherAnimation`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L353) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L355) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L358–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L358-L388)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_113 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L360) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L361) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L362) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L363) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L364) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L365) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L366) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L367) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L368) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L369) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L370) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L371) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L372) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L373) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L374) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L375) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L376) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L377) **assignment_expression** `m_wBonusCP = sCrowBasic.m_wBonusCP`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L378) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L379) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L380) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L381) **assignment_expression** `m_wGatherTimeLow = sCrowBasic.m_wGatherTimeLow`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L382) **assignment_expression** `m_wGatherTimeHigh = sCrowBasic.m_wGatherTimeHigh`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L383) **assignment_expression** `m_fGatherRate = sCrowBasic.m_fGatherRate`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L384) **assignment_expression** `m_wGatherAnimation = sCrowBasic.m_wGatherAnimation`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L385) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L387) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L390–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L390-L424)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_116 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L392) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L393) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L394) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L395) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L396) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L397) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L398) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L399) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L400) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L401) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L402) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L403) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L404) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L405) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L406) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L407) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L408) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L409) **assignment_expression** `m_wBonusCP = sCrowBasic.m_wBonusCP`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L410) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L411) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L412) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L413) **assignment_expression** `m_wGatherTimeLow = sCrowBasic.m_wGatherTimeLow`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L414) **assignment_expression** `m_wGatherTimeHigh = sCrowBasic.m_wGatherTimeHigh`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L415) **assignment_expression** `m_fGatherRate = sCrowBasic.m_fGatherRate`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L416) **assignment_expression** `m_wGatherAnimation = sCrowBasic.m_wGatherAnimation`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L417) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L418) **assignment_expression** `m_emSummonType = sCrowBasic.m_emSummonType`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L419) **assignment_expression** `m_emNPCType = sCrowBasic.m_emNPCType`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L421) **assignment_expression** `dummy_var_0 = sCrowBasic.dummy_var_0`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L423) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L426–464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L426-L464)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_117 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L428) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L429) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L430) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L431) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L432) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L433) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L434) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L435) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L436) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L437) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L438) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L439) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L440) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L441) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L442) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L443) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L444) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L445) **assignment_expression** `m_wBonusCP = sCrowBasic.m_wBonusCP`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L446) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L447) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L448) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L449) **assignment_expression** `m_wGatherTimeLow = sCrowBasic.m_wGatherTimeLow`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L450) **assignment_expression** `m_wGatherTimeHigh = sCrowBasic.m_wGatherTimeHigh`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L451) **assignment_expression** `m_fGatherRate = sCrowBasic.m_fGatherRate`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L452) **assignment_expression** `m_wGatherAnimation = sCrowBasic.m_wGatherAnimation`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L453) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L454) **assignment_expression** `m_emSummonType = sCrowBasic.m_emSummonType`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L455) **assignment_expression** `m_emNPCType = sCrowBasic.m_emNPCType`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L456) **assignment_expression** `m_bHideName = false`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L457) **assignment_expression** `m_dwNotice = 0`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L459) **assignment_expression** `dummy_var_0 = sCrowBasic.dummy_var_0`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L460) **assignment_expression** `dummy_var_1 = false`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L461) **assignment_expression** `dummy_var_2 = false`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L463) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L466–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L466-L498)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_200 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L468) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L469) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L470) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L471) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L472) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L473) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L474) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L475) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L476) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L477) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L478) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L479) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L480) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L481) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L482) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L483) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L484) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L485) **assignment_expression** `m_wBonusCP = 0`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L486) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L487) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L488) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L489) **assignment_expression** `m_wGatherTimeLow = sCrowBasic.m_wGatherTimeLow`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L490) **assignment_expression** `m_wGatherTimeHigh = sCrowBasic.m_wGatherTimeHigh`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L491) **assignment_expression** `m_fGatherRate = sCrowBasic.m_fGatherRate`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L492) **assignment_expression** `m_wGatherAnimation = sCrowBasic.m_wGatherAnimation`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L493) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L494) **assignment_expression** `m_emSummonType = SUMMON_TYPE_A`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L495) **assignment_expression** `m_emNPCType = EMNPC_TYPE_NORMAL`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L497) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L500–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L500-L534)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_201 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L502) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L503) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L504) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L505) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L506) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L507) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L508) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L509) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L510) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L511) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L512) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L513) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L514) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L515) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L516) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L517) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L518) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L519) **assignment_expression** `m_wBonusCP = sCrowBasic.m_wBonusCP`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L520) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L521) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L522) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L523) **assignment_expression** `m_wGatherTimeLow = sCrowBasic.m_wGatherTimeLow`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L524) **assignment_expression** `m_wGatherTimeHigh = sCrowBasic.m_wGatherTimeHigh`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L525) **assignment_expression** `m_fGatherRate = sCrowBasic.m_fGatherRate`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L526) **assignment_expression** `m_wGatherAnimation = sCrowBasic.m_wGatherAnimation`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L527) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L528) **assignment_expression** `m_emSummonType = sCrowBasic.m_emSummonType`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L529) **assignment_expression** `m_emNPCType = sCrowBasic.m_emNPCType`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L530) **assignment_expression** `m_bHideName = false`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L531) **assignment_expression** `m_dwNotice = 0`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L533) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L536–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L536-L570)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_202 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L538) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L539) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L540) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L541) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L542) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L543) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L544) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L545) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L546) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L547) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L548) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L549) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L550) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L551) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L552) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L553) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L554) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L555) **assignment_expression** `m_wBonusCP = sCrowBasic.m_wBonusCP`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L556) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L557) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L558) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L559) **assignment_expression** `m_wGatherTimeLow = sCrowBasic.m_wGatherTimeLow`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L560) **assignment_expression** `m_wGatherTimeHigh = sCrowBasic.m_wGatherTimeHigh`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L561) **assignment_expression** `m_fGatherRate = sCrowBasic.m_fGatherRate`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L562) **assignment_expression** `m_wGatherAnimation = sCrowBasic.m_wGatherAnimation`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L563) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L564) **assignment_expression** `m_emSummonType = sCrowBasic.m_emSummonType`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L565) **assignment_expression** `m_emNPCType = sCrowBasic.m_emNPCType`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L566) **assignment_expression** `m_bHideName = sCrowBasic.m_bHideName`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L567) **assignment_expression** `m_dwNotice = 0`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L569) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L572–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L572-L610)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_203 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L574) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L575) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L576) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L577) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L578) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L579) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L580) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L581) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L582) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L583) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L584) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L585) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L586) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L587) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L588) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L589) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L590) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L591) **assignment_expression** `m_wBonusCP = sCrowBasic.m_wBonusCP`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L592) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L593) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L594) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L595) **assignment_expression** `m_wGatherTimeLow = sCrowBasic.m_wGatherTimeLow`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L596) **assignment_expression** `m_wGatherTimeHigh = sCrowBasic.m_wGatherTimeHigh`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L597) **assignment_expression** `m_fGatherRate = sCrowBasic.m_fGatherRate`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L598) **assignment_expression** `m_wGatherAnimation = sCrowBasic.m_wGatherAnimation`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L599) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L600) **assignment_expression** `m_emSummonType = sCrowBasic.m_emSummonType`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L601) **assignment_expression** `m_emNPCType = sCrowBasic.m_emNPCType`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L602) **assignment_expression** `m_bHideName = sCrowBasic.m_bHideName`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L603) **assignment_expression** `m_dwNotice = sCrowBasic.m_dwNotice`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L605) **assignment_expression** `dummy_var_0 = 0`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L606) **assignment_expression** `dummy_var_1 = false`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L607) **assignment_expression** `dummy_var_2 = false`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L609) **return_statement** `return *this;`


### SCROWBASIC::operator = — [L612–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L612-L652)

`SCROWBASIC& SCROWBASIC::operator = ( const SCROWBASIC_204 &sCrowBasic )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L614) **call_expression** `StringCbCopy( m_szName, CHAR_SZNAME, sCrowBasic.m_szName )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L615) **assignment_expression** `sNativeID = sCrowBasic.sNativeID`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L616) **assignment_expression** `m_emCrow = sCrowBasic.m_emCrow`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L617) **assignment_expression** `m_emTribe = sCrowBasic.m_emTribe`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L618) **assignment_expression** `m_emBright = sCrowBasic.m_emBright`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L619) **assignment_expression** `m_wLevel = sCrowBasic.m_wLevel`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L620) **assignment_expression** `m_dwHP = sCrowBasic.m_dwHP`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L621) **assignment_expression** `m_wMP = sCrowBasic.m_wMP`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L622) **assignment_expression** `m_wSP = sCrowBasic.m_wSP`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L623) **assignment_expression** `m_fIncHP = sCrowBasic.m_fIncHP`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L624) **assignment_expression** `m_fIncMP = sCrowBasic.m_fIncMP`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L625) **assignment_expression** `m_fIncSP = sCrowBasic.m_fIncSP`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L626) **assignment_expression** `m_wDefense = sCrowBasic.m_wDefense`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L627) **assignment_expression** `m_wViewRange = sCrowBasic.m_wViewRange`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L628) **assignment_expression** `m_wAvoidRate = sCrowBasic.m_wAvoidRate`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L629) **assignment_expression** `m_wHitRate = sCrowBasic.m_wHitRate`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L630) **assignment_expression** `m_dwBonusExp = sCrowBasic.m_dwBonusExp`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L631) **assignment_expression** `m_wBonusCP = sCrowBasic.m_wBonusCP`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L632) **assignment_expression** `m_sResist = sCrowBasic.m_sResist`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L633) **assignment_expression** `m_bOverlapAttack = sCrowBasic.m_bOverlapAttack`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L634) **assignment_expression** `m_dwGenTime = sCrowBasic.m_dwGenTime`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L635) **assignment_expression** `m_wGatherTimeLow = sCrowBasic.m_wGatherTimeLow`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L636) **assignment_expression** `m_wGatherTimeHigh = sCrowBasic.m_wGatherTimeHigh`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L637) **assignment_expression** `m_fGatherRate = sCrowBasic.m_fGatherRate`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L638) **assignment_expression** `m_wGatherAnimation = sCrowBasic.m_wGatherAnimation`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L639) **assignment_expression** `m_emPetType = sCrowBasic.m_emPetType`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L640) **assignment_expression** `m_emSummonType = sCrowBasic.m_emSummonType`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L641) **assignment_expression** `m_emNPCType = sCrowBasic.m_emNPCType`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L642) **assignment_expression** `m_bHideName = sCrowBasic.m_bHideName`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L643) **assignment_expression** `m_dwNotice = sCrowBasic.m_dwNotice`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L645) **assignment_expression** `dummy_var_0 = sCrowBasic.dummy_var_0`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L646) **assignment_expression** `dummy_var_1 = sCrowBasic.dummy_var_1`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L647) **assignment_expression** `dummy_var_2 = sCrowBasic.dummy_var_2`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L649) **assignment_expression** `m_emCTFType = EMNPC_CTF_FLAG_TYPE_NONE`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L651) **return_statement** `return *this;`


### SCROWBASIC::SaveCsvHead — [L654–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L654-L720)

`VOID SCROWBASIC::SaveCsvHead ( std::fstream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L656) **binary_expression** `SFile << "<string>"`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L656) **binary_expression** `SFile << "<string>" << "<string>"`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L657) **binary_expression** `SFile << "<string>"`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L657) **binary_expression** `SFile << "<string>" << "<string>"`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L659) **binary_expression** `SFile << "<string>"`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L659) **binary_expression** `SFile << "<string>" << "<string>"`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L664) **binary_expression** `SFile << "<string>"`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L664) **binary_expression** `SFile << "<string>" << "<string>"`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L665) **binary_expression** `SFile << "<string>"`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L665) **binary_expression** `SFile << "<string>" << "<string>"`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L666) **binary_expression** `SFile << "<string>"`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L666) **binary_expression** `SFile << "<string>" << "<string>"`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L668) **binary_expression** `SFile << "<string>"`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L668) **binary_expression** `SFile << "<string>" << "<string>"`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L670) **binary_expression** `SFile << "<string>"`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L670) **binary_expression** `SFile << "<string>" << "<string>"`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L671) **binary_expression** `SFile << "<string>"`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L671) **binary_expression** `SFile << "<string>" << "<string>"`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L672) **binary_expression** `SFile << "<string>"`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L672) **binary_expression** `SFile << "<string>" << "<string>"`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L674) **binary_expression** `SFile << "<string>"`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L674) **binary_expression** `SFile << "<string>" << "<string>"`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L675) **binary_expression** `SFile << "<string>"`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L675) **binary_expression** `SFile << "<string>" << "<string>"`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L676) **binary_expression** `SFile << "<string>"`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L676) **binary_expression** `SFile << "<string>" << "<string>"`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L678) **binary_expression** `SFile << "<string>"`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L678) **binary_expression** `SFile << "<string>" << "<string>"`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L679) **binary_expression** `SFile << "<string>"`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L679) **binary_expression** `SFile << "<string>" << "<string>"`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L681) **binary_expression** `SFile << "<string>"`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L681) **binary_expression** `SFile << "<string>" << "<string>"`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L682) **binary_expression** `SFile << "<string>"`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L682) **binary_expression** `SFile << "<string>" << "<string>"`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L684) **binary_expression** `SFile << "<string>"`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L684) **binary_expression** `SFile << "<string>" << "<string>"`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L685) **binary_expression** `SFile << "<string>"`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L685) **binary_expression** `SFile << "<string>" << "<string>"`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L686) **binary_expression** `SFile << "<string>"`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L686) **binary_expression** `SFile << "<string>" << "<string>"`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L687) **binary_expression** `SFile << "<string>"`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L687) **binary_expression** `SFile << "<string>" << "<string>"`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L688) **binary_expression** `SFile << "<string>"`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L688) **binary_expression** `SFile << "<string>" << "<string>"`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L690) **binary_expression** `SFile << "<string>"`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L690) **binary_expression** `SFile << "<string>" << "<string>"`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L691) **binary_expression** `SFile << "<string>"`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L691) **binary_expression** `SFile << "<string>" << "<string>"`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L693) **binary_expression** `SFile << "<string>"`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L693) **binary_expression** `SFile << "<string>" << "<string>"`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L696) **binary_expression** `SFile << "<string>"`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L696) **binary_expression** `SFile << "<string>" << "<string>"`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L697) **binary_expression** `SFile << "<string>"`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L697) **binary_expression** `SFile << "<string>" << "<string>"`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L698) **binary_expression** `SFile << "<string>"`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L698) **binary_expression** `SFile << "<string>" << "<string>"`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L700) **binary_expression** `SFile << "<string>"`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L700) **binary_expression** `SFile << "<string>" << "<string>"`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L702) **binary_expression** `SFile << "<string>"`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L702) **binary_expression** `SFile << "<string>" << "<string>"`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L703) **binary_expression** `SFile << "<string>"`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L703) **binary_expression** `SFile << "<string>" << "<string>"`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L704) **binary_expression** `SFile << "<string>"`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L704) **binary_expression** `SFile << "<string>" << "<string>"`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L705) **binary_expression** `SFile << "<string>"`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L705) **binary_expression** `SFile << "<string>" << "<string>"`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L708) **binary_expression** `SFile << "<string>"`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L708) **binary_expression** `SFile << "<string>" << "<string>"`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L711) **binary_expression** `SFile << "<string>"`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L711) **binary_expression** `SFile << "<string>" << "<string>"`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L714) **binary_expression** `SFile << "<string>"`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L714) **binary_expression** `SFile << "<string>" << "<string>"`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L715) **binary_expression** `SFile << "<string>"`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L715) **binary_expression** `SFile << "<string>" << "<string>"`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L716) **binary_expression** `SFile << "<string>"`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L716) **binary_expression** `SFile << "<string>" << "<string>"`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L719) **binary_expression** `SFile << "<string>"`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L719) **binary_expression** `SFile << "<string>" << "<string>"`


### SCROWBASIC::SaveCsv — [L722–799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L722-L799)

`VOID SCROWBASIC::SaveCsv ( std::fstream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L724) **binary_expression** `SFile << sNativeID.wMainID`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L724) **binary_expression** `SFile << sNativeID.wMainID << "<string>"`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L725) **binary_expression** `SFile << sNativeID.wSubID`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L725) **binary_expression** `SFile << sNativeID.wSubID << "<string>"`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L727) **init_declarator** `strName = m_szName`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L728) **call_expression** `STRUTIL::OutputStrCsv( SFile, strName )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L743) **binary_expression** `SFile << m_emTribe`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L743) **binary_expression** `SFile << m_emTribe << "<string>"`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L744) **binary_expression** `SFile << m_emCrow`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L744) **binary_expression** `SFile << m_emCrow << "<string>"`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L745) **binary_expression** `SFile << m_emBright`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L745) **binary_expression** `SFile << m_emBright << "<string>"`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L747) **binary_expression** `SFile << m_wLevel`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L747) **binary_expression** `SFile << m_wLevel << "<string>"`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L749) **binary_expression** `SFile << m_dwHP`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L749) **binary_expression** `SFile << m_dwHP << "<string>"`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L750) **binary_expression** `SFile << m_wMP`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L750) **binary_expression** `SFile << m_wMP << "<string>"`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L751) **binary_expression** `SFile << m_wSP`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L751) **binary_expression** `SFile << m_wSP << "<string>"`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L753) **binary_expression** `SFile << m_fIncHP`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L753) **binary_expression** `SFile << m_fIncHP << "<string>"`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L754) **binary_expression** `SFile << m_fIncMP`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L754) **binary_expression** `SFile << m_fIncMP << "<string>"`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L755) **binary_expression** `SFile << m_fIncSP`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L755) **binary_expression** `SFile << m_fIncSP << "<string>"`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L757) **binary_expression** `SFile << m_wAvoidRate`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L757) **binary_expression** `SFile << m_wAvoidRate << "<string>"`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L758) **binary_expression** `SFile << m_wHitRate`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L758) **binary_expression** `SFile << m_wHitRate << "<string>"`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L760) **binary_expression** `SFile << m_wViewRange`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L760) **binary_expression** `SFile << m_wViewRange << "<string>"`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L761) **binary_expression** `SFile << m_wDefense`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L761) **binary_expression** `SFile << m_wDefense << "<string>"`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L763) **binary_expression** `SFile << m_sResist.nFire`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L763) **binary_expression** `SFile << m_sResist.nFire << "<string>"`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L764) **binary_expression** `SFile << m_sResist.nIce`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L764) **binary_expression** `SFile << m_sResist.nIce << "<string>"`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L765) **binary_expression** `SFile << m_sResist.nElectric`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L765) **binary_expression** `SFile << m_sResist.nElectric << "<string>"`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L766) **binary_expression** `SFile << m_sResist.nPoison`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L766) **binary_expression** `SFile << m_sResist.nPoison << "<string>"`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L767) **binary_expression** `SFile << m_sResist.nSpirit`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L767) **binary_expression** `SFile << m_sResist.nSpirit << "<string>"`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L769) **binary_expression** `SFile << m_dwBonusExp`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L769) **binary_expression** `SFile << m_dwBonusExp << "<string>"`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L770) **binary_expression** `SFile << m_wBonusCP`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L770) **binary_expression** `SFile << m_wBonusCP << "<string>"`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L772) **binary_expression** `SFile << m_bOverlapAttack`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L772) **binary_expression** `SFile << m_bOverlapAttack << "<string>"`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L775) **binary_expression** `SFile << m_emPetType`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L775) **binary_expression** `SFile << m_emPetType << "<string>"`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L776) **binary_expression** `SFile << m_emSummonType`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L776) **binary_expression** `SFile << m_emSummonType << "<string>"`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L777) **binary_expression** `SFile << m_emNPCType`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L777) **binary_expression** `SFile << m_emNPCType << "<string>"`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L779) **binary_expression** `SFile << m_dwGenTime`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L779) **binary_expression** `SFile << m_dwGenTime << "<string>"`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L781) **binary_expression** `SFile << m_wGatherTimeLow`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L781) **binary_expression** `SFile << m_wGatherTimeLow << "<string>"`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L782) **binary_expression** `SFile << m_wGatherTimeHigh`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L782) **binary_expression** `SFile << m_wGatherTimeHigh << "<string>"`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L783) **binary_expression** `SFile << m_fGatherRate`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L783) **binary_expression** `SFile << m_fGatherRate << "<string>"`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L784) **binary_expression** `SFile << m_wGatherAnimation`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L784) **binary_expression** `SFile << m_wGatherAnimation << "<string>"`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L787) **binary_expression** `SFile << m_bHideName`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L787) **binary_expression** `SFile << m_bHideName << "<string>"`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L790) **binary_expression** `SFile << m_dwNotice`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L790) **binary_expression** `SFile << m_dwNotice << "<string>"`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L793) **binary_expression** `SFile << dummy_var_0`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L793) **binary_expression** `SFile << dummy_var_0 << "<string>"`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L794) **binary_expression** `SFile << dummy_var_1`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L794) **binary_expression** `SFile << dummy_var_1 << "<string>"`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L795) **binary_expression** `SFile << dummy_var_2`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L795) **binary_expression** `SFile << dummy_var_2 << "<string>"`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L798) **binary_expression** `SFile << m_emCTFType`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L798) **binary_expression** `SFile << m_emCTFType << "<string>"`


### SCROWBASIC::LoadCsv — [L801–869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L801-L869)

`VOID SCROWBASIC::LoadCsv ( CStringArray &StrArray, int& iCsvCur )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L803) **assignment_expression** `sNativeID.wMainID = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L803) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L803) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L803) **update_expression** `iCsvCur++`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L804) **assignment_expression** `sNativeID.wSubID = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L804) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L804) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L804) **update_expression** `iCsvCur++`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L807) **call_expression** `STRUTIL::InputStrCsv( StrArray[ iCsvCur++ ], strName )`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L807) **update_expression** `iCsvCur++`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L808) **call_expression** `strName.c_str()`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L808) **init_declarator** `* pName = strName.c_str()`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L809) **call_expression** `StringCchCopy( m_szName, CHAR_SZNAME, pName )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L814) **assignment_expression** `m_emTribe = (EMTRIBE)atoi( StrArray[ iCsvCur++ ] )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L814) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L814) **cast_expression** `(EMTRIBE)atoi( StrArray[ iCsvCur++ ] )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L814) **update_expression** `iCsvCur++`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L815) **assignment_expression** `m_emCrow = (EMCROW)atoi( StrArray[ iCsvCur++ ] )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L815) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L815) **cast_expression** `(EMCROW)atoi( StrArray[ iCsvCur++ ] )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L815) **update_expression** `iCsvCur++`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L816) **assignment_expression** `m_emBright = (EMBRIGHT)atoi( StrArray[ iCsvCur++ ] )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L816) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L816) **cast_expression** `(EMBRIGHT)atoi( StrArray[ iCsvCur++ ] )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L816) **update_expression** `iCsvCur++`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L818) **assignment_expression** `m_wLevel = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L818) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L818) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L818) **update_expression** `iCsvCur++`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L820) **assignment_expression** `m_dwHP = (DWORD)atol( StrArray[ iCsvCur++ ] )`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L820) **call_expression** `atol( StrArray[ iCsvCur++ ] )`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L820) **cast_expression** `(DWORD)atol( StrArray[ iCsvCur++ ] )`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L820) **update_expression** `iCsvCur++`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L821) **assignment_expression** `m_wMP = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L821) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L821) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L821) **update_expression** `iCsvCur++`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L822) **assignment_expression** `m_wSP = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L822) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L822) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L822) **update_expression** `iCsvCur++`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L824) **assignment_expression** `m_fIncHP = (float)atof( StrArray[ iCsvCur++ ] )`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L824) **call_expression** `atof( StrArray[ iCsvCur++ ] )`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L824) **cast_expression** `(float)atof( StrArray[ iCsvCur++ ] )`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L824) **update_expression** `iCsvCur++`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L825) **assignment_expression** `m_fIncMP = (float)atof( StrArray[ iCsvCur++ ] )`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L825) **call_expression** `atof( StrArray[ iCsvCur++ ] )`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L825) **cast_expression** `(float)atof( StrArray[ iCsvCur++ ] )`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L825) **update_expression** `iCsvCur++`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L826) **assignment_expression** `m_fIncSP = (float)atof( StrArray[ iCsvCur++ ] )`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L826) **call_expression** `atof( StrArray[ iCsvCur++ ] )`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L826) **cast_expression** `(float)atof( StrArray[ iCsvCur++ ] )`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L826) **update_expression** `iCsvCur++`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L828) **assignment_expression** `m_wAvoidRate = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L828) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L828) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L828) **update_expression** `iCsvCur++`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L829) **assignment_expression** `m_wHitRate = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L829) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L829) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L829) **update_expression** `iCsvCur++`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L831) **assignment_expression** `m_wViewRange = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L831) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L831) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L831) **update_expression** `iCsvCur++`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L832) **assignment_expression** `m_wDefense = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L832) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L832) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L832) **update_expression** `iCsvCur++`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L834) **assignment_expression** `m_sResist.nFire = (short)atoi( StrArray[ iCsvCur++ ] )`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L834) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L834) **cast_expression** `(short)atoi( StrArray[ iCsvCur++ ] )`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L834) **update_expression** `iCsvCur++`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L835) **assignment_expression** `m_sResist.nIce = (short)atoi( StrArray[ iCsvCur++ ] )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L835) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L835) **cast_expression** `(short)atoi( StrArray[ iCsvCur++ ] )`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L835) **update_expression** `iCsvCur++`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L836) **assignment_expression** `m_sResist.nElectric = (short)atoi( StrArray[ iCsvCur++ ] )`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L836) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L836) **cast_expression** `(short)atoi( StrArray[ iCsvCur++ ] )`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L836) **update_expression** `iCsvCur++`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L837) **assignment_expression** `m_sResist.nPoison = (short)atoi( StrArray[ iCsvCur++ ] )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L837) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L837) **cast_expression** `(short)atoi( StrArray[ iCsvCur++ ] )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L837) **update_expression** `iCsvCur++`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L838) **assignment_expression** `m_sResist.nSpirit = (short)atoi( StrArray[ iCsvCur++ ] )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L838) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L838) **cast_expression** `(short)atoi( StrArray[ iCsvCur++ ] )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L838) **update_expression** `iCsvCur++`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L840) **assignment_expression** `m_dwBonusExp = (DWORD)atoi( StrArray[ iCsvCur++ ] )`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L840) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L840) **cast_expression** `(DWORD)atoi( StrArray[ iCsvCur++ ] )`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L840) **update_expression** `iCsvCur++`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L841) **assignment_expression** `m_wBonusCP = (WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L841) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L841) **cast_expression** `(WORD)atoi( StrArray[ iCsvCur++ ] )`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L841) **update_expression** `iCsvCur++`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L843) **assignment_expression** `m_bOverlapAttack = (bool)atoi( StrArray[ iCsvCur++ ] )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L843) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L843) **cast_expression** `(bool)atoi( StrArray[ iCsvCur++ ] )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L843) **update_expression** `iCsvCur++`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L846) **assignment_expression** `m_emPetType = (PETTYPE)atoi( StrArray[ iCsvCur++ ] )`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L846) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L846) **cast_expression** `(PETTYPE)atoi( StrArray[ iCsvCur++ ] )`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L846) **update_expression** `iCsvCur++`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L847) **assignment_expression** `m_emSummonType = (SUMMON_TYPE)atoi( StrArray[ iCsvCur++ ] )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L847) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L847) **cast_expression** `(SUMMON_TYPE)atoi( StrArray[ iCsvCur++ ] )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L847) **update_expression** `iCsvCur++`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L848) **assignment_expression** `m_emNPCType = (EMNPC_TYPE)atoi( StrArray[ iCsvCur++ ] )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L848) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L848) **cast_expression** `(EMNPC_TYPE)atoi( StrArray[ iCsvCur++ ] )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L848) **update_expression** `iCsvCur++`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L850) **assignment_expression** `m_dwGenTime = (DWORD)atoi( StrArray[ iCsvCur++ ] )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataBasic.cpp#L850) **call_expression** `atoi( StrArray[ iCsvCur++ ] )`
