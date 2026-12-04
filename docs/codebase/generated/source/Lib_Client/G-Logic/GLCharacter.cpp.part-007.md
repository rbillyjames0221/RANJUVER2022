# RanSource/Lib_Client/G-Logic/GLCharacter.cpp — part 7

[Back to file index](GLCharacter.cpp.md)

- [L5306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5306) **call_expression** `GLItemMan::GetInstance()`
- [L5306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5306) **call_expression** `GLItemMan::GetInstance().GetItem(GET_SLOT_ITEM(emLHand).sNativeID)`
- [L5306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5306) **call_expression** `VALID_SLOT_ITEM(emLHand)`
- [L5306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5306) **if_statement** `if ( VALID_SLOT_ITEM(emLHand) )`
- [L5307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5307) **binary_expression** `pLHAND && pLHAND->sBasicOp.emItemType == ITEM_ARROW`
- [L5307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5307) **binary_expression** `pLHAND->sBasicOp.emItemType == ITEM_ARROW`
- [L5307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5307) **if_statement** `if ( pLHAND && pLHAND->sBasicOp.emItemType == ITEM_ARROW )`
- [L5309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5309) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L5309–5314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5309-L5314) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( pLHAND->GetTargetEffect(), matEffect, &sTargetID )`
- [L5309–5314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5309-L5314) **init_declarator** `* pEffSingleG = DxEffGroupPlayer::GetInstance().NewEffGroup ( pLHAND->GetTargetEffect(), matEffect, &sTargetID )`
- [L5311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5311) **call_expression** `pLHAND->GetTargetEffect()`
- [L5316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5316) **if_statement** `if ( pEffSingleG )`
- [L5318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5318) **call_expression** `GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT)`
- [L5318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5318) **call_expression** `pEffSingleG->AddEffAfter ( EFFASINGLE, GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT) )`
- [L5319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5319) **call_expression** `pEffSingleG->AddEffAfter ( EFFABODY, std::string(pLHAND->GetTargBodyEffect()) )`
- [L5319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5319) **call_expression** `pLHAND->GetTargBodyEffect()`
- [L5319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5319) **call_expression** `std::string(pLHAND->GetTargBodyEffect())`
- [L5320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5320) **call_expression** `pEffSingleG->AddEffAfter ( EFFABODY, GLCONST_CHAR::strAMBIENT_EFFECT )`
- [L5325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5325) **binary_expression** `pItem->sSuitOp.emAttack == ITEMATT_GUN`
- [L5325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5325) **if_statement** `if ( pItem->sSuitOp.emAttack == ITEMATT_GUN \|\| pItem->sSuitOp.emAttack == ITEMATT_RAILGUN \|\| pItem->sSuitOp.emAttack == ITEMATT_PORTALGUN )`
- [L5325–5326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5325-L5326) **binary_expression** `pItem->sSuitOp.emAttack == ITEMATT_GUN \|\| pItem->sSuitOp.emAttack == ITEMATT_RAILGUN`
- [L5325–5327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5325-L5327) **binary_expression** `pItem->sSuitOp.emAttack == ITEMATT_GUN \|\| pItem->sSuitOp.emAttack == ITEMATT_RAILGUN \|\| pItem->sSuitOp.emAttack == ITEMATT_PORTALGUN`
- [L5326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5326) **binary_expression** `pItem->sSuitOp.emAttack == ITEMATT_RAILGUN`
- [L5327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5327) **binary_expression** `pItem->sSuitOp.emAttack == ITEMATT_PORTALGUN`
- [L5329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5329) **call_expression** `GetCurLHand()`
- [L5329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5329) **init_declarator** `emLHand = GetCurLHand()`
- [L5331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5331) **init_declarator** `*pLHAND = NULL`
- [L5332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5332) **assignment_expression** `pLHAND = GLItemMan::GetInstance().GetItem(GET_SLOT_ITEM(emLHand).sNativeID)`
- [L5332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5332) **call_expression** `GET_SLOT_ITEM(emLHand)`
- [L5332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5332) **call_expression** `GLItemMan::GetInstance()`
- [L5332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5332) **call_expression** `GLItemMan::GetInstance().GetItem(GET_SLOT_ITEM(emLHand).sNativeID)`
- [L5332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5332) **call_expression** `VALID_SLOT_ITEM(emLHand)`
- [L5332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5332) **if_statement** `if ( VALID_SLOT_ITEM(emLHand) )`
- [L5333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5333) **binary_expression** `pLHAND && pLHAND->sBasicOp.emItemType == ITEM_BULLET`
- [L5333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5333) **binary_expression** `pLHAND->sBasicOp.emItemType == ITEM_BULLET`
- [L5333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5333) **if_statement** `if ( pLHAND && pLHAND->sBasicOp.emItemType == ITEM_BULLET )`
- [L5335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5335) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L5335–5340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5335-L5340) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( pLHAND->GetTargetEffect(), matEffect, &sTargetID )`
- [L5335–5340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5335-L5340) **init_declarator** `* pEffSingleG = DxEffGroupPlayer::GetInstance().NewEffGroup ( pLHAND->GetTargetEffect(), matEffect, &sTargetID )`
- [L5337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5337) **call_expression** `pLHAND->GetTargetEffect()`
- [L5342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5342) **if_statement** `if ( pEffSingleG )`
- [L5344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5344) **call_expression** `GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT)`
- [L5344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5344) **call_expression** `pEffSingleG->AddEffAfter ( EFFASINGLE, GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT) )`
- [L5345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5345) **call_expression** `pEffSingleG->AddEffAfter ( EFFABODY, std::string(pLHAND->GetTargBodyEffect()) )`
- [L5345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5345) **call_expression** `pLHAND->GetTargBodyEffect()`
- [L5345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5345) **call_expression** `std::string(pLHAND->GetTargBodyEffect())`
- [L5346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5346) **call_expression** `pEffSingleG->AddEffAfter ( EFFABODY, GLCONST_CHAR::strAMBIENT_EFFECT )`
- [L5356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5356) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L5356–5361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5356-L5361) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT), matEffect, &sTargetID )`
- [L5358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5358) **call_expression** `GLCONST_CHAR::GETSTRIKE_EFFECT(emELEMENT)`
- [L5363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5363) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L5363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5363) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffBody ( GLCONST_CHAR::strAMBIENT_EFFECT.c_str(), &sTargetID, &vDir )`
- [L5363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5363) **call_expression** `GLCONST_CHAR::strAMBIENT_EFFECT.c_str()`


### GLCharacter::AttackProc — [L5367–5397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5367-L5397)

`BOOL GLCharacter::AttackProc ( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5369) **assignment_expression** `m_fattTIMER += fElapsedTime * m_fSTATE_MOVE`
- [L5369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5369) **binary_expression** `fElapsedTime * m_fSTATE_MOVE`
- [L5370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5370) **call_expression** `GASSERT(m_pSkinChar->GETCURANIMNODE())`
- [L5370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5370) **call_expression** `m_pSkinChar->GETCURANIMNODE()`
- [L5372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5372) **call_expression** `m_pSkinChar->GETCURANIMNODE()`
- [L5372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5372) **init_declarator** `pAnicontNode = m_pSkinChar->GETCURANIMNODE()`
- [L5373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5373) **call_expression** `GASSERT(pAnicontNode)`
- [L5374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5374) **init_declarator** `pAnimCont = pAnicontNode->pAnimCont`
- [L5376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5376) **binary_expression** `pAnimCont->m_wStrikeCount == 0`
- [L5376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5376) **if_statement** `if ( pAnimCont->m_wStrikeCount == 0 )`
- [L5376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5376) **return_statement** `return FALSE;`
- [L5378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5378) **binary_expression** `m_fattTIMER*UNITANIKEY_PERSEC`
- [L5378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5378) **call_expression** `DWORD(m_fattTIMER*UNITANIKEY_PERSEC)`
- [L5378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5378) **init_declarator** `dwThisKey = DWORD(m_fattTIMER*UNITANIKEY_PERSEC)`
- [L5380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5380) **init_declarator** `dwStrikeKey = pAnimCont->m_sStrikeEff[m_nattSTEP].m_dwFrame`
- [L5381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5381) **binary_expression** `m_nattSTEP < pAnimCont->m_wStrikeCount`
- [L5381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5381) **if_statement** `if ( m_nattSTEP < pAnimCont->m_wStrikeCount )`
- [L5383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5383) **binary_expression** `dwThisKey>=dwStrikeKey`
- [L5383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5383) **if_statement** `if ( dwThisKey>=dwStrikeKey )`
- [L5385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5385) **call_expression** `GLGaeaClient::GetInstance()`
- [L5385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5385) **call_expression** `GLGaeaClient::GetInstance().IsVisibleCV(m_sTargetID)`
- [L5385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5385) **if_statement** `if ( GLGaeaClient::GetInstance().IsVisibleCV(m_sTargetID) )`
- [L5389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5389) **call_expression** `AttackEffect ( pAnimCont->m_sStrikeEff[m_nattSTEP] )`
- [L5392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5392) **update_expression** `m_nattSTEP++`
- [L5396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5396) **return_statement** `return TRUE;`


### GLCharacter::IsReActionable — [L5402–5704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5402-L5704)

`BOOL GLCharacter::IsReActionable ( const STARGETID &sTargetID, BOOL bENEMY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5404) **call_expression** `GLGaeaClient::GetInstance()`
- [L5404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5404) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor(sTargetID)`
- [L5404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5404) **init_declarator** `*pTARGET = GLGaeaClient::GetInstance().GetCopyActor(sTargetID)`
- [L5406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5406) **if_statement** `if ( !pTARGET )`
- [L5406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5406) **return_statement** `return false;`
- [L5406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5406) **unary_expression** `!pTARGET`
- [L5408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5408) **call_expression** `pTARGET->GetCrow()`
- [L5408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5408) **init_declarator** `emCROW = pTARGET->GetCrow()`
- [L5410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5410) **init_declarator** `breaction(true)`
- [L5411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5411) **if_statement** `if ( bENEMY )`
- [L5413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5413) **switch_statement** `switch ( emCROW )`
- [L5415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5415) **case_statement** `case CROW_PC`
- [L5417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5417) **call_expression** `GLGaeaClient::GetInstance()`
- [L5417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5417) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L5417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5417) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L5418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5418) **call_expression** `GLGaeaClient::GetInstance()`
- [L5418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5418) **call_expression** `GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L5418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5418) **init_declarator** `pCHAR = GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L5421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5421) **init_declarator** `bCaptureTheFlag = FALSE`
- [L5422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5422) **if_statement** `if ( pLand )`
- [L5423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5423) **assignment_expression** `bCaptureTheFlag = pLand->m_bPVPCaptureTheFlagMap`
- [L5425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5425) **call_expression** `pCHAR->GetCharData()`
- [L5425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5425) **init_declarator** `&sCHARDATA_TAR = pCHAR->GetCharData()`
- [L5427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5427) **binary_expression** `IsSafeZone() \|\| pTARGET->IsSafeZone()`
- [L5427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5427) **call_expression** `IsSafeZone()`
- [L5427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5427) **call_expression** `pTARGET->IsSafeZone()`
- [L5427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5427) **if_statement** `if ( IsSafeZone() \|\| pTARGET->IsSafeZone() )`
- [L5427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5427) **return_statement** `return false;`
- [L5429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5429) **if_statement** `if ( !GLCONST_CHAR::bSCHOOL_FREE_PK_Z_FORCED )`
- [L5429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5429) **unary_expression** `!GLCONST_CHAR::bSCHOOL_FREE_PK_Z_FORCED`
- [L5431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5431) **call_expression** `GLGaeaClient::GetInstance()`
- [L5431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5431) **call_expression** `GLGaeaClient::GetInstance().IsSchoolFreePk ()`
- [L5431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5431) **init_declarator** `bSCHOOL_FREEPK = GLGaeaClient::GetInstance().IsSchoolFreePk ()`
- [L5434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5434) **binary_expression** `bSCHOOL_FREEPK && m_wSchool!=sCHARDATA_TAR.wSchool`
- [L5434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5434) **binary_expression** `bSCHOOL_FREEPK && m_wSchool!=sCHARDATA_TAR.wSchool && !bCaptureTheFlag`
- [L5434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5434) **binary_expression** `m_wSchool!=sCHARDATA_TAR.wSchool`
- [L5434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5434) **if_statement** `if ( bSCHOOL_FREEPK && m_wSchool!=sCHARDATA_TAR.wSchool && !bCaptureTheFlag )`
- [L5434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5434) **unary_expression** `!bCaptureTheFlag`
- [L5436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5436) **return_statement** `return true;`
- [L5442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5442) **call_expression** `GLGaeaClient::GetInstance()`
- [L5442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5442) **call_expression** `GLGaeaClient::GetInstance().IsBRIGHTEVENT()`
- [L5442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5442) **init_declarator** `bBRIGHTEVENT = GLGaeaClient::GetInstance().IsBRIGHTEVENT()`
- [L5443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5443) **binary_expression** `bBRIGHTEVENT && !bCaptureTheFlag`
- [L5443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5443) **if_statement** `if( bBRIGHTEVENT && !bCaptureTheFlag )`
- [L5443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5443) **unary_expression** `!bCaptureTheFlag`
- [L5445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5445) **return_statement** `return true;`
- [L5449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5449) **binary_expression** `pLand && pLand->IsClubBattleZone()`
- [L5449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5449) **call_expression** `pLand->IsClubBattleZone()`
- [L5449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5449) **if_statement** `if ( pLand && pLand->IsClubBattleZone() )`
- [L5451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5451) **call_expression** `m_sCLUB.IsBattle( pCHAR->GETCLUBID() )`
- [L5451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5451) **call_expression** `pCHAR->GETCLUBID()`
- [L5451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5451) **if_statement** `if ( m_sCLUB.IsBattle( pCHAR->GETCLUBID() ) )`
- [L5451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5451) **return_statement** `return true;`
- [L5452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5452) **call_expression** `m_sCLUB.IsBattleAlliance( pCHAR->GETALLIANCEID() )`
- [L5452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5452) **call_expression** `pCHAR->GETALLIANCEID()`
- [L5452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5452) **if_statement** `if ( m_sCLUB.IsBattleAlliance( pCHAR->GETALLIANCEID() ) )`
- [L5452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5452) **return_statement** `return true;`
- [L5457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5457) **assignment_expression** `breaction = ISCONFRONT_TAR ( sTargetID )`
- [L5457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5457) **call_expression** `ISCONFRONT_TAR ( sTargetID )`
- [L5460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5460) **assignment_expression** `breaction = IS_PLAYHOSTILE ( pTARGET->GetCharID() )`
- [L5460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5460) **call_expression** `IS_PLAYHOSTILE ( pTARGET->GetCharID() )`
- [L5460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5460) **call_expression** `pTARGET->GetCharID()`
- [L5460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5460) **if_statement** `if ( !breaction )`
- [L5460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5460) **unary_expression** `!breaction`
- [L5462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5462) **if_statement** `if ( !breaction )`
- [L5462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5462) **unary_expression** `!breaction`
- [L5465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5465) **if_statement** `if ( pLand )`
- [L5467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5467) **if_statement** `if ( pLand->m_bClubBattle )`
- [L5469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5469) **call_expression** `GLGaeaClient::GetInstance()`
- [L5469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5469) **call_expression** `GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5469) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5470) **call_expression** `m_sCLUB.IsAllianceGuild ( pCLIENT->GETCLUBID() )`
- [L5470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5470) **call_expression** `pCLIENT->GETCLUBID()`
- [L5470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5470) **init_declarator** `bAlliance = m_sCLUB.IsAllianceGuild ( pCLIENT->GETCLUBID() )`
- [L5472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5472) **if_statement** `if ( bAlliance )`
- [L5473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5473) **assignment_expression** `breaction = false`
- [L5475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5475) **assignment_expression** `breaction = true`
- [L5477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5477) **if_statement** `if ( pLand->m_bClubDeathMatch )`
- [L5479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5479) **call_expression** `GLGaeaClient::GetInstance()`
- [L5479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5479) **call_expression** `GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5479) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5480) **assignment_expression** `breaction = false`
- [L5480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5480) **binary_expression** `m_sCLUB.m_dwID == pCLIENT->GETCLUBID()`
- [L5480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5480) **call_expression** `pCLIENT->GETCLUBID()`
- [L5480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5480) **if_statement** `if ( m_sCLUB.m_dwID == pCLIENT->GETCLUBID() )`
- [L5481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5481) **assignment_expression** `breaction = true`
- [L5484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5484) **if_statement** `if ( pLand->m_bPVPTyrannyMap )`
- [L5486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5486) **call_expression** `GLGaeaClient::GetInstance()`
- [L5486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5486) **call_expression** `GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5486) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5487) **assignment_expression** `breaction = false`
- [L5487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5487) **binary_expression** `m_wSchool == pCLIENT->GetCharData().wSchool`
- [L5487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5487) **call_expression** `pCLIENT->GetCharData()`
- [L5487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5487) **if_statement** `if ( m_wSchool == pCLIENT->GetCharData().wSchool )`
- [L5488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5488) **assignment_expression** `breaction = true`
- [L5491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5491) **if_statement** `if ( pLand->m_bPVPSchoolWarsMap )`
- [L5493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5493) **call_expression** `GLGaeaClient::GetInstance()`
- [L5493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5493) **call_expression** `GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5493) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5494) **assignment_expression** `breaction = false`
- [L5494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5494) **binary_expression** `m_wSchool == pCLIENT->GetCharData().wSchool`
- [L5494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5494) **call_expression** `pCLIENT->GetCharData()`
- [L5494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5494) **if_statement** `if ( m_wSchool == pCLIENT->GetCharData().wSchool )`
- [L5495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5495) **assignment_expression** `breaction = true`
- [L5498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5498) **if_statement** `if ( pLand->m_bPVPCaptureTheFlagMap )`
- [L5500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5500) **call_expression** `GLGaeaClient::GetInstance()`
- [L5500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5500) **call_expression** `GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5500) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5501) **if_statement** `if ( pCLIENT )`
- [L5502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5502) **binary_expression** `m_wCaptureTheFlagTeam == pCLIENT->GetCharData().m_wCaptureTheFlagTeam`
- [L5502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5502) **call_expression** `pCLIENT->GetCharData()`
- [L5502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5502) **if_statement** `if ( m_wCaptureTheFlagTeam == pCLIENT->GetCharData().m_wCaptureTheFlagTeam )`
- [L5503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5503) **assignment_expression** `breaction = false`
- [L5505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5505) **assignment_expression** `breaction = true`
- [L5512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5512) **break_statement** `break;`
- [L5514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5514) **case_statement** `case CROW_MOB`
- [L5516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5516) **assignment_expression** `breaction = false`
- [L5516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5516) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L5516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5516) **if_statement** `if ( m_sCONFTING.IsCONFRONTING() )`
- [L5517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5517) **assignment_expression** `breaction = false`
- [L5517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5517) **call_expression** `IsSafeZone()`
- [L5517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5517) **if_statement** `if ( IsSafeZone() )`
- [L5518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5518) **assignment_expression** `breaction = true`
- [L5521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5521) **call_expression** `GLGaeaClient::GetInstance()`
- [L5521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5521) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L5521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5521) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L5522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5522) **binary_expression** `pLand && pLand->m_bPVPTyrannyMap`
- [L5522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5522) **if_statement** `if ( pLand && pLand->m_bPVPTyrannyMap )`
- [L5524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5524) **call_expression** `pLand->GetCrow( sTargetID.dwID )`
- [L5524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5524) **init_declarator** `pCrowClient = pLand->GetCrow( sTargetID.dwID )`
- [L5525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5525) **if_statement** `if ( pCrowClient && pCrowClient->m_wTyrannyOwner != TYRANNY_SCHOOL_SIZE && pCrowClient->m_wTyrannyOwner == m_wSchool )`
- [L5525–5526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5525-L5526) **binary_expression** `pCrowClient && pCrowClient->m_wTyrannyOwner != TYRANNY_SCHOOL_SIZE`
- [L5525–5527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5525-L5527) **binary_expression** `pCrowClient && pCrowClient->m_wTyrannyOwner != TYRANNY_SCHOOL_SIZE && pCrowClient->m_wTyrannyOwner == m_wSchool`
- [L5526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5526) **binary_expression** `pCrowClient->m_wTyrannyOwner != TYRANNY_SCHOOL_SIZE`
- [L5527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5527) **binary_expression** `pCrowClient->m_wTyrannyOwner == m_wSchool`
- [L5529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5529) **assignment_expression** `breaction = false`
- [L5532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5532) **break_statement** `break;`
- [L5535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5535) **case_statement** `case CROW_SUMMON`
- [L5537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5537) **call_expression** `GLGaeaClient::GetInstance()`
- [L5537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5537) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L5537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5537) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L5540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5540) **init_declarator** `bCaptureTheFlag = FALSE`
- [L5541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5541) **if_statement** `if ( pLand )`
- [L5542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5542) **assignment_expression** `bCaptureTheFlag = pLand->m_bPVPCaptureTheFlagMap`
- [L5544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5544) **call_expression** `GLGaeaClient::GetInstance()`
- [L5544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5544) **call_expression** `GLGaeaClient::GetInstance().GetSummon ( sTargetID.dwID )`
- [L5544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5544) **init_declarator** `psummon_any = GLGaeaClient::GetInstance().GetSummon ( sTargetID.dwID )`
- [L5545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5545) **binary_expression** `psummon_any && psummon_any->IsTargetReady()`
- [L5545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5545) **call_expression** `psummon_any->IsTargetReady()`
- [L5545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5545) **if_statement** `if ( psummon_any && psummon_any->IsTargetReady() )`
- [L5547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5547) **call_expression** `GLGaeaClient::GetInstance()`
- [L5547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5547) **call_expression** `GLGaeaClient::GetInstance().GetChar ( psummon_any->m_dwOwner )`
- [L5547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5547) **init_declarator** `pchar_client = GLGaeaClient::GetInstance().GetChar ( psummon_any->m_dwOwner )`
- [L5548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5548) **if_statement** `if ( pchar_client )`
- [L5550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5550) **binary_expression** `IsSafeZone() \|\| pchar_client->IsSafeZone()`
- [L5550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5550) **call_expression** `IsSafeZone()`
- [L5550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5550) **call_expression** `pchar_client->IsSafeZone()`
- [L5550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5550) **if_statement** `if ( IsSafeZone() \|\| pchar_client->IsSafeZone() )`
- [L5550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5550) **return_statement** `return false;`
- [L5552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5552) **if_statement** `if ( !GLCONST_CHAR::bSCHOOL_FREE_PK_Z_FORCED )`
- [L5552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5552) **unary_expression** `!GLCONST_CHAR::bSCHOOL_FREE_PK_Z_FORCED`
- [L5555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5555) **binary_expression** `GLGaeaClient::GetInstance().IsSchoolFreePk () && m_wSchool!=pchar_client->GetCharData().wSchool`
- [L5555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5555) **binary_expression** `GLGaeaClient::GetInstance().IsSchoolFreePk () && m_wSchool!=pchar_client->GetCharData().wSchool && !bCaptureTheFlag`
- [L5555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5555) **binary_expression** `m_wSchool!=pchar_client->GetCharData().wSchool`
- [L5555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5555) **call_expression** `GLGaeaClient::GetInstance()`
- [L5555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5555) **call_expression** `GLGaeaClient::GetInstance().IsSchoolFreePk ()`
- [L5555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5555) **call_expression** `pchar_client->GetCharData()`
- [L5555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5555) **if_statement** `if ( GLGaeaClient::GetInstance().IsSchoolFreePk () && m_wSchool!=pchar_client->GetCharData().wSchool && !bCaptureTheFlag )`
- [L5555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5555) **unary_expression** `!bCaptureTheFlag`
- [L5556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5556) **return_statement** `return true;`
- [L5561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5561) **call_expression** `GLGaeaClient::GetInstance()`
- [L5561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5561) **call_expression** `GLGaeaClient::GetInstance().IsBRIGHTEVENT()`
- [L5561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5561) **init_declarator** `bBRIGHTEVENT = GLGaeaClient::GetInstance().IsBRIGHTEVENT()`
- [L5562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5562) **binary_expression** `bBRIGHTEVENT && !bCaptureTheFlag`
- [L5562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5562) **if_statement** `if( bBRIGHTEVENT && !bCaptureTheFlag )`
- [L5562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5562) **return_statement** `return true;`
- [L5562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5562) **unary_expression** `!bCaptureTheFlag`
- [L5565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5565) **call_expression** `GLGaeaClient::GetInstance()`
- [L5565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5565) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L5565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5565) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L5567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5567) **binary_expression** `pLand && pLand->IsClubBattleZone()`
- [L5567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5567) **call_expression** `pLand->IsClubBattleZone()`
- [L5567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5567) **if_statement** `if ( pLand && pLand->IsClubBattleZone() )`
- [L5569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5569) **call_expression** `m_sCLUB.IsBattle( pchar_client->GETCLUBID() )`
- [L5569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5569) **call_expression** `pchar_client->GETCLUBID()`
- [L5569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5569) **if_statement** `if ( m_sCLUB.IsBattle( pchar_client->GETCLUBID() ) )`
- [L5569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5569) **return_statement** `return true;`
- [L5570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5570) **call_expression** `m_sCLUB.IsBattleAlliance( pchar_client->GETALLIANCEID() )`
- [L5570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5570) **call_expression** `pchar_client->GETALLIANCEID()`
- [L5570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5570) **if_statement** `if ( m_sCLUB.IsBattleAlliance( pchar_client->GETALLIANCEID() ) )`
- [L5570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5570) **return_statement** `return true;`
- [L5576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5576) **assignment_expression** `starget_id_owner.dwID = pchar_client->GetCtrlID()`
- [L5576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5576) **call_expression** `pchar_client->GetCtrlID()`
- [L5577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5577) **assignment_expression** `starget_id_owner.emCrow = pchar_client->GetCrow()`
- [L5577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5577) **call_expression** `pchar_client->GetCrow()`
- [L5579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5579) **assignment_expression** `breaction = ISCONFRONT_TAR ( starget_id_owner )`
- [L5579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5579) **call_expression** `ISCONFRONT_TAR ( starget_id_owner )`
- [L5582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5582) **assignment_expression** `breaction = IS_PLAYHOSTILE ( pchar_client->GetCharID() )`
- [L5582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5582) **call_expression** `IS_PLAYHOSTILE ( pchar_client->GetCharID() )`
- [L5582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5582) **call_expression** `pchar_client->GetCharID()`
- [L5582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5582) **if_statement** `if ( !breaction )`
- [L5582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5582) **unary_expression** `!breaction`
- [L5584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5584) **if_statement** `if ( !breaction )`
- [L5584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5584) **unary_expression** `!breaction`
- [L5587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5587) **if_statement** `if ( pLand )`
- [L5589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5589) **if_statement** `if ( pLand->m_bClubBattle )`
- [L5591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5591) **call_expression** `m_sCLUB.IsAllianceGuild ( pchar_client->GETCLUBID() )`
- [L5591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5591) **call_expression** `pchar_client->GETCLUBID()`
- [L5591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5591) **init_declarator** `bAlliance = m_sCLUB.IsAllianceGuild ( pchar_client->GETCLUBID() )`
- [L5593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5593) **if_statement** `if ( bAlliance )`
- [L5594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5594) **assignment_expression** `breaction = false`
- [L5596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5596) **assignment_expression** `breaction = true`
- [L5598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5598) **if_statement** `if ( pLand->m_bClubDeathMatch )`
- [L5600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5600) **assignment_expression** `breaction = false`
- [L5600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5600) **binary_expression** `m_sCLUB.m_dwID == pchar_client->GETCLUBID()`
- [L5600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5600) **call_expression** `pchar_client->GETCLUBID()`
- [L5600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5600) **if_statement** `if ( m_sCLUB.m_dwID == pchar_client->GETCLUBID() )`
- [L5601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5601) **assignment_expression** `breaction = true`
- [L5604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5604) **if_statement** `if ( pLand->m_bPVPTyrannyMap )`
- [L5606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5606) **assignment_expression** `breaction = false`
- [L5606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5606) **binary_expression** `m_wSchool == pchar_client->GetCharData().wSchool`
- [L5606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5606) **call_expression** `pchar_client->GetCharData()`
- [L5606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5606) **if_statement** `if ( m_wSchool == pchar_client->GetCharData().wSchool )`
- [L5607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5607) **assignment_expression** `breaction = true`
- [L5610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5610) **if_statement** `if ( pLand->m_bPVPSchoolWarsMap )`
- [L5612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5612) **assignment_expression** `breaction = false`
- [L5612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5612) **binary_expression** `m_wSchool == pchar_client->GetCharData().wSchool`
- [L5612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5612) **call_expression** `pchar_client->GetCharData()`
- [L5612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5612) **if_statement** `if ( m_wSchool == pchar_client->GetCharData().wSchool )`
- [L5613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5613) **assignment_expression** `breaction = true`
- [L5616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5616) **if_statement** `if ( pLand->m_bPVPCaptureTheFlagMap )`
- [L5618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5618) **binary_expression** `m_wCaptureTheFlagTeam == pchar_client->GetCharData().m_wCaptureTheFlagTeam`
- [L5618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5618) **call_expression** `pchar_client->GetCharData()`
- [L5618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5618) **if_statement** `if ( m_wCaptureTheFlagTeam == pchar_client->GetCharData().m_wCaptureTheFlagTeam )`
- [L5619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5619) **assignment_expression** `breaction = false`
- [L5621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5621) **assignment_expression** `breaction = true`
- [L5627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5627) **break_statement** `break;`
- [L5629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5629) **case_statement** `case CROW_NPC`
- [L5630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5630) **assignment_expression** `breaction = false`
- [L5631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5631) **break_statement** `break;`
- [L5633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5633) **case_statement** `case CROW_MATERIAL`
- [L5634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5634) **assignment_expression** `breaction = false`
- [L5635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5635) **break_statement** `break;`
- [L5639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5639) **case_statement** `default`
- [L5640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5640) **assignment_expression** `breaction = false`
- [L5641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5641) **break_statement** `break;`
- [L5646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5646) **switch_statement** `switch ( emCROW )`
- [L5648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5648) **case_statement** `case CROW_PC`
- [L5651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5651) **assignment_expression** `breaction = !IS_PLAYHOSTILE ( pTARGET->GetCharID() )`
- [L5651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5651) **call_expression** `IS_PLAYHOSTILE ( pTARGET->GetCharID() )`
- [L5651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5651) **call_expression** `pTARGET->GetCharID()`
- [L5651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5651) **unary_expression** `!IS_PLAYHOSTILE ( pTARGET->GetCharID() )`
- [L5653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5653) **call_expression** `GLGaeaClient::GetInstance()`
- [L5653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5653) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L5653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5653) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L5654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5654) **binary_expression** `pLand && ( pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch \|\| pLand->IsFreePK() )`
- [L5654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5654) **binary_expression** `pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch`
- [L5654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5654) **binary_expression** `pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch \|\| pLand->IsFreePK()`
- [L5654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5654) **call_expression** `pLand->IsFreePK()`
- [L5654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5654) **if_statement** `if ( pLand && ( pLand->m_bClubBattle \|\| pLand->m_bClubDeathMatch \|\| pLand->IsFreePK() ) )`
- [L5656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5656) **call_expression** `GLGaeaClient::GetInstance()`
- [L5656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5656) **call_expression** `GLGaeaClient::GetInstance().GetChar(sTargetID.dwID)`
- [L5656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5656) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar(sTargetID.dwID)`
- [L5657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5657) **assignment_expression** `breaction = (pCLIENT->GETCLUBID()==m_dwGuild)`
- [L5657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5657) **binary_expression** `pCLIENT->GETCLUBID()==m_dwGuild`
- [L5657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5657) **call_expression** `pCLIENT->GETCLUBID()`
- [L5661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5661) **binary_expression** `pLand && pLand->m_bPVPTyrannyMap`
- [L5661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5661) **if_statement** `if ( pLand && pLand->m_bPVPTyrannyMap )`
- [L5663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5663) **call_expression** `GLGaeaClient::GetInstance()`
- [L5663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5663) **call_expression** `GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5663) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5664) **assignment_expression** `breaction = ( pCLIENT && m_wSchool == pCLIENT->GetCharData().wSchool )`
- [L5664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5664) **binary_expression** `m_wSchool == pCLIENT->GetCharData().wSchool`
- [L5664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5664) **binary_expression** `pCLIENT && m_wSchool == pCLIENT->GetCharData().wSchool`
- [L5664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5664) **call_expression** `pCLIENT->GetCharData()`
- [L5668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5668) **binary_expression** `pLand && pLand->m_bPVPSchoolWarsMap`
- [L5668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5668) **if_statement** `if ( pLand && pLand->m_bPVPSchoolWarsMap )`
- [L5670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5670) **call_expression** `GLGaeaClient::GetInstance()`
- [L5670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5670) **call_expression** `GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5670) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5671) **assignment_expression** `breaction = ( pCLIENT && m_wSchool == pCLIENT->GetCharData().wSchool )`
- [L5671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5671) **binary_expression** `m_wSchool == pCLIENT->GetCharData().wSchool`
- [L5671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5671) **binary_expression** `pCLIENT && m_wSchool == pCLIENT->GetCharData().wSchool`
- [L5671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5671) **call_expression** `pCLIENT->GetCharData()`
- [L5675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5675) **binary_expression** `pLand && pLand->m_bPVPCaptureTheFlagMap`
- [L5675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5675) **if_statement** `if ( pLand && pLand->m_bPVPCaptureTheFlagMap )`
- [L5677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5677) **call_expression** `GLGaeaClient::GetInstance()`
- [L5677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5677) **call_expression** `GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5677) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar( sTargetID.dwID )`
- [L5678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5678) **assignment_expression** `breaction = ( pCLIENT && m_wCaptureTheFlagTeam == pCLIENT->GetCharData().m_wCaptureTheFlagTeam )`
- [L5678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5678) **binary_expression** `m_wCaptureTheFlagTeam == pCLIENT->GetCharData().m_wCaptureTheFlagTeam`
- [L5678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5678) **binary_expression** `pCLIENT && m_wCaptureTheFlagTeam == pCLIENT->GetCharData().m_wCaptureTheFlagTeam`
- [L5678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5678) **call_expression** `pCLIENT->GetCharData()`
- [L5681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5681) **break_statement** `break;`
- [L5683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5683) **case_statement** `case CROW_MOB`
- [L5684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5684) **assignment_expression** `breaction = false`
- [L5685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5685) **break_statement** `break;`
- [L5687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5687) **case_statement** `case CROW_NPC`
- [L5688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5688) **assignment_expression** `breaction = m_sCONFTING.IsCONFRONTING() ? false : true`
- [L5688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5688) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L5688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5688) **conditional_expression** `m_sCONFTING.IsCONFRONTING() ? false : true`
- [L5689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5689) **break_statement** `break;`
- [L5691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5691) **case_statement** `case CROW_MATERIAL`
- [L5692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5692) **assignment_expression** `breaction = true`
- [L5693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5693) **break_statement** `break;`
- [L5697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5697) **case_statement** `default`
- [L5698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5698) **assignment_expression** `breaction = false`
- [L5699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5699) **break_statement** `break;`
- [L5703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5703) **return_statement** `return breaction;`


### GLCharacter::ISCONFRONT_TAR — [L5706–5738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5706-L5738)

`BOOL GLCharacter::ISCONFRONT_TAR ( const STARGETID &sTargetID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5708) **binary_expression** `sTargetID.emCrow!=CROW_PC`
- [L5708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5708) **if_statement** `if ( sTargetID.emCrow!=CROW_PC )`
- [L5708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5708) **return_statement** `return FALSE;`
- [L5710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5710) **call_expression** `m_sCONFTING.IsFIGHTING()`
- [L5710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5710) **if_statement** `if ( m_sCONFTING.IsFIGHTING() )`
- [L5712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5712) **switch_statement** `switch ( m_sCONFTING.emTYPE )`
- [L5714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5714) **case_statement** `case EMCONFT_ONE`
- [L5715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5715) **binary_expression** `sTargetID.dwID==m_sCONFTING.dwTAR_ID`
- [L5715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5715) **return_statement** `return ( sTargetID.dwID==m_sCONFTING.dwTAR_ID );`
- [L5716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5716) **break_statement** `break;`
- [L5718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5718) **case_statement** `case EMCONFT_PARTY`
- [L5720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5720) **call_expression** `m_sCONFTING.setConftMember.find(sTargetID.dwID)`
- [L5720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5720) **init_declarator** `iter = m_sCONFTING.setConftMember.find(sTargetID.dwID)`
- [L5721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5721) **binary_expression** `iter!= m_sCONFTING.setConftMember.end()`
- [L5721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5721) **call_expression** `m_sCONFTING.setConftMember.end()`
- [L5721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5721) **return_statement** `return ( iter!= m_sCONFTING.setConftMember.end() );`
- [L5723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5723) **break_statement** `break;`
- [L5725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5725) **case_statement** `case EMCONFT_GUILD`
- [L5727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5727) **call_expression** `GLGaeaClient::GetInstance()`
- [L5727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5727) **call_expression** `GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L5727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5727) **init_declarator** `pCHAR = GLGaeaClient::GetInstance().GetChar ( sTargetID.dwID )`
- [L5728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5728) **if_statement** `if ( !pCHAR )`
- [L5728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5728) **return_statement** `return FALSE;`
- [L5728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5728) **unary_expression** `!pCHAR`
- [L5730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5730) **call_expression** `m_sCONFTING.setConftMember.find(pCHAR->GetCharData().dwCharID)`
- [L5730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5730) **call_expression** `pCHAR->GetCharData()`
- [L5730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5730) **init_declarator** `iter = m_sCONFTING.setConftMember.find(pCHAR->GetCharData().dwCharID)`
- [L5731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5731) **binary_expression** `iter!= m_sCONFTING.setConftMember.end()`
- [L5731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5731) **call_expression** `m_sCONFTING.setConftMember.end()`
- [L5731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5731) **return_statement** `return ( iter!= m_sCONFTING.setConftMember.end() );`
- [L5733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5733) **break_statement** `break;`
- [L5737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5737) **return_statement** `return FALSE;`


### GLCharacter::DELCONFRONT_MEMBER — [L5740–5769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5740-L5769)

`void GLCharacter::DELCONFRONT_MEMBER ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5742) **switch_statement** `switch ( m_sCONFTING.emTYPE )`
- [L5744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5744) **case_statement** `case EMCONFT_ONE`
- [L5745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5745) **break_statement** `break;`
- [L5747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5747) **case_statement** `case EMCONFT_PARTY`
- [L5750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5750) **call_expression** `GLPartyClient::GetInstance()`
- [L5750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5750) **call_expression** `GLPartyClient::GetInstance().ResetConfrontMember ( dwID )`
- [L5753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5753) **call_expression** `m_sCONFTING.DEL_CONFT_MEMBER ( dwID )`
- [L5755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5755) **break_statement** `break;`
- [L5757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5757) **case_statement** `case EMCONFT_GUILD`
- [L5760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5760) **call_expression** `m_sCLUB.DELCONFT_MEMBER ( dwID )`
- [L5763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5763) **call_expression** `m_sCONFTING.DEL_CONFT_MEMBER ( dwID )`
- [L5765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5765) **break_statement** `break;`
- [L5768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5768) **return_statement** `return;`


### GLCharacter::NewConftBoundEffect — [L5771–5817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5771-L5817)

`void GLCharacter::NewConftBoundEffect ( const EMCONFT_TYPE emCONFT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5775) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L5775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5775) **call_expression** `DxEffGroupPlayer::GetInstance().DeleteAllEff ( GLCONST_CHAR::strCONFRONT_BOUND.c_str() )`
- [L5775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5775) **call_expression** `GLCONST_CHAR::strCONFRONT_BOUND.c_str()`
- [L5779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5779) **call_expression** `D3DXMatrixIdentity ( &matTrans )`
- [L5781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5781) **assignment_expression** `fRotY += (D3DX_PI*2.0f/24.0f)`
- [L5781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5781) **binary_expression** `D3DX_PI*2.0f`
- [L5781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5781) **binary_expression** `D3DX_PI*2.0f/24.0f`
- [L5781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5781) **binary_expression** `fRotY<(D3DX_PI*2.0f)`
- [L5781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5781) **for_statement** `for ( float fRotY=0.0f; fRotY<(D3DX_PI*2.0f); fRotY += (D3DX_PI*2.0f/24.0f) )`
- [L5781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5781) **init_declarator** `fRotY=0.0f`
- [L5783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5783) **assignment_expression** `vDist = D3DXVECTOR3(1,0,0)`
- [L5783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5783) **call_expression** `D3DXVECTOR3(1,0,0)`
- [L5784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5784) **call_expression** `D3DXMatrixRotationY(&matRotY,fRotY)`
- [L5785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5785) **call_expression** `D3DXVec3TransformCoord(&vDist,&vDist,&matRotY)`
- [L5788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5788) **switch_statement** `switch ( emCONFT )`
- [L5790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5790) **case_statement** `case EMCONFT_ONE`
- [L5791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5791) **assignment_expression** `fCONFT_DIST = GLCONST_CHAR::fCONFRONT_ONE_DIST`
- [L5792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5792) **break_statement** `break;`
- [L5793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5793) **case_statement** `case EMCONFT_PARTY`
- [L5794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5794) **assignment_expression** `fCONFT_DIST = GLCONST_CHAR::fCONFRONT_PY_DIST`
- [L5795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5795) **break_statement** `break;`
- [L5797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5797) **case_statement** `case EMCONFT_GUILD`
- [L5798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5798) **assignment_expression** `fCONFT_DIST = GLCONST_CHAR::fCONFRONT_CLB_DIST`
- [L5799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5799) **break_statement** `break;`
- [L5802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5802) **assignment_expression** `vDist = m_sCONFTING.vPosition + vDist * fCONFT_DIST`
- [L5802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5802) **binary_expression** `m_sCONFTING.vPosition + vDist * fCONFT_DIST`
- [L5802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5802) **binary_expression** `vDist * fCONFT_DIST`
- [L5804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5804) **init_declarator** `bCollision(FALSE)`
- [L5808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5808) **call_expression** `GLGaeaClient::GetInstance()`
- [L5808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5808) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L5808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5808) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetNaviMesh()`
- [L5808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5808) **init_declarator** `* pNaviMesh = GLGaeaClient::GetInstance().GetActiveMap()->GetNaviMesh()`
- [L5809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5809) **binary_expression** `vDist+D3DXVECTOR3(0,-10000.0f,0)`
- [L5809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5809) **binary_expression** `vDist+D3DXVECTOR3(0,10000.0f,0)`
- [L5809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5809) **call_expression** `D3DXVECTOR3(0,-10000.0f,0)`
- [L5809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5809) **call_expression** `D3DXVECTOR3(0,10000.0f,0)`
- [L5809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5809) **call_expression** `pNaviMesh->IsCollision(vDist+D3DXVECTOR3(0,10000.0f,0),vDist+D3DXVECTOR3(0,-10000.0f,0),vCollision,dwCollisionID,bCollision)`
- [L5811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5811) **assignment_expression** `matTrans._41 = vDist.x`
- [L5812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5812) **assignment_expression** `matTrans._42 = vCollision.y`
- [L5813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5813) **assignment_expression** `matTrans._43 = vDist.z`
- [L5815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5815) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L5815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5815) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::strCONFRONT_BOUND.c_str(), matTrans )`
- [L5815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5815) **call_expression** `GLCONST_CHAR::strCONFRONT_BOUND.c_str()`


### GLCharacter::DelConftBoundEffect — [L5819–5822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5819-L5822)

`void GLCharacter::DelConftBoundEffect ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5821) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L5821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5821) **call_expression** `DxEffGroupPlayer::GetInstance().DeleteAllEff ( GLCONST_CHAR::strCONFRONT_BOUND.c_str() )`
- [L5821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5821) **call_expression** `GLCONST_CHAR::strCONFRONT_BOUND.c_str()`


### GLCharacter::IsVaildTradeInvenSpace — [L5824–5869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5824-L5869)

`BOOL GLCharacter::IsVaildTradeInvenSpace ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5826) **call_expression** `GLTradeClient::GetInstance()`
- [L5826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5826) **call_expression** `GLTradeClient::GetInstance().GetTarTradeBox()`
- [L5826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5826) **init_declarator** `&sTradeBoxTar = GLTradeClient::GetInstance().GetTarTradeBox()`
- [L5829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5829) **call_expression** `m_cInventory.GETAddLine()`
- [L5829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5829) **call_expression** `sInvenTemp.SetAddLine ( m_cInventory.GETAddLine(), true )`
- [L5830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5830) **call_expression** `sInvenTemp.Assign ( m_cInventory )`
- [L5834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5834) **call_expression** `GLTradeClient::GetInstance()`
- [L5834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5834) **call_expression** `GLTradeClient::GetInstance().GetMyTradeBox()`
- [L5834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5834) **init_declarator** `&sTradeBoxMy = GLTradeClient::GetInstance().GetMyTradeBox()`
- [L5835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5835) **call_expression** `sTradeBoxMy.GetItemList()`
- [L5835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5835) **init_declarator** `* pItemListMy = sTradeBoxMy.GetItemList()`
- [L5837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5837) **call_expression** `pItemListMy->begin()`
- [L5837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5837) **init_declarator** `iter = pItemListMy->begin()`
- [L5838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5838) **call_expression** `pItemListMy->end()`
- [L5838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5838) **init_declarator** `iter_end = pItemListMy->end()`
- [L5839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5839) **binary_expression** `iter!=iter_end`
- [L5839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5839) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L5839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5839) **update_expression** `++iter`
- [L5841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5841) **init_declarator** `* pTradeItem = (*iter).second`
- [L5843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5843) **call_expression** `sInvenTemp.DeleteItem ( pTradeItem->wBackX, pTradeItem->wBackY )`
- [L5843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5843) **init_declarator** `bOk = sInvenTemp.DeleteItem ( pTradeItem->wBackX, pTradeItem->wBackY )`
- [L5844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5844) **if_statement** `if ( !bOk )`
- [L5844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5844) **return_statement** `return FALSE;`
- [L5844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5844) **unary_expression** `!bOk`
- [L5849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5849) **call_expression** `sTradeBoxTar.GetItemList()`
- [L5849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5849) **init_declarator** `* pItemListTar = sTradeBoxTar.GetItemList()`
- [L5851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5851) **assignment_expression** `iter = pItemListTar->begin()`
- [L5851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5851) **call_expression** `pItemListTar->begin()`
- [L5852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5852) **assignment_expression** `iter_end = pItemListTar->end()`
- [L5852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5852) **call_expression** `pItemListTar->end()`
- [L5853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5853) **binary_expression** `iter!=iter_end`
- [L5853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5853) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L5853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5853) **update_expression** `++iter`
- [L5855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5855) **init_declarator** `* pTradeItem = (*iter).second`
- [L5857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5857) **call_expression** `GLItemMan::GetInstance()`
- [L5857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5857) **call_expression** `GLItemMan::GetInstance().GetItem ( pTradeItem->sItemCustom.sNativeID )`
- [L5857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5857) **init_declarator** `*pItem = GLItemMan::GetInstance().GetItem ( pTradeItem->sItemCustom.sNativeID )`
- [L5858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5858) **if_statement** `if ( !pItem )`
- [L5858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5858) **return_statement** `return FALSE;`
- [L5858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5858) **unary_expression** `!pItem`
- [L5860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5860) **init_declarator** `wPosX = 0`
- [L5860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5860) **init_declarator** `wPosY = 0`
- [L5861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5861) **call_expression** `sInvenTemp.FindInsrtable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L5861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5861) **init_declarator** `bOk = sInvenTemp.FindInsrtable ( pItem->sBasicOp.wInvenSizeX, pItem->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L5862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5862) **if_statement** `if ( !bOk )`
- [L5862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5862) **return_statement** `return FALSE;`
- [L5862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5862) **unary_expression** `!bOk`
- [L5864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5864) **assignment_expression** `bOk = sInvenTemp.InsertItem ( pTradeItem->sItemCustom, wPosX, wPosY )`
- [L5864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5864) **call_expression** `sInvenTemp.InsertItem ( pTradeItem->sItemCustom, wPosX, wPosY )`
- [L5865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5865) **if_statement** `if ( !bOk )`
- [L5865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5865) **return_statement** `return FALSE;`
- [L5865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5865) **unary_expression** `!bOk`
- [L5868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5868) **return_statement** `return TRUE;`


### GLCharacter::HairStyleInitData — [L5874–5885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5874-L5885)

`void GLCharacter::HairStyleInitData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5876) **assignment_expression** `m_bEnableHairSytle = TRUE`
- [L5878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5878) **assignment_expression** `m_wHairStyleTEMP = m_wHair`
- [L5881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5881) **if_statement** `if( !m_bEnableHairColor )`
- [L5881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5881) **unary_expression** `!m_bEnableHairColor`
- [L5883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5883) **assignment_expression** `m_wHairColorTEMP = m_wHairColor`


### GLCharacter::HairColorInitData — [L5887–5898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5887-L5898)

`void GLCharacter::HairColorInitData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5889) **assignment_expression** `m_bEnableHairColor = TRUE`
- [L5891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5891) **assignment_expression** `m_wHairColorTEMP = m_wHairColor`
- [L5894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5894) **if_statement** `if( !m_bEnableHairSytle )`
- [L5894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5894) **unary_expression** `!m_bEnableHairSytle`
- [L5896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5896) **assignment_expression** `m_wHairStyleTEMP = m_wHair`


### GLCharacter::HairStyleChange — [L5900–5905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5900-L5905)

`void GLCharacter::HairStyleChange( WORD wStyle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5902) **assignment_expression** `m_wHairStyleTEMP = wStyle`
- [L5904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5904) **call_expression** `HairStyleUpdate()`


### GLCharacter::HairColorChange — [L5907–5912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5907-L5912)

`void GLCharacter::HairColorChange( WORD wColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5909) **assignment_expression** `m_wHairColorTEMP = wColor`
- [L5911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5911) **call_expression** `HairColorUpdate()`


### GLCharacter::HairStyleUpdate — [L5914–5939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5914-L5939)

`void GLCharacter::HairStyleUpdate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5916) **call_expression** `CharClassToIndex(m_emClass)`
- [L5916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5916) **init_declarator** `emIndex = CharClassToIndex(m_emClass)`
- [L5917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5917) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L5917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5917) **call_expression** `DxSkinCharDataContainer::GetInstance().FindData ( GLCONST_CHAR::szCharSkin[emIndex] )`
- [L5917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5917) **init_declarator** `* pSkinChar = DxSkinCharDataContainer::GetInstance().FindData ( GLCONST_CHAR::szCharSkin[emIndex] )`
- [L5918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5918) **if_statement** `if ( !pSkinChar )`
- [L5918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5918) **return_statement** `return;`
- [L5918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5918) **unary_expression** `!pSkinChar`
- [L5920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5920) **init_declarator** `&sCONST = GLCONST_CHAR::cCONSTCLASS[emIndex]`
- [L5923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5923) **binary_expression** `sCONST.dwHAIRNUM > m_wHairStyleTEMP`
- [L5923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5923) **if_statement** `if ( sCONST.dwHAIRNUM > m_wHairStyleTEMP )`
- [L5925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5925) **init_declarator** `strHAIR_CPS = sCONST.strHAIR_CPS[m_wHairStyleTEMP]`
- [L5927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5927) **init_declarator** `pCharPart = NULL`
- [L5928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5928) **assignment_expression** `pCharPart = m_pSkinChar->GetPiece(PIECE_HAIR)`
- [L5928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5928) **call_expression** `m_pSkinChar->GetPiece(PIECE_HAIR)`
- [L5930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5930) **binary_expression** `pCharPart && strcmp(strHAIR_CPS.c_str(),pCharPart->m_szFileName)`
- [L5930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5930) **call_expression** `strHAIR_CPS.c_str()`
- [L5930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5930) **call_expression** `strcmp(strHAIR_CPS.c_str(),pCharPart->m_szFileName)`
- [L5930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5930) **if_statement** `if( pCharPart && strcmp(strHAIR_CPS.c_str(),pCharPart->m_szFileName) )`
- [L5932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5932) **call_expression** `m_pSkinChar->SetPiece( strHAIR_CPS.c_str(), m_pd3dDevice, NULL, NULL, TRUE )`
- [L5932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5932) **call_expression** `strHAIR_CPS.c_str()`
- [L5938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5938) **call_expression** `UpdateSuit( FALSE, TRUE )`


### GLCharacter::HairColorUpdate — [L5941–5948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5941-L5948)

`void GLCharacter::HairColorUpdate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5943) **call_expression** `CharClassToIndex(m_emClass)`
- [L5943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5943) **init_declarator** `emIndex = CharClassToIndex(m_emClass)`
- [L5944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5944) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L5944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5944) **call_expression** `DxSkinCharDataContainer::GetInstance().FindData ( GLCONST_CHAR::szCharSkin[emIndex] )`
- [L5944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5944) **init_declarator** `* pSkinChar = DxSkinCharDataContainer::GetInstance().FindData ( GLCONST_CHAR::szCharSkin[emIndex] )`
- [L5945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5945) **if_statement** `if ( !pSkinChar )`
- [L5945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5945) **return_statement** `return;`
- [L5945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5945) **unary_expression** `!pSkinChar`
- [L5947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5947) **call_expression** `m_pSkinChar->SetHairColor( m_wHairColorTEMP )`


### GLCharacter::FaceStyleInitData — [L5950–5955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5950-L5955)

`void GLCharacter::FaceStyleInitData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5952) **assignment_expression** `m_bEnableFaceStyle = TRUE`
- [L5954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5954) **assignment_expression** `m_wFaceStyleTEMP = m_wFace`


### GLCharacter::FaceStyleChange — [L5957–5962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5957-L5962)

`void GLCharacter::FaceStyleChange( WORD wStyle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5959) **assignment_expression** `m_wFaceStyleTEMP = wStyle`
- [L5961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5961) **call_expression** `FaceStyleUpdate()`


### GLCharacter::FaceStyleUpdate — [L5964–5989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5964-L5989)

`void GLCharacter::FaceStyleUpdate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5966) **call_expression** `CharClassToIndex(m_emClass)`
- [L5966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5966) **init_declarator** `emIndex = CharClassToIndex(m_emClass)`
- [L5967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5967) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L5967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5967) **call_expression** `DxSkinCharDataContainer::GetInstance().FindData ( GLCONST_CHAR::szCharSkin[emIndex] )`
- [L5967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5967) **init_declarator** `* pSkinChar = DxSkinCharDataContainer::GetInstance().FindData ( GLCONST_CHAR::szCharSkin[emIndex] )`
- [L5968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5968) **if_statement** `if ( !pSkinChar )`
- [L5968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5968) **return_statement** `return;`
- [L5968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5968) **unary_expression** `!pSkinChar`
- [L5970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5970) **init_declarator** `&sCONST = GLCONST_CHAR::cCONSTCLASS[emIndex]`
- [L5973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5973) **binary_expression** `sCONST.dwHEADNUM > m_wFaceStyleTEMP`
- [L5973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5973) **if_statement** `if ( sCONST.dwHEADNUM > m_wFaceStyleTEMP )`
- [L5975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5975) **init_declarator** `strHEAD_CPS = sCONST.strHEAD_CPS[m_wFaceStyleTEMP]`
- [L5977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5977) **init_declarator** `pCharPart = NULL`
- [L5978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5978) **assignment_expression** `pCharPart = m_pSkinChar->GetPiece(PIECE_HEAD)`
- [L5978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5978) **call_expression** `m_pSkinChar->GetPiece(PIECE_HEAD)`
- [L5980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5980) **binary_expression** `pCharPart && strcmp(strHEAD_CPS.c_str(),pCharPart->m_szFileName)`
- [L5980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5980) **call_expression** `strHEAD_CPS.c_str()`
- [L5980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5980) **call_expression** `strcmp(strHEAD_CPS.c_str(),pCharPart->m_szFileName)`
- [L5980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5980) **if_statement** `if ( pCharPart && strcmp(strHEAD_CPS.c_str(),pCharPart->m_szFileName) )`
- [L5982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5982) **call_expression** `m_pSkinChar->SetPiece ( strHEAD_CPS.c_str(), m_pd3dDevice, 0x0, 0, TRUE )`
- [L5982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5982) **call_expression** `strHEAD_CPS.c_str()`
- [L5988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5988) **call_expression** `UpdateSuit( TRUE, FALSE )`


### GLCharacter::IsMarketClick — [L5991–6001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5991-L6001)

`BOOL GLCharacter::IsMarketClick( DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5993) **binary_expression** `i < ( int ) m_vecMarketClick.size()`
- [L5993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5993) **call_expression** `m_vecMarketClick.size()`
- [L5993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5993) **cast_expression** `( int ) m_vecMarketClick.size()`
- [L5993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5993) **for_statement** `for( int i = 0; i < ( int ) m_vecMarketClick.size(); i++ )`
- [L5993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5993) **init_declarator** `i = 0`
- [L5993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5993) **update_expression** `i++`
- [L5995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5995) **binary_expression** `m_vecMarketClick[ i ] == dwGaeaID`
- [L5995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5995) **if_statement** `if( m_vecMarketClick[ i ] == dwGaeaID )`
- [L5997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L5997) **return_statement** `return TRUE;`
- [L6000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6000) **return_statement** `return FALSE;`


### GLCharacter::InsertMarketClick — [L6003–6006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6003-L6006)

`void GLCharacter::InsertMarketClick( DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6005) **call_expression** `m_vecMarketClick.push_back( dwGaeaID )`


### GLCharacter::InitAllSkillFact — [L6008–6016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6008-L6016)

`void GLCharacter::InitAllSkillFact ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6010) **binary_expression** `i<EMBLOW_MULTI`
- [L6010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6010) **call_expression** `DISABLEBLOW ( i )`
- [L6010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6010) **for_statement** `for ( int i=0; i<EMBLOW_MULTI; ++i )`
- [L6010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6010) **init_declarator** `i=0`
- [L6010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6010) **update_expression** `++i`
- [L6011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6011) **binary_expression** `i<SKILLFACT_SIZE`
- [L6011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6011) **call_expression** `DISABLESKEFF ( i )`
- [L6011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6011) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L6011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6011) **init_declarator** `i=0`
- [L6011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6011) **update_expression** `++i`
- [L6013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6013) **assignment_expression** `m_dwTransfromSkill = SNATIVEID::ID_NULL`
- [L6015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6015) **call_expression** `FACTEFF::DeleteEffect ( STARGETID(CROW_PC,m_dwGaeaID,m_vPos), m_pSkinChar, m_sSKILLFACT, m_sSTATEBLOWS )`
- [L6015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6015) **call_expression** `STARGETID(CROW_PC,m_dwGaeaID,m_vPos)`


### GLCharacter::GetPosBodyHeight — [L6018–6039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6018-L6039)

`D3DXVECTOR3 GLCharacter::GetPosBodyHeight ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6020) **binary_expression** `m_fHeight * m_fScaleRange`
- [L6020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6020) **init_declarator** `fHeight = m_fHeight * m_fScaleRange`
- [L6023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6023) **if_statement** `if ( m_bChangeCharScale )`
- [L6024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6024) **assignment_expression** `fHeight = m_fHeight * m_fActiveCharScale`
- [L6024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6024) **binary_expression** `m_fHeight * m_fActiveCharScale`
- [L6027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6027) **if_statement** `if ( m_bVehicle )`
- [L6029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6029) **init_declarator** `emType = m_sVehicle.m_emTYPE`
- [L6030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6030) **assignment_expression** `fHeight += 10.0f`
- [L6030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6030) **binary_expression** `emType == VEHICLE_TYPE_BOARD`
- [L6030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6030) **if_statement** `if ( emType == VEHICLE_TYPE_BOARD )`
- [L6032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6032) **if_statement** `if ( m_bPassenger )`
- [L6034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6034) **init_declarator** `emType = m_sVehicle.m_emTYPE`
- [L6035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6035) **assignment_expression** `fHeight += 20.0f`
- [L6035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6035) **binary_expression** `emType == VEHICLE_TYPE_BOARD`
- [L6035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6035) **if_statement** `if ( emType == VEHICLE_TYPE_BOARD )`
- [L6038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6038) **binary_expression** `m_vPos.y+fHeight`
- [L6038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6038) **call_expression** `D3DXVECTOR3( m_vPos.x, m_vPos.y+fHeight, m_vPos.z )`
- [L6038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6038) **return_statement** `return D3DXVECTOR3( m_vPos.x, m_vPos.y+fHeight, m_vPos.z );`


### GLCharacter::GetSkinAABB — [L6041–6045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6041-L6045)

`void GLCharacter::GetSkinAABB( D3DXVECTOR3& vMin, D3DXVECTOR3& vMax )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6043) **if_statement** `if( m_pSkinChar )`
- [L6044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6044) **call_expression** `m_pSkinChar->GetAABBBox( vMax, vMin )`


### GLCharacter::GetSkinScale — [L6047–6051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6047-L6051)

`float GLCharacter::GetSkinScale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6049) **if_statement** `if( !m_pSkinChar )`
- [L6049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6049) **return_statement** `return 1.0f;`
- [L6049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6049) **unary_expression** `!m_pSkinChar`
- [L6050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6050) **call_expression** `m_pSkinChar->GetScale()`
- [L6050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6050) **return_statement** `return m_pSkinChar->GetScale();`


### GLCharacter::GetSkinHeight — [L6053–6057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6053-L6057)

`float GLCharacter::GetSkinHeight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6055) **if_statement** `if( !m_pSkinChar )`
- [L6055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6055) **return_statement** `return 20.0f;`
- [L6055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6055) **unary_expression** `!m_pSkinChar`
- [L6056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6056) **return_statement** `return m_pSkinChar->m_fHeight;`


### GLCharacter::GetCalcTaxiCharge — [L6059–6091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6059-L6091)

`LONGLONG GLCharacter::GetCalcTaxiCharge( int nSelectMap, int nSelectStop )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6061) **call_expression** `GLTaxiStation::GetInstance()`
- [L6061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6061) **init_declarator** `& sTaxiStation = GLTaxiStation::GetInstance()`
- [L6063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6063) **call_expression** `sTaxiStation.GetTaxiMap( nSelectMap )`
- [L6063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6063) **init_declarator** `* pTaxiMap = sTaxiStation.GetTaxiMap( nSelectMap )`
- [L6064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6064) **if_statement** `if ( !pTaxiMap )`
- [L6064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6064) **unary_expression** `!pTaxiMap`
- [L6066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6066) **binary_expression** `0 && "<string>"`
- [L6066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6066) **call_expression** `GASSERT ( 0 && "<string>" )`
- [L6067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6067) **return_statement** `return 0;`
- [L6070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6070) **call_expression** `pTaxiMap->GetStation( nSelectStop )`
- [L6070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6070) **init_declarator** `* pSTATION = pTaxiMap->GetStation( nSelectStop )`
- [L6071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6071) **if_statement** `if ( !pSTATION )`
- [L6071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6071) **unary_expression** `!pSTATION`
- [L6073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6073) **binary_expression** `0 && "<string>"`
- [L6073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6073) **call_expression** `GASSERT ( 0 && "<string>" )`
- [L6074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6074) **return_statement** `return 0;`
- [L6077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6077) **call_expression** `GLGaeaClient::GetInstance()`
- [L6077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6077) **call_expression** `GLGaeaClient::GetInstance().GetActiveMapID()`
- [L6077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6077) **init_declarator** `dwCurMapID = GLGaeaClient::GetInstance().GetActiveMapID().dwID`
- [L6078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6078) **call_expression** `sTaxiStation.GetBasicCharge()`
- [L6078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6078) **init_declarator** `dwCharge = sTaxiStation.GetBasicCharge()`
- [L6080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6080) **assignment_expression** `dwCharge += pSTATION->dwMapCharge`
- [L6080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6080) **binary_expression** `pSTATION->dwMAPID != dwCurMapID`
- [L6080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6080) **if_statement** `if ( pSTATION->dwMAPID != dwCurMapID )`
- [L6082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6082) **call_expression** `GLGaeaClient::GetInstance()`
- [L6082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6082) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L6082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6082) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L6083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6083) **if_statement** `if ( pLand )`
- [L6085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6085) **call_expression** `GetBuyRate()`
- [L6085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6085) **init_declarator** `fSHOP_RATE = GetBuyRate()`
- [L6086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6086) **binary_expression** `fSHOP_RATE * 0.01f`
- [L6086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6086) **init_declarator** `fSHOP_RATE_C = fSHOP_RATE * 0.01f`
- [L6087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6087) **assignment_expression** `dwCharge = LONGLONG ( (float)dwCharge * fSHOP_RATE_C )`
- [L6087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6087) **binary_expression** `(float)dwCharge * fSHOP_RATE_C`
- [L6087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6087) **call_expression** `LONGLONG ( (float)dwCharge * fSHOP_RATE_C )`
- [L6087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6087) **cast_expression** `(float)dwCharge`
- [L6090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6090) **return_statement** `return dwCharge;`


### GLCharacter::IsCoolTime — [L6093–6101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6093-L6101)

`bool GLCharacter::IsCoolTime( SNATIVEID sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6095) **call_expression** `GLGaeaClient::GetInstance()`
- [L6095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6095) **call_expression** `GLGaeaClient::GetInstance().GetCurrentTime()`
- [L6095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6095) **call_expression** `GLGaeaClient::GetInstance().GetCurrentTime().GetTime()`
- [L6095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6095) **init_declarator** `tCurTime = GLGaeaClient::GetInstance().GetCurrentTime().GetTime()`
- [L6096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6096) **call_expression** `GetMaxCoolTime( sNativeID )`
- [L6096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6096) **init_declarator** `tCoolTime = GetMaxCoolTime( sNativeID )`
- [L6098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6098) **binary_expression** `tCurTime < tCoolTime`
- [L6098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6098) **if_statement** `if ( tCurTime < tCoolTime )`
- [L6098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6098) **return_statement** `return true;`
- [L6100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6100) **return_statement** `return false;`


### GLCharacter::CheckCoolTime — [L6103–6116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6103-L6116)

`bool GLCharacter::CheckCoolTime( SNATIVEID sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6106) **call_expression** `IsCoolTime ( sNativeID )`
- [L6106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6106) **if_statement** `if ( IsCoolTime ( sNativeID ) )`
- [L6108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6108) **call_expression** `GLItemMan::GetInstance()`
- [L6108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6108) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L6108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6108) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L6109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6109) **if_statement** `if ( !pItem )`
- [L6109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6109) **return_statement** `return true;`
- [L6109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6109) **unary_expression** `!pItem`
- [L6111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6111) **call_expression** `CInnerInterface::GetInstance()`
- [L6111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6111) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pItem->GetName() )`
- [L6111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6111) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L6111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6111) **call_expression** `pItem->GetName()`
- [L6112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6112) **return_statement** `return true;`
- [L6115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6115) **return_statement** `return false;`


### GLCharacter::GetMaxCoolTime — [L6118–6134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6118-L6134)

`__time64_t GLCharacter::GetMaxCoolTime ( SNATIVEID sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6121) **call_expression** `GLItemMan::GetInstance()`
- [L6121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6121) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L6121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6121) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L6122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6122) **if_statement** `if ( !pItem )`
- [L6122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6122) **return_statement** `return 0;`
- [L6122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6122) **unary_expression** `!pItem`
- [L6124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6124) **call_expression** `GetCoolTime( (DWORD) pItem->sBasicOp.emItemType, EMCOOL_ITEMTYPE )`
- [L6124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6124) **cast_expression** `(DWORD) pItem->sBasicOp.emItemType`
- [L6124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6124) **init_declarator** `* pCoolTimeType = GetCoolTime( (DWORD) pItem->sBasicOp.emItemType, EMCOOL_ITEMTYPE )`
- [L6125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6125) **call_expression** `GetCoolTime( pItem->sBasicOp.sNativeID.dwID, EMCOOL_ITEMID )`
- [L6125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6125) **init_declarator** `* pCoolTimeID = GetCoolTime( pItem->sBasicOp.sNativeID.dwID, EMCOOL_ITEMID )`
- [L6127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6127) **init_declarator** `tCoolType = 0`
- [L6128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6128) **init_declarator** `tCoolID = 0`
- [L6130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6130) **assignment_expression** `tCoolType = pCoolTimeType->tCoolTime`
- [L6130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6130) **if_statement** `if ( pCoolTimeType )`
- [L6131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6131) **assignment_expression** `tCoolID = pCoolTimeID->tCoolTime`
- [L6131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6131) **if_statement** `if ( pCoolTimeID )`
- [L6133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6133) **binary_expression** `tCoolType > tCoolID`
- [L6133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6133) **conditional_expression** `(tCoolType > tCoolID) ? tCoolType : tCoolID`
- [L6133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6133) **return_statement** `return (tCoolType > tCoolID) ? tCoolType : tCoolID;`


### GLCharacter::GetCoolTime — [L6136–6152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6136-L6152)

`ITEM_COOLTIME* GLCharacter::GetCoolTime ( SNATIVEID sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6139) **call_expression** `GLItemMan::GetInstance()`
- [L6139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6139) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L6139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6139) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L6140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6140) **if_statement** `if ( !pItem )`
- [L6140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6140) **return_statement** `return 0;`
- [L6140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6140) **unary_expression** `!pItem`
- [L6142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6142) **call_expression** `GetCoolTime( (DWORD) pItem->sBasicOp.emItemType, EMCOOL_ITEMTYPE )`
- [L6142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6142) **cast_expression** `(DWORD) pItem->sBasicOp.emItemType`
- [L6142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6142) **init_declarator** `* pCoolTimeType = GetCoolTime( (DWORD) pItem->sBasicOp.emItemType, EMCOOL_ITEMTYPE )`
- [L6143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6143) **call_expression** `GetCoolTime( pItem->sBasicOp.sNativeID.dwID, EMCOOL_ITEMID )`
- [L6143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6143) **init_declarator** `* pCoolTimeID = GetCoolTime( pItem->sBasicOp.sNativeID.dwID, EMCOOL_ITEMID )`
- [L6145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6145) **init_declarator** `tCoolType = 0`
- [L6146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6146) **init_declarator** `tCoolID = 0`
- [L6148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6148) **assignment_expression** `tCoolType = pCoolTimeType->tCoolTime`
- [L6148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6148) **if_statement** `if ( pCoolTimeType )`
- [L6149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6149) **assignment_expression** `tCoolID = pCoolTimeID->tCoolTime`
- [L6149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6149) **if_statement** `if ( pCoolTimeID )`
- [L6151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6151) **binary_expression** `tCoolType > tCoolID`
- [L6151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6151) **conditional_expression** `(tCoolType > tCoolID) ? pCoolTimeType : pCoolTimeID`
- [L6151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6151) **return_statement** `return (tCoolType > tCoolID) ? pCoolTimeType : pCoolTimeID;`


### GLCharacter::GetCoolTime — [L6156–6174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6156-L6174)

`ITEM_COOLTIME* GLCharacter::GetCoolTime( DWORD dwCoolID, EMCOOL_TYPE emCoolType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6158) **binary_expression** `emCoolType == EMCOOL_ITEMID`
- [L6158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6158) **if_statement** `if ( emCoolType == EMCOOL_ITEMID )`
- [L6160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6160) **call_expression** `m_mapCoolTimeID.find(dwCoolID)`
- [L6160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6160) **init_declarator** `pos = m_mapCoolTimeID.find(dwCoolID)`
- [L6161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6161) **binary_expression** `pos==m_mapCoolTimeID.end()`
- [L6161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6161) **call_expression** `m_mapCoolTimeID.end()`
- [L6161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6161) **if_statement** `if ( pos==m_mapCoolTimeID.end() )`
- [L6161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6161) **return_statement** `return NULL;`
- [L6163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6163) **return_statement** `return &(*pos).second;`
- [L6165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6165) **binary_expression** `emCoolType == EMCOOL_ITEMTYPE`
- [L6165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6165) **if_statement** `if ( emCoolType == EMCOOL_ITEMTYPE )`
- [L6167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6167) **call_expression** `m_mapCoolTimeType.find(dwCoolID)`
- [L6167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6167) **init_declarator** `pos = m_mapCoolTimeType.find(dwCoolID)`
- [L6168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6168) **binary_expression** `pos==m_mapCoolTimeType.end()`
- [L6168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6168) **call_expression** `m_mapCoolTimeType.end()`
- [L6168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6168) **if_statement** `if ( pos==m_mapCoolTimeType.end() )`
- [L6168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6168) **return_statement** `return NULL;`
- [L6170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6170) **return_statement** `return &(*pos).second;`
- [L6173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6173) **return_statement** `return NULL;`


### GLCharacter::SetCoolTime — [L6176–6188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6176-L6188)

`bool GLCharacter::SetCoolTime ( ITEM_COOLTIME& sCoolTime, EMCOOL_TYPE emCoolType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6178) **binary_expression** `emCoolType == EMCOOL_ITEMID`
- [L6178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6178) **if_statement** `if ( emCoolType == EMCOOL_ITEMID )`
- [L6180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6180) **assignment_expression** `m_mapCoolTimeID[sCoolTime.dwCoolID] = sCoolTime`
- [L6182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6182) **binary_expression** `emCoolType == EMCOOL_ITEMTYPE`
- [L6182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6182) **if_statement** `if( emCoolType == EMCOOL_ITEMTYPE )`
- [L6184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6184) **assignment_expression** `m_mapCoolTimeType[sCoolTime.dwCoolID] = sCoolTime`
- [L6187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6187) **return_statement** `return true;`


### GLCharacter::GET_ITEM_MIX — [L6190–6205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6190-L6205)

`const SITEMCUSTOM GLCharacter::GET_ITEM_MIX( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6193) **assignment_expression** `sItemCustom.sNativeID = NATIVEID_NULL()`
- [L6193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6193) **call_expression** `NATIVEID_NULL()`
- [L6195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6195) **call_expression** `m_sItemMixPos[nIndex].VALID()`
- [L6195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharacter.cpp#L6195) **if_statement** `if( !m_sItemMixPos[nIndex].VALID() )`
