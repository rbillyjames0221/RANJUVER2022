# RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp — part 2

[Back to file index](InnerInterfaceSimple.cpp.md)

- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L451) **call_expression** `rand()`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L451) **init_declarator** `xInterval = rand()%nMAXINTERVAL - nBASE`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L452) **binary_expression** `rand()%nMAXINTERVAL`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L452) **binary_expression** `rand()%nMAXINTERVAL - nBASE`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L452) **call_expression** `rand()`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L452) **init_declarator** `yInterval = rand()%nMAXINTERVAL - nBASE`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L453) **assignment_expression** `nPosX += xInterval`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L454) **assignment_expression** `nPosY += yInterval`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L456) **call_expression** `CUIMan::GetResolution ()`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L456) **init_declarator** `lResolution = CUIMan::GetResolution ()`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L457) **call_expression** `HIWORD(lResolution)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L457) **init_declarator** `X_RES = HIWORD(lResolution)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L458) **call_expression** `LOWORD(lResolution)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L458) **init_declarator** `Y_RES = LOWORD(lResolution)`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L459) **binary_expression** `( nPosX < 0.0f ) \|\| ( nPosY < 0.0f )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L459) **binary_expression** `nPosX < 0.0f`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L459) **binary_expression** `nPosY < 0.0f`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L459) **if_statement** `if ( ( nPosX < 0.0f ) \|\| ( nPosY < 0.0f ) \|\| ( float(X_RES) < nPosX ) \|\| ( float(Y_RES) < nPosY ) )`
- [L459–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L459-L460) **binary_expression** `( nPosX < 0.0f ) \|\| ( nPosY < 0.0f ) \|\| ( float(X_RES) < nPosX )`
- [L459–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L459-L460) **binary_expression** `( nPosX < 0.0f ) \|\| ( nPosY < 0.0f ) \|\| ( float(X_RES) < nPosX ) \|\| ( float(Y_RES) < nPosY )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L460) **binary_expression** `float(X_RES) < nPosX`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L460) **binary_expression** `float(Y_RES) < nPosY`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L460) **call_expression** `float(X_RES)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L460) **call_expression** `float(Y_RES)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L462) **return_statement** `return ;`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L465) **call_expression** `m_pDamageDisplayMan->SetDamage ( nPosX, nPosY, nDamage, dwDamageFlag, bAttack )`


### CInnerInterface::SetTargetInfo — [L468–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L468-L611)

`void CInnerInterface::SetTargetInfo ( STARGETID sTargetID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L471) **init_declarator** `dwColor = NS_UITEXTCOLOR::DEFAULT`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L474) **call_expression** `GLGaeaClient::GetInstance()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L474) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L474) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L474) **init_declarator** `pCrow = GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L476) **call_expression** `GLGaeaClient::GetInstance()`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L476) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L476) **init_declarator** `*pCOPY = GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L477) **if_statement** `if ( !pCOPY )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L477) **return_statement** `return;`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L477) **unary_expression** `!pCOPY`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L479) **assignment_expression** `strName = pCOPY->GetName()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L479) **call_expression** `pCOPY->GetName()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L480) **assignment_expression** `sHP = pCOPY->GetHp()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L480) **call_expression** `pCOPY->GetHp()`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L482) **binary_expression** `pCOPY->GetCrow() == CROW_SUMMON`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L482) **call_expression** `pCOPY->GetCrow()`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L482) **if_statement** `if ( pCOPY->GetCrow() == CROW_SUMMON )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L484) **assignment_expression** `dwColor = GLGaeaClient::GetInstance().GetMobNameColor ( sTargetID.dwID )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L484) **call_expression** `GLGaeaClient::GetInstance()`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L484) **call_expression** `GLGaeaClient::GetInstance().GetMobNameColor ( sTargetID.dwID )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L486) **binary_expression** `pCOPY->GetCrow() == CROW_MOB`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L486) **call_expression** `pCOPY->GetCrow()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L486) **if_statement** `if ( pCOPY->GetCrow() == CROW_MOB )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L488) **assignment_expression** `dwColor = GLGaeaClient::GetInstance().GetMobNameColor ( sTargetID.dwID )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L488) **call_expression** `GLGaeaClient::GetInstance()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L488) **call_expression** `GLGaeaClient::GetInstance().GetMobNameColor ( sTargetID.dwID )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L489) **binary_expression** `(float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L489) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L489) **call_expression** `float(sHP.dwMax)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L489) **call_expression** `float(sHP.dwNow)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L489) **init_declarator** `fPercent2 = (float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L490) **call_expression** `m_pCrowTargetInfo->SetTargetInfo ( sHP.dwNow, sHP.dwMax, fPercent2, pCrow->GETLEVEL(), strName, sTargetID )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L490) **call_expression** `pCrow->GETLEVEL()`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L490) **if_statement** `if ( m_pCrowTargetInfo )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L491) **call_expression** `ShowGroupBottom ( CROW_TARGET_INFO )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L493) **binary_expression** `pCOPY->GetCrow () == CROW_PC`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L493) **call_expression** `pCOPY->GetCrow ()`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L493) **if_statement** `if ( pCOPY->GetCrow () == CROW_PC )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L495) **call_expression** `HideGroup ( CROW_TARGET_INFO )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L496) **call_expression** `GLGaeaClient::GetInstance()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L496) **call_expression** `GLGaeaClient::GetInstance().IsBRIGHTEVENT()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L496) **init_declarator** `bBRIGHTEVENT = GLGaeaClient::GetInstance().IsBRIGHTEVENT()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L497) **call_expression** `GLGaeaClient::GetInstance()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L497) **call_expression** `GLGaeaClient::GetInstance().IsSchoolFreePk()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L497) **init_declarator** `bSCHOOL_FREEPK = GLGaeaClient::GetInstance().IsSchoolFreePk()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L498) **init_declarator** `bPVPMap = false`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L500) **call_expression** `GLGaeaClient::GetInstance()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L500) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L500) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L501) **if_statement** `if ( pLand )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L506) **binary_expression** `pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch`
- [L506–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L506-L507) **assignment_expression** `bPVPMap = ( pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch \|\| pLand->m_bPVPTyrannyMap \|\| pLand->m_bPVPSchoolWarsMap \|\| pLand->m_bPVPCaptureTheFlagMap )`
- [L506–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L506-L507) **binary_expression** `pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch \|\| pLand->m_bPVPTyrannyMap`
- [L506–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L506-L507) **binary_expression** `pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch \|\| pLand->m_bPVPTyrannyMap \|\| pLand->m_bPVPSchoolWarsMap`
- [L506–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L506-L507) **binary_expression** `pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch \|\| pLand->m_bPVPTyrannyMap \|\| pLand->m_bPVPSchoolWarsMap \|\| pLand->m_bPVPCaptureTheFlagMap`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L511) **call_expression** `GLGaeaClient::GetInstance()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L511) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L511) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->ISCONFRONT_TAR ( sTargetID )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L511) **if_statement** `if ( !GLGaeaClient::GetInstance().GetCharacter()->ISCONFRONT_TAR ( sTargetID ) && !GLGaeaClient::GetInstance().GetCharacter()->IS_PLAYHOSTILE ( pCOPY->GetCharID() ) )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L511) **unary_expression** `!GLGaeaClient::GetInstance().GetCharacter()->ISCONFRONT_TAR ( sTargetID )`
- [L511–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L511-L512) **binary_expression** `!GLGaeaClient::GetInstance().GetCharacter()->ISCONFRONT_TAR ( sTargetID ) && !GLGaeaClient::GetInstance().GetCharacter()->IS_PLAYHOSTILE ( pCOPY->GetCharID() )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L512) **call_expression** `GLGaeaClient::GetInstance()`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L512) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L512) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->IS_PLAYHOSTILE ( pCOPY->GetCharID() )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L512) **call_expression** `pCOPY->GetCharID()`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L512) **unary_expression** `!GLGaeaClient::GetInstance().GetCharacter()->IS_PLAYHOSTILE ( pCOPY->GetCharID() )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L515) **binary_expression** `bBRIGHTEVENT \|\| bSCHOOL_FREEPK`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L515) **binary_expression** `bBRIGHTEVENT \|\| bSCHOOL_FREEPK \|\| bPVPMap`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L515) **if_statement** `if ( !(bBRIGHTEVENT \|\| bSCHOOL_FREEPK \|\| bPVPMap) )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L515) **unary_expression** `!(bBRIGHTEVENT \|\| bSCHOOL_FREEPK \|\| bPVPMap)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L517) **call_expression** `sHP.TO_FULL ()`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L522) **call_expression** `GLGaeaClient::GetInstance()`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L522) **call_expression** `GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L522) **init_declarator** `pCHAR = GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L523) **if_statement** `if ( !pCHAR )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L523) **return_statement** `return ;`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L523) **unary_expression** `!pCHAR`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L524) **assignment_expression** `dwColor = pCHAR->GET_PK_COLOR ()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L524) **call_expression** `pCHAR->GET_PK_COLOR ()`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L528) **call_expression** `COMMENT::CHARCLASS[CharClassToIndex(pCHAR->GetClass())].c_str()`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L528) **call_expression** `CharClassToIndex(pCHAR->GetClass())`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L528) **call_expression** `pCHAR->GetClass()`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L528) **call_expression** `strCombine.Format("<string>",COMMENT::CHARCLASS[CharClassToIndex(pCHAR->GetClass())].c_str())`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L529) **assignment_expression** `strPartyJoined = "<string>"`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L530) **assignment_expression** `strPartyMember = "<string>"`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L531) **assignment_expression** `strPartyM = "<string>"`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L533) **binary_expression** `pCHAR->IsPartyMem() == true`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L533) **call_expression** `pCHAR->IsPartyMem()`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L533) **if_statement** `if(pCHAR->IsPartyMem() == true)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L534) **call_expression** `strParty.Format ( "<string>", strPartyJoined )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L536) **call_expression** `strParty.Format ( "<string>")`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L538) **binary_expression** `pCHAR->IsPartyMaster() == true`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L538) **call_expression** `pCHAR->IsPartyMaster()`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L538) **if_statement** `if(pCHAR->IsPartyMaster() == true)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L539) **call_expression** `strPartyNew.Format ( "<string>", strPartyM )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L540) **binary_expression** `pCHAR->IsPartyMem() == true`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L540) **call_expression** `pCHAR->IsPartyMem()`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L540) **if_statement** `if(pCHAR->IsPartyMem() == true)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L541) **call_expression** `strPartyNew.Format ( "<string>",strPartyMember )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L543) **binary_expression** `pCHAR->GetClubName() != "<string>"`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L543) **call_expression** `pCHAR->GetClubName()`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L543) **if_statement** `if(pCHAR->GetClubName() != "<string>")`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L544) **call_expression** `pCHAR->GetClubName()`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L544) **call_expression** `strGuild.Format ( "<string>", pCHAR->GetClubName())`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L546) **call_expression** `strGuild.Format ( "<string>")`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L548) **binary_expression** `(float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L548) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L548) **call_expression** `float(sHP.dwMax)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L548) **call_expression** `float(sHP.dwNow)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L548) **init_declarator** `fPercent3 = (float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L549) **call_expression** `m_pCrowTargetInfoPlayer->SetTargetInfo ( sHP.dwNow, sHP.dwMax, fPercent3,pCHAR->GetSchool(), strCombine, pCHAR->GetLevel(), strPartyMember, strPartyM, strPartyNew, strPartyJoined, strParty, strGuild, strName , sTargetID )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L549) **call_expression** `pCHAR->GetLevel()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L549) **call_expression** `pCHAR->GetSchool()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L549) **if_statement** `if ( m_pCrowTargetInfoPlayer )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L550) **call_expression** `ShowGroupBottom ( CROW_TARGET_INFO_PLAYER )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L553) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L553) **call_expression** `float(sHP.dwMax)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L553) **call_expression** `float(sHP.dwNow)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L553) **init_declarator** `fPercent = float(sHP.dwNow) / float(sHP.dwMax)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L554) **call_expression** `m_pTargetInfoDisplay->SetTargetInfo ( fPercent, strName, dwColor )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L554) **if_statement** `if ( m_pTargetInfoDisplay )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L557) **call_expression** `pCOPY->GetPosBodyHeight()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L557) **init_declarator** `vPos = pCOPY->GetPosBodyHeight()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L558) **call_expression** `DxViewPort::GetInstance()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L558) **call_expression** `DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L558) **init_declarator** `vScreen = DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L560) **call_expression** `m_pTargetInfoDisplay->GetGlobalPos ()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L560) **init_declarator** `& rcOriginPos = m_pTargetInfoDisplay->GetGlobalPos ()`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L561) **binary_expression** `rcOriginPos.sizeX * 0.5f`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L561) **binary_expression** `vScreen.x - ( rcOriginPos.sizeX * 0.5f )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L561) **call_expression** `floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f ))`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L561) **cast_expression** `(int)( floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f )))`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L561) **init_declarator** `nPosX = (int)( floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f )))`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L562) **binary_expression** `vScreen.y - rcOriginPos.sizeY`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L562) **cast_expression** `(int)( vScreen.y - rcOriginPos.sizeY )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L562) **init_declarator** `nPosY = (int)( vScreen.y - rcOriginPos.sizeY )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L563) **if_statement** `if ( m_pTargetInfoDisplay )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L566) **call_expression** `D3DXVECTOR2 ( float ( nPosX ), float ( nPosY ) )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L566) **call_expression** `float ( nPosX )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L566) **call_expression** `float ( nPosY )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L566) **call_expression** `m_pTargetInfoDisplay->SetGlobalPos ( D3DXVECTOR2 ( float ( nPosX ), float ( nPosY ) ) )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L569) **if_statement** `if ( m_pTargetInfoDisplay )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L571) **call_expression** `m_pTargetInfoDisplay->GetGlobalPos ()`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L571) **init_declarator** `& rcOriginPos = m_pTargetInfoDisplay->GetGlobalPos ()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L572) **assignment_expression** `nPosX = (int)( floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f )))`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L572) **binary_expression** `rcOriginPos.sizeX * 0.5f`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L572) **binary_expression** `vScreen.x - ( rcOriginPos.sizeX * 0.5f )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L572) **call_expression** `floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f ))`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L572) **cast_expression** `(int)( floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f )))`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L573) **assignment_expression** `nPosY = (int)( vScreen.y - rcOriginPos.sizeY )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L573) **binary_expression** `vScreen.y - rcOriginPos.sizeY`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L573) **cast_expression** `(int)( vScreen.y - rcOriginPos.sizeY )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L574) **call_expression** `D3DXVECTOR2 ( float ( nPosX ), float ( nPosY ) )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L574) **call_expression** `float ( nPosX )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L574) **call_expression** `float ( nPosY )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L574) **call_expression** `m_pTargetInfoDisplay->SetGlobalPos ( D3DXVECTOR2 ( float ( nPosX ), float ( nPosY ) ) )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L577) **call_expression** `ShowGroupBottom ( TARGETINFO_DISPLAY )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L580) **call_expression** `m_pNameDisplayMan->VisibleTargetInfoCtrl ( sTargetID.emCrow, sTargetID.dwID, FALSE )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L580) **if_statement** `if ( m_pNameDisplayMan )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L585) **binary_expression** `pCOPY->GetCrow() == CROW_MOB`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L585) **call_expression** `pCOPY->GetCrow()`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L585) **if_statement** `if ( pCOPY->GetCrow() == CROW_MOB )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L587) **call_expression** `GLGaeaClient::GetInstance()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L587) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L587) **init_declarator** `plandclient = GLGaeaClient::GetInstance().GetActiveMap()`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L588) **if_statement** `if ( plandclient )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L590) **call_expression** `plandclient->GetCrow ( sTargetID.dwID )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L590) **init_declarator** `_pcrow = plandclient->GetCrow ( sTargetID.dwID )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L591) **binary_expression** `_pcrow && _pcrow->m_pCrowData`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L591) **binary_expression** `_pcrow && _pcrow->m_pCrowData && _pcrow->m_pCrowData->m_emNPCType == EMNPC_TYPE_EVENT_TOWER`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L591) **binary_expression** `_pcrow->m_pCrowData->m_emNPCType == EMNPC_TYPE_EVENT_TOWER`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L591) **if_statement** `if ( _pcrow && _pcrow->m_pCrowData && _pcrow->m_pCrowData->m_emNPCType == EMNPC_TYPE_EVENT_TOWER )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L593) **if_statement** `if ( m_pPVPTyrannyTowerProgress )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L594) **call_expression** `m_pPVPTyrannyTowerProgress->UpdateInfo( _pcrow->m_wTyrannyOwner, _pcrow->m_fTyrannyDamage )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L596) **call_expression** `pCOPY->GetPosBodyHeight()`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L596) **init_declarator** `vPos = pCOPY->GetPosBodyHeight()`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L597) **call_expression** `DxViewPort::GetInstance()`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L597) **call_expression** `DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L597) **init_declarator** `vScreen = DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L599) **call_expression** `m_pPVPTyrannyTowerProgress->GetGlobalPos ()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L599) **init_declarator** `& rcOriginPos = m_pPVPTyrannyTowerProgress->GetGlobalPos ()`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L600) **binary_expression** `rcOriginPos.sizeX * 0.5f`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L600) **binary_expression** `vScreen.x - ( rcOriginPos.sizeX * 0.5f )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L600) **call_expression** `floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f ))`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L600) **cast_expression** `(int)( floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f )))`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L600) **init_declarator** `nPosX = (int)( floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f )))`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L601) **binary_expression** `vScreen.y - rcOriginPos.sizeY`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L601) **cast_expression** `(int)( vScreen.y - rcOriginPos.sizeY )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L601) **init_declarator** `nPosY = (int)( vScreen.y - rcOriginPos.sizeY )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L603) **if_statement** `if ( m_pPVPTyrannyTowerProgress )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L604) **call_expression** `D3DXVECTOR2 ( float ( nPosX ), float ( nPosY ) )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L604) **call_expression** `float ( nPosX )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L604) **call_expression** `float ( nPosY )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L604) **call_expression** `m_pPVPTyrannyTowerProgress->SetGlobalPos ( D3DXVECTOR2 ( float ( nPosX ), float ( nPosY ) ) )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L606) **call_expression** `ShowGroupBottom ( PVP_TYRANNY_TOWER_PROGRESS )`


### CInnerInterface::SetTargetInfoNpc — [L612–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L612-L642)

`void CInnerInterface::SetTargetInfoNpc ( STARGETID sTargetID ) //Target Info for NPC`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L615) **init_declarator** `dwColor = NS_UITEXTCOLOR::DEFAULT`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L617) **call_expression** `GLGaeaClient::GetInstance()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L617) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L617) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L617) **init_declarator** `pCrow = GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L620) **call_expression** `GLGaeaClient::GetInstance()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L620) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L620) **init_declarator** `*pCOPY = GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L621) **if_statement** `if ( !pCOPY )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L621) **return_statement** `return;`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L621) **unary_expression** `!pCOPY`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L623) **assignment_expression** `strName = pCOPY->GetName()`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L623) **call_expression** `pCOPY->GetName()`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L624) **assignment_expression** `sHP = pCOPY->GetHp()`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L624) **call_expression** `pCOPY->GetHp()`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L626) **binary_expression** `pCOPY->GetCrow() == CROW_NPC`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L626) **call_expression** `pCOPY->GetCrow()`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L626) **if_statement** `if ( pCOPY->GetCrow() == CROW_NPC )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L628) **assignment_expression** `dwColor = GLGaeaClient::GetInstance().GetMobNameColor ( sTargetID.dwID )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L628) **call_expression** `GLGaeaClient::GetInstance()`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L628) **call_expression** `GLGaeaClient::GetInstance().GetMobNameColor ( sTargetID.dwID )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L632) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax)`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L632) **call_expression** `float(sHP.dwMax)`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L632) **call_expression** `float(sHP.dwNow)`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L632) **init_declarator** `fPercent = float(sHP.dwNow) / float(sHP.dwMax)`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L633) **call_expression** `m_pCrowTargetInfoNpc->SetTargetInfo ( strName )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L633) **if_statement** `if ( m_pCrowTargetInfoNpc )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L636) **call_expression** `pCOPY->GetPosBodyHeight()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L636) **init_declarator** `vPos = pCOPY->GetPosBodyHeight()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L637) **call_expression** `DxViewPort::GetInstance()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L637) **call_expression** `DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L637) **init_declarator** `vScreen = DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L639) **call_expression** `ShowGroupBottom ( CROW_TARGET_INFO_NPC )`


### CInnerInterface::SetTargetInfoPlayer — [L644–727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L644-L727)

`void CInnerInterface::SetTargetInfoPlayer ( STARGETID sTargetID ) //Target Info for PC`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L647) **init_declarator** `dwColor = NS_UITEXTCOLOR::DEFAULT`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L650) **call_expression** `GLGaeaClient::GetInstance()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L650) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L650) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L650) **init_declarator** `pCrow = GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L651) **call_expression** `GLGaeaClient::GetInstance()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L651) **call_expression** `GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L651) **init_declarator** `pCHAR = GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L655) **call_expression** `COMMENT::CHARCLASS[CharClassToIndex(pCHAR->GetClass())].c_str()`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L655) **call_expression** `CharClassToIndex(pCHAR->GetClass())`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L655) **call_expression** `pCHAR->GetClass()`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L655) **call_expression** `strCombine.Format("<string>",COMMENT::CHARCLASS[CharClassToIndex(pCHAR->GetClass())].c_str())`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L656) **assignment_expression** `strPartyJoined = "<string>"`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L657) **assignment_expression** `strPartyMember = "<string>"`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L658) **assignment_expression** `strPartyM = "<string>"`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L660) **binary_expression** `pCHAR->IsPartyMem() == true`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L660) **call_expression** `pCHAR->IsPartyMem()`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L660) **if_statement** `if(pCHAR->IsPartyMem() == true)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L661) **call_expression** `strParty.Format ( "<string>", strPartyJoined )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L663) **call_expression** `strParty.Format ( "<string>")`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L665) **binary_expression** `pCHAR->IsPartyMaster() == true`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L665) **call_expression** `pCHAR->IsPartyMaster()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L665) **if_statement** `if(pCHAR->IsPartyMaster() == true)`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L666) **call_expression** `strPartyNew.Format ( "<string>", strPartyM )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L667) **binary_expression** `pCHAR->IsPartyMem() == true`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L667) **call_expression** `pCHAR->IsPartyMem()`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L667) **if_statement** `if(pCHAR->IsPartyMem() == true)`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L668) **call_expression** `strPartyNew.Format ( "<string>",strPartyMember )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L670) **binary_expression** `pCHAR->GetClubName() != "<string>"`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L670) **call_expression** `pCHAR->GetClubName()`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L670) **if_statement** `if(pCHAR->GetClubName() != "<string>")`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L671) **call_expression** `pCHAR->GetClubName()`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L671) **call_expression** `strGuild.Format ( "<string>", pCHAR->GetClubName())`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L673) **call_expression** `strGuild.Format ( "<string>")`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L675) **call_expression** `GLGaeaClient::GetInstance()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L675) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L675) **init_declarator** `*pCOPY = GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L676) **if_statement** `if ( !pCOPY )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L676) **return_statement** `return;`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L676) **unary_expression** `!pCOPY`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L678) **assignment_expression** `strName = pCOPY->GetName()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L678) **call_expression** `pCOPY->GetName()`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L679) **assignment_expression** `sHP = pCOPY->GetHp()`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L679) **call_expression** `pCOPY->GetHp()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L681) **binary_expression** `pCOPY->GetCrow () == CROW_PC`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L681) **call_expression** `pCOPY->GetCrow ()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L681) **if_statement** `if ( pCOPY->GetCrow () == CROW_PC )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L683) **call_expression** `GLGaeaClient::GetInstance()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L683) **call_expression** `GLGaeaClient::GetInstance().IsBRIGHTEVENT()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L683) **init_declarator** `bBRIGHTEVENT = GLGaeaClient::GetInstance().IsBRIGHTEVENT()`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L684) **call_expression** `GLGaeaClient::GetInstance()`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L684) **call_expression** `GLGaeaClient::GetInstance().IsSchoolFreePk()`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L684) **init_declarator** `bSCHOOL_FREEPK = GLGaeaClient::GetInstance().IsSchoolFreePk()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L685) **init_declarator** `bGuidBattleMap = false`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L686) **init_declarator** `bRoyalRumbleMap = false`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L687) **init_declarator** `bPVPMap = false`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L689) **call_expression** `GLGaeaClient::GetInstance()`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L689) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L689) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L690) **if_statement** `if ( pLand )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L692) **binary_expression** `pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch`
- [L692–693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L692-L693) **assignment_expression** `bPVPMap = ( pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch \|\| pLand->m_bPVPTyrannyMap )`
- [L692–693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L692-L693) **binary_expression** `pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch \|\| pLand->m_bPVPTyrannyMap`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L696) **call_expression** `GLGaeaClient::GetInstance()`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L696) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L696) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->ISCONFRONT_TAR ( sTargetID )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L696) **if_statement** `if ( !GLGaeaClient::GetInstance().GetCharacter()->ISCONFRONT_TAR ( sTargetID ) && !GLGaeaClient::GetInstance().GetCharacter()->IS_PLAYHOSTILE ( pCOPY->GetCharID() ) )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L696) **unary_expression** `!GLGaeaClient::GetInstance().GetCharacter()->ISCONFRONT_TAR ( sTargetID )`
- [L696–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L696-L697) **binary_expression** `!GLGaeaClient::GetInstance().GetCharacter()->ISCONFRONT_TAR ( sTargetID ) && !GLGaeaClient::GetInstance().GetCharacter()->IS_PLAYHOSTILE ( pCOPY->GetCharID() )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L697) **call_expression** `GLGaeaClient::GetInstance()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L697) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L697) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->IS_PLAYHOSTILE ( pCOPY->GetCharID() )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L697) **call_expression** `pCOPY->GetCharID()`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L697) **unary_expression** `!GLGaeaClient::GetInstance().GetCharacter()->IS_PLAYHOSTILE ( pCOPY->GetCharID() )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L699) **binary_expression** `bBRIGHTEVENT \|\| bSCHOOL_FREEPK`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L699) **binary_expression** `bBRIGHTEVENT \|\| bSCHOOL_FREEPK \|\| bPVPMap`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L699) **if_statement** `if ( !(bBRIGHTEVENT \|\| bSCHOOL_FREEPK \|\| bPVPMap ) )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L699) **unary_expression** `!(bBRIGHTEVENT \|\| bSCHOOL_FREEPK \|\| bPVPMap )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L701) **call_expression** `sHP.TO_FULL ()`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L705) **if_statement** `if ( !pCHAR )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L705) **return_statement** `return ;`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L705) **unary_expression** `!pCHAR`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L706) **assignment_expression** `dwColor = pCHAR->GET_PK_COLOR ()`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L706) **call_expression** `pCHAR->GET_PK_COLOR ()`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L710) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L710) **call_expression** `float(sHP.dwMax)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L710) **call_expression** `float(sHP.dwNow)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L710) **init_declarator** `fPercent = float(sHP.dwNow) / float(sHP.dwMax)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L711) **binary_expression** `(float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L711) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L711) **call_expression** `float(sHP.dwMax)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L711) **call_expression** `float(sHP.dwNow)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L711) **init_declarator** `fPercent3 = (float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L712) **call_expression** `m_pCrowTargetInfoPlayer->SetTargetInfo ( sHP.dwNow, sHP.dwMax, fPercent3,pCHAR->GetSchool(), strCombine, pCHAR->GetLevel(),strPartyMember, strPartyM, strPartyNew, strPartyJoined, strParty, strGuild, strName, sTargetID )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L712) **call_expression** `pCHAR->GetLevel()`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L712) **call_expression** `pCHAR->GetSchool()`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L712) **if_statement** `if ( m_pCrowTargetInfoPlayer )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L719) **call_expression** `pCOPY->GetPosBodyHeight()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L719) **init_declarator** `vPos = pCOPY->GetPosBodyHeight()`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L720) **call_expression** `DxViewPort::GetInstance()`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L720) **call_expression** `DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L720) **init_declarator** `vScreen = DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L723) **call_expression** `ShowGroupBottom ( CROW_TARGET_INFO_PLAYER )`


### CInnerInterface::SetTargetInfoCrow — [L728–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L728-L752)

`void CInnerInterface::SetTargetInfoCrow ( STARGETID sTargetID ) //Crow Dispaly Info for Mobs`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L733) **init_declarator** `bOk(FALSE)`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L734) **call_expression** `GLGaeaClient::GetInstance()`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L734) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L734) **init_declarator** `*pCOPY = GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L735) **if_statement** `if ( !pCOPY )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L735) **return_statement** `return;`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L735) **unary_expression** `!pCOPY`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L737) **assignment_expression** `strName = pCOPY->GetName()`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L737) **call_expression** `pCOPY->GetName()`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L738) **assignment_expression** `sHP = pCOPY->GetHp()`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L738) **call_expression** `pCOPY->GetHp()`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L740) **binary_expression** `pCOPY->GetCrow() == CROW_MOB`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L740) **binary_expression** `pCOPY->GetCrow() == CROW_MOB /*\|\| pCOPY->GetCrow() == CROW_SUMMON */\|\| pCOPY->GetCrow() == CROW_NPC`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L740) **binary_expression** `pCOPY->GetCrow() == CROW_NPC`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L740) **call_expression** `pCOPY->GetCrow()`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L740) **if_statement** `if ( pCOPY->GetCrow() == CROW_MOB /*\|\| pCOPY->GetCrow() == CROW_SUMMON */\|\| pCOPY->GetCrow() == CROW_NPC )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L742) **call_expression** `GLGaeaClient::GetInstance()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L742) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L742) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L742) **init_declarator** `pCrow = GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L743) **if_statement** `if ( !pCrow )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L743) **return_statement** `return;`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L743) **unary_expression** `!pCrow`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L745) **binary_expression** `(float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L745) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L745) **call_expression** `float(sHP.dwMax)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L745) **call_expression** `float(sHP.dwNow)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L745) **init_declarator** `fPercent2 = (float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L746) **call_expression** `m_pCrowTargetInfo->SetTargetInfo ( sHP.dwNow, sHP.dwMax, fPercent2, pCrow->GETLEVEL(), strName, sTargetID )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L746) **call_expression** `pCrow->GETLEVEL()`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L746) **if_statement** `if ( m_pCrowTargetInfo )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L748) **assignment_expression** `bOk = TRUE`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L750) **call_expression** `ShowGroupTop ( CROW_TARGET_INFO )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L750) **if_statement** `if ( bOk )`


### CInnerInterface::SetTargetInfoCrowNpc — [L753–774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L753-L774)

`void CInnerInterface::SetTargetInfoCrowNpc ( STARGETID sTargetID ) //Crow Dispaly Info for Npc`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L757) **init_declarator** `bOk(FALSE)`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L758) **call_expression** `GLGaeaClient::GetInstance()`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L758) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L758) **init_declarator** `*pCOPY = GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L759) **if_statement** `if ( !pCOPY )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L759) **return_statement** `return;`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L759) **unary_expression** `!pCOPY`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L761) **assignment_expression** `strName = pCOPY->GetName()`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L761) **call_expression** `pCOPY->GetName()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L763) **binary_expression** `pCOPY->GetCrow() == CROW_MOB`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L763) **binary_expression** `pCOPY->GetCrow() == CROW_MOB /*\|\| pCOPY->GetCrow() == CROW_SUMMON */\|\| pCOPY->GetCrow() == CROW_NPC`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L763) **binary_expression** `pCOPY->GetCrow() == CROW_NPC`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L763) **call_expression** `pCOPY->GetCrow()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L763) **if_statement** `if ( pCOPY->GetCrow() == CROW_MOB /*\|\| pCOPY->GetCrow() == CROW_SUMMON */\|\| pCOPY->GetCrow() == CROW_NPC )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L765) **call_expression** `GLGaeaClient::GetInstance()`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L765) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L765) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L765) **init_declarator** `pCrow = GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L766) **if_statement** `if ( !pCrow )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L766) **return_statement** `return;`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L766) **unary_expression** `!pCrow`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L768) **call_expression** `m_pCrowTargetInfoNpc->SetTargetInfo ( strName )`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L768) **if_statement** `if ( m_pCrowTargetInfoNpc )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L770) **assignment_expression** `bOk = TRUE`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L773) **call_expression** `ShowGroupTop ( CROW_TARGET_INFO_NPC )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L773) **if_statement** `if ( bOk )`


### CInnerInterface::SetTargetInfoCrowPlayer — [L775–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L775-L824)

`void CInnerInterface::SetTargetInfoCrowPlayer ( STARGETID sTargetID ) //Crow Dispaly Info for PC`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L779) **call_expression** `GLGaeaClient::GetInstance()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L779) **call_expression** `GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L779) **init_declarator** `pCHAR = GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L781) **call_expression** `pCHAR->GetLevel()`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L781) **call_expression** `strLevel.Format ( "<string>", pCHAR->GetLevel())`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L783) **call_expression** `COMMENT::CHARCLASS[CharClassToIndex(pCHAR->GetClass())].c_str()`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L783) **call_expression** `CharClassToIndex(pCHAR->GetClass())`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L783) **call_expression** `pCHAR->GetClass()`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L783) **call_expression** `strCombine.Format("<string>",COMMENT::CHARCLASS[CharClassToIndex(pCHAR->GetClass())].c_str())`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L784) **assignment_expression** `strPartyJoined = "<string>"`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L785) **assignment_expression** `strPartyMember = "<string>"`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L786) **assignment_expression** `strPartyM = "<string>"`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L788) **binary_expression** `pCHAR->IsPartyMem() == true`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L788) **call_expression** `pCHAR->IsPartyMem()`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L788) **if_statement** `if(pCHAR->IsPartyMem() == true)`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L789) **call_expression** `strParty.Format ( "<string>", strPartyJoined )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L791) **call_expression** `strParty.Format ( "<string>")`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L793) **binary_expression** `pCHAR->IsPartyMaster() == true`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L793) **call_expression** `pCHAR->IsPartyMaster()`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L793) **if_statement** `if(pCHAR->IsPartyMaster() == true)`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L794) **call_expression** `strPartyNew.Format ( "<string>", strPartyM )`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L795) **binary_expression** `pCHAR->IsPartyMem() == true`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L795) **call_expression** `pCHAR->IsPartyMem()`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L795) **if_statement** `if(pCHAR->IsPartyMem() == true)`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L796) **call_expression** `strPartyNew.Format ( "<string>",strPartyMember )`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L798) **binary_expression** `pCHAR->GetClubName() != "<string>"`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L798) **call_expression** `pCHAR->GetClubName()`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L798) **if_statement** `if(pCHAR->GetClubName() != "<string>")`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L799) **call_expression** `pCHAR->GetClubName()`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L799) **call_expression** `strGuild.Format ( "<string>", pCHAR->GetClubName())`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L801) **call_expression** `strGuild.Format ( "<string>")`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L804) **init_declarator** `bOk(FALSE)`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L805) **call_expression** `GLGaeaClient::GetInstance()`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L805) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L805) **init_declarator** `*pCOPY = GLGaeaClient::GetInstance().GetCopyActor ( sTargetID )`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L806) **if_statement** `if ( !pCOPY )`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L806) **return_statement** `return;`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L806) **unary_expression** `!pCOPY`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L808) **assignment_expression** `strName = pCOPY->GetName()`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L808) **call_expression** `pCOPY->GetName()`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L809) **assignment_expression** `sHP = pCOPY->GetHp()`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L809) **call_expression** `pCOPY->GetHp()`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L811) **binary_expression** `pCOPY->GetCrow() == CROW_PC`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L811) **call_expression** `pCOPY->GetCrow()`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L811) **if_statement** `if ( pCOPY->GetCrow() == CROW_PC )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L814) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax)`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L814) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax) * 100`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L814) **call_expression** `float(sHP.dwMax)`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L814) **call_expression** `float(sHP.dwNow)`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L814) **init_declarator** `fPercent3 = (float(sHP.dwNow) / float(sHP.dwMax) * 100)`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L815) **call_expression** `GLGaeaClient::GetInstance()`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L815) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L815) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L815) **init_declarator** `pCrow = GLGaeaClient::GetInstance().GetActiveMap()->GetCrow ( sTargetID.dwID )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L816) **if_statement** `if ( !pCrow )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L816) **return_statement** `return;`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L816) **unary_expression** `!pCrow`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L817) **binary_expression** `(float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L817) **binary_expression** `float(sHP.dwNow) / float(sHP.dwMax)`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L817) **call_expression** `float(sHP.dwMax)`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L817) **call_expression** `float(sHP.dwNow)`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L817) **init_declarator** `fPercent = (float(sHP.dwNow) / float(sHP.dwMax)) * 100`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L818) **call_expression** `m_pCrowTargetInfoPlayer->SetTargetInfo ( sHP.dwNow, sHP.dwMax, fPercent3,pCHAR->GetSchool(), strCombine, pCHAR->GetLevel(),strPartyMember, strPartyM, strPartyNew, strPartyJoined, strParty, strGuild, strName, sTargetID )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L818) **call_expression** `pCHAR->GetLevel()`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L818) **call_expression** `pCHAR->GetSchool()`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L818) **if_statement** `if ( m_pCrowTargetInfoPlayer )`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L820) **assignment_expression** `bOk = TRUE`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L823) **call_expression** `ShowGroupTop ( CROW_TARGET_INFO_PLAYER )`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L823) **if_statement** `if ( bOk )`


### CInnerInterface::SetMarketWindowOpen — [L827–834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L827-L834)

`void CInnerInterface::SetMarketWindowOpen ( SNATIVEID sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L829) **if_statement** `if ( m_pMarketWindow )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L831) **call_expression** `m_pMarketWindow->InitMarket ( sNativeID )`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L832) **call_expression** `ShowGroupFocus ( MARKET_WINDOW )`


### CInnerInterface::SetStorageWindowOpen — [L836–843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L836-L843)

`void CInnerInterface::SetStorageWindowOpen ( DWORD dwNPCID = 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L838) **if_statement** `if ( m_pStorageWindow )`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L840) **call_expression** `m_pStorageWindow->InitStorage ( dwNPCID )`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L841) **call_expression** `ShowGroupFocus ( STORAGE_WINDOW )`


### CInnerInterface::SetBusWindowOpen — [L845–856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L845-L856)

`void CInnerInterface::SetBusWindowOpen ( const DWORD dwGaeaID, SNpcTalk* pNpcTalk )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L847) **if_statement** `if ( m_pBusWindow )`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L849) **call_expression** `m_pBusWindow->SetBusData ( dwGaeaID, pNpcTalk )`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L849) **if_statement** `if ( !m_pBusWindow->SetBusData ( dwGaeaID, pNpcTalk ) )`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L849) **unary_expression** `!m_pBusWindow->SetBusData ( dwGaeaID, pNpcTalk )`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L851) **return_statement** `return ;`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L854) **call_expression** `ShowGroupFocus ( BUS_WINDOW, true )`


### CInnerInterface::SetDialogueWindowOpen — [L858–876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L858-L876)

`void CInnerInterface::SetDialogueWindowOpen ( STARGETID sCrowID, GLCHARLOGIC* pCHAR )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L860) **if_statement** `if ( m_pDialogueWindow )`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L869) **call_expression** `m_pDialogueWindow->SetDialogueData ( sCrowID, pCHAR )`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L869) **if_statement** `if ( !m_pDialogueWindow->SetDialogueData ( sCrowID, pCHAR ) )`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L869) **unary_expression** `!m_pDialogueWindow->SetDialogueData ( sCrowID, pCHAR )`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L872) **return_statement** `return;`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L874) **call_expression** `ShowGroupFocus ( DIALOGUE_WINDOW )`


### CInnerInterface::PrintMsgText — [L878–900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L878-L900)

`BOOL CInnerInterface::PrintMsgText ( D3DCOLOR dwColor, const char* szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L880) **init_declarator** `MAX_STRLENGTH = 512`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L885) **call_expression** `va_start(argList, szFormat)`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L886) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L887) **call_expression** `va_end(argList)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L889) **call_expression** `GetChat()`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L889) **if_statement** `if ( GetChat() )`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L892) **call_expression** `GetChat()`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L892) **call_expression** `GetChat()->AddStringToSystemMessage ( szBuffer, dwColor, NULL )`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L894) **return_statement** `return TRUE;`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L898) **return_statement** `return FALSE;`


### CInnerInterface::PrintConsoleText — [L902–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L902-L924)

`BOOL CInnerInterface::PrintConsoleText ( const char* szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L904) **init_declarator** `MAX_STRLENGTH = 512`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L909) **call_expression** `va_start(argList, szFormat)`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L910) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L911) **call_expression** `va_end(argList)`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L913) **call_expression** `GetChat()`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L913) **if_statement** `if ( GetChat() )`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L916) **call_expression** `GetChat()`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L916) **call_expression** `GetChat()->AddStringToChatEx ( szBuffer, CHAT_SYSTEM, NULL )`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L918) **return_statement** `return TRUE;`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L922) **return_statement** `return FALSE;`


### CInnerInterface::PrintMsgTextDlg — [L927–950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L927-L950)

`BOOL CInnerInterface::PrintMsgTextDlg ( D3DCOLOR dwColor, const char* szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L929) **init_declarator** `MAX_STRLENGTH = 512`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L934) **call_expression** `va_start(argList, szFormat)`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L935) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L936) **call_expression** `va_end(argList)`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L938) **call_expression** `GetChat()`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L938) **if_statement** `if ( GetChat() )`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L941) **call_expression** `GetChat()`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L941) **call_expression** `GetChat()->AddStringToSystemMessage ( szBuffer, dwColor, NULL )`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L943) **call_expression** `m_pSystemMessageWindow->SetSystemMessage ( szBuffer, dwColor )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L944) **return_statement** `return TRUE;`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L948) **return_statement** `return FALSE;`


### CInnerInterface::PrintConsoleTextDlg — [L952–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L952-L975)

`BOOL CInnerInterface::PrintConsoleTextDlg ( const char* szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L954) **init_declarator** `MAX_STRLENGTH = 512`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L959) **call_expression** `va_start(argList, szFormat)`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L960) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L961) **call_expression** `va_end(argList)`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L963) **call_expression** `GetChat()`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L963) **if_statement** `if ( GetChat() )`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L966) **call_expression** `GetChat()`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L966) **call_expression** `GetChat()->AddStringToChatEx ( szBuffer, CHAT_SYSTEM, NULL )`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L968) **call_expression** `m_pSystemMessageWindow->SetSystemMessage ( szBuffer, NS_UITEXTCOLOR::HOTPINK )`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L969) **return_statement** `return TRUE;`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L973) **return_statement** `return FALSE;`


### CInnerInterface::PrintMsgDlg — [L977–997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L977-L997)

`BOOL CInnerInterface::PrintMsgDlg ( D3DCOLOR dwColor, const char* szFormat, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L979) **call_expression** `GASSERT( szFormat )`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L981) **init_declarator** `MAX_STRLENGTH = 512`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L986) **call_expression** `va_start(argList, szFormat)`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L987) **call_expression** `StringCbVPrintf(szBuffer, MAX_STRLENGTH, szFormat, argList)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L988) **call_expression** `va_end(argList)`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L990) **call_expression** `GASSERT( m_pSystemMessageWindow )`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L991) **if_statement** `if( m_pSystemMessageWindow )`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L993) **call_expression** `m_pSystemMessageWindow->SetSystemMessage( szBuffer, dwColor )`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L994) **return_statement** `return TRUE;`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L996) **return_statement** `return FALSE;`


### CInnerInterface::SetTradeWindowClose — [L999–1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L999-L1003)

`void CInnerInterface::SetTradeWindowClose ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1001) **call_expression** `HideGroup ( TRADE_WINDOW )`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1002) **call_expression** `HideGroup ( TRADEINVENTORY_WINDOW )`


### CInnerInterface::SetTradeWindowCloseReq — [L1005–1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1005-L1011)

`void CInnerInterface::SetTradeWindowCloseReq ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1010) **call_expression** `NETSEND ( (NET_MSG_GENERIC*) &NetMsg )`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1010) **cast_expression** `(NET_MSG_GENERIC*) &NetMsg`


### CInnerInterface::SetFightBegin — [L1013–1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1013-L1017)

`void CInnerInterface::SetFightBegin ( const int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1015) **call_expression** `GetConftDisplayMan()`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1015) **call_expression** `GetConftDisplayMan()->SetFightBegin ( nIndex )`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1016) **call_expression** `ShowGroupTop ( CONFT_DISPLAY_MAN )`


### CInnerInterface::SetFightEnd — [L1019–1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1019-L1023)

`void CInnerInterface::SetFightEnd ( const int nResult )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1021) **call_expression** `GetConftDisplayMan()`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1021) **call_expression** `GetConftDisplayMan()->SetFightEnd ( nResult )`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1022) **call_expression** `ShowGroupTop ( CONFT_DISPLAY_MAN )`


### CInnerInterface::SetStorageWindowClose — [L1025–1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1025-L1029)

`void CInnerInterface::SetStorageWindowClose ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1027) **call_expression** `HideGroup ( STORAGE_WINDOW )`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1028) **call_expression** `HideGroup ( INVENTORY_WINDOW )`


### CInnerInterface::SetClubStorageWindowOpen — [L1031–1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1031-L1038)

`void CInnerInterface::SetClubStorageWindowOpen ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1033) **if_statement** `if ( m_pClubStorageWindow )`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1035) **call_expression** `m_pClubStorageWindow->InitStorage ()`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1036) **call_expression** `ShowGroupFocus ( CLUB_STORAGE_WINDOW )`


### CInnerInterface::SetClubStorageWindowClose — [L1040–1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1040-L1044)

`void CInnerInterface::SetClubStorageWindowClose ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1042) **call_expression** `HideGroup ( CLUB_STORAGE_WINDOW )`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1043) **call_expression** `HideGroup ( INVENTORY_WINDOW )`


### CInnerInterface::SetMarketWindowClose — [L1046–1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1046-L1050)

`void CInnerInterface::SetMarketWindowClose ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1048) **call_expression** `HideGroup ( MARKET_WINDOW )`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1049) **call_expression** `HideGroup ( INVENTORY_WINDOW )`


### CInnerInterface::CLEAR_TEXT — [L1052–1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1052-L1067)

`void CInnerInterface::CLEAR_TEXT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1055) **if_statement** `if ( m_bITEM_INFO_ITEM_LINK_DISPLAY_MODE )`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1057) **call_expression** `m_pInfoDisplayItemLink->ClearText ()`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1059) **if_statement** `if ( m_bITEM_INFO_EX_DISPLAY_MODE )`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1061) **call_expression** `m_pInfoDisplayEx->ClearText ()`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1065) **call_expression** `m_pInfoDisplay->ClearText ()`


### CInnerInterface::RESET_INFO — [L1069–1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1069-L1079)

`void CInnerInterface::RESET_INFO ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1071) **call_expression** `NS_SKILLINFO::RESET ()`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1072) **call_expression** `NS_ITEMINFO::RESET ()`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1073) **call_expression** `m_strGeneralInfoBack.Empty ()`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1075) **if_statement** `if( m_pInfoDisplay )`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1076) **call_expression** `m_pInfoDisplay->ClearText ()`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1078) **assignment_expression** `m_sItemInfoTemp = SITEMCUSTOM()`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1078) **call_expression** `SITEMCUSTOM()`


### CInnerInterface::RESET_INFO_ITEM_LINK — [L1082–1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1082-L1091)

`void CInnerInterface::RESET_INFO_ITEM_LINK ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1084) **call_expression** `NS_ITEMINFO::RESET ()`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1085) **call_expression** `m_strGeneralInfoBack.Empty ()`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1087) **if_statement** `if( m_pInfoDisplayItemLink )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1088) **call_expression** `m_pInfoDisplayItemLink->ClearText ()`


### CInnerInterface::CLEAR_INFO_ITEM_LINK — [L1094–1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1094-L1100)

`void CInnerInterface::CLEAR_INFO_ITEM_LINK ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1096) **assignment_expression** `m_sItemInfoLinkTemp = SITEMCUSTOM()`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1096) **call_expression** `SITEMCUSTOM()`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1098) **call_expression** `RESET_INFO_ITEM_LINK ()`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1099) **call_expression** `HideGroup( INFO_DISPLAY_ITEM_LINK )`


### CInnerInterface::SET_INFO_ITEM_LINK — [L1103–1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1103-L1108)

`void CInnerInterface::SET_INFO_ITEM_LINK ( SITEMCUSTOM sITEM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1105) **assignment_expression** `m_sItemInfoLinkTemp = sITEM`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1106) **call_expression** `RESET_INFO_ITEM_LINK ()`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1107) **call_expression** `SHOW_INFO_ITEM_LINK( m_sItemInfoLinkTemp )`


### CInnerInterface::ADDTEXT_NOSPLIT — [L1110–1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1110-L1125)

`void CInnerInterface::ADDTEXT_NOSPLIT ( const CString& strText, const D3DCOLOR& dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1113) **if_statement** `if ( m_bITEM_INFO_ITEM_LINK_DISPLAY_MODE )`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1115) **call_expression** `m_pInfoDisplayItemLink->AddTextNoSplit ( strText, dwColor )`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1117) **if_statement** `if ( m_bITEM_INFO_EX_DISPLAY_MODE )`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1119) **call_expression** `m_pInfoDisplayEx->AddTextNoSplit ( strText, dwColor )`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1123) **call_expression** `m_pInfoDisplay->AddTextNoSplit ( strText, dwColor )`


### CInnerInterface::ADDTEXT_LONGESTLINE_SPLIT — [L1127–1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1127-L1142)

`void CInnerInterface::ADDTEXT_LONGESTLINE_SPLIT ( const CString& strText, const D3DCOLOR& dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1130) **if_statement** `if ( m_bITEM_INFO_ITEM_LINK_DISPLAY_MODE )`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1132) **call_expression** `m_pInfoDisplayItemLink->AddTextLongestLineSplit ( strText, dwColor )`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1134) **if_statement** `if ( m_bITEM_INFO_EX_DISPLAY_MODE )`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1136) **call_expression** `m_pInfoDisplayEx->AddTextLongestLineSplit ( strText, dwColor )`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1140) **call_expression** `m_pInfoDisplay->AddTextLongestLineSplit ( strText, dwColor )`


### CInnerInterface::SHOW_ITEM_INFO — [L1147–1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1147-L1203)

`void CInnerInterface::SHOW_ITEM_INFO ( SITEMCUSTOM &sItemCustom, BOOL bShopOpen, BOOL bInMarket, BOOL bInPrivateMarket, WORD wPosX, WORD wPosY, SNATIVEID sNpcNativeID /* = SNATIVEID */, BOOL bNPCShop /*= FALSE*/, WORD wNPCShopType /*= 0*/, BOOL bInInventory /*= FALSE*/, BOOL bInCompoundResult/* = FALSE*/, BOOL bCompoundGenerateRandomOption/* = FALSE*/ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1150) **call_expression** `IsMouseInControl ()`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1150) **if_statement** `if ( IsMouseInControl () )`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1150) **return_statement** `return ;`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1155) **call_expression** `IsVisibleGroup ( INFO_DISPLAY )`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1155) **if_statement** `if ( IsVisibleGroup ( INFO_DISPLAY ) )`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1155) **return_statement** `return ;`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1156) **binary_expression** `m_etInfoType != ET_ITEM_INFO`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1156) **if_statement** `if ( m_etInfoType != ET_ITEM_INFO )`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1158) **call_expression** `RESET_INFO ()`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1159) **assignment_expression** `m_etInfoType = ET_ITEM_INFO`
- [L1165–1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1165-L1166) **call_expression** `NS_ITEMINFO::LOAD ( sItemCustom, bShopOpen, bInMarket, bInPrivateMarket, FALSE, wPosX, wPosY, sNpcNativeID, bNPCShop, wNPCShopType, FALSE, bInInventory, bInCompoundResult, bCompoundGenerateRandomOption )`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1167) **assignment_expression** `m_sItemInfoTemp = sItemCustom`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1170) **call_expression** `ShowGroupTop ( INFO_DISPLAY )`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1172) **assignment_expression** `m_bUSING_INFO_DISPLAY = true`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1173) **assignment_expression** `m_bITEM_INFO_ITEM_LINK_DISPLAY_MODE = false`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1176) **call_expression** `IsVisibleGroup ( TRADE_WINDOW )`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1176) **init_declarator** `bTRADE = IsVisibleGroup ( TRADE_WINDOW )`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1179) **binary_expression** `bTRADE \|\| bInMarket`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1179) **binary_expression** `bTRADE \|\| bInMarket \|\| bInPrivateMarket`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1179) **binary_expression** `bTRADE \|\| bInMarket \|\| bInPrivateMarket \|\| bNPCShop`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1179) **if_statement** `if ( bTRADE \|\| bInMarket \|\| bInPrivateMarket \|\| bNPCShop )`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1181) **binary_expression** `nSLOT < SLOT_NSIZE_S_2`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1181) **for_statement** `for( int nSLOT = SLOT_HEADGEAR; nSLOT < SLOT_NSIZE_S_2; ++nSLOT )`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1181) **init_declarator** `nSLOT = SLOT_HEADGEAR`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1181) **update_expression** `++nSLOT`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1183) **call_expression** `GLGaeaClient::GetInstance()`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1183) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1183) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->CHECKSLOT_ITEM ( sItemCustom.sNativeID, (EMSLOT) nSLOT )`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1183) **cast_expression** `(EMSLOT) nSLOT`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1183) **if_statement** `if ( GLGaeaClient::GetInstance().GetCharacter()->CHECKSLOT_ITEM ( sItemCustom.sNativeID, (EMSLOT) nSLOT ) )`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1185) **call_expression** `GLGaeaClient::GetInstance()`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1185) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1185) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->GET_SLOT_ITEM ( (EMSLOT) nSLOT )`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1185) **cast_expression** `(EMSLOT) nSLOT`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1185) **init_declarator** `sItemCustom = GLGaeaClient::GetInstance().GetCharacter()->GET_SLOT_ITEM ( (EMSLOT) nSLOT )`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1186) **binary_expression** `sItemCustom.sNativeID == NATIVEID_NULL ()`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1186) **call_expression** `NATIVEID_NULL ()`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1186) **if_statement** `if ( sItemCustom.sNativeID == NATIVEID_NULL () )`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1186) **return_statement** `return ;`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1188) **assignment_expression** `m_bITEM_INFO_EX_DISPLAY_MODE = true`
- [L1194–1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1194-L1195) **call_expression** `NS_ITEMINFO::LOAD ( sItemCustom, FALSE, FALSE, FALSE, TRUE, wPosX, wPosY, sNpcNativeID, FALSE, 0, FALSE )`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1197) **assignment_expression** `m_bITEM_INFO_EX_DISPLAY_MODE = false`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1199) **call_expression** `ShowGroupTop ( INFO_DISPLAY_EX )`


### CInnerInterface::SHOW_INFO_ITEM_LINK — [L1206–1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1206-L1224)

`void CInnerInterface::SHOW_INFO_ITEM_LINK ( SITEMCUSTOM &sItemCustom )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1208) **call_expression** `IsVisibleGroup ( INFO_DISPLAY_ITEM_LINK )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1208) **if_statement** `if ( IsVisibleGroup ( INFO_DISPLAY_ITEM_LINK ) )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1208) **return_statement** `return ;`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1210) **binary_expression** `m_etInfoType != ET_ITEM_INFO_LINK`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1210) **if_statement** `if ( m_etInfoType != ET_ITEM_INFO_LINK )`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1212) **call_expression** `RESET_INFO_ITEM_LINK ()`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1213) **assignment_expression** `m_etInfoType = ET_ITEM_INFO_LINK`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1216) **assignment_expression** `m_bITEM_INFO_ITEM_LINK_DISPLAY_MODE = true`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1218) **call_expression** `NS_ITEMINFO::LOAD ( sItemCustom, FALSE, FALSE, FALSE, FALSE, 0, 0, SNATIVEID( false ), FALSE, 0, TRUE )`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1218) **call_expression** `SNATIVEID( false )`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1219) **assignment_expression** `m_sItemInfoTemp = sItemCustom`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1221) **assignment_expression** `m_bITEM_INFO_ITEM_LINK_DISPLAY_MODE = false`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1223) **call_expression** `ShowGroupTop ( INFO_DISPLAY_ITEM_LINK )`


### CInnerInterface::SHOW_SKILL_INFO — [L1226–1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1226-L1242)

`void CInnerInterface::SHOW_SKILL_INFO ( SNATIVEID sNativeID, const BOOL bNextLevel )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1228) **call_expression** `IsMouseInControl ()`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1228) **if_statement** `if ( IsMouseInControl () )`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1228) **return_statement** `return ;`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1230) **call_expression** `IsVisibleGroup ( INFO_DISPLAY )`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1230) **if_statement** `if ( IsVisibleGroup ( INFO_DISPLAY ) )`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1230) **return_statement** `return ;`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1231) **binary_expression** `m_etInfoType != ET_SKILL_INFO`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1231) **if_statement** `if ( m_etInfoType != ET_SKILL_INFO )`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1233) **call_expression** `RESET_INFO ()`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1234) **assignment_expression** `m_etInfoType = ET_SKILL_INFO`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1237) **call_expression** `NS_SKILLINFO::LOAD ( sNativeID, bNextLevel )`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1238) **call_expression** `ShowGroupTop ( INFO_DISPLAY )`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1240) **assignment_expression** `m_bUSING_INFO_DISPLAY = true`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1241) **assignment_expression** `m_bITEM_INFO_ITEM_LINK_DISPLAY_MODE = false`


### CInnerInterface::BEGIN_COMMON_LINEINFO_MULTI — [L1244–1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1244-L1261)

`bool CInnerInterface::BEGIN_COMMON_LINEINFO_MULTI ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1246) **call_expression** `IsMouseInControl ()`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1246) **if_statement** `if ( IsMouseInControl () )`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1246) **return_statement** `return false;`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1247) **call_expression** `IsVisibleGroup ( INFO_DISPLAY )`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1247) **if_statement** `if ( IsVisibleGroup ( INFO_DISPLAY ) )`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1247) **return_statement** `return false;`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1248) **binary_expression** `m_etInfoType != ET_GENERAL_INFO`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1248) **if_statement** `if ( m_etInfoType != ET_GENERAL_INFO )`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1250) **call_expression** `RESET_INFO ()`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1251) **assignment_expression** `m_etInfoType = ET_GENERAL_INFO`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1254) **call_expression** `m_strGeneralInfoBack.Empty ()`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1255) **call_expression** `m_pInfoDisplay->ClearText ()`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1257) **assignment_expression** `m_bUSING_INFO_DISPLAY = true`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1258) **assignment_expression** `m_bITEM_INFO_ITEM_LINK_DISPLAY_MODE = false`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1260) **return_statement** `return true;`


### CInnerInterface::ADD_COMMON_LINEINFO_MULTI — [L1263–1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1263-L1270)

`bool CInnerInterface::ADD_COMMON_LINEINFO_MULTI ( const CString& strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1265) **call_expression** `IsVisibleGroup ( INFO_DISPLAY )`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1265) **if_statement** `if ( IsVisibleGroup ( INFO_DISPLAY ) )`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1265) **return_statement** `return false;`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1267) **call_expression** `m_pInfoDisplay->AddTextNoSplit ( strText, dwColor )`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1269) **return_statement** `return true;`


### CInnerInterface::END_COMMON_LINEINFO_MULTI — [L1272–1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1272-L1275)

`void CInnerInterface::END_COMMON_LINEINFO_MULTI ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1274) **call_expression** `ShowGroupTop ( INFO_DISPLAY )`


### CInnerInterface::SHOW_COMMON_LINEINFO — [L1277–1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1277-L1301)

`void CInnerInterface::SHOW_COMMON_LINEINFO ( const CString& strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1279) **call_expression** `IsMouseInControl ()`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1279) **if_statement** `if ( IsMouseInControl () )`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1279) **return_statement** `return ;`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1280) **call_expression** `IsVisibleGroup ( INFO_DISPLAY )`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1280) **if_statement** `if ( IsVisibleGroup ( INFO_DISPLAY ) )`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1280) **return_statement** `return ;`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1281) **binary_expression** `m_etInfoType != ET_GENERAL_INFO`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1281) **if_statement** `if ( m_etInfoType != ET_GENERAL_INFO )`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1283) **call_expression** `RESET_INFO ()`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1284) **assignment_expression** `m_etInfoType = ET_GENERAL_INFO`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1287) **call_expression** `strText.GetLength()`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1287) **if_statement** `if ( !strText.GetLength() )`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1287) **return_statement** `return ;`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1287) **unary_expression** `!strText.GetLength()`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1289) **binary_expression** `m_strGeneralInfoBack != strText`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1289) **if_statement** `if ( m_strGeneralInfoBack != strText )`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1291) **call_expression** `m_pInfoDisplay->ClearText ()`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1292) **call_expression** `m_pInfoDisplay->AddTextNoSplit ( strText, dwColor )`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1294) **assignment_expression** `m_strGeneralInfoBack = strText`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1297) **call_expression** `ShowGroupTop ( INFO_DISPLAY )`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1299) **assignment_expression** `m_bUSING_INFO_DISPLAY = true`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1300) **assignment_expression** `m_bITEM_INFO_ITEM_LINK_DISPLAY_MODE = false`


### CInnerInterface::SHOW_COMMON_LINEINFO_SPLIT — [L1303–1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterfaceSimple.cpp#L1303-L1338)

`void CInnerInterface::SHOW_COMMON_LINEINFO_SPLIT ( const CString& strText, D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
