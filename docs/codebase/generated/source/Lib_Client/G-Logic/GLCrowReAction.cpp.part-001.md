# RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp — part 1

[Back to file index](GLCrowReAction.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L2) `./GLCrow.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L3) `./GLGaeaServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L4) `./stl_func.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/stl_Func.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/stl_Func.h)


## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L380) **type_definition** `typedef std::pair<int,int> PRIOR_PAIR;`
- [L381–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L381-L388) **class_specifier** `prior_sort`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L391) **declaration** `float g_fMINNEAR(21.0f);`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L392) **declaration** `float g_fMAXNEAR(35.0f);`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L924) **declaration** `static int nSkillReActionError = 0;`


## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L8) `#endif`


## Function list
- [L10–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L10-L139) `STARGETID GLCrow::FindEnemyChar ()` → [`FindEnemyChar`](../../../symbols/d0.md#sym-d06a8dfd347fdcfd8dd862c8b6cda630e2bfb54d)
- [L142–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L142-L195) `VEC_SK_TAR GLCrow::DetectTarget ( const D3DXVECTOR3 &vDetectPosA, const D3DXVECTOR3 &vDetectPosB, const DWORD dwMaxFind )` → [`DetectTarget`](../../../symbols/e3.md#sym-e3bd89a284164601bf0441f1e3d35a690720f547)
- [L198–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L198-L246) `VEC_SK_TAR GLCrow::DetectTarget ( const D3DXVECTOR3 &vDetectPos, const int nRange, const DWORD dwMaxFind )` → [`DetectTarget`](../../../symbols/e3.md#sym-e3bd89a284164601bf0441f1e3d35a690720f547)
- [L248–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L248-L299) `void GLCrow::RunNextAct ()` → [`RunNextAct`](../../../symbols/1b.md#sym-1b02d6e73d31307e60fc14b4ec52b75524cbdaeb)
- [L301–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L301-L321) `BOOL GLCrow::CheckGroupAttack()` → [`CheckGroupAttack`](../../../symbols/45.md#sym-4561c9085db9e5e4df41498fedaceee08c21e467)
- [L323–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L323-L358) `void GLCrow::GroupAttackProcess( const STARGETID sTargetID )` → [`GroupAttackProcess`](../../../symbols/b0.md#sym-b0ccaf1fac0a425b3cd87773591f089a8cd28ef6)
- [L360–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L360-L376) `void GLCrow::NewTarget( const STARGETID &sTargetID, BOOL bCheckMember /* = FALSE */ )` → [`NewTarget`](../../../symbols/73.md#sym-733bdb20926ddc514c1a5e317890cd897c508819)
- [L384–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L384-L387) `bool operator () ( const PRIOR_PAIR &lvalue, const PRIOR_PAIR &rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L395–485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L395-L485) `DWORD GLCrow::FindOptAType ( const STARGETID &sTargetID, bool branvar )` → [`FindOptAType`](../../../symbols/f1.md#sym-f1a8e0b28d0a3ff1ed190c9f113291862419f22c)
- [L489–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L489-L508) `void GLCrow::ReAction ( const STARGETID &sTargetID, float fElapsedTime )` → [`ReAction`](../../../symbols/1c.md#sym-1cb85871085e003d342d6998fbf1a6b25419ad52)
- [L510–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L510-L516) `void GLCrow::ResetAction ()` → [`ResetAction`](../../../symbols/8b.md#sym-8b76a579c7e5d5bc5e62ce859db2b0e2fb0ebb07)
- [L518–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L518-L577) `bool GLCrow::FindLongTracePos ( const D3DXVECTOR3 &vCur, const D3DXVECTOR3 &vTar, const float fMin, const float fMax, D3DXVECTOR3 &vTracePos )` → [`FindLongTracePos`](../../../symbols/43.md#sym-4390d75f561e1ff41f7aa112b7677ff5ea5a0657)
- [L579–780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L579-L780) `bool GLCrow::DoShortTracing ( const WORD wTARRANGE, const float fElapsedTime )` → [`DoShortTracing`](../../../symbols/d0.md#sym-d03d12e5ef67e4978c9812870de79ac8b540ae2a)
- [L782–922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L782-L922) `bool GLCrow::DoLongTracing ( const WORD wTARRANGE, const float fElapsedTime )` → [`DoLongTracing`](../../../symbols/37.md#sym-37d4971096a49bbf1ddb7102f2d7443f2a96a5f7)
- [L926–1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L926-L1022) `bool GLCrow::SkillReAction ( float fTime, float fElapsedTime )` → [`SkillReAction`](../../../symbols/51.md#sym-5149c1ed5ad71c879c2045022c622c2dfaa5ed0c)
- [L1024–1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L1024-L1086) `bool GLCrow::AttackReAction ( float fTime, float fElapsedTime )` → [`AttackReAction`](../../../symbols/8e.md#sym-8e2a87edd2cbf46eebcb1a9520f4a1337684db51)
- [L1088–1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L1088-L1142) `void GLCrow::RunSchedule ( float fTime, float fElapsedTime )` → [`RunSchedule`](../../../symbols/ce.md#sym-ce0c886d2b449bc0210db129beca67349e1e2717)


### GLCrow::FindEnemyChar — [L10–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L10-L139)

`STARGETID GLCrow::FindEnemyChar ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L13) **call_expression** `targetID.RESET()`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L15) **if_statement** `if ( !m_pLandMan )`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L15) **return_statement** `return targetID;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L15) **unary_expression** `!m_pLandMan`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L18) **call_expression** `vCharArray.clear()`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L20) **call_expression** `GetActPattern()`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L20) **init_declarator** `emACT_UP = GetActPattern()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L21) **call_expression** `GetAttackRangeType()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L21) **init_declarator** `emAttRgType = GetAttackRangeType()`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L22) **cast_expression** `(int) m_pCrowData->m_wViewRange`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L22) **init_declarator** `nRange = (int) m_pCrowData->m_wViewRange`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L24) **binary_expression** `i<m_dwPC_AMOUNT`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L24) **binary_expression** `i<m_dwPC_AMOUNT && i<m_vecPC_VIEW.size()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L24) **binary_expression** `i<m_vecPC_VIEW.size()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L24) **call_expression** `m_vecPC_VIEW.size()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L24) **for_statement** `for ( DWORD i=0; i<m_dwPC_AMOUNT && i<m_vecPC_VIEW.size(); ++i )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L24) **init_declarator** `i=0`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L24) **update_expression** `++i`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L26) **init_declarator** `dwGAEAID = m_vecPC_VIEW[i]`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L27) **call_expression** `GLGaeaServer::GetInstance()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L27) **call_expression** `GLGaeaServer::GetInstance().GetChar ( dwGAEAID )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L27) **init_declarator** `*pChar = GLGaeaServer::GetInstance().GetChar ( dwGAEAID )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L28) **continue_statement** `continue;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L28) **if_statement** `if ( !pChar )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L28) **unary_expression** `!pChar`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L30) **call_expression** `pChar->IsSafeTime()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L30) **continue_statement** `continue;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L30) **if_statement** `if ( pChar->IsSafeTime() )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L31) **call_expression** `pChar->IsSafeZone()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L31) **continue_statement** `continue;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L31) **if_statement** `if ( pChar->IsSafeZone() )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L32) **call_expression** `pChar->IsValidBody()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L32) **continue_statement** `continue;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L32) **if_statement** `if ( !pChar->IsValidBody() )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L32) **unary_expression** `!pChar->IsValidBody()`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L33) **call_expression** `pChar->IsVisibleDetect(m_bRECVISIBLE)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L33) **continue_statement** `continue;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L33) **if_statement** `if ( !pChar->IsVisibleDetect(m_bRECVISIBLE) )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L33) **unary_expression** `!pChar->IsVisibleDetect(m_bRECVISIBLE)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L36) **call_expression** `pChar->GETCONFTING()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L36) **call_expression** `pChar->GETCONFTING()->IsCONFRONTING()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L36) **continue_statement** `continue;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L36) **if_statement** `if ( pChar->GETCONFTING()->IsCONFRONTING() )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L38) **init_declarator** `bTarget = FALSE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L39) **init_declarator** `fTarLeng = FLT_MAX`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L40) **binary_expression** `emAttRgType==EMATT_SHORT`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L40) **if_statement** `if ( emAttRgType==EMATT_SHORT )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L43) **call_expression** `pChar->IsFreeARSlot()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L43) **if_statement** `if ( pChar->IsFreeARSlot() )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L45) **binary_expression** `pChar->GetPosition() - m_vPos`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L45) **call_expression** `pChar->GetPosition()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L45) **init_declarator** `vLengA = pChar->GetPosition() - m_vPos`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L46) **assignment_expression** `fTarLeng = D3DXVec3Length(&vLengA)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L46) **call_expression** `D3DXVec3Length(&vLengA)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L47) **assignment_expression** `bTarget = TRUE`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L47) **binary_expression** `fTarLeng <= nRange`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L47) **if_statement** `if ( fTarLeng <= nRange )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L54) **binary_expression** `pChar->GetPosition() - m_vPos`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L54) **call_expression** `pChar->GetPosition()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L54) **init_declarator** `vLengA = pChar->GetPosition() - m_vPos`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L55) **assignment_expression** `fTarLeng = D3DXVec3Length(&vLengA)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L55) **call_expression** `D3DXVec3Length(&vLengA)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L56) **assignment_expression** `bTarget = TRUE`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L56) **binary_expression** `fTarLeng <= nRange`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L56) **if_statement** `if ( fTarLeng <= nRange )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L59) **continue_statement** `continue;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L59) **if_statement** `if ( !bTarget )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L59) **unary_expression** `!bTarget`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L61) **switch_statement** `switch ( emACT_UP )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L63) **break_statement** `break;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L63) **case_statement** `default`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L64) **case_statement** `case EMCROWACT_UP_LOWLEVEL`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L65) **assignment_expression** `bTarget = FALSE`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L65) **binary_expression** `pChar->GETLEVEL() > GETLEVEL()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L65) **call_expression** `GETLEVEL()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L65) **call_expression** `pChar->GETLEVEL()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L65) **if_statement** `if ( pChar->GETLEVEL() > GETLEVEL() )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L66) **break_statement** `break;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L67) **case_statement** `case EMCROWACT_UP_LOWHP`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L68) **assignment_expression** `bTarget = FALSE`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L68) **binary_expression** `pChar->GETHP() > GETHP()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L68) **call_expression** `GETHP()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L68) **call_expression** `pChar->GETHP()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L68) **if_statement** `if ( pChar->GETHP() > GETHP() )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L69) **break_statement** `break;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L71) **case_statement** `case EMCROWACT_UP_BRIGHT`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L72) **assignment_expression** `bTarget = FALSE`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L72) **binary_expression** `pChar->GETBRIGHT() != BRIGHT_LIGHT`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L72) **call_expression** `pChar->GETBRIGHT()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L72) **if_statement** `if ( pChar->GETBRIGHT() != BRIGHT_LIGHT )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L73) **break_statement** `break;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L75) **case_statement** `case EMCROWACT_UP_DARK`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L76) **assignment_expression** `bTarget = FALSE`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L76) **binary_expression** `pChar->GETBRIGHT() != BRIGHT_DARK`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L76) **call_expression** `pChar->GETBRIGHT()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L76) **if_statement** `if ( pChar->GETBRIGHT() != BRIGHT_DARK )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L77) **break_statement** `break;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L79) **case_statement** `case EMCROWACT_UP_BLOW`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L80) **assignment_expression** `bTarget = FALSE`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L80) **call_expression** `pChar->ISSTATEBLOW()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L80) **if_statement** `if ( !pChar->ISSTATEBLOW() )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L80) **unary_expression** `!pChar->ISSTATEBLOW()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L81) **break_statement** `break;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L83) **case_statement** `case EMCROWACT_UP_ARMER`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L85) **call_expression** `pChar->GetCurRHand()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L85) **init_declarator** `emRHand = pChar->GetCurRHand()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L86) **assignment_expression** `bTarget = FALSE`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L86) **call_expression** `pChar->VALID_SLOT_ITEM(emRHand)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L86) **if_statement** `if ( !pChar->VALID_SLOT_ITEM(emRHand) )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L86) **unary_expression** `!pChar->VALID_SLOT_ITEM(emRHand)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L88) **break_statement** `break;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L90) **case_statement** `case EMCROWACT_UP_RUNNER`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L91) **assignment_expression** `bTarget = FALSE`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L91) **call_expression** `pChar->IsRunning()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L91) **if_statement** `if ( !pChar->IsRunning() )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L91) **unary_expression** `!pChar->IsRunning()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L92) **break_statement** `break;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L95) **continue_statement** `continue;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L95) **if_statement** `if ( !bTarget )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L95) **unary_expression** `!bTarget`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L98) **call_expression** `std_afunc::CHARDIST(fTarLeng,pChar)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L98) **call_expression** `vCharArray.push_back ( std_afunc::CHARDIST(fTarLeng,pChar) )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L101) **call_expression** `vCharArray.empty()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L101) **if_statement** `if ( !vCharArray.empty() )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L101) **unary_expression** `!vCharArray.empty()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L104) **call_expression** `std::sort ( vCharArray.begin(), vCharArray.end(), Comp )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L104) **call_expression** `vCharArray.begin()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L104) **call_expression** `vCharArray.end()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L106) **call_expression** `vCharArray.begin()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L106) **init_declarator** `&Target = *vCharArray.begin()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L108) **if_statement** `if( Target.pChar )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L111) **init_declarator** `bFoundTarget = FALSE`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L113) **binary_expression** `Target.pChar->GetPosition() - m_vPos`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L113) **call_expression** `Target.pChar->GetPosition()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L113) **init_declarator** `vLeng = Target.pChar->GetPosition() - m_vPos`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L114) **call_expression** `D3DXVec3Length(&vLeng)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L114) **init_declarator** `fTarLeng1 = D3DXVec3Length(&vLeng)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L116) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L116) **for_statement** `for( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L116) **init_declarator** `i=0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L116) **update_expression** `++i`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L118) **call_expression** `GLGaeaServer::GetInstance()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L118) **call_expression** `GLGaeaServer::GetInstance().GetSummon ( Target.pChar->m_dwSummonGUID_FLD[i] )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L118) **init_declarator** `pEnemySummon = GLGaeaServer::GetInstance().GetSummon ( Target.pChar->m_dwSummonGUID_FLD[i] )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L119) **binary_expression** `pEnemySummon && pEnemySummon->IsValid ()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L119) **binary_expression** `pEnemySummon && pEnemySummon->IsValid () && pEnemySummon->IsTargetReady()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L119) **call_expression** `pEnemySummon->IsTargetReady()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L119) **call_expression** `pEnemySummon->IsValid ()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L119) **if_statement** `if( pEnemySummon && pEnemySummon->IsValid () && pEnemySummon->IsTargetReady() )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L121) **assignment_expression** `vLeng = pEnemySummon->GetPosition() - m_vPos`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L121) **binary_expression** `pEnemySummon->GetPosition() - m_vPos`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L121) **call_expression** `pEnemySummon->GetPosition()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L122) **call_expression** `D3DXVec3Length(&vLeng)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L122) **init_declarator** `fTarLeng2 = D3DXVec3Length(&vLeng)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L124) **binary_expression** `fTarLeng1 > fTarLeng2`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L124) **if_statement** `if( fTarLeng1 > fTarLeng2 )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L126) **assignment_expression** `targetID = STARGETID( CROW_SUMMON, pEnemySummon->m_dwGUID, pEnemySummon->GetPosition() )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L126) **call_expression** `STARGETID( CROW_SUMMON, pEnemySummon->m_dwGUID, pEnemySummon->GetPosition() )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L126) **call_expression** `pEnemySummon->GetPosition()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L127) **assignment_expression** `bFoundTarget = TRUE`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L128) **break_statement** `break;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L133) **if_statement** `if ( !bFoundTarget )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L133) **unary_expression** `!bFoundTarget`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L134) **assignment_expression** `targetID = STARGETID( CROW_PC, Target.pChar->m_dwGaeaID, Target.pChar->GetPosition() )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L134) **call_expression** `STARGETID( CROW_PC, Target.pChar->m_dwGaeaID, Target.pChar->GetPosition() )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L134) **call_expression** `Target.pChar->GetPosition()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L138) **return_statement** `return targetID;`


### GLCrow::DetectTarget — [L142–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L142-L195)

`VEC_SK_TAR GLCrow::DetectTarget ( const D3DXVECTOR3 &vDetectPosA, const D3DXVECTOR3 &vDetectPosB, const DWORD dwMaxFind )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L146) **init_declarator** `fTarLeng(0.0f)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L149) **binary_expression** `i<m_dwPC_AMOUNT`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L149) **binary_expression** `i<m_dwPC_AMOUNT && i<m_vecPC_VIEW.size()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L149) **binary_expression** `i<m_vecPC_VIEW.size()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L149) **call_expression** `m_vecPC_VIEW.size()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L149) **for_statement** `for ( DWORD i=0; i<m_dwPC_AMOUNT && i<m_vecPC_VIEW.size(); ++i )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L149) **init_declarator** `i=0`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L149) **update_expression** `++i`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L151) **init_declarator** `dwGAEAID = m_vecPC_VIEW[i]`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L152) **call_expression** `GLGaeaServer::GetInstance()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L152) **call_expression** `GLGaeaServer::GetInstance().GetChar ( dwGAEAID )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L152) **init_declarator** `*pChar = GLGaeaServer::GetInstance().GetChar ( dwGAEAID )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L153) **continue_statement** `continue;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L153) **if_statement** `if ( !pChar )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L153) **unary_expression** `!pChar`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L154) **call_expression** `pChar->IsSafeTime()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L154) **continue_statement** `continue;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L154) **if_statement** `if ( pChar->IsSafeTime() )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L155) **call_expression** `pChar->IsSafeZone()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L155) **continue_statement** `continue;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L155) **if_statement** `if ( pChar->IsSafeZone() )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L156) **call_expression** `pChar->GETCONFTING()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L156) **call_expression** `pChar->GETCONFTING()->IsCONFRONTING()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L156) **continue_statement** `continue;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L156) **if_statement** `if ( pChar->GETCONFTING()->IsCONFRONTING() )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L158) **assignment_expression** `vPos = pChar->GetPosition()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L158) **call_expression** `pChar->GetPosition()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L160) **assignment_expression** `vMax = vPos + D3DXVECTOR3(8,20,8)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L160) **binary_expression** `vPos + D3DXVECTOR3(8,20,8)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L160) **call_expression** `D3DXVECTOR3(8,20,8)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L161) **assignment_expression** `vMin = vPos + D3DXVECTOR3(-8,0,-8)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L161) **binary_expression** `vPos + D3DXVECTOR3(-8,0,-8)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L161) **call_expression** `D3DXVECTOR3(-8,0,-8)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L163) **call_expression** `COLLISION::IsCollisionLineToAABB ( vDetectPosA, vDetectPosB, vMax, vMin )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L163) **if_statement** `if ( COLLISION::IsCollisionLineToAABB ( vDetectPosA, vDetectPosB, vMax, vMin ) )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L165) **call_expression** `STARGETID(pChar->GetCrow(), pChar->GetCtrlID(), pChar->GetPosition() )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L165) **call_expression** `pChar->GetCrow()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L165) **call_expression** `pChar->GetCtrlID()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L165) **call_expression** `pChar->GetPosition()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L165) **call_expression** `vecTargetID.push_back( STARGETID(pChar->GetCrow(), pChar->GetCtrlID(), pChar->GetPosition() ) )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L170) **binary_expression** `ii<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L170) **for_statement** `for ( int ii=0; ii<SKILL_SUMMON_MAX_CLIENT_NUM; ++ii )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L170) **init_declarator** `ii=0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L170) **update_expression** `++ii`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L172) **call_expression** `GLGaeaServer::GetInstance()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L172) **call_expression** `GLGaeaServer::GetInstance().GetSummon( pChar->m_dwSummonGUID_FLD[ii] )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L172) **init_declarator** `pMySummon = GLGaeaServer::GetInstance().GetSummon( pChar->m_dwSummonGUID_FLD[ii] )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L173) **binary_expression** `pMySummon && pMySummon->IsValid()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L173) **binary_expression** `pMySummon && pMySummon->IsValid() && pMySummon->IsTargetReady()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L173) **call_expression** `pMySummon->IsTargetReady()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L173) **call_expression** `pMySummon->IsValid()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L173) **if_statement** `if ( pMySummon && pMySummon->IsValid() && pMySummon->IsTargetReady() )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L175) **assignment_expression** `vPos = pMySummon->GetPosition()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L175) **call_expression** `pMySummon->GetPosition()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L176) **assignment_expression** `vMax = vPos + D3DXVECTOR3(8,20,8)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L176) **binary_expression** `vPos + D3DXVECTOR3(8,20,8)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L176) **call_expression** `D3DXVECTOR3(8,20,8)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L177) **assignment_expression** `vMin = vPos + D3DXVECTOR3(-8,0,-8)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L177) **binary_expression** `vPos + D3DXVECTOR3(-8,0,-8)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L177) **call_expression** `D3DXVECTOR3(-8,0,-8)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L179) **call_expression** `COLLISION::IsCollisionLineToAABB ( vDetectPosA, vDetectPosB, vMax, vMin )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L179) **if_statement** `if ( COLLISION::IsCollisionLineToAABB ( vDetectPosA, vDetectPosB, vMax, vMin ) )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L181) **call_expression** `STARGETID(pMySummon->GetCrow(), pMySummon->GetCtrlID(), pMySummon->GetPosition() )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L181) **call_expression** `pMySummon->GetCrow()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L181) **call_expression** `pMySummon->GetCtrlID()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L181) **call_expression** `pMySummon->GetPosition()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L181) **call_expression** `vecTargetID.push_back( STARGETID(pMySummon->GetCrow(), pMySummon->GetCtrlID(), pMySummon->GetPosition() ) )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L187) **call_expression** `vecTargetID.empty()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L187) **if_statement** `if( vecTargetID.empty() )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L187) **return_statement** `return vecTargetID;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L189) **call_expression** `D3DXVECTOR3(0.0f,0.0f,0.0f)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L189) **init_declarator** `Comp(D3DXVECTOR3(0.0f,0.0f,0.0f))`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L190) **call_expression** `std::sort ( vecTargetID.begin(), vecTargetID.end(), Comp )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L190) **call_expression** `vecTargetID.begin()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L190) **call_expression** `vecTargetID.end()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L191) **binary_expression** `vecTargetID.size() > dwMaxFind`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L191) **call_expression** `vecTargetID.size()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L191) **if_statement** `if( vecTargetID.size() > dwMaxFind )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L192) **binary_expression** `vecTargetID.begin()+dwMaxFind`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L192) **call_expression** `vecTargetID.begin()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L192) **call_expression** `vecTargetID.end()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L192) **call_expression** `vecTargetID.erase( vecTargetID.begin()+dwMaxFind, vecTargetID.end() )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L194) **return_statement** `return vecTargetID;`


### GLCrow::DetectTarget — [L198–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L198-L246)

`VEC_SK_TAR GLCrow::DetectTarget ( const D3DXVECTOR3 &vDetectPos, const int nRange, const DWORD dwMaxFind )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L202) **init_declarator** `fTarLeng(0.0f)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L205) **binary_expression** `i<m_dwPC_AMOUNT`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L205) **binary_expression** `i<m_dwPC_AMOUNT && i<m_vecPC_VIEW.size()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L205) **binary_expression** `i<m_vecPC_VIEW.size()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L205) **call_expression** `m_vecPC_VIEW.size()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L205) **for_statement** `for ( DWORD i=0; i<m_dwPC_AMOUNT && i<m_vecPC_VIEW.size(); ++i )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L205) **init_declarator** `i=0`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L205) **update_expression** `++i`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L207) **init_declarator** `dwGAEAID = m_vecPC_VIEW[i]`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L208) **call_expression** `GLGaeaServer::GetInstance()`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L208) **call_expression** `GLGaeaServer::GetInstance().GetChar ( dwGAEAID )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L208) **init_declarator** `*pChar = GLGaeaServer::GetInstance().GetChar ( dwGAEAID )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L209) **continue_statement** `continue;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L209) **if_statement** `if ( !pChar )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L209) **unary_expression** `!pChar`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L210) **call_expression** `pChar->IsSafeTime()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L210) **continue_statement** `continue;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L210) **if_statement** `if ( pChar->IsSafeTime() )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L211) **call_expression** `pChar->IsSafeZone()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L211) **continue_statement** `continue;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L211) **if_statement** `if ( pChar->IsSafeZone() )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L212) **call_expression** `pChar->GETCONFTING()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L212) **call_expression** `pChar->GETCONFTING()->IsCONFRONTING()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L212) **continue_statement** `continue;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L212) **if_statement** `if ( pChar->GETCONFTING()->IsCONFRONTING() )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L214) **binary_expression** `pChar->GetPosition() - vDetectPos`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L214) **call_expression** `pChar->GetPosition()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L214) **init_declarator** `vLengA = pChar->GetPosition() - vDetectPos`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L215) **assignment_expression** `fTarLeng = D3DXVec3Length(&vLengA)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L215) **call_expression** `D3DXVec3Length(&vLengA)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L216) **binary_expression** `fTarLeng <= nRange`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L216) **if_statement** `if ( fTarLeng <= nRange )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L218) **call_expression** `STARGETID(pChar->GetCrow(), pChar->GetCtrlID(), pChar->GetPosition() )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L218) **call_expression** `pChar->GetCrow()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L218) **call_expression** `pChar->GetCtrlID()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L218) **call_expression** `pChar->GetPosition()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L218) **call_expression** `vecTargetID.push_back( STARGETID(pChar->GetCrow(), pChar->GetCtrlID(), pChar->GetPosition() ) )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L223) **binary_expression** `ii<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L223) **for_statement** `for ( int ii=0; ii<SKILL_SUMMON_MAX_CLIENT_NUM; ++ii )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L223) **init_declarator** `ii=0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L223) **update_expression** `++ii`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L225) **call_expression** `GLGaeaServer::GetInstance()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L225) **call_expression** `GLGaeaServer::GetInstance().GetSummon( pChar->m_dwSummonGUID_FLD[ii] )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L225) **init_declarator** `pMySummon = GLGaeaServer::GetInstance().GetSummon( pChar->m_dwSummonGUID_FLD[ii] )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L226) **binary_expression** `pMySummon && pMySummon->IsValid()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L226) **binary_expression** `pMySummon && pMySummon->IsValid() && pMySummon->IsTargetReady()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L226) **call_expression** `pMySummon->IsTargetReady()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L226) **call_expression** `pMySummon->IsValid()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L226) **if_statement** `if ( pMySummon && pMySummon->IsValid() && pMySummon->IsTargetReady() )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L228) **binary_expression** `pMySummon->GetPosition() - vDetectPos`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L228) **call_expression** `pMySummon->GetPosition()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L228) **init_declarator** `vLengA = pMySummon->GetPosition() - vDetectPos`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L229) **assignment_expression** `fTarLeng = D3DXVec3Length(&vLengA)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L229) **call_expression** `D3DXVec3Length(&vLengA)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L230) **binary_expression** `fTarLeng <= nRange`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L230) **if_statement** `if ( fTarLeng <= nRange )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L232) **call_expression** `STARGETID(pMySummon->GetCrow(), pMySummon->GetCtrlID(), pMySummon->GetPosition() )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L232) **call_expression** `pMySummon->GetCrow()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L232) **call_expression** `pMySummon->GetCtrlID()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L232) **call_expression** `pMySummon->GetPosition()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L232) **call_expression** `vecTargetID.push_back( STARGETID(pMySummon->GetCrow(), pMySummon->GetCtrlID(), pMySummon->GetPosition() ) )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L238) **call_expression** `vecTargetID.empty()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L238) **if_statement** `if( vecTargetID.empty() )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L238) **return_statement** `return vecTargetID;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L240) **call_expression** `D3DXVECTOR3(0.0f,0.0f,0.0f)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L240) **init_declarator** `Comp(D3DXVECTOR3(0.0f,0.0f,0.0f))`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L241) **call_expression** `std::sort ( vecTargetID.begin(), vecTargetID.end(), Comp )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L241) **call_expression** `vecTargetID.begin()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L241) **call_expression** `vecTargetID.end()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L242) **binary_expression** `vecTargetID.size() > dwMaxFind`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L242) **call_expression** `vecTargetID.size()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L242) **if_statement** `if( vecTargetID.size() > dwMaxFind )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L243) **binary_expression** `vecTargetID.begin()+dwMaxFind`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L243) **call_expression** `vecTargetID.begin()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L243) **call_expression** `vecTargetID.end()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L243) **call_expression** `vecTargetID.erase( vecTargetID.begin()+dwMaxFind, vecTargetID.end() )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L245) **return_statement** `return vecTargetID;`


### GLCrow::RunNextAct — [L248–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L248-L299)

`void GLCrow::RunNextAct ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L250) **call_expression** `m_pCrowData->IsPosHold()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L250) **if_statement** `if ( m_pCrowData->IsPosHold() )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L250) **return_statement** `return;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L252) **if_statement** `if ( m_pCurAct )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L254) **init_declarator** `&MobAction = m_pCurAct->Data`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L256) **switch_statement** `switch ( MobAction.emAction )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L258) **case_statement** `case EMACTION_MOVE`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L259) **call_expression** `ToWalk()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L260) **call_expression** `MoveTo ( MobAction.vPos )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L261) **break_statement** `break;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L263) **case_statement** `case EMACTION_ACTSTAY`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L265) **call_expression** `SetFLAG(EMSTAY)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L266) **assignment_expression** `m_fStayTimer = MobAction.fLife`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L268) **break_statement** `break;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L271) **call_expression** `IsFLAG(EMPREORDER)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L271) **if_statement** `if ( IsFLAG(EMPREORDER) )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L273) **call_expression** `ReSetFLAG(EMPREORDER)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L273) **if_statement** `if ( !m_pCurAct->pPrev )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L273) **unary_expression** `!m_pCurAct->pPrev`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L275) **assignment_expression** `m_pCurAct = m_pCurAct->pPrev`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L275) **if_statement** `if ( m_pCurAct->pPrev )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L276) **assignment_expression** `m_pCurAct = m_pCurAct->pNext`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L280) **call_expression** `SetFLAG(EMPREORDER)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L280) **if_statement** `if ( !m_pCurAct->pNext )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L280) **unary_expression** `!m_pCurAct->pNext`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L282) **assignment_expression** `m_pCurAct = m_pCurAct->pNext`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L282) **if_statement** `if ( m_pCurAct->pNext )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L283) **assignment_expression** `m_pCurAct = m_pCurAct->pPrev`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L291) **binary_expression** `m_vPos - m_vGenPos`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L291) **init_declarator** `vDist = m_vPos - m_vGenPos`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L292) **call_expression** `D3DXVec3Length(&vDist)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L292) **init_declarator** `fDist = D3DXVec3Length(&vDist)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L293) **binary_expression** `fDist > GLCONST_CHAR::fMOB_TRACING`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L293) **if_statement** `if ( fDist > GLCONST_CHAR::fMOB_TRACING )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L295) **call_expression** `ToRun()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L295) **if_statement** `if ( m_pCrowData->m_sAction.m_bRun )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L296) **call_expression** `MoveTo ( m_vGenPos )`


### GLCrow::CheckGroupAttack — [L301–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L301-L321)

`BOOL GLCrow::CheckGroupAttack()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L304) **call_expression** `IsGroupLeader()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L304) **if_statement** `if( IsGroupLeader() )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L307) **binary_expression** `m_pLandMan->GET_GROUPTARGET( GetGroupName() ).dwID == EMTARGET_NULL`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L307) **call_expression** `GetGroupName()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L307) **call_expression** `m_pLandMan->GET_GROUPTARGET( GetGroupName() )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L307) **if_statement** `if( m_pLandMan->GET_GROUPTARGET( GetGroupName() ).dwID == EMTARGET_NULL )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L309) **call_expression** `GLGaeaServer::GetInstance()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L309) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, m_TargetID )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L309) **if_statement** `if ( GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, m_TargetID ) )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L309) **return_statement** `return TRUE;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L311) **return_statement** `return FALSE;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L315) **call_expression** `GetGroupName()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L315) **call_expression** `m_pLandMan->GET_GROUPLEADER(GetGroupName())`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L315) **init_declarator** `pGLLeader = m_pLandMan->GET_GROUPLEADER(GetGroupName())`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L316) **binary_expression** `pGLLeader && pGLLeader->GetTargetID().dwID == EMTARGET_NULL`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L316) **binary_expression** `pGLLeader->GetTargetID().dwID == EMTARGET_NULL`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L316) **call_expression** `pGLLeader->GetTargetID()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L316) **if_statement** `if( pGLLeader && pGLLeader->GetTargetID().dwID == EMTARGET_NULL )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L316) **return_statement** `return TRUE;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L319) **return_statement** `return FALSE;`


### GLCrow::GroupAttackProcess — [L323–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L323-L358)

`void GLCrow::GroupAttackProcess( const STARGETID sTargetID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L325) **call_expression** `IsGroupMember()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L325) **if_statement** `if( !IsGroupMember() )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L325) **return_statement** `return;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L325) **unary_expression** `!IsGroupMember()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L328) **call_expression** `IsGroupLeader()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L328) **if_statement** `if( IsGroupLeader() )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L332) **binary_expression** `m_pLandMan->GET_GROUPTARGET( GetGroupName() ).dwID == EMTARGET_NULL`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L332) **call_expression** `GetGroupName()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L332) **call_expression** `m_pLandMan->GET_GROUPTARGET( GetGroupName() )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L332) **if_statement** `if( m_pLandMan->GET_GROUPTARGET( GetGroupName() ).dwID == EMTARGET_NULL )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L335) **call_expression** `GetGroupName()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L335) **call_expression** `m_pLandMan->SET_GROUPTARGET( GetGroupName(), sTargetID )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L337) **call_expression** `GetGroupName()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L337) **call_expression** `m_pLandMan->GET_GROUPMEMBER(GetGroupName())`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L337) **init_declarator** `setGroupMember = m_pLandMan->GET_GROUPMEMBER(GetGroupName())`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L338) **call_expression** `setGroupMember.begin()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L338) **init_declarator** `setMember_iter = setGroupMember.begin()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L339) **binary_expression** `setMember_iter != setGroupMember.end()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L339) **call_expression** `setGroupMember.end()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L339) **for_statement** `for( ; setMember_iter != setGroupMember.end(); ++setMember_iter )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L339) **update_expression** `++setMember_iter`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L342) **call_expression** `GetGroupName()`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L342) **call_expression** `m_pLandMan->IS_GROUPMEMBER(GetGroupName(), *setMember_iter )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L342) **continue_statement** `continue;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L342) **if_statement** `if( !m_pLandMan->IS_GROUPMEMBER(GetGroupName(), *setMember_iter ) )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L342) **unary_expression** `!m_pLandMan->IS_GROUPMEMBER(GetGroupName(), *setMember_iter )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L344) **binary_expression** `m_dwGlobID == *setMember_iter`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L344) **continue_statement** `continue;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L344) **if_statement** `if( m_dwGlobID == *setMember_iter )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L345) **call_expression** `m_pLandMan->GetCrow(*setMember_iter)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L345) **init_declarator** `pGLCrow = m_pLandMan->GetCrow(*setMember_iter)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L346) **continue_statement** `continue;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L346) **if_statement** `if( !pGLCrow )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L346) **unary_expression** `!pGLCrow`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L348) **call_expression** `pGLCrow->NewTarget( sTargetID )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L352) **call_expression** `GetGroupName()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L352) **call_expression** `m_pLandMan->GET_GROUPLEADER(GetGroupName())`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L352) **init_declarator** `pGLLeader = m_pLandMan->GET_GROUPLEADER(GetGroupName())`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L353) **binary_expression** `pGLLeader && pGLLeader->GetTargetID().dwID == EMTARGET_NULL`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L353) **binary_expression** `pGLLeader->GetTargetID().dwID == EMTARGET_NULL`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L353) **call_expression** `pGLLeader->GetTargetID()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L353) **if_statement** `if( pGLLeader && pGLLeader->GetTargetID().dwID == EMTARGET_NULL )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L355) **call_expression** `pGLLeader->NewTarget( sTargetID )`


### GLCrow::NewTarget — [L360–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L360-L376)

`void GLCrow::NewTarget( const STARGETID &sTargetID, BOOL bCheckMember /* = FALSE */ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L363) **call_expression** `GLGaeaServer::GetInstance()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L363) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, sTargetID )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L363) **init_declarator** `* pTarget = GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, sTargetID )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L364) **if_statement** `if ( !pTarget )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L364) **return_statement** `return;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L364) **unary_expression** `!pTarget`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L366) **assignment_expression** `m_vOrgTarPos = m_vPos`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L369) **assignment_expression** `m_TargetID.emCrow = sTargetID.emCrow`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L370) **assignment_expression** `m_TargetID.dwID = pTarget->GetCtrlID()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L370) **call_expression** `pTarget->GetCtrlID()`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L371) **assignment_expression** `m_TargetID.vPos = pTarget->GetPosition()`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L371) **call_expression** `pTarget->GetPosition()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L373) **call_expression** `SetFLAG(EMTARGET)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L375) **call_expression** `GroupAttackProcess(sTargetID)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L375) **if_statement** `if( bCheckMember )`


### operator () — [L384–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L384-L387)

`bool operator () ( const PRIOR_PAIR &lvalue, const PRIOR_PAIR &rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L386) **binary_expression** `lvalue.first > rvalue.first`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L386) **return_statement** `return lvalue.first > rvalue.first;`


### GLCrow::FindOptAType — [L395–485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L395-L485)

`DWORD GLCrow::FindOptAType ( const STARGETID &sTargetID, bool branvar )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L397) **call_expression** `GLGaeaServer::GetInstance()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L397) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, sTargetID )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L397) **init_declarator** `*pTarget = GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, sTargetID )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L398) **if_statement** `if ( !pTarget )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L398) **return_statement** `return SCROWDATA::EMMAXATTACK;`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L398) **unary_expression** `!pTarget`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L400) **binary_expression** `pTarget->IsRunning()==TRUE`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L400) **call_expression** `pTarget->IsRunning()`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L400) **init_declarator** `bTarStateRun = (pTarget->IsRunning()==TRUE)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L402) **binary_expression** `m_vPos - pTarget->GetPosition()`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L402) **call_expression** `pTarget->GetPosition()`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L402) **init_declarator** `vDX = m_vPos - pTarget->GetPosition()`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L403) **call_expression** `D3DXVec3Length ( &vDX )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L403) **init_declarator** `fLength = D3DXVec3Length ( &vDX )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L406) **init_declarator** `bprior_near(false)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L407) **assignment_expression** `bprior_near = true`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L407) **binary_expression** `g_fMAXNEAR>fLength`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L407) **binary_expression** `g_fMAXNEAR>fLength && !bTarStateRun`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L407) **if_statement** `if ( g_fMAXNEAR>fLength && !bTarStateRun )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L407) **unary_expression** `!bTarStateRun`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L410) **call_expression** `vecPRIOR.clear ()`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L412) **call_expression** `IsLowerHP()`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L412) **init_declarator** `nIndex = IsLowerHP()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L413) **binary_expression** `nIndex >= 0`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L413) **if_statement** `if( nIndex >= 0 )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L415) **binary_expression** `m_pCrowData->m_sAction.m_vecPatternList[ nIndex ].m_dwPatternAttackSet < SCROWDATA::EMMAXATTACK`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L415) **if_statement** `if( m_pCrowData->m_sAction.m_vecPatternList[ nIndex ].m_dwPatternAttackSet < SCROWDATA::EMMAXATTACK )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L416) **cast_expression** `( DWORD )m_pCrowData->m_sAction.m_vecPatternList[ nIndex ].m_dwPatternAttackSet`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L416) **return_statement** `return ( DWORD )m_pCrowData->m_sAction.m_vecPatternList[ nIndex ].m_dwPatternAttackSet;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L419) **binary_expression** `i<SCROWDATA::EMMAXATTACK`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L419) **for_statement** `for ( int i=0; i<SCROWDATA::EMMAXATTACK; ++i )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L419) **init_declarator** `i=0`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L419) **update_expression** `++i`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L421) **init_declarator** `&sATTACK = m_pCrowData->m_sCrowAttack[i]`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L422) **continue_statement** `continue;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L422) **if_statement** `if ( !sATTACK.bUsed )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L422) **unary_expression** `!sATTACK.bUsed`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L424) **binary_expression** `m_fACTIONDELAY[i] > 0.0f`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L424) **continue_statement** `continue;`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L424) **if_statement** `if ( m_fACTIONDELAY[i] > 0.0f )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L426) **init_declarator** `bskill(false)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L427) **init_declarator** `bnear(false)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L428) **binary_expression** `sATTACK.skill_id!=SNATIVEID(false)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L428) **call_expression** `SNATIVEID(false)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L428) **if_statement** `if ( sATTACK.skill_id!=SNATIVEID(false) )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L430) **call_expression** `GLSkillMan::GetInstance()`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L430) **call_expression** `GLSkillMan::GetInstance().GetData ( sATTACK.skill_id )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L430) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( sATTACK.skill_id )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L431) **continue_statement** `continue;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L431) **if_statement** `if ( !pSkill )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L431) **unary_expression** `!pSkill`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L432) **binary_expression** `sATTACK.skill_tar == CROWSKTAR_OUR`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L432) **continue_statement** `continue;`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L432) **if_statement** `if ( sATTACK.skill_tar == CROWSKTAR_OUR )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L435) **call_expression** `CHECHSKILL ( DWORD(i) )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L435) **call_expression** `DWORD(i)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L435) **init_declarator** `emcheck = CHECHSKILL ( DWORD(i) )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L436) **binary_expression** `emcheck!=EMSKILL_NOTSP`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L436) **binary_expression** `emcheck!=EMSKILL_OK`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L436) **binary_expression** `emcheck!=EMSKILL_OK && emcheck!=EMSKILL_NOTSP`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L436) **continue_statement** `continue;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L436) **if_statement** `if ( emcheck!=EMSKILL_OK && emcheck!=EMSKILL_NOTSP )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L438) **assignment_expression** `bskill = true`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L440) **assignment_expression** `bnear = true`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L440) **binary_expression** `pSkill->m_sBASIC.wTARRANGE < g_fMAXNEAR`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L440) **if_statement** `if ( pSkill->m_sBASIC.wTARRANGE < g_fMAXNEAR )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L441) **assignment_expression** `bnear = false`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L445) **assignment_expression** `bnear = true`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L445) **binary_expression** `sATTACK.emAttRgType == EMATT_SHORT`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L445) **if_statement** `if ( sATTACK.emAttRgType == EMATT_SHORT )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L446) **assignment_expression** `bnear = false`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L450) **init_declarator** `nprior(0)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L453) **assignment_expression** `nprior += int ( (RANDOM_POS) * SCROWDATA::EMMAXATTACK )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L453) **binary_expression** `(RANDOM_POS) * SCROWDATA::EMMAXATTACK`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L453) **call_expression** `int ( (RANDOM_POS) * SCROWDATA::EMMAXATTACK )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L453) **if_statement** `if ( branvar )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L456) **assignment_expression** `nprior += 11`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L456) **if_statement** `if ( bskill )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L459) **if_statement** `if ( bprior_near )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L462) **assignment_expression** `nprior += 10`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L462) **if_statement** `if ( bnear )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L463) **assignment_expression** `nprior += 5`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L468) **assignment_expression** `nprior += 5`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L468) **if_statement** `if ( bnear )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L469) **assignment_expression** `nprior += 10`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L472) **call_expression** `std::make_pair(nprior,i)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L472) **call_expression** `vecPRIOR.push_back ( std::make_pair(nprior,i) )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L475) **call_expression** `vecPRIOR.empty()`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L475) **if_statement** `if ( vecPRIOR.empty() )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L475) **return_statement** `return SCROWDATA::EMMAXATTACK;`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L477) **call_expression** `prior_sort()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L477) **call_expression** `std::sort ( vecPRIOR.begin(), vecPRIOR.end(), prior_sort() )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L477) **call_expression** `vecPRIOR.begin()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L477) **call_expression** `vecPRIOR.end()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L479) **call_expression** `vecPRIOR.begin()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L479) **init_declarator** `&sPRIOR = *vecPRIOR.begin()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L481) **binary_expression** `sPRIOR.second < SCROWDATA::EMMAXATTACK`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L481) **call_expression** `GASSERT ( sPRIOR.second < SCROWDATA::EMMAXATTACK )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L482) **binary_expression** `sPRIOR.second >= SCROWDATA::EMMAXATTACK`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L482) **if_statement** `if ( sPRIOR.second >= SCROWDATA::EMMAXATTACK )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L482) **return_statement** `return SCROWDATA::EMMAXATTACK;`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L484) **return_statement** `return sPRIOR.second;`


### GLCrow::ReAction — [L489–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L489-L508)

`void GLCrow::ReAction ( const STARGETID &sTargetID, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L491) **call_expression** `FindOptAType ( sTargetID, false )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L491) **init_declarator** `dwFoundAType = FindOptAType ( sTargetID, false )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L492) **binary_expression** `dwFoundAType >= SCROWDATA::EMMAXATTACK`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L492) **if_statement** `if ( dwFoundAType >= SCROWDATA::EMMAXATTACK )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L492) **return_statement** `return;`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L494) **assignment_expression** `m_dwAType = dwFoundAType`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L495) **assignment_expression** `m_pAttackProp = &(m_pCrowData->m_sCrowAttack[m_dwAType])`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L497) **binary_expression** `m_pAttackProp->skill_id==SNATIVEID(false)`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L497) **call_expression** `SNATIVEID(false)`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L497) **if_statement** `if ( m_pAttackProp->skill_id==SNATIVEID(false) )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L499) **call_expression** `NewTarget ( sTargetID )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L500) **assignment_expression** `m_emReAction = EMREACT_ATTACK`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L504) **call_expression** `NewTarget ( sTargetID )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L505) **call_expression** `SETACTIVESKILL ( m_pAttackProp->skill_id, m_pAttackProp->skill_lev )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L506) **assignment_expression** `m_emReAction = EMREACT_SKILL`


### GLCrow::ResetAction — [L510–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L510-L516)

`void GLCrow::ResetAction ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L512) **assignment_expression** `m_emReAction = EMREACT_NUNE`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L514) **call_expression** `ReSetFLAG(EMTARGET)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L515) **call_expression** `ReSetFLAG(EMTRACING)`


### GLCrow::FindLongTracePos — [L518–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L518-L577)

`bool GLCrow::FindLongTracePos ( const D3DXVECTOR3 &vCur, const D3DXVECTOR3 &vTar, const float fMin, const float fMax, D3DXVECTOR3 &vTracePos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L520) **binary_expression** `fMin<=fMax`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L520) **call_expression** `GASSERT(fMin<=fMax)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L522) **binary_expression** `vCur - vTar`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L522) **init_declarator** `vDir = vCur - vTar`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L524) **call_expression** `D3DXVec3Normalize(&vNDir, &vDir)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L525) **call_expression** `D3DXVec3Length(&vDir)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L525) **init_declarator** `fLength = D3DXVec3Length(&vDir)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L528) **binary_expression** `fLength < fMin`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L528) **if_statement** `if ( fLength < fMin )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L530) **assignment_expression** `fTestTrace = fMin * 1.2f`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L530) **binary_expression** `fMin * 1.2f`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L531) **assignment_expression** `fTestTrace = fMin`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L531) **binary_expression** `fTestTrace >= fMax`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L531) **if_statement** `if ( fTestTrace >= fMax )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L535) **assignment_expression** `fTestTrace = fMax * 0.85f`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L535) **binary_expression** `fMax * 0.85f`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L536) **assignment_expression** `fTestTrace = fMax`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L536) **binary_expression** `fTestTrace <= fMin`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L536) **if_statement** `if ( fTestTrace <= fMin )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L540) **init_declarator** `nMaxCircular = 9`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L541) **init_declarator** `fCircular[nMaxCircular] = { 0, 5, -5, 10, -10, 15, -15, 20, -20 }`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L542) **binary_expression** `vNDir * fTestTrace`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L542) **init_declarator** `vMarkPos = vNDir * fTestTrace`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L544) **call_expression** `m_pLandMan->GetNavi ()`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L544) **init_declarator** `* pNaviMesh = m_pLandMan->GetNavi ()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L546) **binary_expression** `vTar.y+15.0f`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L546) **init_declarator** `vTarCol(vTar.x,vTar.y+15.0f,vTar.z)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L547) **binary_expression** `i<nMaxCircular`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L547) **for_statement** `for ( int i=0; i<nMaxCircular; ++i )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L547) **init_declarator** `i=0`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L547) **update_expression** `++i`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L549) **binary_expression** `fCircular[i] / fTestTrace`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L549) **init_declarator** `fRadian = fCircular[i] / fTestTrace`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L550) **call_expression** `D3DXMatrixRotationY ( &matRotY, fRadian )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L553) **call_expression** `D3DXVec3TransformCoord ( &vTestPos, &vMarkPos, &matRotY )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L554) **assignment_expression** `vTestPos = vTar + vTestPos`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L554) **binary_expression** `vTar + vTestPos`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L557) **init_declarator** `bNaviCo(FALSE)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L558) **init_declarator** `dwCoID(0)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L559) **init_declarator** `vNaviCo(0,0,0)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L560) **binary_expression** `vTestPos.y+5.0f`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L560) **init_declarator** `vPos1(vTestPos.x,vTestPos.y+5.0f,vTestPos.z)`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L561) **binary_expression** `vTestPos.y-5.0f`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L561) **init_declarator** `vPos2(vTestPos.x,vTestPos.y-5.0f,vTestPos.z)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L563) **call_expression** `pNaviMesh->IsCollision ( vPos1, vPos2, vNaviCo, dwCoID, bNaviCo )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L564) **continue_statement** `continue;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L564) **if_statement** `if ( !bNaviCo )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L564) **unary_expression** `!bNaviCo`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L566) **binary_expression** `vTestPos.y+15.0f`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L566) **init_declarator** `vSuitable(vTestPos.x,vTestPos.y+15.0f,vTestPos.z)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L567) **call_expression** `m_pLandMan->IsCollision( vSuitable, vTarCol, FALSE )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L567) **init_declarator** `bCollision = m_pLandMan->IsCollision( vSuitable, vTarCol, FALSE )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L568) **continue_statement** `continue;`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L568) **if_statement** `if ( bCollision )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L570) **assignment_expression** `vTracePos = vTestPos`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L571) **return_statement** `return true;`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L574) **assignment_expression** `vTracePos = vTar`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L576) **return_statement** `return true;`


### GLCrow::DoShortTracing — [L579–780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L579-L780)

`bool GLCrow::DoShortTracing ( const WORD wTARRANGE, const float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L584) **call_expression** `GLGaeaServer::GetInstance()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L584) **call_expression** `GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, m_TargetID )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L584) **init_declarator** `*pTarget = GLGaeaServer::GetInstance().GetTarget ( m_pLandMan, m_TargetID )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L585) **if_statement** `if ( !pTarget )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L585) **return_statement** `return false;`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L585) **unary_expression** `!pTarget`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L587) **call_expression** `pTarget->GETSLOT ()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L587) **init_declarator** `* pARoundSlot = pTarget->GETSLOT ()`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L588) **binary_expression** `pARoundSlot && "<string>"`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L588) **call_expression** `GASSERT ( pARoundSlot && "<string>" )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L590) **init_declarator** `wTarBodyRadius(0)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L591) **init_declarator** `vTarPos(0,0,0)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L592) **init_declarator** `vTarDist(0,0,0)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L593) **init_declarator** `fDist(0.0f)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L595) **assignment_expression** `vTarPos = pTarget->GetPosition()`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L595) **call_expression** `pTarget->GetPosition()`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L596) **assignment_expression** `wTarBodyRadius = pTarget->GetBodyRadius()`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L596) **call_expression** `pTarget->GetBodyRadius()`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L598) **assignment_expression** `vTarDist = m_vPos-vTarPos`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L598) **binary_expression** `m_vPos-vTarPos`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L599) **assignment_expression** `fDist = D3DXVec3Length ( &vTarDist )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L599) **call_expression** `D3DXVec3Length ( &vTarDist )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L604) **binary_expression** `fDist < GLCONST_CHAR::fMOB_TRACING`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L604) **if_statement** `if ( fDist < GLCONST_CHAR::fMOB_TRACING )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L606) **call_expression** `SetFLAG(EMTARGET)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L610) **call_expression** `m_pLandMan->GetLevelEtcFunc()`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L610) **init_declarator** `*pLevelEtcFunc = m_pLandMan->GetLevelEtcFunc()`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L611) **binary_expression** `pLevelEtcFunc && pLevelEtcFunc->m_bUseFunction[EMETCFUNC_MOBCHASE]`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L611) **if_statement** `if( pLevelEtcFunc && pLevelEtcFunc->m_bUseFunction[EMETCFUNC_MOBCHASE] )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L613) **call_expression** `SetFLAG(EMTARGET)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L615) **call_expression** `pARoundSlot->ResetTargetOptSlot ( m_dwGlobID, m_dwAttPosSlot )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L616) **assignment_expression** `m_dwAttPosSlot = GLARoundSlot::SLOT_SIZE`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L618) **call_expression** `ReSetFLAG(EMTARGET)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L625) **call_expression** `IsFLAG(EMTARGET)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L625) **if_statement** `if ( !IsFLAG(EMTARGET) )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L625) **unary_expression** `!IsFLAG(EMTARGET)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L627) **call_expression** `ReSetFLAG(EMTRACING)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L628) **return_statement** `return false;`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L633) **assignment_expression** `m_fStayTimer -= fElapsedTime`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L635) **binary_expression** `wTarBodyRadius + GETBODYRADIUS()`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L635) **binary_expression** `wTarBodyRadius + GETBODYRADIUS() + wTARRANGE`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L635) **binary_expression** `wTarBodyRadius + GETBODYRADIUS() + wTARRANGE + 3`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L635) **call_expression** `GETBODYRADIUS()`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L635) **init_declarator** `wActionAble = wTarBodyRadius + GETBODYRADIUS() + wTARRANGE + 3`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L636) **binary_expression** `(wTarBodyRadius+GETBODYRADIUS())*0.4f`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L636) **binary_expression** `wTarBodyRadius+GETBODYRADIUS()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L636) **call_expression** `GETBODYRADIUS()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L636) **call_expression** `static_cast<WORD> ( (wTarBodyRadius+GETBODYRADIUS())*0.4f )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L636) **init_declarator** `wActionAbleMin = static_cast<WORD> ( (wTarBodyRadius+GETBODYRADIUS())*0.4f )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L637) **binary_expression** `fDist<wActionAble`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L637) **binary_expression** `fDist<wActionAble && fDist>wActionAbleMin`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L637) **binary_expression** `fDist>wActionAbleMin`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L637) **if_statement** `if ( fDist<wActionAble && fDist>wActionAbleMin )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L639) **call_expression** `SetFLAG(EMATTACKABLE)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L640) **assignment_expression** `m_fStayTimer = 0.0f`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L644) **call_expression** `ReSetFLAG(EMATTACKABLE)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L648) **call_expression** `m_pCrowData->IsPosHold()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L648) **if_statement** `if ( m_pCrowData->IsPosHold() )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L650) **binary_expression** `fDist<wActionAble`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L650) **if_statement** `if ( fDist<wActionAble )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L652) **assignment_expression** `m_fStayTimer = 0.0f`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L653) **call_expression** `SetFLAG(EMATTACKABLE)`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L654) **return_statement** `return true;`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L657) **return_statement** `return false;`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L662) **call_expression** `IsFLAG(EMTRACING)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L662) **if_statement** `if ( IsFLAG(EMTRACING) )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L664) **binary_expression** `wTarBodyRadius + GETBODYRADIUS()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L664) **binary_expression** `wTarBodyRadius + GETBODYRADIUS() + wTARRANGE`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L664) **call_expression** `GETBODYRADIUS()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L664) **init_declarator** `wActionRange = wTarBodyRadius + GETBODYRADIUS() + wTARRANGE`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L665) **binary_expression** `wActionRange * 1.2f`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L665) **call_expression** `WORD ( wActionRange * 1.2f )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L665) **init_declarator** `wTracingRange = WORD ( wActionRange * 1.2f )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L667) **binary_expression** `m_TargetID.vPos-vTarPos`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L667) **init_declarator** `vEndDist = m_TargetID.vPos-vTarPos`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L668) **call_expression** `D3DXVec3Length ( &vEndDist )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L668) **init_declarator** `fEndDist = D3DXVec3Length ( &vEndDist )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L672) **binary_expression** `!IsACTION(GLAT_MOVE) \|\| fEndDist>wTracingRange`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L672) **binary_expression** `fEndDist>wTracingRange`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L672) **call_expression** `IsACTION(GLAT_MOVE)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L672) **if_statement** `if ( !IsACTION(GLAT_MOVE) \|\| fEndDist>wTracingRange )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L672) **unary_expression** `!IsACTION(GLAT_MOVE)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L674) **call_expression** `ReSetFLAG(EMTRACING)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L680) **call_expression** `pTarget->IsAction(GLAT_MOVE)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L680) **if_statement** `if ( !pTarget->IsAction(GLAT_MOVE) )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L680) **unary_expression** `!pTarget->IsAction(GLAT_MOVE)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L683) **call_expression** `m_pLandMan->GetNavi()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L683) **call_expression** `pARoundSlot->TestOptimumSlot ( this, wActionRange, m_pLandMan->GetNavi(), vNewTracePos )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L683) **init_declarator** `dwAttPosSlot = pARoundSlot->TestOptimumSlot ( this, wActionRange, m_pLandMan->GetNavi(), vNewTracePos )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L684) **binary_expression** `GLARoundSlot::SLOT_SIZE!=dwAttPosSlot`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L684) **if_statement** `if ( GLARoundSlot::SLOT_SIZE!=dwAttPosSlot )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L686) **call_expression** `m_pLandMan->GetNavi()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L686) **call_expression** `pARoundSlot->ValidOptimumSlot ( m_pLandMan->GetNavi(), vNewTracePos )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L686) **init_declarator** `bValidSlot = pARoundSlot->ValidOptimumSlot ( m_pLandMan->GetNavi(), vNewTracePos )`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L687) **if_statement** `if ( bValidSlot )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L689) **binary_expression** `m_TargetID.vPos - m_vPos`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L689) **init_declarator** `vOldTraceDist = m_TargetID.vPos - m_vPos`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L690) **call_expression** `D3DXVec3LengthSq ( &vOldTraceDist )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L690) **init_declarator** `fOldTraceDist = D3DXVec3LengthSq ( &vOldTraceDist )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L692) **binary_expression** `vNewTracePos - m_vPos`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L692) **init_declarator** `vNewTraceDist = vNewTracePos - m_vPos`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L693) **call_expression** `D3DXVec3LengthSq ( &vNewTraceDist )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L693) **init_declarator** `fNewTraceDist = D3DXVec3LengthSq ( &vNewTraceDist )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L697) **binary_expression** `fNewTraceDist < fOldTraceDist`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L697) **if_statement** `if ( fNewTraceDist < fOldTraceDist )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L699) **assignment_expression** `m_dwAttPosSlot = dwAttPosSlot`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L700) **call_expression** `pARoundSlot->SetTargetOptSlot ( m_dwGlobID, dwAttPosSlot )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L703) **call_expression** `ToRun()`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L703) **if_statement** `if ( m_pCrowData->m_sAction.m_bRun )`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L704) **call_expression** `MoveTo ( vNewTracePos )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L707) **assignment_expression** `m_fStayTimer = RANDOM_POS * 0.3f`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L707) **binary_expression** `RANDOM_POS * 0.3f`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L717) **call_expression** `IsFLAG(EMTRACING)`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L717) **if_statement** `if ( !IsFLAG(EMTRACING) )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L717) **unary_expression** `!IsFLAG(EMTRACING)`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L720) **init_declarator** `bToTrace = FALSE`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L721) **binary_expression** `!IsFLAG(EMATTACKABLE) && m_fStayTimer<=0.0f`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L721) **binary_expression** `m_fStayTimer<=0.0f`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L721) **call_expression** `IsFLAG(EMATTACKABLE)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L721) **if_statement** `if ( !IsFLAG(EMATTACKABLE) && m_fStayTimer<=0.0f )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L721) **unary_expression** `!IsFLAG(EMATTACKABLE)`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L723) **assignment_expression** `bToTrace = TRUE`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L726) **binary_expression** `fDist < GetBodyRadius()`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L726) **binary_expression** `fDist < GetBodyRadius() && m_pCrowData->m_bOverlapAttack`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L726) **call_expression** `GetBodyRadius()`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L726) **if_statement** `if( fDist < GetBodyRadius() && m_pCrowData->m_bOverlapAttack )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L728) **assignment_expression** `bToTrace = FALSE`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L729) **call_expression** `SetFLAG(EMATTACKABLE)`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L730) **assignment_expression** `m_fStayTimer = 0.0f`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L735) **if_statement** `if ( bToTrace )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L737) **binary_expression** `wTarBodyRadius + GETBODYRADIUS()`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L737) **binary_expression** `wTarBodyRadius + GETBODYRADIUS() + wTARRANGE`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L737) **call_expression** `GETBODYRADIUS()`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L737) **init_declarator** `wActionRange = wTarBodyRadius + GETBODYRADIUS() + wTARRANGE`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L740) **call_expression** `pARoundSlot->ResetTargetOptSlot ( m_dwGlobID, m_dwAttPosSlot )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L742) **assignment_expression** `m_dwAttPosSlot = pARoundSlot->ReqOptimumSlot ( this, wActionRange, m_pLandMan->GetNavi(), vTracePos )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L742) **call_expression** `m_pLandMan->GetNavi()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L742) **call_expression** `pARoundSlot->ReqOptimumSlot ( this, wActionRange, m_pLandMan->GetNavi(), vTracePos )`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L744) **call_expression** `m_pLandMan->GetLevelEtcFunc()`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L744) **init_declarator** `*pLevelEtcFunc = m_pLandMan->GetLevelEtcFunc()`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L745) **binary_expression** `GLARoundSlot::SLOT_SIZE!=m_dwAttPosSlot`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L745) **if_statement** `if ( GLARoundSlot::SLOT_SIZE!=m_dwAttPosSlot )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L748) **call_expression** `SetFLAG(EMTRACING)`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L750) **call_expression** `ToRun()`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L750) **if_statement** `if ( m_pCrowData->m_sAction.m_bRun )`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowReAction.cpp#L751) **call_expression** `MoveTo ( vTracePos )`
