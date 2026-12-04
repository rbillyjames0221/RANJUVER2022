# RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h)

- Encoding: `utf-8-sig`; lines: 401
- Parsed function definitions: 23; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L10–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L10-L24) **struct_specifier** `SNET_PARTY_LURE`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L12) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L14) **field_declaration** `DWORD dwGaeaID;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L15) **field_declaration** `SPARTY_OPT sOption;`
- [L27–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L27-L42) **struct_specifier** `SNET_PARTY_LURE_FB`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L29) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L31) **field_declaration** `DWORD dwGaeaID;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L32) **field_declaration** `EMPARTY_LURE_FB emAnswer;`
- [L45–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L45-L61) **struct_specifier** `SNET_PARTY_LURE_TAR`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L47) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L49) **field_declaration** `DWORD dwPartyID;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L50) **field_declaration** `DWORD dwMasterID;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L51) **field_declaration** `SPARTY_OPT sOption;`
- [L64–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L64-L82) **struct_specifier** `SNET_PARTY_LURE_TAR_ANS`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L66) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L67) **field_declaration** `EMPARTY_LURE_FB emAnswer;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L69) **field_declaration** `DWORD dwPartyID;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L70) **field_declaration** `DWORD dwMasterID;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L71) **field_declaration** `SPARTY_OPT sOption;`
- [L85–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L85-L99) **struct_specifier** `SNET_PARTY_SECEDE`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L87) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L89) **field_declaration** `DWORD dwPartyID;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L90) **field_declaration** `DWORD dwGaeaID;`
- [L102–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L102-L116) **struct_specifier** `SNET_PARTY_AUTHORITY`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L104) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L106) **field_declaration** `DWORD dwPartyID;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L107) **field_declaration** `DWORD dwGaeaID;`
- [L120–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L120-L166) **struct_specifier** `SNET_PARTY_FNEW`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L122) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L124) **field_declaration** `DWORD dwPartyID;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L125) **field_declaration** `DWORD dwMaster;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L126) **field_declaration** `SPARTY_OPT sOption;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L128) **field_declaration** `DWORD dwPartyNum;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L129) **field_declaration** `GLPARTY_FNET sPartyInfo[MAXPARTY];`
- [L169–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L169-L186) **struct_specifier** `SNET_PARTY_MBR_DETAIL`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L171) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L173) **field_declaration** `DWORD dwGaeaID;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L174) **field_declaration** `D3DXVECTOR3 vPos;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L175) **field_declaration** `GLPADATA sHP;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L176) **field_declaration** `GLPADATA sMP;`
- [L189–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L189-L202) **struct_specifier** `SNET_PARTY_DISSOLVE`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L191) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L193) **field_declaration** `DWORD dwPartyID;`
- [L205–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L205-L218) **struct_specifier** `SNET_PARTY_ADD`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L207) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L209) **field_declaration** `DWORD dwPartyID;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L210) **field_declaration** `GLPARTY_FNET sPartyInfo;`
- [L221–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L221-L235) **struct_specifier** `SNET_PARTY_DEL`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L223) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L225) **field_declaration** `DWORD dwPartyID;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L226) **field_declaration** `DWORD dwDelMember;`
- [L237–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L237-L256) **struct_specifier** `SNET_PARTY_MASTER_RENEW`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L239) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L241) **field_declaration** `DWORD dwPartyID;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L242) **field_declaration** `DWORD dwNewMaster;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L243) **field_declaration** `DWORD dwDelMaster;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L245) **field_declaration** `GLPARTY_FNET sNewMaster;`
- [L259–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L259-L275) **struct_specifier** `SNET_PARTY_MBR_MOVEMAP`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L261) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L263) **field_declaration** `DWORD dwPartyID;`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L264) **field_declaration** `DWORD dwGaeaID;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L265) **field_declaration** `SNATIVEID sMapID;`
- [L278–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L278-L293) **struct_specifier** `SNET_PARTY_MBR_POINT`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L280) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L282) **field_declaration** `DWORD dwGaeaID;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L283) **field_declaration** `GLPADATA sHP;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L284) **field_declaration** `GLPADATA sMP;`
- [L296–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L296-L313) **struct_specifier** `SNET_PARTY_MBR_POS`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L298) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L300) **field_declaration** `DWORD dwGaeaID;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L301) **field_declaration** `D3DXVECTOR3 vPos;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L302) **field_declaration** `GLPADATA sHP;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L303) **field_declaration** `GLPADATA sMP;`
- [L316–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L316-L326) **struct_specifier** `SNETPC_PARTY_MBR_PICKUP_BRD`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L318) **field_declaration** `SNATIVEID sNID_ITEM;`
- [L329–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L329-L342) **struct_specifier** `SNET_PARTY_BRD`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L331) **field_declaration** `DWORD dwPartyID;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L332) **field_declaration** `DWORD dwPMasterID;`
- [L344–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L344-L359) **struct_specifier** `SNET_CONFT_SPTY_EXP_FLD`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L346) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L348) **field_declaration** `WORD wSCHOOL;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L349) **field_declaration** `float fEXP_RATE;`
- [L361–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L361-L378) **struct_specifier** `SNET_PARTY_MEMBER_RENAME_CLT`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L363) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L365) **field_declaration** `DWORD dwGaeaID;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L366) **field_declaration** `DWORD dwPartyID;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L367) **field_declaration** `char szName[CHAR_SZNAME];`
- [L380–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L380-L397) **struct_specifier** `SNET_PARTY_MEMBER_RENAME_FLD`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L382) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L384) **field_declaration** `DWORD dwGaeaID;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L385) **field_declaration** `DWORD dwPartyID;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L386) **field_declaration** `char szName[CHAR_SZNAME];`

## Function list
- [L17–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L17-L23) `SNET_PARTY_LURE () : dwGaeaID(0)` → [`SNET_PARTY_LURE`](../../../symbols/43.md#sym-433585ed4b5a813d1d69aa7d493493ddd0f7abdd)
- [L34–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L34-L41) `SNET_PARTY_LURE_FB () : dwGaeaID(0) , emAnswer(EMPARTY_LURE_OK)` → [`SNET_PARTY_LURE_FB`](../../../symbols/70.md#sym-7056012ec96d704250db50a3ba084b45b374b2d2)
- [L53–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L53-L60) `SNET_PARTY_LURE_TAR () : dwPartyID(0) , dwMasterID(0)` → [`SNET_PARTY_LURE_TAR`](../../../symbols/d6.md#sym-d673018d0808cffd21551eb0f7c4f06ffe5f21d1)
- [L73–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L73-L81) `SNET_PARTY_LURE_TAR_ANS () : emAnswer(EMPARTY_LURE_OK) , dwPartyID(0) , dwMasterID(0)` → [`SNET_PARTY_LURE_TAR_ANS`](../../../symbols/fe.md#sym-fe3c72460e635b5f6fae56bf4f1beddb605f31c1)
- [L92–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L92-L98) `SNET_PARTY_SECEDE () : dwPartyID(0) , dwGaeaID(0)` → [`SNET_PARTY_SECEDE`](../../../symbols/b3.md#sym-b379e95c581c8c2f5792f8ef948f43c24d7930e5)
- [L109–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L109-L115) `SNET_PARTY_AUTHORITY () : dwPartyID(0) , dwGaeaID(0)` → [`SNET_PARTY_AUTHORITY`](../../../symbols/b0.md#sym-b0ba36716e9729444a325ca0da749a75dbfdfe10)
- [L131–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L131-L135) `void SETINFO ( DWORD _dwPartyID, DWORD _dwMaster )` → [`SETINFO`](../../../symbols/d1.md#sym-d1cf935712f2171130bd5876ebe8e34719689fdd)
- [L137–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L137-L145) `void ADDMEMBER ( GLPARTY_FNET &sParty )` → [`ADDMEMBER`](../../../symbols/fe.md#sym-fe31b9a58e783dfe7e720b7e49dbd38cd45e55b1)
- [L147–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L147-L154) `DWORD GETHEADSIZE ()` → [`GETHEADSIZE`](../../../symbols/41.md#sym-41cc43dd9c808347589851552119c9d83e753062)
- [L156–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L156-L165) `SNET_PARTY_FNEW () : dwPartyID(0), dwMaster(0), dwPartyNum(0)` → [`SNET_PARTY_FNEW`](../../../symbols/db.md#sym-db2d94d24060b07952933a7fccffb7bac9a02032)
- [L178–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L178-L185) `SNET_PARTY_MBR_DETAIL () : dwGaeaID(0), vPos(0,0,0)` → [`SNET_PARTY_MBR_DETAIL`](../../../symbols/db.md#sym-db4e12911a701085a28da9e276b1729b7e8b8648)
- [L195–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L195-L201) `SNET_PARTY_DISSOLVE () : dwPartyID(0)` → [`SNET_PARTY_DISSOLVE`](../../../symbols/67.md#sym-67fec5e9304b4071f5f483fd7e229655f9039551)
- [L212–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L212-L217) `SNET_PARTY_ADD ()` → [`SNET_PARTY_ADD`](../../../symbols/fc.md#sym-fc472bb982ad70b79cff36d3f491110f641c1045)
- [L228–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L228-L234) `SNET_PARTY_DEL () : dwDelMember(0)` → [`SNET_PARTY_DEL`](../../../symbols/54.md#sym-543c4a564842fefe1d2f069b80f0b67ebffeb1fe)
- [L247–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L247-L255) `SNET_PARTY_MASTER_RENEW () : dwPartyID(0) , dwNewMaster(0) , dwDelMaster(0)` → [`SNET_PARTY_MASTER_RENEW`](../../../symbols/17.md#sym-17b03ab950ac88e92d863c0aff5e0f3131a0fec8)
- [L267–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L267-L274) `SNET_PARTY_MBR_MOVEMAP () : dwPartyID(PARTY_NULL), dwGaeaID(0)` → [`SNET_PARTY_MBR_MOVEMAP`](../../../symbols/d2.md#sym-d25a6fe55fc317497288c0a5586a2dbc70aedf73)
- [L286–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L286-L292) `SNET_PARTY_MBR_POINT () : dwGaeaID(0)` → [`SNET_PARTY_MBR_POINT`](../../../symbols/8b.md#sym-8b4e545cc8f8867d471bd6ea104c91fd20bbff6f)
- [L305–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L305-L312) `SNET_PARTY_MBR_POS () : dwGaeaID(0), vPos(0,0,0)` → [`SNET_PARTY_MBR_POS`](../../../symbols/23.md#sym-23f51144a68dc50dc6e423f9c3afeda9cb914d92)
- [L320–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L320-L325) `SNETPC_PARTY_MBR_PICKUP_BRD ()` → [`SNETPC_PARTY_MBR_PICKUP_BRD`](../../../symbols/b1.md#sym-b15d79052882fa4e246bcfec22d137f30a44a65c)
- [L334–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L334-L341) `SNET_PARTY_BRD () : dwPartyID(GAEAID_NULL), dwPMasterID(GAEAID_NULL)` → [`SNET_PARTY_BRD`](../../../symbols/7b.md#sym-7b3cfc41d8bb053ed63eeddae5429c06f426db1d)
- [L351–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L351-L358) `SNET_CONFT_SPTY_EXP_FLD () : wSCHOOL(0), fEXP_RATE(0)` → [`SNET_CONFT_SPTY_EXP_FLD`](../../../symbols/39.md#sym-39ae6d584666527c01d56cb7243d0c281bdeb384)
- [L369–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L369-L377) `SNET_PARTY_MEMBER_RENAME_CLT (): dwGaeaID(0), dwPartyID(0)` → [`SNET_PARTY_MEMBER_RENAME_CLT`](../../../symbols/8c.md#sym-8c270e21296a094fb3b0b69047506c43ae24402b)
- [L388–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L388-L396) `SNET_PARTY_MEMBER_RENAME_FLD (): dwGaeaID(0), dwPartyID(0)` → [`SNET_PARTY_MEMBER_RENAME_FLD`](../../../symbols/83.md#sym-8364f4de6796a5484735a94d692d02a505cad896)

### SNET_PARTY_LURE — [L17–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L17-L23)

`SNET_PARTY_LURE () : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L20) **assignment_expression** `nmg.dwSize = sizeof(SNET_PARTY_LURE)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L20) **sizeof_expression** `sizeof(SNET_PARTY_LURE)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L21) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_LURE`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L22) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L22) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_LURE_FB — [L34–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L34-L41)

`SNET_PARTY_LURE_FB () : dwGaeaID(0) , emAnswer(EMPARTY_LURE_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L38) **assignment_expression** `nmg.dwSize = sizeof(SNET_PARTY_LURE_FB)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L38) **sizeof_expression** `sizeof(SNET_PARTY_LURE_FB)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L39) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_LURE_FB`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L40) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L40) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_LURE_TAR — [L53–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L53-L60)

`SNET_PARTY_LURE_TAR () : dwPartyID(0) , dwMasterID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L57) **assignment_expression** `nmg.dwSize = sizeof(SNET_PARTY_LURE_TAR)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L57) **sizeof_expression** `sizeof(SNET_PARTY_LURE_TAR)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L58) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_LURE_TAR`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L59) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L59) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_LURE_TAR_ANS — [L73–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L73-L81)

`SNET_PARTY_LURE_TAR_ANS () : emAnswer(EMPARTY_LURE_OK) , dwPartyID(0) , dwMasterID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L78) **assignment_expression** `nmg.dwSize = sizeof(SNET_PARTY_LURE_TAR_ANS)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L78) **sizeof_expression** `sizeof(SNET_PARTY_LURE_TAR_ANS)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L79) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_LURE_TAR_ANS`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L80) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L80) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_SECEDE — [L92–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L92-L98)

`SNET_PARTY_SECEDE () : dwPartyID(0) , dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L96) **assignment_expression** `nmg.dwSize = sizeof(SNET_PARTY_SECEDE)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L96) **sizeof_expression** `sizeof(SNET_PARTY_SECEDE)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L97) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_SECEDE`

### SNET_PARTY_AUTHORITY — [L109–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L109-L115)

`SNET_PARTY_AUTHORITY () : dwPartyID(0) , dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L113) **assignment_expression** `nmg.dwSize = sizeof( SNET_PARTY_AUTHORITY )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L113) **sizeof_expression** `sizeof( SNET_PARTY_AUTHORITY )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L114) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_AUTHORITY`

### SETINFO — [L131–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L131-L135)

`void SETINFO ( DWORD _dwPartyID, DWORD _dwMaster )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L133) **assignment_expression** `dwPartyID = _dwPartyID`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L134) **assignment_expression** `dwMaster = _dwMaster`

### ADDMEMBER — [L137–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L137-L145)

`void ADDMEMBER ( GLPARTY_FNET &sParty )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L139) **binary_expression** `dwPartyNum < (MAXPARTY)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L139) **if_statement** `if (dwPartyNum < (MAXPARTY))`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L141) **assignment_expression** `sPartyInfo[dwPartyNum] = sParty`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L142) **update_expression** `++dwPartyNum`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L143) **assignment_expression** `nmg.dwSize = GETHEADSIZE() + sizeof(GLPARTY_FNET)*dwPartyNum`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L143) **binary_expression** `GETHEADSIZE() + sizeof(GLPARTY_FNET)*dwPartyNum`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L143) **binary_expression** `sizeof(GLPARTY_FNET)*dwPartyNum`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L143) **call_expression** `GETHEADSIZE()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L143) **sizeof_expression** `sizeof(GLPARTY_FNET)`

### GETHEADSIZE — [L147–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L147-L154)

`DWORD GETHEADSIZE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L149) **sizeof_expression** `sizeof(nmg)`
- [L149–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L149-L150) **binary_expression** `sizeof(nmg) + sizeof(dwPartyID)`
- [L149–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L149-L151) **binary_expression** `sizeof(nmg) + sizeof(dwPartyID) + sizeof(dwMaster)`
- [L149–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L149-L152) **binary_expression** `sizeof(nmg) + sizeof(dwPartyID) + sizeof(dwMaster) + sizeof(sOption)`
- [L149–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L149-L153) **binary_expression** `sizeof(nmg) + sizeof(dwPartyID) + sizeof(dwMaster) + sizeof(sOption) + sizeof(dwPartyNum)`
- [L149–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L149-L153) **return_statement** `return sizeof(nmg) + sizeof(dwPartyID) + sizeof(dwMaster) + sizeof(sOption) + sizeof(dwPartyNum);`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L150) **sizeof_expression** `sizeof(dwPartyID)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L151) **sizeof_expression** `sizeof(dwMaster)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L152) **sizeof_expression** `sizeof(sOption)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L153) **sizeof_expression** `sizeof(dwPartyNum)`

### SNET_PARTY_FNEW — [L156–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L156-L165)

`SNET_PARTY_FNEW () : dwPartyID(0), dwMaster(0), dwPartyNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L162) **assignment_expression** `nmg.dwSize = GETHEADSIZE()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L162) **call_expression** `GETHEADSIZE()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L163) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_FNEW`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L164) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L164) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_MBR_DETAIL — [L178–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L178-L185)

`SNET_PARTY_MBR_DETAIL () : dwGaeaID(0), vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L182) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L182) **sizeof_expression** `sizeof(*this)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L183) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_MBR_DETAIL`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L184) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L184) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_DISSOLVE — [L195–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L195-L201)

`SNET_PARTY_DISSOLVE () : dwPartyID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L198) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L198) **sizeof_expression** `sizeof(*this)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L199) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_DISSOLVE`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L200) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L200) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_ADD — [L212–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L212-L217)

`SNET_PARTY_ADD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L214) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L214) **sizeof_expression** `sizeof(*this)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L215) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_ADD`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L216) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L216) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_DEL — [L228–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L228-L234)

`SNET_PARTY_DEL () : dwDelMember(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L231) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L231) **sizeof_expression** `sizeof(*this)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L232) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_DEL`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L233) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L233) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_MASTER_RENEW — [L247–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L247-L255)

`SNET_PARTY_MASTER_RENEW () : dwPartyID(0) , dwNewMaster(0) , dwDelMaster(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L252) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L252) **sizeof_expression** `sizeof(*this)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L253) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_MASTER_RENEW`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L254) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L254) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_MBR_MOVEMAP — [L267–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L267-L274)

`SNET_PARTY_MBR_MOVEMAP () : dwPartyID(PARTY_NULL), dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L271) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L271) **sizeof_expression** `sizeof(*this)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L272) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_MBR_MOVEMAP`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L273) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L273) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_MBR_POINT — [L286–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L286-L292)

`SNET_PARTY_MBR_POINT () : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L289) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L289) **sizeof_expression** `sizeof(*this)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L290) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_MBR_POINT`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L291) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L291) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_MBR_POS — [L305–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L305-L312)

`SNET_PARTY_MBR_POS () : dwGaeaID(0), vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L309) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L309) **sizeof_expression** `sizeof(*this)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L310) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_MBR_POS`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L311) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L311) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PARTY_MBR_PICKUP_BRD — [L320–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L320-L325)

`SNETPC_PARTY_MBR_PICKUP_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L322) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L322) **sizeof_expression** `sizeof(*this)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L323) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_MBR_PICKUP_BRD`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L324) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L324) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_BRD — [L334–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L334-L341)

`SNET_PARTY_BRD () : dwPartyID(GAEAID_NULL), dwPMasterID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L338) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L338) **sizeof_expression** `sizeof(*this)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L339) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_BRD`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L340) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L340) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CONFT_SPTY_EXP_FLD — [L351–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L351-L358)

`SNET_CONFT_SPTY_EXP_FLD () : wSCHOOL(0), fEXP_RATE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L355) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L355) **sizeof_expression** `sizeof(*this)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L356) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTSPTY_EXP_FLD`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L357) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L357) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_MEMBER_RENAME_CLT — [L369–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L369-L377)

`SNET_PARTY_MEMBER_RENAME_CLT (): dwGaeaID(0), dwPartyID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L373) **call_expression** `memset ( szName, 0, CHAR_SZNAME )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L374) **assignment_expression** `nmg.dwSize = sizeof(SNET_PARTY_MEMBER_RENAME_CLT)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L374) **sizeof_expression** `sizeof(SNET_PARTY_MEMBER_RENAME_CLT)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L375) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_MBR_RENAME_CLT`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L376) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L376) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PARTY_MEMBER_RENAME_FLD — [L388–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L388-L396)

`SNET_PARTY_MEMBER_RENAME_FLD (): dwGaeaID(0), dwPartyID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L392) **call_expression** `memset ( szName, 0, CHAR_SZNAME )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L393) **assignment_expression** `nmg.dwSize = sizeof(SNET_PARTY_MEMBER_RENAME_FLD)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L393) **sizeof_expression** `sizeof(SNET_PARTY_MEMBER_RENAME_FLD)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L394) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PARTY_MBR_RENAME_FLD`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L395) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L395) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L22), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L40), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L59), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L80), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L164), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L184), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L200), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L216), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L233), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L254), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L273), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L291), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L311), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L324), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L340), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L357), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L376), [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L395)
- [`GETHEADSIZE`](../../../symbols/41.md#sym-41cc43dd9c808347589851552119c9d83e753062): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L143), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L162)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L373), [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPartyMsg.h#L392)
