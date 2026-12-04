# RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp — part 5

[Back to file index](GLGaeaServerMsg.cpp.md)

- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3624) **unary_expression** `!pCharA`
- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3624) **unary_expression** `!pCharB`
- [L3627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3627) **assignment_expression** `NetMsgFB.emTYPE = EMCONFT_GUILD`
- [L3628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3628) **assignment_expression** `NetMsgFB.dwID = pNetMsg->dwCLUB_A`
- [L3629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3629) **assignment_expression** `NetMsgFB.emFB = EMCONFRONT_FAIL`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3631) **call_expression** `GLGaeaServer::GetInstance()`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3631) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pCharA->m_dwClientID, &NetMsgFB )`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3631) **if_statement** `if ( pCharA )`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3632) **call_expression** `GLGaeaServer::GetInstance()`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3632) **call_expression** `GLGaeaServer::GetInstance().SENDTOAGENT ( pCharB->m_dwClientID, &NetMsgFB )`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3632) **if_statement** `if ( pCharB )`
- [L3634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3634) **return_statement** `return FALSE;`
- [L3637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3637) **init_declarator** `vPosition = pNetMsg->vPos`
- [L3641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3641) **assignment_expression** `pClubA->m_conftOPT = pNetMsg->sOption`
- [L3642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3642) **assignment_expression** `pClubA->m_dwconftCLUB = pNetMsg->dwCLUB_B`
- [L3645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3645) **assignment_expression** `sNetMsgClt.dwconftCLUB = pNetMsg->dwCLUB_B`
- [L3646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3646) **assignment_expression** `sNetMsgClt.dwCLUB_MY_NUM = pNetMsg->dwCLUB_A_NUM`
- [L3647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3647) **binary_expression** `sizeof(DWORD)*EMMAX_CLUB_NUM`
- [L3647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3647) **call_expression** `memcpy ( sNetMsgClt.dwCONFRONT_MY_MEMBER, pNetMsg->dwCLUB_A_MEMBER, sizeof(DWORD)*EMMAX_CLUB_NUM )`
- [L3647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3647) **sizeof_expression** `sizeof(DWORD)`
- [L3648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3648) **assignment_expression** `sNetMsgClt.dwCLUB_TAR_NUM = pNetMsg->dwCLUB_B_NUM`
- [L3649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3649) **binary_expression** `sizeof(DWORD)*EMMAX_CLUB_NUM`
- [L3649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3649) **call_expression** `memcpy ( sNetMsgClt.dwCONFRONT_TAR_MEMBER, pNetMsg->dwCLUB_B_MEMBER, sizeof(DWORD)*EMMAX_CLUB_NUM )`
- [L3649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3649) **sizeof_expression** `sizeof(DWORD)`
- [L3650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3650) **assignment_expression** `sNetMsgClt.vPosition = vPosition`
- [L3651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3651) **assignment_expression** `sNetMsgClt.sOption = pNetMsg->sOption`
- [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3653) **binary_expression** `CHR_ID_LENGTH+1`
- [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3653) **binary_expression** `sizeof(char)*(CHR_ID_LENGTH+1)`
- [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3653) **call_expression** `StringCchCopy ( sNetMsgClt.szName, sizeof(char)*(CHR_ID_LENGTH+1), pClubB->m_szName )`
- [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3653) **sizeof_expression** `sizeof(char)`
- [L3655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3655) **init_declarator** `i(0)`
- [L3656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3656) **init_declarator** `dwMember = 0`
- [L3657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3657) **init_declarator** `* pChar = NULL`
- [L3658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3658) **assignment_expression** `i=0`
- [L3658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3658) **binary_expression** `i<pNetMsg->dwCLUB_A_NUM`
- [L3658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3658) **for_statement** `for ( i=0; i<pNetMsg->dwCLUB_A_NUM; ++i )`
- [L3658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3658) **update_expression** `++i`
- [L3660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3660) **assignment_expression** `dwMember = pNetMsg->dwCLUB_A_MEMBER[i]`
- [L3661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3661) **assignment_expression** `pChar = GetCharID ( dwMember )`
- [L3661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3661) **call_expression** `GetCharID ( dwMember )`
- [L3662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3662) **if_statement** `if ( !pChar )`
- [L3662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3662) **unary_expression** `!pChar`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3664) **continue_statement** `continue;`
- [L3668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3668) **call_expression** `pClubA->ADDCONFT_MEMBER ( dwMember )`
- [L3670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3670) **call_expression** `pChar->m_sCONFTING.RESET()`
- [L3671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3671) **assignment_expression** `pChar->m_sCONFTING.emTYPE = EMCONFT_GUILD`
- [L3672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3672) **assignment_expression** `pChar->m_sCONFTING.dwTAR_ID = pClubA->m_dwconftCLUB`
- [L3673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3673) **assignment_expression** `pChar->m_sCONFTING.vPosition = vPosition`
- [L3674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3674) **assignment_expression** `pChar->m_sCONFTING.sOption = pNetMsg->sOption`
- [L3678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3678) **call_expression** `SENDTOCLIENT ( pChar->m_dwClientID, &sNetMsgClt )`
- [L3682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3682) **call_expression** `pChar->DelPlayHostile()`
- [L3686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3686) **call_expression** `pChar->DoConftStateBackup()`
- [L3689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3689) **call_expression** `pClubA->SETCONFT_MEMBER ()`
- [L3693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3693) **assignment_expression** `pClubB->m_conftOPT = pNetMsg->sOption`
- [L3694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3694) **assignment_expression** `pClubB->m_dwconftCLUB = pNetMsg->dwCLUB_A`
- [L3696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3696) **assignment_expression** `sNetMsgClt.dwconftCLUB = pNetMsg->dwCLUB_A`
- [L3698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3698) **assignment_expression** `sNetMsgClt.dwCLUB_MY_NUM = pNetMsg->dwCLUB_B_NUM`
- [L3699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3699) **binary_expression** `sizeof(DWORD)*EMMAX_CLUB_NUM`
- [L3699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3699) **call_expression** `memcpy ( sNetMsgClt.dwCONFRONT_MY_MEMBER, pNetMsg->dwCLUB_B_MEMBER, sizeof(DWORD)*EMMAX_CLUB_NUM )`
- [L3699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3699) **sizeof_expression** `sizeof(DWORD)`
- [L3700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3700) **assignment_expression** `sNetMsgClt.dwCLUB_TAR_NUM = pNetMsg->dwCLUB_A_NUM`
- [L3701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3701) **binary_expression** `sizeof(DWORD)*EMMAX_CLUB_NUM`
- [L3701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3701) **call_expression** `memcpy ( sNetMsgClt.dwCONFRONT_TAR_MEMBER, pNetMsg->dwCLUB_A_MEMBER, sizeof(DWORD)*EMMAX_CLUB_NUM )`
- [L3701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3701) **sizeof_expression** `sizeof(DWORD)`
- [L3702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3702) **assignment_expression** `sNetMsgClt.vPosition = vPosition`
- [L3703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3703) **assignment_expression** `sNetMsgClt.sOption = pNetMsg->sOption`
- [L3705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3705) **binary_expression** `CHR_ID_LENGTH+1`
- [L3705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3705) **binary_expression** `sizeof(char)*(CHR_ID_LENGTH+1)`
- [L3705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3705) **call_expression** `StringCchCopy ( sNetMsgClt.szName, sizeof(char)*(CHR_ID_LENGTH+1), pClubA->m_szName )`
- [L3705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3705) **sizeof_expression** `sizeof(char)`
- [L3707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3707) **assignment_expression** `i=0`
- [L3707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3707) **binary_expression** `i<pNetMsg->dwCLUB_B_NUM`
- [L3707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3707) **for_statement** `for ( i=0; i<pNetMsg->dwCLUB_B_NUM; ++i )`
- [L3707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3707) **update_expression** `++i`
- [L3709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3709) **assignment_expression** `dwMember = pNetMsg->dwCLUB_B_MEMBER[i]`
- [L3710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3710) **assignment_expression** `pChar = GetCharID ( dwMember )`
- [L3710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3710) **call_expression** `GetCharID ( dwMember )`
- [L3711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3711) **if_statement** `if ( !pChar )`
- [L3711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3711) **unary_expression** `!pChar`
- [L3713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3713) **continue_statement** `continue;`
- [L3717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3717) **call_expression** `pClubB->ADDCONFT_MEMBER ( dwMember )`
- [L3719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3719) **call_expression** `pChar->m_sCONFTING.RESET()`
- [L3720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3720) **assignment_expression** `pChar->m_sCONFTING.emTYPE = EMCONFT_GUILD`
- [L3721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3721) **assignment_expression** `pChar->m_sCONFTING.dwTAR_ID = pClubB->m_dwconftCLUB`
- [L3722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3722) **assignment_expression** `pChar->m_sCONFTING.vPosition = vPosition`
- [L3723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3723) **assignment_expression** `pChar->m_sCONFTING.sOption = pNetMsg->sOption`
- [L3727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3727) **call_expression** `SENDTOCLIENT ( pChar->m_dwClientID, &sNetMsgClt )`
- [L3731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3731) **call_expression** `pChar->DelPlayHostile()`
- [L3735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3735) **call_expression** `pChar->DoConftStateBackup()`
- [L3738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3738) **call_expression** `pClubB->SETCONFT_MEMBER ()`
- [L3740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3740) **return_statement** `return TRUE;`


### GLGaeaServer::RequestConfrontClubEnd — [L3743–3881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3743-L3881)

`BOOL GLGaeaServer::RequestConfrontClubEnd ( GLMSG::SNETPC_CONFRONTCLB_END2_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3745) **binary_expression** `pNetMsg->dwCLUB_A!=CLUB_NULL`
- [L3745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3745) **binary_expression** `pNetMsg->dwCLUB_A!=CLUB_NULL && pNetMsg->dwCLUB_B!=CLUB_NULL`
- [L3745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3745) **binary_expression** `pNetMsg->dwCLUB_B!=CLUB_NULL`
- [L3745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3745) **if_statement** `if ( pNetMsg->dwCLUB_A!=CLUB_NULL && pNetMsg->dwCLUB_B!=CLUB_NULL )`
- [L3747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3747) **call_expression** `m_cClubMan.GetClub(pNetMsg->dwCLUB_A)`
- [L3747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3747) **init_declarator** `*pClubA = m_cClubMan.GetClub(pNetMsg->dwCLUB_A)`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3748) **call_expression** `m_cClubMan.GetClub(pNetMsg->dwCLUB_B)`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3748) **init_declarator** `*pClubB = m_cClubMan.GetClub(pNetMsg->dwCLUB_B)`
- [L3750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3750) **binary_expression** `pClubA && pClubB`
- [L3750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3750) **if_statement** `if ( pClubA && pClubB )`
- [L3752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3752) **init_declarator** `fLIFE_P_A(0)`
- [L3752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3752) **init_declarator** `fLIFE_P_B(0)`
- [L3754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3754) **binary_expression** `pNetMsg->emEND_A==EMCONFRONT_END_CWIN`
- [L3754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3754) **if_statement** `if ( pNetMsg->emEND_A==EMCONFRONT_END_CWIN )`
- [L3756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3756) **assignment_expression** `fLIFE_P_A = (float) GLCONST_CHAR::nCONFRONT_CLB_WIN_LP`
- [L3756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3756) **cast_expression** `(float) GLCONST_CHAR::nCONFRONT_CLB_WIN_LP`
- [L3758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3758) **binary_expression** `pNetMsg->emEND_A==EMCONFRONT_END_CLOSS`
- [L3758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3758) **if_statement** `if ( pNetMsg->emEND_A==EMCONFRONT_END_CLOSS )`
- [L3760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3760) **assignment_expression** `fLIFE_P_A = (float) GLCONST_CHAR::nCONFRONT_CLB_LOSS_LP`
- [L3760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3760) **cast_expression** `(float) GLCONST_CHAR::nCONFRONT_CLB_LOSS_LP`
- [L3763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3763) **binary_expression** `pNetMsg->emEND_B==EMCONFRONT_END_CWIN`
- [L3763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3763) **if_statement** `if ( pNetMsg->emEND_B==EMCONFRONT_END_CWIN )`
- [L3765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3765) **assignment_expression** `fLIFE_P_B = (float) GLCONST_CHAR::nCONFRONT_CLB_WIN_LP`
- [L3765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3765) **cast_expression** `(float) GLCONST_CHAR::nCONFRONT_CLB_WIN_LP`
- [L3767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3767) **binary_expression** `pNetMsg->emEND_B==EMCONFRONT_END_CLOSS`
- [L3767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3767) **if_statement** `if ( pNetMsg->emEND_B==EMCONFRONT_END_CLOSS )`
- [L3769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3769) **assignment_expression** `fLIFE_P_B = (float) GLCONST_CHAR::nCONFRONT_CLB_LOSS_LP`
- [L3769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3769) **cast_expression** `(float) GLCONST_CHAR::nCONFRONT_CLB_LOSS_LP`
- [L3773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3773) **call_expression** `pClubA->m_setConftSTART.begin()`
- [L3773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3773) **init_declarator** `pos = pClubA->m_setConftSTART.begin()`
- [L3774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3774) **call_expression** `pClubA->m_setConftSTART.end()`
- [L3774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3774) **init_declarator** `end = pClubA->m_setConftSTART.end()`
- [L3775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3775) **binary_expression** `pos!=end`
- [L3775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3775) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3775) **update_expression** `++pos`
- [L3777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3777) **call_expression** `GetCharID ( *pos )`
- [L3777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3777) **init_declarator** `pCHAR = GetCharID ( *pos )`
- [L3778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3778) **if_statement** `if ( pCHAR )`
- [L3780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3780) **call_expression** `pCHAR->ReceiveLivingPoint ( (int)fLIFE_P_A )`
- [L3780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3780) **cast_expression** `(int)fLIFE_P_A`
- [L3782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3782) **call_expression** `pCHAR->m_sCONFTING.IsCONFRONTING()`
- [L3782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3782) **if_statement** `if ( pCHAR->m_sCONFTING.IsCONFRONTING() )`
- [L3784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3784) **binary_expression** `pCHAR->m_sCONFTING.emTYPE==EMCONFT_GUILD`
- [L3784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3784) **if_statement** `if ( pCHAR->m_sCONFTING.emTYPE==EMCONFT_GUILD )`
- [L3787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3787) **call_expression** `pCHAR->DoConftStateRestore()`
- [L3788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3788) **call_expression** `pCHAR->m_sCONFTING.RESET()`
- [L3789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3789) **call_expression** `pCHAR->m_sCONFTING.SETPOWERFULTIME ( 10.0f )`
- [L3797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3797) **call_expression** `pClubB->m_setConftSTART.begin()`
- [L3797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3797) **init_declarator** `pos = pClubB->m_setConftSTART.begin()`
- [L3798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3798) **call_expression** `pClubB->m_setConftSTART.end()`
- [L3798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3798) **init_declarator** `end = pClubB->m_setConftSTART.end()`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3799) **binary_expression** `pos!=end`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3799) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3799) **update_expression** `++pos`
- [L3801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3801) **call_expression** `GetCharID ( *pos )`
- [L3801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3801) **init_declarator** `pCHAR = GetCharID ( *pos )`
- [L3802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3802) **if_statement** `if ( pCHAR )`
- [L3804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3804) **call_expression** `pCHAR->ReceiveLivingPoint ( (int)fLIFE_P_B )`
- [L3804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3804) **cast_expression** `(int)fLIFE_P_B`
- [L3806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3806) **call_expression** `pCHAR->m_sCONFTING.IsCONFRONTING()`
- [L3806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3806) **if_statement** `if ( pCHAR->m_sCONFTING.IsCONFRONTING() )`
- [L3808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3808) **binary_expression** `pCHAR->m_sCONFTING.emTYPE==EMCONFT_GUILD`
- [L3808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3808) **if_statement** `if ( pCHAR->m_sCONFTING.emTYPE==EMCONFT_GUILD )`
- [L3811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3811) **call_expression** `pCHAR->DoConftStateRestore()`
- [L3812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3812) **call_expression** `pCHAR->m_sCONFTING.RESET()`
- [L3813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3813) **call_expression** `pCHAR->m_sCONFTING.SETPOWERFULTIME ( 10.0f )`
- [L3821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3821) **if_statement** `if ( pClubA )`
- [L3826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3826) **assignment_expression** `NetMsgClt.emEND = pNetMsg->emEND_A`
- [L3828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3828) **call_expression** `GLGaeaServer::GetInstance()`
- [L3828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3828) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLUBCLIENT ( pClubA->m_dwID, &NetMsgClt )`
- [L3830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3830) **binary_expression** `pNetMsg->emEND_A==EMCONFRONT_END_PLOSS`
- [L3830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3830) **binary_expression** `pNetMsg->emEND_A==EMCONFRONT_END_PWIN`
- [L3830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3830) **binary_expression** `pNetMsg->emEND_A==EMCONFRONT_END_PWIN \|\| pNetMsg->emEND_A==EMCONFRONT_END_PLOSS`
- [L3830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3830) **if_statement** `if ( pNetMsg->emEND_A==EMCONFRONT_END_PWIN \|\| pNetMsg->emEND_A==EMCONFRONT_END_PLOSS )`
- [L3833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3833) **assignment_expression** `NetMsgBrd.emEND = pNetMsg->emEND_A`
- [L3835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3835) **call_expression** `pClubA->m_mapMembers.begin()`
- [L3835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3835) **init_declarator** `pos = pClubA->m_mapMembers.begin()`
- [L3836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3836) **call_expression** `pClubA->m_mapMembers.end()`
- [L3836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3836) **init_declarator** `end = pClubA->m_mapMembers.end()`
- [L3837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3837) **binary_expression** `pos!=end`
- [L3837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3837) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3837) **update_expression** `++pos`
- [L3839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3839) **call_expression** `GetCharID ( (*pos).first )`
- [L3839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3839) **init_declarator** `pCHAR = GetCharID ( (*pos).first )`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3840) **continue_statement** `continue;`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3840) **if_statement** `if( !pCHAR )`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3840) **unary_expression** `!pCHAR`
- [L3842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3842) **assignment_expression** `NetMsgBrd.dwGaeaID = pCHAR->m_dwGaeaID`
- [L3843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3843) **call_expression** `pCHAR->SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBrd )`
- [L3843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3843) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBrd`
- [L3847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3847) **call_expression** `pClubA->CLEARCONFT()`
- [L3850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3850) **if_statement** `if ( pClubB )`
- [L3855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3855) **assignment_expression** `NetMsgClt.emEND = pNetMsg->emEND_B`
- [L3857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3857) **call_expression** `GLGaeaServer::GetInstance()`
- [L3857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3857) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLUBCLIENT ( pClubB->m_dwID, &NetMsgClt )`
- [L3859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3859) **binary_expression** `pNetMsg->emEND_B==EMCONFRONT_END_PLOSS`
- [L3859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3859) **binary_expression** `pNetMsg->emEND_B==EMCONFRONT_END_PWIN`
- [L3859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3859) **binary_expression** `pNetMsg->emEND_B==EMCONFRONT_END_PWIN \|\| pNetMsg->emEND_B==EMCONFRONT_END_PLOSS`
- [L3859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3859) **if_statement** `if ( pNetMsg->emEND_B==EMCONFRONT_END_PWIN \|\| pNetMsg->emEND_B==EMCONFRONT_END_PLOSS )`
- [L3862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3862) **assignment_expression** `NetMsgBrd.emEND = pNetMsg->emEND_B`
- [L3864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3864) **call_expression** `pClubB->m_mapMembers.begin()`
- [L3864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3864) **init_declarator** `pos = pClubB->m_mapMembers.begin()`
- [L3865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3865) **call_expression** `pClubB->m_mapMembers.end()`
- [L3865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3865) **init_declarator** `end = pClubB->m_mapMembers.end()`
- [L3866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3866) **binary_expression** `pos!=end`
- [L3866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3866) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3866) **update_expression** `++pos`
- [L3868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3868) **call_expression** `GetCharID ( (*pos).first )`
- [L3868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3868) **init_declarator** `pCHAR = GetCharID ( (*pos).first )`
- [L3869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3869) **continue_statement** `continue;`
- [L3869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3869) **if_statement** `if( !pCHAR )`
- [L3869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3869) **unary_expression** `!pCHAR`
- [L3871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3871) **assignment_expression** `NetMsgBrd.dwGaeaID = pCHAR->m_dwGaeaID`
- [L3872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3872) **call_expression** `pCHAR->SendMsgViewAround ( (NET_MSG_GENERIC*) &NetMsgBrd )`
- [L3872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3872) **cast_expression** `(NET_MSG_GENERIC*) &NetMsgBrd`
- [L3876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3876) **call_expression** `pClubB->CLEARCONFT()`
- [L3880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3880) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubDeathMatchReady — [L3883–3887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3883-L3887)

`BOOL GLGaeaServer::ServerClubDeathMatchReady ( GLMSG::SNET_CLUB_DEATHMATCH_READY_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3885) **call_expression** `GLClubDeathMatchFieldMan::GetInstance()`
- [L3885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3885) **call_expression** `GLClubDeathMatchFieldMan::GetInstance().ReadyBattle ( pNetMsg->dwID )`
- [L3887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3887) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubDeathMatchStart — [L3889–3895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3889-L3895)

`BOOL GLGaeaServer::ServerClubDeathMatchStart ( GLMSG::SNET_CLUB_DEATHMATCH_START_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3891) **assignment_expression** `m_bClubDMStarted = true`
- [L3892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3892) **call_expression** `GLClubDeathMatchFieldMan::GetInstance()`
- [L3892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3892) **call_expression** `GLClubDeathMatchFieldMan::GetInstance().BeginBattle ( pNetMsg->dwID )`
- [L3894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3894) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubDeathMatchEnd — [L3897–3903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3897-L3903)

`BOOL GLGaeaServer::ServerClubDeathMatchEnd ( GLMSG::SNET_CLUB_DEATHMATCH_END_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3899) **assignment_expression** `m_bClubDMStarted = false`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3900) **call_expression** `GLClubDeathMatchFieldMan::GetInstance()`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3900) **call_expression** `GLClubDeathMatchFieldMan::GetInstance().EndBattle ( pNetMsg->dwID )`
- [L3902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3902) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubBattleStart — [L3905–3911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3905-L3911)

`BOOL GLGaeaServer::ServerClubBattleStart ( GLMSG::SNET_CLUB_BATTLE_START_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3907) **assignment_expression** `m_bClubBattleStarted = true`
- [L3908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3908) **call_expression** `GLGuidanceFieldMan::GetInstance()`
- [L3908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3908) **call_expression** `GLGuidanceFieldMan::GetInstance().BeginBattle ( pNetMsg->dwID )`
- [L3910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3910) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubBattleEnd — [L3913–3919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3913-L3919)

`BOOL GLGaeaServer::ServerClubBattleEnd ( GLMSG::SNET_CLUB_BATTLE_END_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3915) **assignment_expression** `m_bClubBattleStarted = false`
- [L3916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3916) **call_expression** `GLGuidanceFieldMan::GetInstance()`
- [L3916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3916) **call_expression** `GLGuidanceFieldMan::GetInstance().EndBattle ( pNetMsg->dwID )`
- [L3918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3918) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubCertify — [L3921–3926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3921-L3926)

`BOOL GLGaeaServer::ServerClubCertify ( GLMSG::SNET_CLUB_CERTIFIED_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3923) **call_expression** `GLGuidanceFieldMan::GetInstance()`
- [L3923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3923) **call_expression** `GLGuidanceFieldMan::GetInstance().ChangeGuidClub ( pNetMsg->dwID, pNetMsg->dwCLUBID )`
- [L3925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3925) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubGuidCommission — [L3928–3933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3928-L3933)

`BOOL GLGaeaServer::ServerClubGuidCommission ( GLMSG::SNET_CLUB_GUID_COMMISSION_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3930) **call_expression** `GLGuidanceFieldMan::GetInstance()`
- [L3930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3930) **call_expression** `GLGuidanceFieldMan::GetInstance().ChangeCommission ( pNetMsg->dwID, pNetMsg->fCommission )`
- [L3932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3932) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubNotice — [L3935–3948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3935-L3948)

`BOOL GLGaeaServer::ServerClubNotice ( GLMSG::SNET_CLUB_NOTICE_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3937) **call_expression** `m_cClubMan.GetClub ( pNetMsg->dwCLUB_ID )`
- [L3937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3937) **init_declarator** `* pCLUB = m_cClubMan.GetClub ( pNetMsg->dwCLUB_ID )`
- [L3938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3938) **if_statement** `if ( !pCLUB )`
- [L3938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3938) **return_statement** `return FALSE;`
- [L3938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3938) **unary_expression** `!pCLUB`
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3940) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3940) **call_expression** `StringCchCopy ( pCLUB->m_szNotice, EMCLUB_NOTICE_LEN+1, pNetMsg->szNotice )`
- [L3944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3944) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L3944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3944) **call_expression** `StringCchCopy ( NetMsgClt.szNotice, EMCLUB_NOTICE_LEN+1, pNetMsg->szNotice )`
- [L3945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3945) **call_expression** `GLGaeaServer::GetInstance()`
- [L3945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3945) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLUBCLIENT ( pCLUB->m_dwID, &NetMsgClt )`
- [L3947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3947) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubStorageGetDB — [L3950–3976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3950-L3976)

`BOOL GLGaeaServer::ServerClubStorageGetDB ( GLMSG::SNET_CLUB_STORAGE_GET_DB *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3952) **if_statement** `if ( !pNetMsg->m_pStream )`
- [L3952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3952) **return_statement** `return FALSE;`
- [L3952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3952) **unary_expression** `!pNetMsg->m_pStream`
- [L3955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3955) **init_declarator** `pCHAR(NULL)`
- [L3957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3957) **assignment_expression** `pCLUB = GetClubMan().GetClub ( pNetMsg->m_dwClubID )`
- [L3957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3957) **call_expression** `GetClubMan()`
- [L3957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3957) **call_expression** `GetClubMan().GetClub ( pNetMsg->m_dwClubID )`
- [L3958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3958) **goto_statement** `goto _END;`
- [L3958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3958) **if_statement** `if ( !pCLUB )`
- [L3958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3958) **unary_expression** `!pCLUB`
- [L3960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3960) **assignment_expression** `pCHAR = GetCharID ( pNetMsg->m_dwCharID )`
- [L3960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3960) **call_expression** `GetCharID ( pNetMsg->m_dwCharID )`
- [L3961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3961) **goto_statement** `goto _END;`
- [L3961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3961) **if_statement** `if ( !pCHAR )`
- [L3961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3961) **unary_expression** `!pCHAR`
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3963) **binary_expression** `pCHAR->m_dwGuild != pCLUB->m_dwID`
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3963) **goto_statement** `goto _END;`
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3963) **if_statement** `if ( pCHAR->m_dwGuild != pCLUB->m_dwID )`
- [L3964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3964) **binary_expression** `pCHAR->m_dwCharID != pCLUB->m_dwMasterID`
- [L3964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3964) **goto_statement** `goto _END;`
- [L3964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3964) **if_statement** `if ( pCHAR->m_dwCharID != pCLUB->m_dwMasterID )`
- [L3966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3966) **assignment_expression** `pCLUB->m_bVALID_STORAGE = TRUE`
- [L3967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3967) **assignment_expression** `pCLUB->m_lnStorageMoney = pNetMsg->m_lnStorageMoney`
- [L3968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3968) **call_expression** `pCLUB->SETSTORAGE_BYBUF ( *pNetMsg->m_pStream )`
- [L3970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3970) **call_expression** `pCHAR->MsgClubStorage ()`
- [L3973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3973) **call_expression** `SAFE_DELETE(pNetMsg->m_pStream)`
- [L3975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3975) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubInComeDn — [L3978–4011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3978-L4011)

`BOOL GLGaeaServer::ServerClubInComeDn ( DWORD dwClientID, GLMSG::SNET_CLUB_INCOME_DN *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3980) **binary_expression** `dwClientID != m_dwAgentSlot`
- [L3980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3980) **if_statement** `if ( dwClientID != m_dwAgentSlot )`
- [L3980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3980) **return_statement** `return FALSE;`
- [L3982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3982) **call_expression** `GetClubMan()`
- [L3982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3982) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwClubID )`
- [L3982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3982) **init_declarator** `*pCLUB = GetClubMan().GetClub ( pNetMsg->dwClubID )`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3983) **if_statement** `if ( !pCLUB )`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3983) **return_statement** `return FALSE;`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3983) **unary_expression** `!pCLUB`
- [L3985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3985) **call_expression** `GetCharID ( pCLUB->m_dwMasterID )`
- [L3985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3985) **init_declarator** `pCHAR = GetCharID ( pCLUB->m_dwMasterID )`
- [L3986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3986) **if_statement** `if ( !pCHAR )`
- [L3986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3986) **return_statement** `return FALSE;`
- [L3986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3986) **unary_expression** `!pCHAR`
- [L3987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3987) **if_statement** `if ( !pCLUB->m_bVALID_STORAGE )`
- [L3987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3987) **return_statement** `return FALSE;`
- [L3987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3987) **unary_expression** `!pCLUB->m_bVALID_STORAGE`
- [L3989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3989) **assignment_expression** `pCLUB->m_lnStorageMoney += pNetMsg->lnInComeMoney`
- [L3991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3991) **call_expression** `GLITEMLMT::GetInstance()`
- [L3991–3994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3991-L3994) **call_expression** `GLITEMLMT::GetInstance().ReqMoneyExc ( ID_CLUB, 0, ID_CLUB, pNetMsg->dwClubID, pNetMsg->lnInComeMoney, EMITEM_ROUTE_CLUBINCOME )`
- [L3996–3997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L3996-L3997) **call_expression** `CDebugSet::ToFile ( "<string>", "<string>", pNetMsg->dwClubID, pCLUB->m_dwMasterID, pNetMsg->lnInComeMoney )`
- [L4007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4007) **assignment_expression** `NetMsgClt.lnMoney = pCLUB->m_lnStorageMoney`
- [L4008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4008) **call_expression** `SENDTOCLIENT ( pCHAR->m_dwClientID, &NetMsgClt )`
- [L4010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4010) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubAllianceAddFld — [L4013–4054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4013-L4054)

`BOOL GLGaeaServer::ServerClubAllianceAddFld ( GLMSG::SNET_CLUB_ALLIANCE_ADD_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4015) **call_expression** `GetClubMan()`
- [L4015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4015) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwChiefClubID )`
- [L4015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4015) **init_declarator** `*pCLUB_CHIEF = GetClubMan().GetClub ( pNetMsg->dwChiefClubID )`
- [L4016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4016) **if_statement** `if ( !pCLUB_CHIEF )`
- [L4016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4016) **return_statement** `return FALSE;`
- [L4016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4016) **unary_expression** `!pCLUB_CHIEF`
- [L4018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4018) **call_expression** `GetClubMan()`
- [L4018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4018) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwIndianClubID )`
- [L4018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4018) **init_declarator** `*pCLUB_INDIAN = GetClubMan().GetClub ( pNetMsg->dwIndianClubID )`
- [L4019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4019) **if_statement** `if ( !pCLUB_INDIAN )`
- [L4019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4019) **return_statement** `return FALSE;`
- [L4019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4019) **unary_expression** `!pCLUB_INDIAN`
- [L4022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4022) **assignment_expression** `pCLUB_CHIEF->m_dwAlliance = pCLUB_CHIEF->m_dwID`
- [L4023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4023) **assignment_expression** `pCLUB_INDIAN->m_dwAlliance = pCLUB_CHIEF->m_dwID`
- [L4025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4025) **assignment_expression** `pCLUB_INDIAN->m_dwAllianceBattleWin = pCLUB_CHIEF->m_dwAllianceBattleWin`
- [L4026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4026) **assignment_expression** `pCLUB_INDIAN->m_dwAllianceBattleLose = pCLUB_CHIEF->m_dwAllianceBattleLose`
- [L4027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4027) **assignment_expression** `pCLUB_INDIAN->m_dwAllianceBattleDraw = pCLUB_CHIEF->m_dwAllianceBattleDraw`
- [L4029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4029) **call_expression** `pCLUB_CHIEF->AddAlliance ( pCLUB_CHIEF->m_dwID, pCLUB_CHIEF->m_szName )`
- [L4030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4030) **call_expression** `pCLUB_CHIEF->AddAlliance ( pCLUB_INDIAN->m_dwID, pCLUB_INDIAN->m_szName )`
- [L4053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4053) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubAllianceDel — [L4056–4074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4056-L4074)

`BOOL GLGaeaServer::ServerClubAllianceDel ( GLMSG::SNET_CLUB_ALLIANCE_DEL_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4058) **call_expression** `GetClubMan()`
- [L4058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4058) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwAlliance )`
- [L4058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4058) **init_declarator** `*pCLUB_CHIEF = GetClubMan().GetClub ( pNetMsg->dwAlliance )`
- [L4059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4059) **if_statement** `if ( !pCLUB_CHIEF )`
- [L4059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4059) **return_statement** `return FALSE;`
- [L4059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4059) **unary_expression** `!pCLUB_CHIEF`
- [L4061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4061) **call_expression** `GetClubMan()`
- [L4061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4061) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwDelClubID )`
- [L4061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4061) **init_declarator** `*pCLUB_INDIAN = GetClubMan().GetClub ( pNetMsg->dwDelClubID )`
- [L4062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4062) **if_statement** `if ( !pCLUB_INDIAN )`
- [L4062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4062) **return_statement** `return FALSE;`
- [L4062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4062) **unary_expression** `!pCLUB_INDIAN`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4064) **call_expression** `GLCLUBALLIANCE(pNetMsg->dwDelClubID,"<string>")`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4064) **call_expression** `pCLUB_CHIEF->m_setAlliance.find ( GLCLUBALLIANCE(pNetMsg->dwDelClubID,"<string>") )`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4064) **init_declarator** `del = pCLUB_CHIEF->m_setAlliance.find ( GLCLUBALLIANCE(pNetMsg->dwDelClubID,"<string>") )`
- [L4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4065) **binary_expression** `pCLUB_CHIEF->m_setAlliance.end()==del`
- [L4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4065) **call_expression** `pCLUB_CHIEF->m_setAlliance.end()`
- [L4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4065) **if_statement** `if ( pCLUB_CHIEF->m_setAlliance.end()==del )`
- [L4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4065) **return_statement** `return FALSE;`
- [L4068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4068) **call_expression** `pCLUB_CHIEF->m_setAlliance.erase ( del )`
- [L4071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4071) **call_expression** `pCLUB_INDIAN->ClearAlliance()`
- [L4073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4073) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubAllianceDis — [L4076–4099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4076-L4099)

`BOOL GLGaeaServer::ServerClubAllianceDis ( GLMSG::SNET_CLUB_ALLIANCE_DIS_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4078) **call_expression** `GetClubMan()`
- [L4078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4078) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwChiefClubID )`
- [L4078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4078) **init_declarator** `*pCLUB_CHIEF = GetClubMan().GetClub ( pNetMsg->dwChiefClubID )`
- [L4079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4079) **if_statement** `if ( !pCLUB_CHIEF )`
- [L4079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4079) **return_statement** `return FALSE;`
- [L4079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4079) **unary_expression** `!pCLUB_CHIEF`
- [L4082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4082) **call_expression** `pCLUB_CHIEF->m_setAlliance.begin()`
- [L4082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4082) **init_declarator** `pos = pCLUB_CHIEF->m_setAlliance.begin()`
- [L4083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4083) **call_expression** `pCLUB_CHIEF->m_setAlliance.end()`
- [L4083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4083) **init_declarator** `end = pCLUB_CHIEF->m_setAlliance.end()`
- [L4084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4084) **binary_expression** `pos!=end`
- [L4084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4084) **for_statement** `for ( ; pos!=end; ++pos )`
- [L4084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4084) **update_expression** `++pos`
- [L4086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4086) **init_declarator** `&sALLIANCE = *pos`
- [L4087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4087) **binary_expression** `sALLIANCE.m_dwID==pCLUB_CHIEF->m_dwID`
- [L4087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4087) **continue_statement** `continue;`
- [L4087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4087) **if_statement** `if ( sALLIANCE.m_dwID==pCLUB_CHIEF->m_dwID )`
- [L4089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4089) **call_expression** `GetClubMan()`
- [L4089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4089) **call_expression** `GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4089) **init_declarator** `*pCLUB_IND = GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4090) **continue_statement** `continue;`
- [L4090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4090) **if_statement** `if ( !pCLUB_IND )`
- [L4090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4090) **unary_expression** `!pCLUB_IND`
- [L4092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4092) **call_expression** `pCLUB_IND->ClearAlliance()`
- [L4096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4096) **call_expression** `pCLUB_CHIEF->ClearAlliance()`
- [L4098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4098) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubBattleBeginFld — [L4101–4161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4101-L4161)

`BOOL GLGaeaServer::ServerClubBattleBeginFld ( GLMSG::SNET_CLUB_BATTLE_BEGIN_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4103) **call_expression** `GetClubMan()`
- [L4103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4103) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwChiefClubID )`
- [L4103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4103) **init_declarator** `*pCLUB_CHIEF = GetClubMan().GetClub ( pNetMsg->dwChiefClubID )`
- [L4104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4104) **if_statement** `if ( !pCLUB_CHIEF )`
- [L4104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4104) **return_statement** `return FALSE;`
- [L4104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4104) **unary_expression** `!pCLUB_CHIEF`
- [L4106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4106) **call_expression** `GetClubMan()`
- [L4106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4106) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwIndianClubID )`
- [L4106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4106) **init_declarator** `*pCLUB_INDIAN = GetClubMan().GetClub ( pNetMsg->dwIndianClubID )`
- [L4107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4107) **if_statement** `if ( !pCLUB_INDIAN )`
- [L4107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4107) **return_statement** `return FALSE;`
- [L4107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4107) **unary_expression** `!pCLUB_INDIAN`
- [L4111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4111) **assignment_expression** `sClubBattle.m_tStartTime = pNetMsg->tStartTime`
- [L4112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4112) **assignment_expression** `sClubBattle.m_tEndTime = pNetMsg->tEndTime`
- [L4113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4113) **assignment_expression** `sClubBattle.m_bAlliance = pNetMsg->bAlliance`
- [L4115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4115) **if_statement** `if( pNetMsg->bAlliance )`
- [L4117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4117) **assignment_expression** `sClubBattle.m_dwCLUBID = pNetMsg->dwIndianClubID`
- [L4118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4118) **call_expression** `StringCchCopy ( sClubBattle.m_szClubName, CHAR_SZNAME, pCLUB_INDIAN->m_szName )`
- [L4120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4120) **call_expression** `pCLUB_CHIEF->m_setAlliance.begin()`
- [L4120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4120) **init_declarator** `pos = pCLUB_CHIEF->m_setAlliance.begin()`
- [L4121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4121) **call_expression** `pCLUB_CHIEF->m_setAlliance.end()`
- [L4121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4121) **init_declarator** `end = pCLUB_CHIEF->m_setAlliance.end()`
- [L4122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4122) **binary_expression** `pos!=end`
- [L4122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4122) **for_statement** `for ( ; pos!=end; ++pos )`
- [L4122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4122) **update_expression** `++pos`
- [L4124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4124) **init_declarator** `&sALLIANCE = *pos`
- [L4126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4126) **call_expression** `GetClubMan()`
- [L4126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4126) **call_expression** `GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4126) **init_declarator** `*pCLUB = GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4127) **continue_statement** `continue;`
- [L4127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4127) **if_statement** `if ( !pCLUB )`
- [L4127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4127) **unary_expression** `!pCLUB`
- [L4129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4129) **call_expression** `pCLUB->ADDBATTLECLUB( sClubBattle )`
- [L4133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4133) **assignment_expression** `sClubBattle.m_dwCLUBID = pNetMsg->dwChiefClubID`
- [L4134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4134) **call_expression** `StringCchCopy ( sClubBattle.m_szClubName, CHAR_SZNAME, pCLUB_CHIEF->m_szName )`
- [L4136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4136) **assignment_expression** `pos = pCLUB_INDIAN->m_setAlliance.begin()`
- [L4136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4136) **call_expression** `pCLUB_INDIAN->m_setAlliance.begin()`
- [L4137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4137) **assignment_expression** `end = pCLUB_INDIAN->m_setAlliance.end()`
- [L4137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4137) **call_expression** `pCLUB_INDIAN->m_setAlliance.end()`
- [L4138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4138) **binary_expression** `pos!=end`
- [L4138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4138) **for_statement** `for ( ; pos!=end; ++pos )`
- [L4138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4138) **update_expression** `++pos`
- [L4140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4140) **init_declarator** `&sALLIANCE = *pos`
- [L4142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4142) **call_expression** `GetClubMan()`
- [L4142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4142) **call_expression** `GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4142) **init_declarator** `*pCLUB = GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4143) **continue_statement** `continue;`
- [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4143) **if_statement** `if ( !pCLUB )`
- [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4143) **unary_expression** `!pCLUB`
- [L4145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4145) **call_expression** `pCLUB->ADDBATTLECLUB( sClubBattle )`
- [L4151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4151) **assignment_expression** `sClubBattle.m_dwCLUBID = pNetMsg->dwIndianClubID`
- [L4152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4152) **call_expression** `StringCchCopy ( sClubBattle.m_szClubName, CHAR_SZNAME, pCLUB_INDIAN->m_szName )`
- [L4153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4153) **call_expression** `pCLUB_CHIEF->ADDBATTLECLUB( sClubBattle )`
- [L4155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4155) **assignment_expression** `sClubBattle.m_dwCLUBID = pNetMsg->dwChiefClubID`
- [L4156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4156) **call_expression** `StringCchCopy ( sClubBattle.m_szClubName, CHAR_SZNAME, pCLUB_CHIEF->m_szName )`
- [L4157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4157) **call_expression** `pCLUB_INDIAN->ADDBATTLECLUB( sClubBattle )`
- [L4160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4160) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubBattleOverFld — [L4163–4273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4163-L4273)

`BOOL GLGaeaServer::ServerClubBattleOverFld ( GLMSG::SNET_CLUB_BATTLE_OVER_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4165) **call_expression** `GetClubMan()`
- [L4165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4165) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwWinClubID )`
- [L4165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4165) **init_declarator** `*pCLUB_CHIEF = GetClubMan().GetClub ( pNetMsg->dwWinClubID )`
- [L4166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4166) **if_statement** `if ( !pCLUB_CHIEF )`
- [L4166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4166) **return_statement** `return FALSE;`
- [L4166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4166) **unary_expression** `!pCLUB_CHIEF`
- [L4168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4168) **call_expression** `GetClubMan()`
- [L4168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4168) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwLoseClubID )`
- [L4168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4168) **init_declarator** `*pCLUB_INDIAN = GetClubMan().GetClub ( pNetMsg->dwLoseClubID )`
- [L4169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4169) **if_statement** `if ( !pCLUB_INDIAN )`
- [L4169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4169) **return_statement** `return FALSE;`
- [L4169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4169) **unary_expression** `!pCLUB_INDIAN`
- [L4171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4171) **call_expression** `pCLUB_CHIEF->GetClubBattle( pNetMsg->dwLoseClubID )`
- [L4171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4171) **init_declarator** `* pClubBattle = pCLUB_CHIEF->GetClubBattle( pNetMsg->dwLoseClubID )`
- [L4172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4172) **if_statement** `if ( !pClubBattle )`
- [L4172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4172) **return_statement** `return FALSE;`
- [L4172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4172) **unary_expression** `!pClubBattle`
- [L4174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4174) **if_statement** `if ( pClubBattle->m_bAlliance )`
- [L4178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4178) **call_expression** `DelPlayHostileAllianceBattle( pNetMsg->dwWinClubID, pNetMsg->dwLoseClubID )`
- [L4181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4181) **call_expression** `pCLUB_CHIEF->m_setAlliance.begin()`
- [L4181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4181) **init_declarator** `pos = pCLUB_CHIEF->m_setAlliance.begin()`
- [L4182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4182) **call_expression** `pCLUB_CHIEF->m_setAlliance.end()`
- [L4182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4182) **init_declarator** `end = pCLUB_CHIEF->m_setAlliance.end()`
- [L4183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4183) **binary_expression** `pos!=end`
- [L4183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4183) **for_statement** `for ( ; pos!=end; ++pos )`
- [L4183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4183) **update_expression** `++pos`
- [L4185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4185) **init_declarator** `&sALLIANCE = *pos`
- [L4186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4186) **call_expression** `GetClubMan()`
- [L4186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4186) **call_expression** `GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4186) **init_declarator** `*pCLUB = GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4187) **continue_statement** `continue;`
- [L4187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4187) **if_statement** `if ( !pCLUB )`
- [L4187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4187) **unary_expression** `!pCLUB`
- [L4189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4189) **switch_statement** `switch( pNetMsg->emFB )`
- [L4191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4191) **break_statement** `break;`
- [L4191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4191) **case_statement** `case EMCLUB_BATTLE_OVER_DRAW`
- [L4191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4191) **update_expression** `pCLUB->m_dwAllianceBattleDraw++`
- [L4192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4192) **break_statement** `break;`
- [L4192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4192) **case_statement** `case EMCLUB_BATTLE_OVER_WIN`
- [L4192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4192) **update_expression** `pCLUB->m_dwAllianceBattleWin++`
- [L4193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4193) **break_statement** `break;`
- [L4193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4193) **case_statement** `case EMCLUB_BATTLE_OVER_LOSE`
- [L4194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4194) **break_statement** `break;`
- [L4194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4194) **case_statement** `case EMCLUB_BATTLE_OVER_ARMISTICE`
- [L4194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4194) **update_expression** `pCLUB->m_dwAllianceBattleDraw++`
- [L4195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4195) **break_statement** `break;`
- [L4195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4195) **case_statement** `case EMCLUB_BATTLE_OVER_SUBMISSION`
- [L4195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4195) **update_expression** `pCLUB->m_dwAllianceBattleWin++`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4196) **break_statement** `break;`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4196) **case_statement** `case EMCLUB_BATTLE_OVER_TARSUBMISSION`
- [L4199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4199) **call_expression** `pCLUB->DELBATTLECLUB( pNetMsg->dwLoseClubID )`
- [L4204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4204) **assignment_expression** `pos = pCLUB_INDIAN->m_setAlliance.begin()`
- [L4204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4204) **call_expression** `pCLUB_INDIAN->m_setAlliance.begin()`
- [L4205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4205) **assignment_expression** `end = pCLUB_INDIAN->m_setAlliance.end()`
- [L4205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4205) **call_expression** `pCLUB_INDIAN->m_setAlliance.end()`
- [L4206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4206) **binary_expression** `pos!=end`
- [L4206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4206) **for_statement** `for ( ; pos!=end; ++pos )`
- [L4206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4206) **update_expression** `++pos`
- [L4208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4208) **init_declarator** `&sALLIANCE = *pos`
- [L4209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4209) **call_expression** `GetClubMan()`
- [L4209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4209) **call_expression** `GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4209) **init_declarator** `*pCLUB = GetClubMan().GetClub ( sALLIANCE.m_dwID )`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4210) **continue_statement** `continue;`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4210) **if_statement** `if ( !pCLUB )`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4210) **unary_expression** `!pCLUB`
- [L4212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4212) **switch_statement** `switch( pNetMsg->emFB )`
- [L4214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4214) **break_statement** `break;`
- [L4214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4214) **case_statement** `case EMCLUB_BATTLE_OVER_DRAW`
- [L4214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4214) **update_expression** `pCLUB->m_dwAllianceBattleDraw++`
- [L4215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4215) **break_statement** `break;`
- [L4215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4215) **case_statement** `case EMCLUB_BATTLE_OVER_WIN`
- [L4215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4215) **update_expression** `pCLUB->m_dwAllianceBattleLose++`
- [L4216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4216) **break_statement** `break;`
- [L4216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4216) **case_statement** `case EMCLUB_BATTLE_OVER_LOSE`
- [L4217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4217) **break_statement** `break;`
- [L4217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4217) **case_statement** `case EMCLUB_BATTLE_OVER_ARMISTICE`
- [L4217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4217) **update_expression** `pCLUB->m_dwAllianceBattleDraw++`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4218) **break_statement** `break;`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4218) **case_statement** `case EMCLUB_BATTLE_OVER_SUBMISSION`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4218) **update_expression** `pCLUB->m_dwAllianceBattleLose++`
- [L4219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4219) **break_statement** `break;`
- [L4219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4219) **case_statement** `case EMCLUB_BATTLE_OVER_TARSUBMISSION`
- [L4222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4222) **call_expression** `pCLUB->DELBATTLECLUB( pNetMsg->dwWinClubID )`
- [L4229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4229) **switch_statement** `switch( pNetMsg->emFB )`
- [L4231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4231) **case_statement** `case EMCLUB_BATTLE_OVER_DRAW`
- [L4233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4233) **update_expression** `pCLUB_CHIEF->m_dwBattleDraw++`
- [L4234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4234) **update_expression** `pCLUB_INDIAN->m_dwBattleDraw++`
- [L4236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4236) **break_statement** `break;`
- [L4237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4237) **case_statement** `case EMCLUB_BATTLE_OVER_WIN`
- [L4239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4239) **update_expression** `pCLUB_CHIEF->m_dwBattleWin++`
- [L4240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4240) **update_expression** `pCLUB_INDIAN->m_dwBattleLose++`
- [L4242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4242) **break_statement** `break;`
- [L4243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4243) **case_statement** `case EMCLUB_BATTLE_OVER_LOSE`
- [L4244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4244) **break_statement** `break;`
- [L4245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4245) **case_statement** `case EMCLUB_BATTLE_OVER_ARMISTICE`
- [L4247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4247) **update_expression** `pCLUB_CHIEF->m_dwBattleDraw++`
- [L4248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4248) **update_expression** `pCLUB_INDIAN->m_dwBattleDraw++`
- [L4250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4250) **break_statement** `break;`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4251) **case_statement** `case EMCLUB_BATTLE_OVER_SUBMISSION`
- [L4253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4253) **update_expression** `pCLUB_CHIEF->m_dwBattleWin++`
- [L4254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4254) **update_expression** `pCLUB_INDIAN->m_dwBattleLose++`
- [L4256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4256) **break_statement** `break;`
- [L4257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4257) **case_statement** `case EMCLUB_BATTLE_OVER_TARSUBMISSION`
- [L4258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4258) **break_statement** `break;`
- [L4263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4263) **call_expression** `DelPlayHostileClubBattle( pNetMsg->dwWinClubID, pNetMsg->dwLoseClubID )`
- [L4265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4265) **call_expression** `pCLUB_CHIEF->DELBATTLECLUB( pNetMsg->dwLoseClubID )`
- [L4266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4266) **call_expression** `pCLUB_INDIAN->DELBATTLECLUB( pNetMsg->dwWinClubID )`
- [L4271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4271) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubBattleKillUpdate — [L4275–4287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4275-L4287)

`BOOL GLGaeaServer::ServerClubBattleKillUpdate( GLMSG::SNET_CLUB_BATTLE_KILL_UPDATE_FLD* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4277) **call_expression** `GetClubMan()`
- [L4277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4277) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwClubID )`
- [L4277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4277) **init_declarator** `*pMyClub = GetClubMan().GetClub ( pNetMsg->dwClubID )`
- [L4278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4278) **if_statement** `if ( !pMyClub )`
- [L4278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4278) **return_statement** `return FALSE;`
- [L4278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4278) **unary_expression** `!pMyClub`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4280) **call_expression** `pMyClub->GetClubBattle( pNetMsg->dwBattleClubID )`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4280) **init_declarator** `* pBattle = pMyClub->GetClubBattle( pNetMsg->dwBattleClubID )`
- [L4281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4281) **if_statement** `if ( !pBattle )`
- [L4281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4281) **return_statement** `return FALSE;`
- [L4281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4281) **unary_expression** `!pBattle`
- [L4283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4283) **assignment_expression** `pBattle->m_wKillPoint = pNetMsg->wKillPoint`
- [L4284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4284) **assignment_expression** `pBattle->m_wDeathPoint = pNetMsg->wDeathPoint`
- [L4286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4286) **return_statement** `return TRUE;`


### GLGaeaServer::ServerClubBattleLastKillUpdate — [L4289–4309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4289-L4309)

`BOOL GLGaeaServer::ServerClubBattleLastKillUpdate( GLMSG::SNET_CLUB_BATTLE_LAST_KILL_UPDATE_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4291) **call_expression** `GetClubMan()`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4291) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwClubID_A )`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4291) **init_declarator** `*pMyClub = GetClubMan().GetClub ( pNetMsg->dwClubID_A )`
- [L4292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4292) **if_statement** `if ( !pMyClub )`
- [L4292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4292) **return_statement** `return FALSE;`
- [L4292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4292) **unary_expression** `!pMyClub`
- [L4294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4294) **call_expression** `GetClubMan()`
- [L4294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4294) **call_expression** `GetClubMan().GetClub ( pNetMsg->dwClubID_B )`
- [L4294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4294) **init_declarator** `*pTarClub = GetClubMan().GetClub ( pNetMsg->dwClubID_B )`
- [L4295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4295) **if_statement** `if ( !pTarClub )`
- [L4295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4295) **return_statement** `return FALSE;`
- [L4295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4295) **unary_expression** `!pTarClub`
- [L4297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4297) **call_expression** `pMyClub->GetClubBattle( pNetMsg->dwClubID_B )`
- [L4297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4297) **init_declarator** `* pBattle = pMyClub->GetClubBattle( pNetMsg->dwClubID_B )`
- [L4298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4298) **if_statement** `if ( !pBattle )`
- [L4298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4298) **return_statement** `return FALSE;`
- [L4298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4298) **unary_expression** `!pBattle`
- [L4301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4301) **assignment_expression** `NetMsg.dwClubID_A = pNetMsg->dwClubID_A`
- [L4302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4302) **assignment_expression** `NetMsg.dwClubID_B = pNetMsg->dwClubID_B`
- [L4303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4303) **assignment_expression** `NetMsg.wKillPoint = pBattle->m_wKillPointTemp`
- [L4304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4304) **assignment_expression** `NetMsg.wDeathPoint = pBattle->m_wDeathPointTemp`
- [L4306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4306) **call_expression** `SENDTOAGENT( &NetMsg )`
- [L4308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4308) **return_statement** `return TRUE;`


### GLGaeaServer::ServerLevelEventEnd — [L4311–4359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4311-L4359)

`BOOL GLGaeaServer::ServerLevelEventEnd( GLMSG::SNET_LEVEL_EVENT_END_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4313) **init_declarator** `nidMAP( pNetMsg->dwMapID )`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4314) **call_expression** `GetByMapID( nidMAP )`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4314) **init_declarator** `*pLandMan = GetByMapID( nidMAP )`
- [L4315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4315) **if_statement** `if( pLandMan )`
- [L4317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4317) **init_declarator** `nidMAP( pNetMsg->dwHallMapID )`
- [L4319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4319) **call_expression** `m_MapList.find ( nidMAP.dwID )`
- [L4319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4319) **init_declarator** `iter = m_MapList.find ( nidMAP.dwID )`
- [L4320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4320) **binary_expression** `iter==m_MapList.end()`
- [L4320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4320) **call_expression** `m_MapList.end()`
- [L4320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4320) **if_statement** `if( iter==m_MapList.end() )`
- [L4320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4320) **return_statement** `return FALSE;`
- [L4322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4322) **init_declarator** `*pMapNode = &(*iter).second`
- [L4325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4325) **call_expression** `pMapNode->strFile.c_str()`
- [L4325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4325) **call_expression** `sMapAxisInfo.LoadFile ( pMapNode->strFile.c_str() )`
- [L4328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4328) **assignment_expression** `NetMsgAg.sMAPID = nidMAP`
- [L4329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4329) **assignment_expression** `NetMsgAg.dwGATEID = UINT_MAX`
- [L4331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4331) **init_declarator** `* pCharNode = pLandMan->m_GlobPCList.m_pHead`
- [L4332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4332) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L4332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4332) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L4334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4334) **init_declarator** `pChar = pCharNode->Data`
- [L4335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4335) **continue_statement** `continue;`
- [L4335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4335) **if_statement** `if( !pChar )`
- [L4335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4335) **unary_expression** `!pChar`
- [L4337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4337) **binary_expression** `rand() % MAX_EVENT_POS`
- [L4337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4337) **call_expression** `rand()`
- [L4337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4337) **init_declarator** `nRandNum = rand() % MAX_EVENT_POS`
- [L4338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4338) **init_declarator** `levPos = pNetMsg->levPos[nRandNum]`
- [L4340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4340) **init_declarator** `vPOS(0,0,0)`
- [L4341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4341) **call_expression** `sMapAxisInfo.MapPos2MiniPos ( levPos.m_dwPOS_X, levPos.m_dwPOS_Y, vPOS.x, vPOS.z )`
- [L4343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4343) **assignment_expression** `NetMsgAg.vPOS = vPOS`
- [L4345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4345) **call_expression** `SENDTOAGENT( pChar->m_dwClientID, &NetMsgAg )`
- [L4348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4348) **call_expression** `DropOutPET ( pChar->m_dwPetGUID, true, true )`
- [L4350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4350) **call_expression** `SaveVehicle( pChar->m_dwClientID, pChar->m_dwGaeaID, true )`
- [L4353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4353) **binary_expression** `i<SKILL_SUMMON_MAX_CLIENT_NUM`
- [L4353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4353) **for_statement** `for ( int i=0; i<SKILL_SUMMON_MAX_CLIENT_NUM; ++i )`
- [L4353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4353) **init_declarator** `i=0`
- [L4353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4353) **update_expression** `++i`
- [L4354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4354) **call_expression** `DropOutSummon ( pChar->m_dwSummonGUID_FLD[i] )`
- [L4358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4358) **return_statement** `return TRUE;`


### GLGaeaServer::ServerLevelEventWarning — [L4361–4381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4361-L4381)

`BOOL GLGaeaServer::ServerLevelEventWarning( GLMSG::SNET_LEVEL_EVENT_WARNING_FLD * pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4363) **init_declarator** `nidMAP( pNetMsg->dwMapID )`
- [L4364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4364) **call_expression** `GetByMapID( nidMAP )`
- [L4364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4364) **init_declarator** `*pLandMan = GetByMapID( nidMAP )`
- [L4365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4365) **if_statement** `if( pLandMan )`
- [L4368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4368) **assignment_expression** `NetMsgBrd.bOn = pNetMsg->bOn`
- [L4370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4370) **init_declarator** `* pCharNode = pLandMan->m_GlobPCList.m_pHead`
- [L4371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4371) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L4371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4371) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L4373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4373) **init_declarator** `pChar = pCharNode->Data`
- [L4374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4374) **continue_statement** `continue;`
- [L4374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4374) **if_statement** `if( !pChar )`
- [L4374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4374) **unary_expression** `!pChar`
- [L4376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4376) **call_expression** `SENDTOCLIENT( pChar->m_dwClientID, &NetMsgBrd )`
- [L4380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4380) **return_statement** `return TRUE;`


### GLGaeaServer::ServerLevelEventCountdown — [L4383–4403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4383-L4403)

`BOOL GLGaeaServer::ServerLevelEventCountdown( GLMSG::SNET_LEVEL_EVENT_COUNTDOWN_FLD * pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4385) **init_declarator** `nidMAP( pNetMsg->dwMapID )`
- [L4386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4386) **call_expression** `GetByMapID( nidMAP )`
- [L4386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4386) **init_declarator** `*pLandMan = GetByMapID( nidMAP )`
- [L4387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4387) **if_statement** `if( pLandMan )`
- [L4390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4390) **assignment_expression** `NetMsgBrd.nCount = pNetMsg->nCount`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4392) **init_declarator** `* pCharNode = pLandMan->m_GlobPCList.m_pHead`
- [L4393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4393) **assignment_expression** `pCharNode = pCharNode->pNext`
- [L4393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4393) **for_statement** `for ( ; pCharNode; pCharNode = pCharNode->pNext )`
- [L4395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4395) **init_declarator** `pChar = pCharNode->Data`
- [L4396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4396) **continue_statement** `continue;`
- [L4396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4396) **if_statement** `if( !pChar )`
- [L4396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4396) **unary_expression** `!pChar`
- [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4398) **call_expression** `SENDTOCLIENT( pChar->m_dwClientID, &NetMsgBrd )`
- [L4402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4402) **return_statement** `return TRUE;`


### GLGaeaServer::RequestChargedItem2Inven — [L4405–4497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4405-L4497)

`BOOL GLGaeaServer::RequestChargedItem2Inven ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNET_CHARGED_ITEM2_INVEN *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4408) **init_declarator** `wPosX(0)`
- [L4408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4408) **init_declarator** `wPosY(0)`
- [L4410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4410) **call_expression** `CTime::GetCurrentTime()`
- [L4410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4410) **init_declarator** `cTIME = CTime::GetCurrentTime()`
- [L4415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4415) **call_expression** `GetChar(dwGaeaID)`
- [L4415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4415) **init_declarator** `*pChar = GetChar(dwGaeaID)`
- [L4416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4416) **goto_statement** `goto _DB_RESTORE;`
- [L4416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4416) **if_statement** `if ( !pChar )`
- [L4416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4416) **unary_expression** `!pChar`
- [L4418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4418) **binary_expression** `pNetMsg->dwUserID != pChar->GetUserID()`
- [L4418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4418) **call_expression** `pChar->GetUserID()`
- [L4418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4418) **goto_statement** `goto _DB_RESTORE;`
- [L4418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4418) **if_statement** `if ( pNetMsg->dwUserID != pChar->GetUserID() )`
- [L4420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4420) **assignment_expression** `pITEM = GLItemMan::GetInstance().GetItem ( pNetMsg->nidITEM )`
- [L4420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4420) **call_expression** `GLItemMan::GetInstance()`
- [L4420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4420) **call_expression** `GLItemMan::GetInstance().GetItem ( pNetMsg->nidITEM )`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4421) **goto_statement** `goto _DB_RESTORE;`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4421) **if_statement** `if ( !pITEM )`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4421) **unary_expression** `!pITEM`
- [L4423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4423) **call_expression** `pChar->m_cInventory.FindInsrtable ( pITEM->sBasicOp.wInvenSizeX, pITEM->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L4423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4423) **init_declarator** `bOK = pChar->m_cInventory.FindInsrtable ( pITEM->sBasicOp.wInvenSizeX, pITEM->sBasicOp.wInvenSizeY, wPosX, wPosY )`
- [L4424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4424) **goto_statement** `goto _DB_RESTORE;`
- [L4424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4424) **if_statement** `if ( !bOK )`
- [L4424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4424) **unary_expression** `!bOK`
- [L4427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4427) **assignment_expression** `sITEM_NEW.sNativeID = pNetMsg->nidITEM`
- [L4428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4428) **assignment_expression** `sITEM_NEW.tBORNTIME = cTIME.GetTime()`
- [L4428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4428) **call_expression** `cTIME.GetTime()`
- [L4431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4431) **assignment_expression** `sITEM_NEW.wTurnNum = pITEM->GETAPPLYNUM()`
- [L4431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4431) **call_expression** `pITEM->GETAPPLYNUM()`
- [L4434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4434) **assignment_expression** `sITEM_NEW.cDAMAGE = (BYTE)pITEM->sBasicOp.wGradeAttack`
- [L4434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4434) **cast_expression** `(BYTE)pITEM->sBasicOp.wGradeAttack`
- [L4435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4435) **assignment_expression** `sITEM_NEW.cDEFENSE = (BYTE)pITEM->sBasicOp.wGradeDefense`
- [L4435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4435) **cast_expression** `(BYTE)pITEM->sBasicOp.wGradeDefense`
- [L4439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4439) **call_expression** `sITEM_NEW.GENERATE_RANDOM_OPT()`
- [L4439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4439) **if_statement** `if( sITEM_NEW.GENERATE_RANDOM_OPT() )`
- [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4441) **call_expression** `GLITEMLMT::GetInstance()`
- [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4441) **call_expression** `GLITEMLMT::GetInstance().ReqRandomItem( sITEM_NEW )`
- [L4446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4446) **assignment_expression** `sITEM_NEW.cGenType = EMGEN_BILLING`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4447) **assignment_expression** `sITEM_NEW.cChnID = (BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4447) **call_expression** `GLGaeaServer::GetInstance()`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4447) **call_expression** `GLGaeaServer::GetInstance().GetServerChannel()`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4447) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetServerChannel()`
- [L4448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4448) **assignment_expression** `sITEM_NEW.cFieldID = (BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L4448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4448) **call_expression** `GLGaeaServer::GetInstance()`
- [L4448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4448) **call_expression** `GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L4448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4448) **cast_expression** `(BYTE)GLGaeaServer::GetInstance().GetFieldSvrID()`
- [L4449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4449) **assignment_expression** `sITEM_NEW.lnGenNum = GLITEMLMT::GetInstance().RegItemGen ( sITEM_NEW.sNativeID, EMGEN_BILLING )`
- [L4449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4449) **call_expression** `GLITEMLMT::GetInstance()`
- [L4449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4449) **call_expression** `GLITEMLMT::GetInstance().RegItemGen ( sITEM_NEW.sNativeID, EMGEN_BILLING )`
- [L4452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4452) **call_expression** `GLItemMan::GetInstance()`
- [L4452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4452) **call_expression** `GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L4452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4452) **init_declarator** `* pitem_data_check = GLItemMan::GetInstance().GetItem( sITEM_NEW.sNativeID )`
- [L4453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4453) **binary_expression** `pitem_data_check && pitem_data_check->sBasicOp.bItemColor`
- [L4453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4453) **if_statement** `if ( pitem_data_check && pitem_data_check->sBasicOp.bItemColor )`
- [L4455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4455) **assignment_expression** `sITEM_NEW.wColor1 = pitem_data_check->sBasicOp.wItemColor1`
- [L4456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4456) **assignment_expression** `sITEM_NEW.wColor2 = pitem_data_check->sBasicOp.wItemColor2`
- [L4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4459) **call_expression** `pChar->m_cInventory.InsertItem ( sITEM_NEW, wPosX, wPosY )`
- [L4462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4462) **call_expression** `pChar->DoActivityTakeItem( sITEM_NEW.sNativeID, sITEM_NEW.wTurnNum )`
- [L4466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4466) **call_expression** `pChar->m_cInventory.GetItem ( wPosX, wPosY )`
- [L4466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4466) **init_declarator** `*pINVENITEM = pChar->m_cInventory.GetItem ( wPosX, wPosY )`
- [L4467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4467) **if_statement** `if ( !pINVENITEM )`
- [L4467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4467) **return_statement** `return FALSE;`
- [L4467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4467) **unary_expression** `!pINVENITEM`
- [L4468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4468) **assignment_expression** `NetMsgInven.Data = *pINVENITEM`
- [L4469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4469) **call_expression** `GLGaeaServer::GetInstance()`
- [L4469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4469) **call_expression** `GLGaeaServer::GetInstance().SENDTOCLIENT(pChar->m_dwClientID,&NetMsgInven)`
- [L4473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4473) **call_expression** `GLITEMLMT::GetInstance()`
- [L4473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4473) **call_expression** `GLITEMLMT::GetInstance().ReqItemRoute ( sITEM_NEW, ID_CHAR, 0, ID_CHAR, pChar->m_dwCharID, EMITEM_ROUTE_CHAR, sITEM_NEW.wTurnNum )`
- [L4476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4476) **assignment_expression** `pos = pChar->m_mapCharged.find ( pNetMsg->szPurKey )`
- [L4476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4476) **call_expression** `pChar->m_mapCharged.find ( pNetMsg->szPurKey )`
- [L4477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4477) **binary_expression** `pos!=pChar->m_mapCharged.end()`
- [L4477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4477) **call_expression** `pChar->m_mapCharged.end()`
- [L4477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4477) **if_statement** `if ( pos!=pChar->m_mapCharged.end() )`
- [L4479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4479) **call_expression** `pChar->m_mapCharged.erase ( pos )`
- [L4484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4484) **assignment_expression** `NetMsgDel.dwID = pNetMsg->dwInvenPos`
- [L4485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4485) **call_expression** `SENDTOCLIENT ( pChar->m_dwClientID, &NetMsgDel )`
- [L4487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4487) **return_statement** `return TRUE;`
- [L4490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4490) **call_expression** `GetDBMan()`
- [L4490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4490) **if_statement** `if ( GetDBMan() )`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4492) **init_declarator** `*pDbAction = new CPurchaseItem_Restore(pNetMsg->szPurKey)`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4492) **new_expression** `new CPurchaseItem_Restore(pNetMsg->szPurKey)`
- [L4493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4493) **call_expression** `GetDBMan()`
- [L4493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4493) **call_expression** `GetDBMan()->AddJob ( pDbAction )`
- [L4496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4496) **return_statement** `return FALSE;`


### GLGaeaServer::RequestConftSPtyExp — [L4499–4513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4499-L4513)

`BOOL GLGaeaServer::RequestConftSPtyExp ( GLMSG::SNET_CONFT_SPTY_EXP_FLD *pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4501) **init_declarator** `*pCharNode = m_GaeaPCList.m_pHead`
- [L4502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4502) **assignment_expression** `pCharNode=pCharNode->pNext`
- [L4502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4502) **for_statement** `for ( ; pCharNode; pCharNode=pCharNode->pNext )`
- [L4504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4504) **init_declarator** `*pChar = pCharNode->Data`
- [L4506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4506) **binary_expression** `pChar->m_wSchool != pNetMsg->wSCHOOL`
- [L4506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4506) **continue_statement** `continue;`
- [L4506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4506) **if_statement** `if ( pChar->m_wSchool != pNetMsg->wSCHOOL )`
- [L4508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4508) **binary_expression** `pChar->m_sExperience.lnMax * pNetMsg->fEXP_RATE`
- [L4508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4508) **call_expression** `int ( pChar->m_sExperience.lnMax * pNetMsg->fEXP_RATE )`
- [L4508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4508) **init_declarator** `nExp = int ( pChar->m_sExperience.lnMax * pNetMsg->fEXP_RATE )`
- [L4509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4509) **call_expression** `pChar->ReceiveExp ( nExp, true )`
- [L4512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4512) **return_statement** `return TRUE;`


### GLGaeaServer::RequestGenItemFieldFB — [L4515–4523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4515-L4523)

`BOOL GLGaeaServer::RequestGenItemFieldFB ( GLMSG::SNET_REQ_GENITEM_FLD_FB * pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4517) **call_expression** `GetByMapID ( pNetMsg->sMAPID )`
- [L4517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4517) **init_declarator** `* pLandMan = GetByMapID ( pNetMsg->sMAPID )`
- [L4518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4518) **if_statement** `if ( !pLandMan )`
- [L4518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4518) **return_statement** `return FALSE;`
- [L4518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4518) **unary_expression** `!pLandMan`
- [L4520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4520) **call_expression** `pLandMan->RequestGenItemFieldFB ( pNetMsg )`
- [L4522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4522) **return_statement** `return TRUE;`


### GLGaeaServer::RequestInvenTeleport — [L4528–4697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4528-L4697)

`BOOL GLGaeaServer::RequestInvenTeleport ( DWORD dwClientID, DWORD dwGaeaID, GLMSG::SNETPC_REQ_INVEN_TELEPORT* pNetMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4530) **call_expression** `GetChar(dwGaeaID)`
- [L4530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4530) **init_declarator** `* pChar = GetChar(dwGaeaID)`
- [L4531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4531) **if_statement** `if ( !pChar )`
- [L4531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4531) **return_statement** `return FALSE;`
- [L4531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4531) **unary_expression** `!pChar`
- [L4536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4536) **call_expression** `pChar->IsValidBody()`
- [L4536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4536) **if_statement** `if ( !pChar->IsValidBody() )`
- [L4536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4536) **unary_expression** `!pChar->IsValidBody()`
- [L4538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4538) **assignment_expression** `NetMsgFB.emFB = EMREQ_TELEPORT_FB_CONDITION`
- [L4539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4539) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4540) **return_statement** `return FALSE;`
- [L4544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4544) **call_expression** `pChar->m_sCONFTING.IsCONFRONTING()`
- [L4544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4544) **if_statement** `if ( pChar->m_sCONFTING.IsCONFRONTING() )`
- [L4546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4546) **assignment_expression** `NetMsgFB.emFB = EMREQ_TELEPORT_FB_CONDITION`
- [L4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4547) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4548) **return_statement** `return FALSE;`
- [L4552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4552) **call_expression** `pChar->m_sTrade.Valid()`
- [L4552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4552) **if_statement** `if ( pChar->m_sTrade.Valid() )`
- [L4554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4554) **assignment_expression** `NetMsgFB.emFB = EMREQ_TELEPORT_FB_CONDITION`
- [L4555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4555) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4556) **return_statement** `return FALSE;`
- [L4561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4561) **call_expression** `pChar->GET_PK_LEVEL()`
- [L4561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4561) **init_declarator** `dwPK_LEVEL = pChar->GET_PK_LEVEL()`
- [L4562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4562) **binary_expression** `dwPK_LEVEL != UINT_MAX`
- [L4562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4562) **binary_expression** `dwPK_LEVEL != UINT_MAX && dwPK_LEVEL>GLCONST_CHAR::dwPK_RECALL_ENABLE_LEVEL`
- [L4562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4562) **binary_expression** `dwPK_LEVEL>GLCONST_CHAR::dwPK_RECALL_ENABLE_LEVEL`
- [L4562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4562) **if_statement** `if ( dwPK_LEVEL != UINT_MAX && dwPK_LEVEL>GLCONST_CHAR::dwPK_RECALL_ENABLE_LEVEL )`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4564) **assignment_expression** `NetMsgFB.emFB = EMREQ_TELEPORT_FB_PK_LEVEL`
- [L4565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4565) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4566) **return_statement** `return E_FAIL;`
- [L4570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4570) **call_expression** `pChar->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L4570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4570) **init_declarator** `*pINVENITEM = pChar->m_cInventory.FindPosItem ( pNetMsg->wPosX, pNetMsg->wPosY )`
- [L4571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4571) **if_statement** `if ( !pINVENITEM )`
- [L4571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4571) **unary_expression** `!pINVENITEM`
- [L4573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4573) **assignment_expression** `NetMsgFB.emFB = EMREQ_TELEPORT_FB_ITEM`
- [L4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4574) **call_expression** `SENDTOCLIENT ( dwClientID, &NetMsgFB )`
- [L4575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4575) **return_statement** `return FALSE;`
- [L4578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4578) **call_expression** `pChar->CheckCoolTime( pINVENITEM->sItemCustom.sNativeID )`
- [L4578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4578) **if_statement** `if ( pChar->CheckCoolTime( pINVENITEM->sItemCustom.sNativeID ) )`
- [L4578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4578) **return_statement** `return FALSE;`
- [L4581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4581) **call_expression** `GLItemMan::GetInstance()`
- [L4581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4581) **call_expression** `GLItemMan::GetInstance().GetItem ( pINVENITEM->sItemCustom.sNativeID )`
- [L4581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4581) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pINVENITEM->sItemCustom.sNativeID )`
- [L4582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4582) **binary_expression** `!pItem \|\| pItem->sBasicOp.emItemType!=ITEM_TELEPORT_CARD`
- [L4582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4582) **binary_expression** `!pItem \|\| pItem->sBasicOp.emItemType!=ITEM_TELEPORT_CARD \|\| pItem->sDrugOp.emDrug!=ITEM_DRUG_CALL_TELEPORT`
- [L4582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4582) **binary_expression** `pItem->sBasicOp.emItemType!=ITEM_TELEPORT_CARD`
- [L4582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4582) **binary_expression** `pItem->sDrugOp.emDrug!=ITEM_DRUG_CALL_TELEPORT`
- [L4582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServerMsg.cpp#L4582) **if_statement** `if ( !pItem \|\| pItem->sBasicOp.emItemType!=ITEM_TELEPORT_CARD \|\| pItem->sDrugOp.emDrug!=ITEM_DRUG_CALL_TELEPORT )`
