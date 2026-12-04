# RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h — part 2

[Back to file index](GLContrlPcMsg.h.md)

- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3136) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3137) **field_declaration** `EMREQ_GATHER_RESULT emFB;`
- [L3147–3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3147-L3157) **struct_specifier** `SNETPC_REQ_GATHERING_RESULT_BRD`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3149) **field_declaration** `EMREQ_GATHER_RESULT emFB;`
- [L3159–3168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3159-L3168) **struct_specifier** `SNETPC_REQ_GATHERING_CANCEL`
- [L3161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3161) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3170–3177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3170-L3177) **struct_specifier** `SNETPC_REQ_GATHERING_CANCEL_BRD`
- [L3179–3192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3179-L3192) **struct_specifier** `SNETPC_LANDEFFECT`
- [L3181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3181) **field_declaration** `SLANDEFFECT sLandEffect[EMLANDEFFECT_MULTI];`
- [L3195–3203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3195-L3203) **struct_specifier** `SNETPC_REQ_REVIVE_DEATHTIMER_FB`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3197) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3205–3222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3205-L3222) **struct_specifier** `SNETPC_DROPCHAR_TOAGENT`
- [L3207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3207) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3209) **field_declaration** `DWORD dwCHARID;`
- [L3210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3210) **field_declaration** `bool bCheat;`
- [L3211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3211) **field_declaration** `int nCheatType;`
- [L3225–3238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3225-L3238) **struct_specifier** `SNETPC_FITEMFACT_BRD`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3227) **field_declaration** `SNATIVEID sidSkill;`
- [L3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3228) **field_declaration** `WORD wSLOT;`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3229) **field_declaration** `SFITEMFACT sFACT;`
- [L3241–3257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3241-L3257) **struct_specifier** `SNETPC_UPDATE_CP`
- [L3243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3243) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3244) **field_declaration** `WORD wNowCP;`
- [L3245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3245) **field_declaration** `BOOL bReset;`
- [L3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3246) **field_declaration** `BOOL bDie;`
- [L3260–3270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3260-L3270) **struct_specifier** `SNETPC_PING_PACKET`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3262) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3273–3285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3273-L3285) **struct_specifier** `SNETPC_PING_PACKET_FB`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3275) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3276) **field_declaration** `DWORD dwType;`
- [L3288–3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3288-L3304) **struct_specifier** `SNET_VEHICLE_REQ_ENABLE_BOOSTER`
- [L3290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3290) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3292) **field_declaration** `WORD wPosX;`
- [L3293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3293) **field_declaration** `WORD wPosY;`
- [L3307–3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3307-L3327) **struct_specifier** `SNET_VEHICLE_REQ_ENABLE_BOOSTER_FB`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3309) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3311) **field_declaration** `DWORD dwVehicleID;`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3312) **field_declaration** `SNATIVEID sItemID;`
- [L3313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3313) **field_declaration** `SNATIVEID sCardID;`
- [L3315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3315) **field_declaration** `EMVEHICLE_REQ_ENABLE_BOOSTER_FB emFB;`
- [L3331–3343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3331-L3343) **struct_specifier** `SNETPC_REQ_VEHICLE_BOOSTER`
- [L3333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3333) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3334) **field_declaration** `bool bStart;`
- [L3346–3360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3346-L3360) **struct_specifier** `SNETPC_REQ_VEHICLE_BOOSTER_STATE_CHARGE`
- [L3348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3348) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3349) **field_declaration** `bool bStart;`
- [L3350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3350) **field_declaration** `float fTime;`
- [L3363–3377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3363-L3377) **struct_specifier** `SNETPC_REQ_VEHICLE_BOOSTER_STATE_START`
- [L3365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3365) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3366) **field_declaration** `bool bStart;`
- [L3367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3367) **field_declaration** `float fTime;`
- [L3380–3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3380-L3390) **struct_specifier** `SNETPC_REQ_VEHICLE_BOOSTER_STATE_RESET`
- [L3382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3382) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3393–3404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3393-L3404) **struct_specifier** `SNETPC_REQ_VEHICLE_BOOSTER_STATE_START_BRD`
- [L3395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3395) **field_declaration** `bool bStart;`
- [L3407–3415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3407-L3415) **struct_specifier** `SNETPC_REQ_VEHICLE_BOOSTER_STATE_RESET_BRD`
- [L3418–3432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3418-L3432) **struct_specifier** `SNETPC_UPDATE_CONTRIBUTION_POINT`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3420) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3421) **field_declaration** `LONGLONG llPoint;`
- [L3422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3422) **field_declaration** `bool bNotice;`
- [L3435–3449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3435-L3449) **struct_specifier** `SNETPC_UPDATE_ACTIVITY_POINT`
- [L3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3437) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3438) **field_declaration** `DWORD dwPoint;`
- [L3439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3439) **field_declaration** `bool bNotice;`
- [L3453–3465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3453-L3465) **struct_specifier** `SNETPC_REQ_EVENT_MOVEMAP_FB`
- [L3455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3455) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3457) **field_declaration** `EMEVENT_MOVEMAP_FB emFB;`
- [L3468–3490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3468-L3490) **struct_specifier** `SNETPC_REQ_EVENT_MOVEMAP_FLD`
- [L3470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3470) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3471) **field_declaration** `SNATIVEID nidMAP;`
- [L3472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3472) **field_declaration** `DWORD dwCharID;`
- [L3473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3473) **field_declaration** `WORD wPosX;`
- [L3474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3474) **field_declaration** `WORD wPosY;`
- [L3475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3475) **field_declaration** `BOOL bCurMapCheck;`
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3476) **field_declaration** `BOOL bCalculatePos;`
- [L3493–3508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3493-L3508) **struct_specifier** `SNETPC_GM_MOVE2_MAPPOS`
- [L3495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3495) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3496) **field_declaration** `SNATIVEID nidMAP;`
- [L3497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3497) **field_declaration** `WORD wPosX;`
- [L3498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3498) **field_declaration** `WORD wPosY;`
- [L3511–3520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3511-L3520) **struct_specifier** `SNETPC_SYSTEMBUFF_BRD`
- [L3513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3513) **field_declaration** `SDROP_SYSTEM_BUFF sSYSTEM_BUFF[SYSTEM_BUFF_SIZE];`
- [L3523–3534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3523-L3534) **struct_specifier** `SNETPC_REQ_CHARINFO`
- [L3525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3525) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3526) **field_declaration** `DWORD dwGaeaID;`
- [L3538–3551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3538-L3551) **struct_specifier** `SNETPC_REQ_CHARINFO_FB`
- [L3540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3540) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3541) **field_declaration** `EMREQ_CHARINFO_FB emFB;`
- [L3542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3542) **field_declaration** `SINFO_CHAR sCharInfo;`
- [L3554–3567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3554-L3567) **struct_specifier** `SNET_PRIVATE_STATS_REQ`
- [L3556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3556) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3558) **field_declaration** `BOOL bPrivateStats;`
- [L3570–3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3570-L3584) **struct_specifier** `SNET_VEHICLE_REQ_CHANGE_COLOR`
- [L3572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3572) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3574) **field_declaration** `WORD wColor[BIKE_COLOR_SLOT_PART_SIZE];`
- [L3587–3606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3587-L3606) **struct_specifier** `SNET_VEHICLE_REQ_CHANGE_COLOR_FB`
- [L3589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3589) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3591) **field_declaration** `EMREQ_CHANGE_BIKE_COLOR_FB emFB;`
- [L3592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3592) **field_declaration** `WORD wColor[BIKE_COLOR_SLOT_PART_SIZE];`
- [L3593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3593) **field_declaration** `DWORD dwVehicleID;`
- [L3609–3623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3609-L3623) **struct_specifier** `SNET_VEHICLE_REQ_CHANGE_COLOR_BRD`
- [L3611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3611) **field_declaration** `WORD wColor[BIKE_COLOR_SLOT_PART_SIZE];`
- [L3612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3612) **field_declaration** `DWORD dwVehicleID;`
- [L3626–3639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3626-L3639) **struct_specifier** `SNET_VEHICLE_REQ_CHANGE_CAR_COLOR`
- [L3628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3628) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3629) **field_declaration** `WORD wColorA;`
- [L3630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3630) **field_declaration** `WORD wColorB;`
- [L3642–3661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3642-L3661) **struct_specifier** `SNET_VEHICLE_REQ_CHANGE_CAR_COLOR_FB`
- [L3644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3644) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3646) **field_declaration** `EMREQ_CHANGE_CAR_COLOR_FB emFB;`
- [L3647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3647) **field_declaration** `WORD wColorA;`
- [L3648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3648) **field_declaration** `WORD wColorB;`
- [L3649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3649) **field_declaration** `DWORD dwVehicleID;`
- [L3664–3678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3664-L3678) **struct_specifier** `SNET_VEHICLE_REQ_CHANGE_CAR_COLOR_BRD`
- [L3666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3666) **field_declaration** `WORD wColorA;`
- [L3667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3667) **field_declaration** `WORD wColorB;`
- [L3668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3668) **field_declaration** `DWORD dwVehicleID;`
- [L3681–3697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3681-L3697) **struct_specifier** `SNET_ALLVEHICLE_REQ_ENABLE_BOOSTER`
- [L3683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3683) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3685) **field_declaration** `WORD wPosX;`
- [L3686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3686) **field_declaration** `WORD wPosY;`
- [L3700–3720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3700-L3720) **struct_specifier** `SNET_ALLVEHICLE_REQ_ENABLE_BOOSTER_FB`
- [L3702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3702) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3704) **field_declaration** `DWORD dwVehicleID;`
- [L3705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3705) **field_declaration** `SNATIVEID sItemID;`
- [L3706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3706) **field_declaration** `SNATIVEID sCardID;`
- [L3708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3708) **field_declaration** `EMALLVEHICLE_REQ_ENABLE_BOOSTER_FB emFB;`
- [L3722–3735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3722-L3735) **struct_specifier** `SNET_DISTRADE_REQ`
- [L3724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3724) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3726) **field_declaration** `BOOL bDisTrade;`
- [L3737–3751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3737-L3751) **struct_specifier** `SNETPC_HP_CHECK`
- [L3739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3739) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3740) **field_declaration** `GLPADATA m_sClientHP;`
- [L3741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3741) **field_declaration** `WORD m_wClientLevel;`
- [L3742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3742) **field_declaration** `WORD m_wLastHPCounter;`
- [L3754–3771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3754-L3771) **struct_specifier** `SNETPC_HS_CALLBACK`
- [L3756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3756) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3757) **field_declaration** `int type;`
- [L3758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3758) **field_declaration** `char info[MAX_PATH];`
- [L3759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3759) **field_declaration** `char file[MAX_PATH];`
- [L3774–3786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3774-L3786) **struct_specifier** `SNETPC_HS_HEARTBEAT`
- [L3776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3776) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L3777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3777) **field_declaration** `DWORD hs_sdk_version;`
- [L3789–3798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3789-L3798) **struct_specifier** `SNETPC_HS_CLOSE_CLIENT`
- [L3791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3791) **field_declaration** `NET_MSG_GENERIC nmg;`


## Function list
- [L267–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L267-L275) `SNETPC_GOTO () : dwActState(NULL), vCurPos(0,0,0), vTarPos(0,0,0)` → [`SNETPC_GOTO`](../../../symbols/41.md#sym-4162613ac714104128aa6e183d5307dd090114f0)
- [L287–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L287-L297) `SNETPC_GOTO_BRD () : dwActState(NULL), vCurPos(0,0,0), vTarPos(0,0,0), fDelay(0)` → [`SNETPC_GOTO_BRD`](../../../symbols/29.md#sym-29894150f9b1a9e38588e89632e13bb5842c7ed3)
- [L308–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L308-L314) `SNETPC_ACTSTATE () : dwActState(0)` → [`SNETPC_ACTSTATE`](../../../symbols/50.md#sym-50507f7e57f0ca81d0a8e957301617a46b5b6614)
- [L324–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L324-L330) `SNETPC_MOVESTATE () : dwActState(0)` → [`SNETPC_MOVESTATE`](../../../symbols/28.md#sym-28ea5f0a8ad63ed6aafb871f333f9378ab2d4a37)
- [L339–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L339-L345) `SNETPC_MOVESTATE_BRD () : dwActState(0)` → [`SNETPC_MOVESTATE_BRD`](../../../symbols/74.md#sym-74a6ce009f4a6a62b45c26f70fde9fee2d3f7c8e)
- [L352–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L352-L358) `SNETPC_UPDATE_FLAGS_BRD () : dwFLAGS(NULL)` → [`SNETPC_UPDATE_FLAGS_BRD`](../../../symbols/6d.md#sym-6d3c200e054497a19315f740f4641c7add8329a8)
- [L367–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L367-L375) `SNETPC_JUMP_POS_BRD () : vPOS(0,0,0), bPassenger(false), vDir(0,0,0)` → [`SNETPC_JUMP_POS_BRD`](../../../symbols/0d.md#sym-0d9f4e52e65ec0ee22627cc780d8ee0b7a19d858)
- [L388–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L388-L397) `SNETPC_ATTACK () : emTarCrow(CROW_MOB), dwTarID(0), dwAniSel(0), dwFlags(NULL)` → [`SNETPC_ATTACK`](../../../symbols/7c.md#sym-7c630982ac1925d9c4ea54daf4b03c6e332af225)
- [L407–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L407-L415) `SNETPC_ATTACK_BRD () : emTarCrow(CROW_MOB), dwTarID(0), dwAniSel(0)` → [`SNETPC_ATTACK_BRD`](../../../symbols/31.md#sym-31f608c090cb1529e18de81da628a78344a81f83)
- [L423–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L423-L427) `SNETPC_ATTACK_CANCEL ()` → [`SNETPC_ATTACK_CANCEL`](../../../symbols/d7.md#sym-d7412031fd783127481674693001b28387cd285e)
- [L433–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L433-L437) `SNETPC_ATTACK_CANCEL_BRD ()` → [`SNETPC_ATTACK_CANCEL_BRD`](../../../symbols/c3.md#sym-c31f78ebd515e4daaa6deab247b211cc4765e51e)
- [L448–455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L448-L455) `SNETPC_ATTACK_AVOID () : emTarCrow(CROW_MOB), dwTarID(0)` → [`SNETPC_ATTACK_AVOID`](../../../symbols/d2.md#sym-d23f38fe849824f425f1b4e3259bf082f9b92d9c)
- [L464–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L464-L471) `SNETPC_ATTACK_AVOID_BRD () : emTarCrow(CROW_MOB), dwTarID(0)` → [`SNETPC_ATTACK_AVOID_BRD`](../../../symbols/72.md#sym-72a1a6b4a1be5c060859b644fa5c65adda0f6edb)
- [L484–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L484-L493) `SNETPC_ATTACK_DAMAGE () : emTarCrow(CROW_MOB), dwTarID(0), nDamage(0), dwDamageFlag( DAMAGE_TYPE_NONE )` → [`SNETPC_ATTACK_DAMAGE`](../../../symbols/ea.md#sym-ea3fc2a1419720c54793fd412dbb84a8f48242ea)
- [L505–514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L505-L514) `SNETPC_DEFENSE_SKILL_ACTIVE () : emTarCrow(CROW_MOB), dwTarID(0), sNativeID(NATIVEID_NULL()), wLevel(0)` → [`SNETPC_DEFENSE_SKILL_ACTIVE`](../../../symbols/51.md#sym-515a922fb3af251c5a761b1b6e3b698bd15d36f1)
- [L526–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L526-L535) `SNETPC_ATTACK_DAMAGE_BRD () : emTarCrow(CROW_MOB), dwTarID(0), nDamage(0), dwDamageFlag(DAMAGE_TYPE_NONE)` → [`SNETPC_ATTACK_DAMAGE_BRD`](../../../symbols/4d.md#sym-4df831aa0d4d3ae3d8c0f0acae097cceedf84758)
- [L542–548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L542-L548) `SNET_POSITIONCHK_BRD () : vPOS(0,0,0)` → [`SNET_POSITIONCHK_BRD`](../../../symbols/c3.md#sym-c30cfc4fd52ed8c3760b6e27b3631bc079bca292)
- [L557–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L557-L564) `SNET_ACTION_BRD () : emAction(GLAT_IDLE), dwFLAG(NULL)` → [`SNET_ACTION_BRD`](../../../symbols/98.md#sym-98bd6c4cf476a74566609dd334a79d99226072ff)
- [L585–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L585-L593) `SNETPC_UPDATE_STATE () : dwCharGaeaID( GAEAID_NULL ) , dwCharID( GAEAID_NULL )` → [`SNETPC_UPDATE_STATE`](../../../symbols/da.md#sym-da3a08ae5ce9b66f4969321679109f5bec236f00)
- [L601–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L601-L606) `SNETPC_UPDATE_STATE_BRD ()` → [`SNETPC_UPDATE_STATE_BRD`](../../../symbols/5f.md#sym-5f4dfcbbd3d66a7e193a44008a67b524eb36f669)
- [L613–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L613-L618) `SNETPC_UPDATE_PASSIVE_BRD ()` → [`SNETPC_UPDATE_PASSIVE_BRD`](../../../symbols/4f.md#sym-4f9976d8d2ef4382c283030ac9206c3c98c823bc)
- [L627–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L627-L633) `SNETPC_UPDATE_EXP() : lnNowExp(0)` → [`SNETPC_UPDATE_EXP`](../../../symbols/3e.md#sym-3e8643471eb1491384be3536d56fe95e5d5c4ba9)
- [L642–648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L642-L648) `SNETPC_UPDATE_MONEY () : lnMoney(0)` → [`SNETPC_UPDATE_MONEY`](../../../symbols/68.md#sym-6802469e6b8621fd752313a56c6c8d5a6a9ecb47)
- [L657–663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L657-L663) `SNETPC_UPDATE_SP () : wNowSP(0)` → [`SNETPC_UPDATE_SP`](../../../symbols/05.md#sym-05038f01afd50d14291b5a44d312a7e11f1f4d77)
- [L672–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L672-L678) `SNETPC_UPDATE_LP () : nLP(0)` → [`SNETPC_UPDATE_LP`](../../../symbols/2e.md#sym-2e8c031eacd587c06a98408a913dab7650705478)
- [L687–693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L687-L693) `SNETPC_UPDATE_SKP () : dwSkillPoint(0)` → [`SNETPC_UPDATE_SKP`](../../../symbols/b4.md#sym-b47020c92657886d13a8db39c37286189971ea6d)
- [L702–708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L702-L708) `SNETPC_UPDATE_BRIGHT () : nBright(0)` → [`SNETPC_UPDATE_BRIGHT`](../../../symbols/3a.md#sym-3aeb0b9d950c6950ca3092f29de18101ed09d5a9)
- [L716–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L716-L722) `SNETPC_UPDATE_BRIGHT_BRD () : nBright(0)` → [`SNETPC_UPDATE_BRIGHT_BRD`](../../../symbols/76.md#sym-76bac93fec2b034d30341ae52152c5a6e2b2379d)
- [L731–737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L731-L737) `SNETPC_UPDATE_STATS () : wStatsPoint(0)` → [`SNETPC_UPDATE_STATS`](../../../symbols/4e.md#sym-4e15777f9ed91c4a83601a673f6b25a1106516b9)
- [L754–769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L754-L769) `SNET_PUSHPULL_BRD () : vMovePos(0,0,0) /*push pull skill logic, Juver, 2017/06/04 */ , fSpeed(0.0f) , bSkillMove(false) , bReverseDir(false) /*dash skill logic, Juver, 2017/06/17 */ , bSkillDash(false) , wActionAnim(AN_SUB_00_SIZE)` → [`SNET_PUSHPULL_BRD`](../../../symbols/19.md#sym-19c3ccb54b0ebd040862461f963c93c6be8ef7c4)
- [L777–781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L777-L781) `SNETPC_REQ_LEVELUP ()` → [`SNETPC_REQ_LEVELUP`](../../../symbols/1e.md#sym-1eaa3007e872fe91b967c559eeeb4c10f694118e)
- [L793–802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L793-L802) `SNETPC_REQ_LEVELUP_FB () : wLevel(0), wStatsPoint(0), dwSkillPoint(0), bInitNowLevel(TRUE), sMapID(NATIVEID_NULL())` → [`SNETPC_REQ_LEVELUP_FB`](../../../symbols/71.md#sym-71eeef38b8bb8d646365c94187395f170f11ad7a)
- [L807–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L807-L811) `SNETPC_REQ_LEVELUP_BRD ()` → [`SNETPC_REQ_LEVELUP_BRD`](../../../symbols/b9.md#sym-b9f9c1dbb976ac68c87ceef79ee808e159e4ab73)
- [L819–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L819-L826) `SNETPC_UPDATE_MONEYTYPE () : lnGold(0)` → [`SNETPC_UPDATE_MONEYTYPE`](../../../symbols/10.md#sym-10fa503bc438f2d9f884e8f7bf36a4ae3b1ae38e)
- [L834–839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L834-L839) `SNETPC_REQ_STATSUP ()/* :*/ //emStats(EMPOW)` → [`SNETPC_REQ_STATSUP`](../../../symbols/12.md#sym-12fadc359c70b0eed0a4adcc7c1d7746bbd7a2d9)
- [L848–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L848-L854) `SNETPC_REQ_STATSUP_FB () : /*emStats(EMPOW),*/ wStatsPoint(0)` → [`SNETPC_REQ_STATSUP_FB`](../../../symbols/aa.md#sym-aa6f6991a329162f3fb2a16cfa268ec529eda7d5)
- [L867–875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L867-L875) `SNETPC_REQ_BUS () : wPosX(0), wPosY(0), dwNPC_ID(0), dwSTATION_ID(0)` → [`SNETPC_REQ_BUS`](../../../symbols/bb.md#sym-bb0fd07033b4bfea62ee1db9b8da380170b8c6a3)
- [L884–889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L884-L889) `SNETPC_REQ_BUS_FB () : emFB(EMBUS_TAKE_OK)` → [`SNETPC_REQ_BUS_FB`](../../../symbols/89.md#sym-89699d44fcfdd45b6d920f70d0b737864f304052)
- [L904–914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L904-L914) `SNETPC_REQ_TAXI () : wPosX(0), wPosY(0), dwSelectMap(0), dwSelectStop(0), dwGaeaID(0), vPos(0,0,0)` → [`SNETPC_REQ_TAXI`](../../../symbols/fe.md#sym-fede1e0fe15055824277b2430a26f42282a5ca2e)
- [L929–939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L929-L939) `SNETPC_REQ_TAXI_NPCPOS () : wPosX(0), wPosY(0), dwSelectMap(0), dwSelectStop(0), dwGaeaID(0), vPos(0,0,0)` → [`SNETPC_REQ_TAXI_NPCPOS`](../../../symbols/e9.md#sym-e981de53aa6fe6d44eaffef4f683828111ece035)
- [L954–964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L954-L964) `SNETPC_REQ_TAXI_NPCPOS_FB () : wPosX(0), wPosY(0), dwSelectMap(0), dwSelectStop(0), dwGaeaID(0), vPos(0,0,0)` → [`SNETPC_REQ_TAXI_NPCPOS_FB`](../../../symbols/36.md#sym-36b9727e73dc130d81c0465c42cf5fee6a323b63)
- [L973–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L973-L978) `SNETPC_REQ_TAXI_FB () : emFB(EMTAXI_TAKE_FAIL)` → [`SNETPC_REQ_TAXI_FB`](../../../symbols/0a.md#sym-0a9495f8463d15fb00dccf45b616b1548c89502c)
- [L986–993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L986-L993) `SNETPC_STORAGE_STATE ()` → [`SNETPC_STORAGE_STATE`](../../../symbols/8f.md#sym-8f652f42add0637736019173a5d5348f8d5bb18a)
- [L1001–1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1001-L1006) `SNETPC_PREMIUM_STATE () : bPREMIUM(0)` → [`SNETPC_PREMIUM_STATE`](../../../symbols/9a.md#sym-9ae135bff16917de4aaa1c568b3ea7d1588f207b)
- [L1014–1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1014-L1019) `SNETPC_REQ_FIRECRACKER () : vPOS(0,0,0)` → [`SNETPC_REQ_FIRECRACKER`](../../../symbols/2f.md#sym-2f8c77ffe944e85691d730805e169a5dde87d73a)
- [L1027–1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1027-L1032) `SNETPC_REQ_FIRECRACKER_FB () : emFB(EMREQ_FIRECRACKER_FB_FAIL)` → [`SNETPC_REQ_FIRECRACKER_FB`](../../../symbols/6b.md#sym-6b922114ee731532b671bcd62477916ffa1e63ed)
- [L1042–1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1042-L1048) `SNETPC_REQ_FIRECRACKER_BRD () : vPOS(0,0,0), nidITEM(false)` → [`SNETPC_REQ_FIRECRACKER_BRD`](../../../symbols/e1.md#sym-e15686735967d16d7c201564d694113c83681cbe)
- [L1055–1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1055-L1059) `SNETPC_REQ_REVIVE ()` → [`SNETPC_REQ_REVIVE`](../../../symbols/cf.md#sym-cf3c41c1958ff7d82a9e287dc349c355a67a59a6)
- [L1068–1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1068-L1074) `SNETPC_REQ_REVIVE_FB () : emFB(EMREQ_REVIVE_FB_FAIL) , bEventRevive(false) /*pvp tyranny, Juver, 2017/08/25 */` → [`SNETPC_REQ_REVIVE_FB`](../../../symbols/34.md#sym-346623249bc58b941b7bb0352a723a23e3f420d7)
- [L1082–1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1082-L1086) `SNETPC_REQ_GETEXP_RECOVERY ()` → [`SNETPC_REQ_GETEXP_RECOVERY`](../../../symbols/16.md#sym-16358f7d4ab0de08b8bd4b8d95fcd3e580d6457d)
- [L1097–1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1097-L1104) `SNETPC_REQ_GETEXP_RECOVERY_FB () : nDecExp ( 0 ) , nReExp ( 0 ) , nDecMoney ( 0 )` → [`SNETPC_REQ_GETEXP_RECOVERY_FB`](../../../symbols/67.md#sym-67f90baa5f35dc495ab001faf561e77155aa9afd)
- [L1112–1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1112-L1117) `SNETPC_REQ_GETEXP_RECOVERY_NPC () : dwNPCID( 0 )` → [`SNETPC_REQ_GETEXP_RECOVERY_NPC`](../../../symbols/a4.md#sym-a4c64e33b6895cc4f217996f5dd24a88fa13924a)
- [L1128–1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1128-L1135) `SNETPC_REQ_GETEXP_RECOVERY_NPC_FB () : nReExp ( 0 ) , nDecMoney ( 0 ) , dwNPCID( 0 )` → [`SNETPC_REQ_GETEXP_RECOVERY_NPC_FB`](../../../symbols/de.md#sym-de0116a9f03c5de7e2ffe83203be8f8d1f22b256)
- [L1142–1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1142-L1146) `SNETPC_REQ_RECOVERY ()` → [`SNETPC_REQ_RECOVERY`](../../../symbols/b4.md#sym-b4b437fa87b70555c696d765e041291ad0a4685d)
- [L1157–1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1157-L1163) `SNETPC_REQ_RECOVERY_FB () : emFB(EMREQ_RECOVERY_FB_FAIL) , nReExp( 0 )` → [`SNETPC_REQ_RECOVERY_FB`](../../../symbols/13.md#sym-130c01df593aa9f75a14f9c9ce9e7998440933e6)
- [L1171–1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1171-L1176) `SNETPC_REQ_RECOVERY_NPC () : dwNPCID ( 0 )` → [`SNETPC_REQ_RECOVERY_NPC`](../../../symbols/a2.md#sym-a2a5ee2f2b51ecb552ec9fbab24def3b95e75f9c)
- [L1186–1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1186-L1192) `SNETPC_REQ_RECOVERY_NPC_FB () : emFB(EMREQ_RECOVERY_NPC_FB_FAIL) , nReExp( 0 )` → [`SNETPC_REQ_RECOVERY_NPC_FB`](../../../symbols/64.md#sym-64e7e800139ca9a05f652fce8dad66b55a4c921a)
- [L1207–1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1207-L1217) `SNETPC_PLAYERKILLING_ADD () : dwCharID(0) , wSchoolID(0) , bBAD(FALSE) , fTime(0) , bClubBattle(0)` → [`SNETPC_PLAYERKILLING_ADD`](../../../symbols/bc.md#sym-bc6226f5855177b75b67efbc27db4892b3910988)
- [L1226–1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1226-L1231) `SNETPC_PLAYERKILLING_DEL () : dwCharID(0)` → [`SNETPC_PLAYERKILLING_DEL`](../../../symbols/f7.md#sym-f7a703fca8ef3f2366cf63011c300da953a06e82)
- [L1241–1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1241-L1247) `SNETPC_INVEN_HAIR_CHANGE () : wPosX(0) , wPosY(0)` → [`SNETPC_INVEN_HAIR_CHANGE`](../../../symbols/36.md#sym-36e9ff5ae5fda72092c36da05e8e3738bd488c3f)
- [L1257–1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1257-L1263) `SNETPC_INVEN_HAIR_CHANGE_FB () : emFB(EMINVEN_HAIR_CHANGE_FB_FAIL), dwID(0)` → [`SNETPC_INVEN_HAIR_CHANGE_FB`](../../../symbols/79.md#sym-79a4f131864bdb6e9d9f1961d7cfe812f61ab33e)
- [L1270–1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1270-L1275) `SNETPC_INVEN_HAIR_CHANGE_BRD () : dwID(0)` → [`SNETPC_INVEN_HAIR_CHANGE_BRD`](../../../symbols/26.md#sym-26a7449d19dd5894016fd8e52e72bf39ef8853b0)
- [L1286–1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1286-L1293) `SNETPC_INVEN_HAIRSTYLE_CHANGE () : wPosX(0) , wPosY(0) , wHairStyle(0)` → [`SNETPC_INVEN_HAIRSTYLE_CHANGE`](../../../symbols/6b.md#sym-6bf7940512d328b9dffaf5fec3bc0c6bd847e92a)
- [L1303–1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1303-L1309) `SNETPC_INVEN_HAIRSTYLE_CHANGE_FB () : emFB(EMINVEN_HAIR_CHANGE_FB_FAIL), dwID(0)` → [`SNETPC_INVEN_HAIRSTYLE_CHANGE_FB`](../../../symbols/36.md#sym-36a913fa5802255b65e8d5a1bc2b550912c9c94e)
- [L1316–1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1316-L1321) `SNETPC_INVEN_HAIRSTYLE_CHANGE_BRD () : dwID(0)` → [`SNETPC_INVEN_HAIRSTYLE_CHANGE_BRD`](../../../symbols/f8.md#sym-f8f766f17a73bb302cdcf6f102f00b79dc29f1a3)
- [L1332–1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1332-L1339) `SNETPC_INVEN_HAIRCOLOR_CHANGE () : wPosX(0) , wPosY(0) , wHairColor(0)` → [`SNETPC_INVEN_HAIRCOLOR_CHANGE`](../../../symbols/24.md#sym-24738f4d1e252c2b28e7c3fa439c7188f9a98c10)
- [L1349–1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1349-L1355) `SNETPC_INVEN_HAIRCOLOR_CHANGE_FB () : emFB(EMINVEN_HAIR_CHANGE_FB_FAIL), wHairColor(0)` → [`SNETPC_INVEN_HAIRCOLOR_CHANGE_FB`](../../../symbols/ad.md#sym-ad2d75e8734d5d1f394fc11214965856c5c59a94)
- [L1362–1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1362-L1367) `SNETPC_INVEN_HAIRCOLOR_CHANGE_BRD () : wHairColor(0)` → [`SNETPC_INVEN_HAIRCOLOR_CHANGE_BRD`](../../../symbols/11.md#sym-11b04799db923d54bdf44020b78b5ff960e43151)
- [L1377–1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1377-L1383) `SNETPC_INVEN_FACE_CHANGE () : wPosX(0), wPosY(0)` → [`SNETPC_INVEN_FACE_CHANGE`](../../../symbols/cc.md#sym-cc13b6fb3143db21c47111139daa4759c32b39df)
- [L1393–1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1393-L1399) `SNETPC_INVEN_FACE_CHANGE_FB () : emFB(EMINVEN_FACE_CHANGE_FB_FAIL), dwID(0)` → [`SNETPC_INVEN_FACE_CHANGE_FB`](../../../symbols/03.md#sym-030c99de0d38320238507c4ae273995f1db774b3)
- [L1406–1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1406-L1411) `SNETPC_INVEN_FACE_CHANGE_BRD () : dwID(0)` → [`SNETPC_INVEN_FACE_CHANGE_BRD`](../../../symbols/f3.md#sym-f3f5e934030ba4554c5da0320410dd29d7f2a8e0)
- [L1422–1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1422-L1429) `SNETPC_INVEN_FACESTYLE_CHANGE () : wPosX(0) , wPosY(0) , wFaceStyle(0)` → [`SNETPC_INVEN_FACESTYLE_CHANGE`](../../../symbols/ae.md#sym-ae30e191c1005bef669e52a9eb4bb837c3db837c)
- [L1439–1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1439-L1445) `SNETPC_INVEN_FACESTYLE_CHANGE_FB () : emFB(EMINVEN_HAIR_CHANGE_FB_FAIL), dwID(0)` → [`SNETPC_INVEN_FACESTYLE_CHANGE_FB`](../../../symbols/f3.md#sym-f31d42f2b8e588fa405ab8ca00059a07fd79d3e2)
- [L1452–1457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1452-L1457) `SNETPC_INVEN_FACESTYLE_CHANGE_BRD () : dwID(0)` → [`SNETPC_INVEN_FACESTYLE_CHANGE_BRD`](../../../symbols/b2.md#sym-b214408f0ae388a039af24ffe5f3ae02f042be53)
- [L1469–1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1469-L1477) `SNETPC_INVEN_GENDER_CHANGE () : wPosX(0) , wPosY(0) , wFace(0) , wHair(0)` → [`SNETPC_INVEN_GENDER_CHANGE`](../../../symbols/36.md#sym-3691186ec044e68bfa5de29d9d2b9ac0e0af23bc)
- [L1491–1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1491-L1502) `SNETPC_INVEN_GENDER_CHANGE_FB () : emFB(EMINVEN_GENDER_CHANGE_FB_FAIL), wFace(0), wHair(0), wHairColor(0), emClass ( GLCC_NONE ), wSex ( 0 )` → [`SNETPC_INVEN_GENDER_CHANGE_FB`](../../../symbols/d3.md#sym-d3eab23009d38241be719d7681886569a4540e19)
- [L1514–1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1514-L1521) `SNETPC_INVEN_RENAME () : wPosX(0), wPosY(0)` → [`SNETPC_INVEN_RENAME`](../../../symbols/8c.md#sym-8c1f7ea10bf2a731be15b6e24bbbff1644d36575)
- [L1531–1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1531-L1537) `SNETPC_INVEN_RENAME_FB () : emFB(EMINVEN_RENAME_FB_FAIL)` → [`SNETPC_INVEN_RENAME_FB`](../../../symbols/13.md#sym-137d4e3f1fbbbbb18fa21ec3ef855039680d4247)
- [L1553–1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1553-L1562) `SNETPC_INVEN_RENAME_FROM_DB () : emFB(EMINVEN_RENAME_FROM_DB_FAIL), dwCharID(0), wPosX(0), wPosY(0)` → [`SNETPC_INVEN_RENAME_FROM_DB`](../../../symbols/5a.md#sym-5abedb6dfbad7e0bae42c43062d114d5ecbda723)
- [L1569–1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1569-L1574) `SNETPC_INVEN_RENAME_BRD ()` → [`SNETPC_INVEN_RENAME_BRD`](../../../symbols/e2.md#sym-e2f4b65298213e1e63c432c29ab0cc2915f1259d)
- [L1588–1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1588-L1595) `SNETPC_INVEN_RENAME_AGTBRD () : dwID(0)` → [`SNETPC_INVEN_RENAME_AGTBRD`](../../../symbols/b5.md#sym-b516e24b095153afefec71b5e2a6558941302dea)
- [L1603–1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1603-L1609) `SNETPC_CHANGE_NAMEMAP ()` → [`SNETPC_CHANGE_NAMEMAP`](../../../symbols/db.md#sym-dbf7fca181a3f5dcdfed5e4861b8e1a95e40552f)
- [L1621–1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1621-L1626) `SNETPC_REQ_GESTURE () : dwID(0)` → [`SNETPC_REQ_GESTURE`](../../../symbols/f6.md#sym-f6ff160faf6dd29f960b624e4fe2a172c474b31f)
- [L1633–1638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1633-L1638) `SNETPC_REQ_GESTURE_BRD () : dwID(0)` → [`SNETPC_REQ_GESTURE_BRD`](../../../symbols/18.md#sym-1870939612551965124d951efd43958dbcc0b9fc)
- [L1645–1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1645-L1649) `SNETPC_QITEMFACT_BRD ()` → [`SNETPC_QITEMFACT_BRD`](../../../symbols/33.md#sym-337f2f888dae42873f181183124ede97252ce190)
- [L1654–1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1654-L1658) `SNETPC_QITEMFACT_END_BRD ()` → [`SNETPC_QITEMFACT_END_BRD`](../../../symbols/d2.md#sym-d2a0a899f515a40adafb0aa352e5d155310deb57)
- [L1665–1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1665-L1669) `SNETPC_PKCOMBO_BRD ()` → [`SNETPC_PKCOMBO_BRD`](../../../symbols/7e.md#sym-7e7eb71a1c442a3c9cdf2cb6fecd1035a94baf5f)
- [L1674–1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1674-L1678) `SNETPC_PKCOMBO_END_BRD()` → [`SNETPC_PKCOMBO_END_BRD`](../../../symbols/66.md#sym-6633a6aa25ef44633ada6ce1e1178a75c5644e17)
- [L1686–1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1686-L1692) `SNETPC_EVENTFACT_BRD () : emType(EMGM_EVENT_NONE) , wValue(0)` → [`SNETPC_EVENTFACT_BRD`](../../../symbols/dd.md#sym-dd92385a4414512eda91e567cb820829044fa535)
- [L1699–1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1699-L1704) `SNETPC_EVENTFACT_END_BRD () : emType(EMGM_EVENT_NONE)` → [`SNETPC_EVENTFACT_END_BRD`](../../../symbols/d7.md#sym-d7896eae83355d9510e11eb84827dee60eb301bb)
- [L1712–1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1712-L1716) `SNETPC_EVENTFACT_INFO ()` → [`SNETPC_EVENTFACT_INFO`](../../../symbols/b3.md#sym-b3f7d31575a6ae860be86c99955be31eed1c7e9a)
- [L1726–1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1726-L1733) `SNETPC_2_FRIEND_REQ () : wItemPosX(0), wItemPosY(0)` → [`SNETPC_2_FRIEND_REQ`](../../../symbols/15.md#sym-15adae7321f0e9f86b0a593b56453539ec5c82de)
- [L1744–1752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1744-L1752) `SNETPC_2_FRIEND_CK () : dwCOMMAND_CHARID(0), dwFRIEND_CHARID(0), wItemPosX(0), wItemPosY(0)` → [`SNETPC_2_FRIEND_CK`](../../../symbols/62.md#sym-6242d1ca8a8853c4f230ecb5a57c8890a0b68ef3)
- [L1767–1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1767-L1779) `SNETPC_2_FRIEND_AG () : dwCOMMAND_CHARID(0), dwFRIEND_CHARID(0), wItemPosX(0), wItemPosY(0), emFB(EM2FRIEND_FB_FAIL), sFriendMapID(0,0), vFriendPos(0,0,0)` → [`SNETPC_2_FRIEND_AG`](../../../symbols/50.md#sym-509f75d57c1c6dd6075f8b1e39251cce2e530377)
- [L1791–1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1791-L1800) `SNETPC_2_FRIEND_FLD () : wItemPosX(0), wItemPosY(0), sFriendMapID(0,0), vFriendPos(0,0,0)` → [`SNETPC_2_FRIEND_FLD`](../../../symbols/39.md#sym-3910b397d10ac8879559c66a4107335e0c164d15)
- [L1808–1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1808-L1813) `SNETPC_2_FRIEND_FB () : emFB(EM2FRIEND_FB_FAIL)` → [`SNETPC_2_FRIEND_FB`](../../../symbols/b5.md#sym-b5dc6851e4b241a328bb2aaf9d2d66bf2037fb3c)
- [L1822–1828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1822-L1828) `SNETPC_GM_GENCHAR () : dwCHARID(0)` → [`SNETPC_GM_GENCHAR`](../../../symbols/05.md#sym-05bd92a6ab36eaa410d26fef7ee6d5dd8555e71c)
- [L1838–1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1838-L1844) `SNETPC_GM_GENCHAR_FB () : nChannel(0), emFB(EMGM_MOVE2CHAR_FB_FAIL)` → [`SNETPC_GM_GENCHAR_FB`](../../../symbols/85.md#sym-85a77ca9e4b16d51cfefcb7244749e0e7e6f1702)
- [L1852–1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1852-L1857) `SNETPC_GM_GETWHISPERMSG ()` → [`SNETPC_GM_GETWHISPERMSG`](../../../symbols/9c.md#sym-9c4eab2f09aa8f99a2c0afaf0582666dbef94056)
- [L1868–1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1868-L1874) `SNETPC_GM_MOVE2CHAR () : dwCHARID(0)` → [`SNETPC_GM_MOVE2CHAR`](../../../symbols/d5.md#sym-d56846a7d18c726029fbdc2581148692cb9157c2)
- [L1883–1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1883-L1889) `SNETPC_GM_MOVE2CHAR_POS () : dwCOMMAND_CHARID(0) , dwTO_CHARID(0)` → [`SNETPC_GM_MOVE2CHAR_POS`](../../../symbols/f7.md#sym-f748cd3bc77a668360561ce092ec4a03fe2ac537)
- [L1902–1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1902-L1912) `SNETPC_GM_MOVE2CHAR_AG () : dwCOMMAND_CHARID(0), dwTO_CHARID(0), emFB(EMGM_MOVE2CHAR_FB_FAIL), sToMapID(0,0), vToPos(0,0,0)` → [`SNETPC_GM_MOVE2CHAR_AG`](../../../symbols/a9.md#sym-a985efff5287eda2d4b620b83a997b50af753f0f)
- [L1922–1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1922-L1928) `SNETPC_GM_MOVE2CHAR_FLD () : sToMapID(0,0), vToPos(0,0,0)` → [`SNETPC_GM_MOVE2CHAR_FLD`](../../../symbols/9c.md#sym-9ceb6509e61842de60837582b7d4299d8e49299e)
- [L1938–1944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1938-L1944) `SNETPC_GM_MOVE2CHAR_FB () : nChannel(0), emFB(EMGM_MOVE2CHAR_FB_FAIL)` → [`SNETPC_GM_MOVE2CHAR_FB`](../../../symbols/50.md#sym-506faf96b9cc10bec642287d77d7d64400b95776)
- [L1954–1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1954-L1960) `SNETPC_UPDATE_LASTCALL () : vLastCallPos(0,0,0)` → [`SNETPC_UPDATE_LASTCALL`](../../../symbols/64.md#sym-64d1f4813b79550e6360f943c3719b4cd25b617f)
- [L1972–1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1972-L1979) `SNETPC_UPDATE_STARTCALL () : dwStartGateID(0), vStartPos(0,0,0)` → [`SNETPC_UPDATE_STARTCALL`](../../../symbols/1a.md#sym-1a3d3b64b0bfc3ab05b817fd3a966b583e8d31f0)
- [L1991–1999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1991-L1999) `SNETPC_MGAME_ODDEVEN () : dwNPCID(0), emEvent(EMMGAME_ODDEVEN_CANCEL), emCase(EMMGAME_ODDEVEN_ODD), uiBattingMoney(0)` → [`SNETPC_MGAME_ODDEVEN`](../../../symbols/1c.md#sym-1ca69ae41b53a366ac7f7c370fde06173e722b92)
- [L2012–2021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2012-L2021) `SNETPC_MGAME_ODDEVEN_FB () : emResult(EMMGAME_ODDEVEN_FB_FAIL), emCase(EMMGAME_ODDEVEN_ODD), ui64DividendMoney(0), ui64ActualMoney(0), wRound(0)` → [`SNETPC_MGAME_ODDEVEN_FB`](../../../symbols/80.md#sym-80c2f8990800b31255a547d83629cca40e682a7f)
- [L2035–2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2035-L2044) `SNETPC_SEND_SMS () : wItemPosX(0), wItemPosY(0), dwReceiveChaNum(0)` → [`SNETPC_SEND_SMS`](../../../symbols/0c.md#sym-0c0f627a040aa10d50af6560f8450f3ea278ec32)
- [L2053–2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2053-L2058) `SNETPC_SEND_SMS_FB () : emFB(EMSMS_SEND_FB_FAIL)` → [`SNETPC_SEND_SMS_FB`](../../../symbols/c9.md#sym-c97891153c9ad77b376e678a462313537b34c3ce)
- [L2073–2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2073-L2080) `SNETPC_SEND_SMS_FROM_DB () : emFB(EMSMS_SEND_FROM_DB_FAIL), wPosX(0), wPosY(0)` → [`SNETPC_SEND_SMS_FROM_DB`](../../../symbols/70.md#sym-70580f15808c46bc646ab8befe0e0dbdf7d87ea9)
- [L2089–2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2089-L2094) `SNETPC_PHONE_NUMBER ()` → [`SNETPC_PHONE_NUMBER`](../../../symbols/86.md#sym-86a36da67d400f7c6664f372ac409a4e89aff544)
- [L2104–2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2104-L2110) `SNETPC_PHONE_NUMBER_FB () : emFB(EMSMS_PHONE_NUMBER_FB_FAIL)` → [`SNETPC_PHONE_NUMBER_FB`](../../../symbols/0b.md#sym-0be308d02b7b7ea5be5daa8cd7e328443bc34d59)
- [L2124–2131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2124-L2131) `SNETPC_PHONE_NUMBER_FROM_DB () : emFB(EMSMS_PHONE_NUMBER_FROM_DB_FAIL), dwCharID(0)` → [`SNETPC_PHONE_NUMBER_FROM_DB`](../../../symbols/4c.md#sym-4ca33d2150766a6037de0b53104e5341d1124bb7)
- [L2145–2152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2145-L2152) `SNETPC_PHONE_NUMBER_AGTBRD () : dwID(0)` → [`SNETPC_PHONE_NUMBER_AGTBRD`](../../../symbols/2e.md#sym-2e1d3963fd0100693b52a4c1eb3e403df299eb74)
- [L2162–2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2162-L2167) `SNETPC_CHINA_GAINTYPE () : dwGainType(0)` → [`SNETPC_CHINA_GAINTYPE`](../../../symbols/99.md#sym-99f4ef90a68bce6fa1818a01ec0b6982103ad6f8)
- [L2177–2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2177-L2182) `SNETPC_VIETNAM_GAINTYPE () : dwGainType(0)` → [`SNETPC_VIETNAM_GAINTYPE`](../../../symbols/42.md#sym-42b4cd520560d8f7149d4d9090c739b9816733ab)
- [L2191–2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2191-L2196) `SNETPC_VIETNAM_TIME_REQ () : dwGaeaID(0)` → [`SNETPC_VIETNAM_TIME_REQ`](../../../symbols/06.md#sym-06d3b29be62e8b28dbbf8392ed3b10696cba5c31)
- [L2207–2213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2207-L2213) `SNETPC_VIETNAM_TIME_REQ_FB () : gameTime(0), loginTime(0)` → [`SNETPC_VIETNAM_TIME_REQ_FB`](../../../symbols/b2.md#sym-b207001785078627e9248b46b7a4541ead6dbc29)
- [L2221–2226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2221-L2226) `SNETPC_VIETNAM_GAIN_EXP () : gainExp(0)` → [`SNETPC_VIETNAM_GAIN_EXP`](../../../symbols/81.md#sym-819ae019ce1158f47689e5a27abd488980c321bb)
- [L2234–2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2234-L2239) `SNETPC_VIETNAM_GAIN_MONEY () : gainMoney(0)` → [`SNETPC_VIETNAM_GAIN_MONEY`](../../../symbols/5f.md#sym-5fbfc1d8aaf467895265c18e5e64bff3be31f5b1)
- [L2250–2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2250-L2257) `SNETPC_INVEN_VIETNAM_INVENGET () : wPosX(0), wPosY(0), bGetExp(TRUE)` → [`SNETPC_INVEN_VIETNAM_INVENGET`](../../../symbols/a9.md#sym-a917fc02ca0f64c522b807c9f7d0ec3cd8eb96dc)
- [L2266–2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2266-L2271) `SNETPC_INVEN_VIETNAM_EXPGET_FB () : lnVnMoney ( 0 )` → [`SNETPC_INVEN_VIETNAM_EXPGET_FB`](../../../symbols/cb.md#sym-cb123e50ca97ad0b2aaf987232d2a356566b31e7)
- [L2281–2286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2281-L2286) `SNETPC_INVEN_VIETNAM_ITEMGETNUM_UPDATE () : dwVietnamInvenCount(0)` → [`SNETPC_INVEN_VIETNAM_ITEMGETNUM_UPDATE`](../../../symbols/11.md#sym-11519bc93da7061130c12020795f4c3b313daf4e)
- [L2294–2300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2294-L2300) `SNETPC_INVEN_VIETNAM_ITEMGET_FB () : dwVietnamInvenCount(0)` → [`SNETPC_INVEN_VIETNAM_ITEMGET_FB`](../../../symbols/3e.md#sym-3ee69dd4f1eb8bb3061c766cd683d0cf5434766b)
- [L2309–2313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2309-L2313) `SNETPC_VIETNAM_ALLINITTIME ()` → [`SNETPC_VIETNAM_ALLINITTIME`](../../../symbols/56.md#sym-56e9a840ceb95735da02609f7207d3da30ef5384)
- [L2324–2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2324-L2329) `SNETPC_VIETNAM_TIME_RESET () : dwGaeaID ( 0 )` → [`SNETPC_VIETNAM_TIME_RESET`](../../../symbols/25.md#sym-25a91a5d9e631c115e2d5b35245b1b737fde340a)
- [L2339–2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2339-L2344) `SNETPC_ACTIVE_VEHICLE () : bActive(0)` → [`SNETPC_ACTIVE_VEHICLE`](../../../symbols/ed.md#sym-edf298d54f3122ba2c6879706cc9b4ae53b66dd2)
- [L2354–2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2354-L2359) `SNETPC_ZOOMOUT_CHEAT_DETECTED () : fZoomOutValue(0.0f)` → [`SNETPC_ZOOMOUT_CHEAT_DETECTED`](../../../symbols/10.md#sym-10c67c1a1058a382caa71fce7ec8fafa73412877)
- [L2370–2375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2370-L2375) `SNETPC_ACTIVE_VEHICLE_CONFIRM () : bActive(0)` → [`SNETPC_ACTIVE_VEHICLE_CONFIRM`](../../../symbols/01.md#sym-01e0972d992aa191357e437b1e80a9ac19de9b02)
- [L2387–2394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2387-L2394) `SNETPC_ACTIVE_VEHICLE_FB () : emFB(EMVEHICLE_SET_FB_FAIL), bActive(0), bLeaveFieldServer( false )` → [`SNETPC_ACTIVE_VEHICLE_FB`](../../../symbols/3a.md#sym-3a21fff2adee9e9deecdb4942670b22eaa216e7b)
- [L2402–2407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2402-L2407) `SNETPC_ACTIVE_VEHICLE_BRD () : bActive(0)` → [`SNETPC_ACTIVE_VEHICLE_BRD`](../../../symbols/d7.md#sym-d78ddd8e9456a0105628d1b186795a4c4b970452)
- [L2415–2420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2415-L2420) `SNETPC_GET_VEHICLE () : nItemID(false)` → [`SNETPC_GET_VEHICLE`](../../../symbols/15.md#sym-15d33b7e18996e49930c03fd5e4c4ff2792ebf28)
- [L2427–2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2427-L2431) `SNETPC_UNGET_VEHICLE_FB ()` → [`SNETPC_UNGET_VEHICLE_FB`](../../../symbols/a8.md#sym-a83d4255513ed5691392a3e68ebc9f9cb35b1afb)
- [L2436–2440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2436-L2440) `SNETPC_UNGET_VEHICLE_BRD ()` → [`SNETPC_UNGET_VEHICLE_BRD`](../../../symbols/fe.md#sym-febff90f508423c6a782dea0503f099ac160e1af)
- [L2458–2473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2458-L2473) `SNETPC_GET_VEHICLE_FB () : emTYPE( VEHICLE_TYPE_NONE ), dwGUID ( UINT_MAX ), dwOwner ( 0 ), sVehicleID ( NATIVEID_NULL() ), nFull ( 0 ), emFB( EMVEHICLE_GET_FB_FAIL ), bBooster(false) /*vehicle booster system, Juver, 2017/08/10 */` → [`SNETPC_GET_VEHICLE_FB`](../../../symbols/cb.md#sym-cb7f5c4b07b9dbfe4d398dfdfb46c3f1a4116b51)
- [L2486–2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2486-L2497) `SNETPC_GET_VEHICLE_BRD () : dwGUID ( 0 ), emTYPE ( VEHICLE_TYPE_NONE ), sVehicleID ( NATIVEID_NULL() )` → [`SNETPC_GET_VEHICLE_BRD`](../../../symbols/be.md#sym-be6ae6da85c19c959d66b6dde9b60dfa6dd2ea1e)
- [L2511–2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2511-L2519) `SNET_VEHICLE_CREATE_FROMDB_FB () : emTYPE ( VEHICLE_TYPE_NONE ), sVehicleID ( NATIVEID_NULL() ), dwVehicleID ( 0 )` → [`SNET_VEHICLE_CREATE_FROMDB_FB`](../../../symbols/41.md#sym-412847df4dda8ad91cad87a88b87c5d7ab9e2a42)
- [L2536–2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2536-L2546) `SNET_VEHICLE_GET_FROMDB_FB () : pVehicle ( NULL ), dwVehicleNum ( UINT_MAX ), bLMTItemCheck( false ), bCardInfo( false ), bTrade ( false )` → [`SNET_VEHICLE_GET_FROMDB_FB`](../../../symbols/e5.md#sym-e5e4eb6a44478c8aee7b08c7e6b79595f4cc58aa)
- [L2560–2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2560-L2568) `SNET_VEHICLE_GET_FROMDB_ERROR () : bLMTItemCheck( false ), bCardInfo( false ), bTrade ( false )` → [`SNET_VEHICLE_GET_FROMDB_ERROR`](../../../symbols/d7.md#sym-d7a2a0e1af1d6e37d4fd9053a82bf5e4481cecc1)
- [L2578–2584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2578-L2584) `SNET_VEHICLE_ACCESSORY_DELETE () : accetype ( VEHICLE_ACCETYPE_SIZE ), dwVehicleNum ( 0 )` → [`SNET_VEHICLE_ACCESSORY_DELETE`](../../../symbols/ab.md#sym-ab4160732a2bbdb7d39f03f293d2e483dafaf02a)
- [L2593–2599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2593-L2599) `SNET_VEHICLE_ACCESSORY_DELETE_BRD () : dwVehicleNum ( 0 ), accetype ( VEHICLE_ACCETYPE_SIZE )` → [`SNET_VEHICLE_ACCESSORY_DELETE_BRD`](../../../symbols/15.md#sym-1560be344de7454a5504ef4062a9d64338ac6044)
- [L2609–2614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2609-L2614) `SNET_VEHICLE_REQ_SLOT_EX_HOLD () : emSuit(SUIT_NSIZE)` → [`SNET_VEHICLE_REQ_SLOT_EX_HOLD`](../../../symbols/b3.md#sym-b34d863b75b8cf78dbc0c3c7ae5191756d9045eb)
- [L2625–2631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2625-L2631) `SNET_VEHICLE_REQ_SLOT_EX_HOLD_FB () : emSuit(SUIT_NSIZE) , emFB(EMVEHICLE_REQ_SLOT_EX_HOLD_FB_FAIL)` → [`SNET_VEHICLE_REQ_SLOT_EX_HOLD_FB`](../../../symbols/d3.md#sym-d34a6ad9f3af37c28d9d88e15906c835899359f4)
- [L2639–2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2639-L2644) `SNET_VEHICLE_REQ_SLOT_EX_HOLD_BRD () : emSuit(SUIT_NSIZE)` → [`SNET_VEHICLE_REQ_SLOT_EX_HOLD_BRD`](../../../symbols/26.md#sym-26503daa3cfec443e1f6432c56670240aa4e6294)
- [L2653–2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2653-L2658) `SNET_VEHICLE_REQ_HOLD_TO_SLOT () : emSuit(SUIT_NSIZE)` → [`SNET_VEHICLE_REQ_HOLD_TO_SLOT`](../../../symbols/b9.md#sym-b9b9658633204df30319a4991a51b2ba4049e518)
- [L2669–2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2669-L2675) `SNET_VEHICLE_REQ_HOLD_TO_SLOT_FB () : emSuit(SUIT_NSIZE) , emFB(EMVEHICLE_REQ_SLOT_EX_HOLD_FB_FAIL)` → [`SNET_VEHICLE_REQ_HOLD_TO_SLOT_FB`](../../../symbols/a7.md#sym-a77a052aa6daf3f13cb4fe2845c6191c2d388520)
- [L2684–2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2684-L2689) `SNET_VEHICLE_REQ_SLOT_TO_HOLD () : emSuit(SUIT_NSIZE)` → [`SNET_VEHICLE_REQ_SLOT_TO_HOLD`](../../../symbols/84.md#sym-84cbe140cac9f220b4221dd6d67f5c53ba8ffa5a)
- [L2700–2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2700-L2706) `SNET_VEHICLE_REQ_SLOT_TO_HOLD_FB () : emSuit(SUIT_NSIZE) , emFB(EMVEHICLE_REQ_SLOT_EX_HOLD_FB_FAIL)` → [`SNET_VEHICLE_REQ_SLOT_TO_HOLD_FB`](../../../symbols/28.md#sym-284bcf5cfe39b3e33f8511c65ca378e50ab31025)
- [L2715–2720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2715-L2720) `SNET_VEHICLE_REQ_REMOVE_SLOTITEM () : emSuit(SUIT_NSIZE)` → [`SNET_VEHICLE_REQ_REMOVE_SLOTITEM`](../../../symbols/4e.md#sym-4e72c8c0aeb7d82afe4b14b2519d03e411cbadbc)
- [L2729–2734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2729-L2734) `SNET_VEHICLE_REQ_REMOVE_SLOTITEM_FB () : emSuit(SUIT_NSIZE)` → [`SNET_VEHICLE_REQ_REMOVE_SLOTITEM_FB`](../../../symbols/dc.md#sym-dcbccafc77841e03dedf6a21fe08752083bb366d)
- [L2741–2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2741-L2746) `SNET_VEHICLE_REQ_REMOVE_SLOTITEM_BRD () : emSuit(SUIT_NSIZE)` → [`SNET_VEHICLE_REQ_REMOVE_SLOTITEM_BRD`](../../../symbols/10.md#sym-10b535835102ba39d7d05af45df04b17babbd975)
- [L2755–2760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2755-L2760) `SNET_VEHICLE_UPDATE_CLIENT_BATTERY () : nFull(0)` → [`SNET_VEHICLE_UPDATE_CLIENT_BATTERY`](../../../symbols/b7.md#sym-b7e0a0b5b62a7c9011043537930d3baa69481430)
- [L2771–2777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2771-L2777) `SNET_VEHICLE_REQ_GIVE_BATTERY () : wPosX(0) , wPosY(0)` → [`SNET_VEHICLE_REQ_GIVE_BATTERY`](../../../symbols/17.md#sym-17427918e78d9a22df9930c355058e99037b123e)
- [L2793–2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2793-L2803) `SNET_VEHICLE_REQ_GIVE_BATTERY_FB () : dwVehicleID(0), sItemID(NATIVEID_NULL()), sBatteryID(NATIVEID_NULL()), nFull(0), emFB(EMVEHICLE_REQ_GIVE_BATTERY_FB_FAIL)` → [`SNET_VEHICLE_REQ_GIVE_BATTERY_FB`](../../../symbols/73.md#sym-7395b6bc93dfbfbc0f1d70601df3593d988b1133)
- [L2824–2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2824-L2838) `SNET_VEHICLE_REQ_GET_BATTERY_FROMDB_FB () : dwVehicleID(0), sItemID( NATIVEID_NULL() ), nFull(0), wPosX(0), wPosY(0), wCureVolume(0), bRatio(false), sBatteryID(NATIVEID_NULL()), emFB(EMVEHICLE_REQ_GIVE_BATTERY_FB_FAIL), emType( VEHICLE_TYPE_NONE )` → [`SNET_VEHICLE_REQ_GET_BATTERY_FROMDB_FB`](../../../symbols/76.md#sym-7669957bb409e50a34f6fcefd2a119b16dc064a8)
- [L2849–2856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2849-L2856) `SNET_VEHICLE_REQ_ITEM_INFO () : dwVehicleID(0), bTrade(false)` → [`SNET_VEHICLE_REQ_ITEM_INFO`](../../../symbols/65.md#sym-65eeeefacd195946abf846d4f6dd2bc21f7df4b4)
- [L2872–2886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2872-L2886) `SNET_VEHICLE_REQ_ITEM_INFO_FB () : emTYPE(VEHICLE_TYPE_NONE), nFull(0), dwVehicleID(0), bTrade(false), bBooster(false) /*vehicle booster system, Juver, 2017/08/10 */` → [`SNET_VEHICLE_REQ_ITEM_INFO_FB`](../../../symbols/4d.md#sym-4df4c0ddda3c207df439e9b8d5219f128a853420)
- [L2895–2901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2895-L2901) `SNET_NON_REBIRTH_REQ () : bNon_Rebirth(FALSE)` → [`SNET_NON_REBIRTH_REQ`](../../../symbols/8a.md#sym-8a8e20bd623d57479a2fe16250677a3a095e3846)
- [L2911–2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2911-L2917) `SNET_QBOX_OPTION_REQ_AG () : bQBoxEnable(FALSE)` → [`SNET_QBOX_OPTION_REQ_AG`](../../../symbols/f6.md#sym-f6a2a2d85238906c161ca26b2781f0c3a898a3cc)
- [L2927–2934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2927-L2934) `SNET_QBOX_OPTION_REQ_FLD () : bQBoxEnable(FALSE), dwPartyID(0)` → [`SNET_QBOX_OPTION_REQ_FLD`](../../../symbols/bf.md#sym-bf184d0b8edd8583e3d58ddf61a1542d5af88e0b)
- [L2943–2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2943-L2949) `SNET_QBOX_OPTION_MEMBER () : bQBoxEnable(FALSE)` → [`SNET_QBOX_OPTION_MEMBER`](../../../symbols/1f.md#sym-1f8a537e184c7e61ac98bed1cc6cd3a36885300c)
- [L2958–2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2958-L2963) `SNETPC_OPEN_ITEMSHOP () : bOpen(0)` → [`SNETPC_OPEN_ITEMSHOP`](../../../symbols/b4.md#sym-b476a9f17bd98f686774d34bd7d6525b7773fad4)
- [L2970–2975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2970-L2975) `SNETPC_OPEN_ITEMSHOP_BRD () : bOpen(0)` → [`SNETPC_OPEN_ITEMSHOP_BRD`](../../../symbols/2d.md#sym-2db2790559770f27649e00ba880258592d72e410)
- [L2982–2986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L2982-L2986) `SNETPC_REQ_ATTENDLIST ()` → [`SNETPC_REQ_ATTENDLIST`](../../../symbols/fc.md#sym-fc3cd32eeb05aa60fc5d4096d29c69d89031c20b)
- [L3002–3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3002-L3012) `SNETPC_REQ_ATTENDLIST_FB () : dwAttenNum(0) , dwAttendCombo(0) , tLoginTime(0) , dwAttendTime(0)` → [`SNETPC_REQ_ATTENDLIST_FB`](../../../symbols/c5.md#sym-c5dc54066e1e8c766f6561ad4d03653b6ff3b9ad)
- [L3014–3021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3014-L3021) `void SetSize( int nSize )` → [`SetSize`](../../../symbols/e2.md#sym-e22ea1293fb042adc10f80bde302f0bdba0a8509)
- [L3023–3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3023-L3029) `void RESET ()` → [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710)
- [L3037–3041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3037-L3041) `SNETPC_REQ_ATTENDANCE ()` → [`SNETPC_REQ_ATTENDANCE`](../../../symbols/c5.md#sym-c509fbd5e979d848dab9e5255af055cae037ca7e)
- [L3053–3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3053-L3061) `SNETPC_REQ_ATTENDANCE_FB () : emFB ( EMREQ_ATTEND_FB_FAIL ) , tAttendTime ( 0 ) , dwComboAttend ( 0 ) , bAttendReward (false)` → [`SNETPC_REQ_ATTENDANCE_FB`](../../../symbols/a4.md#sym-a4eaa12f3b6beb4a7037a99f673d9664f1cdb07f)
- [L3069–3074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3069-L3074) `SNETPC_REQ_ATTEND_REWARD_FLD () : idAttendReward ( NATIVEID_NULL() )` → [`SNETPC_REQ_ATTEND_REWARD_FLD`](../../../symbols/a5.md#sym-a5b0caea89c4305670d97bdbf37e339da142d2d8)
- [L3082–3087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3082-L3087) `SNETPC_REQ_ATTEND_REWARD_CLT () : idAttendReward ( NATIVEID_NULL() )` → [`SNETPC_REQ_ATTEND_REWARD_CLT`](../../../symbols/82.md#sym-828a976803362a13c23d505987e41b63de641d19)
- [L3096–3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3096-L3101) `SNETPC_REQ_GATHERING () : dwTargetID(0)` → [`SNETPC_REQ_GATHERING`](../../../symbols/1d.md#sym-1dc708491ad807abbe9993c83cf40dff777f0c18)
- [L3112–3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3112-L3120) `SNETPC_REQ_GATHERING_FB () : emFB ( EMREQ_GATHER_FB_FAIL ) , dwTime ( 0 ) , dwGaeaID ( GAEAID_NULL ) , dwAniSel ( 0 )` → [`SNETPC_REQ_GATHERING_FB`](../../../symbols/52.md#sym-5286160e4e7973f4d80777dd7d30242865a3ef90)
- [L3127–3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3127-L3131) `SNETPC_REQ_GATHERING_BRD ()` → [`SNETPC_REQ_GATHERING_BRD`](../../../symbols/b1.md#sym-b12eb370b75da071f5ff1109ec4be42addd08eea)
- [L3139–3144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3139-L3144) `SNETPC_REQ_GATHERING_RESULT () : emFB ( EMREQ_GATHER_RESULT_FAIL )` → [`SNETPC_REQ_GATHERING_RESULT`](../../../symbols/96.md#sym-9627b214657df7a097c39c0e60ea19c26f02ce40)
- [L3151–3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3151-L3156) `SNETPC_REQ_GATHERING_RESULT_BRD () : emFB ( EMREQ_GATHER_RESULT_FAIL )` → [`SNETPC_REQ_GATHERING_RESULT_BRD`](../../../symbols/cc.md#sym-cc4ed38328221ee11b42306bb5ef178dbcd92884)
- [L3163–3167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3163-L3167) `SNETPC_REQ_GATHERING_CANCEL ()` → [`SNETPC_REQ_GATHERING_CANCEL`](../../../symbols/da.md#sym-dab3b4fcbfbf5bfbcbbe3d5a6e002b8489cb5245)
- [L3172–3176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3172-L3176) `SNETPC_REQ_GATHERING_CANCEL_BRD ()` → [`SNETPC_REQ_GATHERING_CANCEL_BRD`](../../../symbols/e6.md#sym-e65250a44f04da5525e3b5475209e8d18439a994)
- [L3183–3190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3183-L3190) `SNETPC_LANDEFFECT ()` → [`SNETPC_LANDEFFECT`](../../../symbols/64.md#sym-648e8880c984e1c21369730fe9c92e449d4427be)
- [L3198–3202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3198-L3202) `SNETPC_REQ_REVIVE_DEATHTIMER_FB ()` → [`SNETPC_REQ_REVIVE_DEATHTIMER_FB`](../../../symbols/77.md#sym-77bd683099d49d3cc7bd2c510964fe5247bb4685)
- [L3213–3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3213-L3221) `SNETPC_DROPCHAR_TOAGENT () : dwCHARID(0), bCheat(false), nCheatType(0)` → [`SNETPC_DROPCHAR_TOAGENT`](../../../symbols/8d.md#sym-8d3f30a2af6212fd67de5b44bb30ee5e67763cf3)
- [L3231–3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3231-L3237) `SNETPC_FITEMFACT_BRD () : sidSkill(NATIVEID_NULL()) , wSLOT( FITEMFACT_SIZE )` → [`SNETPC_FITEMFACT_BRD`](../../../symbols/e3.md#sym-e3ea80dc519473ce02e8e31e26caf2b1c40cab7b)
- [L3248–3256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3248-L3256) `SNETPC_UPDATE_CP() : wNowCP(0) , bReset(FALSE) , bDie(FALSE)` → [`SNETPC_UPDATE_CP`](../../../symbols/e7.md#sym-e7bd3ebd6d403d769b7f61cebc903dc179839bdf)
- [L3264–3269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3264-L3269) `SNETPC_PING_PACKET ()` → [`SNETPC_PING_PACKET`](../../../symbols/ab.md#sym-aba10169b018b65640673f75c8e1a0a569d07751)
- [L3278–3284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3278-L3284) `SNETPC_PING_PACKET_FB() : dwType(0)` → [`SNETPC_PING_PACKET_FB`](../../../symbols/5e.md#sym-5e2a277acdb6f4a84db6ff2e533b7a67a9efa294)
- [L3295–3302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3295-L3302) `SNET_VEHICLE_REQ_ENABLE_BOOSTER () : wPosX(0) , wPosY(0)` → [`SNET_VEHICLE_REQ_ENABLE_BOOSTER`](../../../symbols/60.md#sym-60db756b6d2449ea0eebafb867381e42b89d9b76)
- [L3317–3326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3317-L3326) `SNET_VEHICLE_REQ_ENABLE_BOOSTER_FB () : dwVehicleID(0), sItemID(false), sCardID(false), emFB(EMVEHICLE_REQ_ENABLE_BOOSTER_FB_FAIL)` → [`SNET_VEHICLE_REQ_ENABLE_BOOSTER_FB`](../../../symbols/e0.md#sym-e0b4a2758351190b543a59a54e173d117cde03eb)
- [L3336–3342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3336-L3342) `SNETPC_REQ_VEHICLE_BOOSTER () : bStart(false)` → [`SNETPC_REQ_VEHICLE_BOOSTER`](../../../symbols/2f.md#sym-2f8fc0642835a4f339d722807060f4482aa3232f)
- [L3352–3359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3352-L3359) `SNETPC_REQ_VEHICLE_BOOSTER_STATE_CHARGE () : bStart(false), fTime(0.0f)` → [`SNETPC_REQ_VEHICLE_BOOSTER_STATE_CHARGE`](../../../symbols/8f.md#sym-8f659f1ca4202af67f2892aee604910d5c02f03c)
- [L3369–3376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3369-L3376) `SNETPC_REQ_VEHICLE_BOOSTER_STATE_START () : bStart(false), fTime(0.0f)` → [`SNETPC_REQ_VEHICLE_BOOSTER_STATE_START`](../../../symbols/45.md#sym-45de4ca25e88a63b63d54356c1471b23aa50ddec)
- [L3384–3389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3384-L3389) `SNETPC_REQ_VEHICLE_BOOSTER_STATE_RESET ()` → [`SNETPC_REQ_VEHICLE_BOOSTER_STATE_RESET`](../../../symbols/53.md#sym-532ca8eeb9cbe1696c507996a2d2256dea585a22)
- [L3397–3403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3397-L3403) `SNETPC_REQ_VEHICLE_BOOSTER_STATE_START_BRD () : bStart(false)` → [`SNETPC_REQ_VEHICLE_BOOSTER_STATE_START_BRD`](../../../symbols/9f.md#sym-9faf6bf0525780c3f79c9494ee5c4c990f94b588)
- [L3409–3414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3409-L3414) `SNETPC_REQ_VEHICLE_BOOSTER_STATE_RESET_BRD ()` → [`SNETPC_REQ_VEHICLE_BOOSTER_STATE_RESET_BRD`](../../../symbols/eb.md#sym-ebd74d8a18427f6bcc33d224040eb6aed872b739)
- [L3424–3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3424-L3431) `SNETPC_UPDATE_CONTRIBUTION_POINT () : llPoint(0) , bNotice(false)` → [`SNETPC_UPDATE_CONTRIBUTION_POINT`](../../../symbols/48.md#sym-4832bae0a7bd96ab395f913fe1474c3f7c4b8824)
- [L3441–3448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3441-L3448) `SNETPC_UPDATE_ACTIVITY_POINT () : dwPoint(0) , bNotice(false)` → [`SNETPC_UPDATE_ACTIVITY_POINT`](../../../symbols/ce.md#sym-ce5f81cc321080f75e987058ac6ae2af48e7401c)
- [L3459–3464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3459-L3464) `SNETPC_REQ_EVENT_MOVEMAP_FB () : emFB(EMEVENT_MOVEMAP_FB_FAIL)` → [`SNETPC_REQ_EVENT_MOVEMAP_FB`](../../../symbols/c3.md#sym-c3368428535572a6421efeeef2f9e74a6baf79f4)
- [L3478–3489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3478-L3489) `SNETPC_REQ_EVENT_MOVEMAP_FLD () : nidMAP(false), dwCharID(GAEAID_NULL), wPosX(0), wPosY(0), bCurMapCheck(TRUE), bCalculatePos(TRUE)` → [`SNETPC_REQ_EVENT_MOVEMAP_FLD`](../../../symbols/2e.md#sym-2e647be2686fa6e56fadce7dbed8d463eb165cd8)
- [L3500–3507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3500-L3507) `SNETPC_GM_MOVE2_MAPPOS () : nidMAP(false), wPosX(0), wPosY(0)` → [`SNETPC_GM_MOVE2_MAPPOS`](../../../symbols/61.md#sym-61bfbf93fbbf571fcda529841f8c66392d04c1d9)
- [L3515–3519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3515-L3519) `SNETPC_SYSTEMBUFF_BRD ()` → [`SNETPC_SYSTEMBUFF_BRD`](../../../symbols/27.md#sym-27aef691bdb011579ceae5bb6efefa3c8f319c6e)
- [L3528–3533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3528-L3533) `SNETPC_REQ_CHARINFO () : dwGaeaID( GAEAID_NULL)` → [`SNETPC_REQ_CHARINFO`](../../../symbols/2c.md#sym-2cba070c845d0c2fbc9b090ef60db83cf2a930c4)
- [L3544–3550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3544-L3550) `SNETPC_REQ_CHARINFO_FB () : emFB(EMREQ_CHARINFO_FB_OK)` → [`SNETPC_REQ_CHARINFO_FB`](../../../symbols/60.md#sym-601ad8881eb3799b2717b7b152b0b35be9bf2140)
- [L3560–3566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3560-L3566) `SNET_PRIVATE_STATS_REQ () : bPrivateStats(FALSE)` → [`SNET_PRIVATE_STATS_REQ`](../../../symbols/23.md#sym-23651fed267259ea270bac9b7a6d29ccbf66d63f)
- [L3576–3583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3576-L3583) `SNET_VEHICLE_REQ_CHANGE_COLOR ()` → [`SNET_VEHICLE_REQ_CHANGE_COLOR`](../../../symbols/6d.md#sym-6d3604cefde5bd661151896ab2d77d52720e3288)
- [L3595–3605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3595-L3605) `SNET_VEHICLE_REQ_CHANGE_COLOR_FB () : dwVehicleID(0), emFB(EMREQ_CHANGE_BIKE_COLOR_FB_CHANGE_FAIL)` → [`SNET_VEHICLE_REQ_CHANGE_COLOR_FB`](../../../symbols/e2.md#sym-e2d723b6d9373508ddaffb2286951bb78b315228)
- [L3614–3622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3614-L3622) `SNET_VEHICLE_REQ_CHANGE_COLOR_BRD () : dwVehicleID(0)` → [`SNET_VEHICLE_REQ_CHANGE_COLOR_BRD`](../../../symbols/48.md#sym-484a0c6037343ae3e65b350aaa41865d0699b5f8)
- [L3632–3638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3632-L3638) `SNET_VEHICLE_REQ_CHANGE_CAR_COLOR () : wColorA(0) , wColorB(0)` → [`SNET_VEHICLE_REQ_CHANGE_CAR_COLOR`](../../../symbols/69.md#sym-6950ce52519796f2b4e15596a3594e0db978d2e5)
- [L3651–3660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3651-L3660) `SNET_VEHICLE_REQ_CHANGE_CAR_COLOR_FB () : dwVehicleID(0) , wColorA(0) , wColorB(0) , emFB(EMREQ_CHANGE_CAR_COLOR_FB_CHANGE_FAIL)` → [`SNET_VEHICLE_REQ_CHANGE_CAR_COLOR_FB`](../../../symbols/a1.md#sym-a132555b28aa5c0e38a001c29e310f889ffbb7fe)
- [L3670–3677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3670-L3677) `SNET_VEHICLE_REQ_CHANGE_CAR_COLOR_BRD () : dwVehicleID(0) , wColorA(0) , wColorB(0)` → [`SNET_VEHICLE_REQ_CHANGE_CAR_COLOR_BRD`](../../../symbols/44.md#sym-443b5caaba243ffa0fa8777ace2c514587a94f99)
- [L3688–3695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3688-L3695) `SNET_ALLVEHICLE_REQ_ENABLE_BOOSTER () : wPosX(0) , wPosY(0)` → [`SNET_ALLVEHICLE_REQ_ENABLE_BOOSTER`](../../../symbols/70.md#sym-70bd3c880e4d8ba9192690ca95bd8b16910f5b3a)
- [L3710–3719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3710-L3719) `SNET_ALLVEHICLE_REQ_ENABLE_BOOSTER_FB () : dwVehicleID(0), sItemID(false), sCardID(false), emFB(EMALLVEHICLE_REQ_ENABLE_BOOSTER_FB_FAIL)` → [`SNET_ALLVEHICLE_REQ_ENABLE_BOOSTER_FB`](../../../symbols/6c.md#sym-6ce3097cc797c971a80263cb09f11bb9262c7dfd)
- [L3728–3734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3728-L3734) `SNET_DISTRADE_REQ () : bDisTrade(FALSE)` → [`SNET_DISTRADE_REQ`](../../../symbols/b6.md#sym-b6539e275b322cb92e443f69dfa4b5649974dd51)
- [L3744–3750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3744-L3750) `SNETPC_HP_CHECK (): m_wClientLevel(0), m_wLastHPCounter(0)` → [`SNETPC_HP_CHECK`](../../../symbols/50.md#sym-50867c65d02d33f640294316cd60d6183734a560)
- [L3761–3770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3761-L3770) `SNETPC_HS_CALLBACK () : type(0)` → [`SNETPC_HS_CALLBACK`](../../../symbols/a7.md#sym-a75f01c12fe01bffa3d797d868bf81b9656e2379)
- [L3779–3785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3779-L3785) `SNETPC_HS_HEARTBEAT () : hs_sdk_version(0)` → [`SNETPC_HS_HEARTBEAT`](../../../symbols/49.md#sym-4913f03546a9e1222144af6fd33a5993c25dfbbc)
- [L3793–3797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L3793-L3797) `SNETPC_HS_CLOSE_CLIENT ()` → [`SNETPC_HS_CLOSE_CLIENT`](../../../symbols/e2.md#sym-e2b0d909ccdb788e283372d5b4720de5c0ed592e)


### SNETPC_GOTO — [L267–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L267-L275)

`SNETPC_GOTO () : dwActState(NULL), vCurPos(0,0,0), vTarPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L272) **assignment_expression** `nmg.dwSize = (DWORD) sizeof(SNETPC_GOTO)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L272) **cast_expression** `(DWORD) sizeof(SNETPC_GOTO)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L272) **sizeof_expression** `sizeof(SNETPC_GOTO)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L273) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_GOTO`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L274) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L274) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_GOTO_BRD — [L287–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L287-L297)

`SNETPC_GOTO_BRD () : dwActState(NULL), vCurPos(0,0,0), vTarPos(0,0,0), fDelay(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L294) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L294) **sizeof_expression** `sizeof(*this)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L295) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_GOTO_BRD`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L296) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L296) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_ACTSTATE — [L308–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L308-L314)

`SNETPC_ACTSTATE () : dwActState(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L311) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L311) **sizeof_expression** `sizeof(*this)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L312) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ACTSTATE`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L313) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L313) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_MOVESTATE — [L324–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L324-L330)

`SNETPC_MOVESTATE () : dwActState(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L327) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L327) **sizeof_expression** `sizeof(*this)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L328) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_MOVESTATE`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L329) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L329) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_MOVESTATE_BRD — [L339–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L339-L345)

`SNETPC_MOVESTATE_BRD () : dwActState(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L342) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L342) **sizeof_expression** `sizeof(*this)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L343) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_MOVESTATE_BRD`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L344) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L344) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_FLAGS_BRD — [L352–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L352-L358)

`SNETPC_UPDATE_FLAGS_BRD () : dwFLAGS(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L355) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L355) **sizeof_expression** `sizeof(*this)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L356) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_FLAGS`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L357) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L357) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_JUMP_POS_BRD — [L367–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L367-L375)

`SNETPC_JUMP_POS_BRD () : vPOS(0,0,0), bPassenger(false), vDir(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L372) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L372) **sizeof_expression** `sizeof(*this)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L373) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_JUMP_POS_BRD`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L374) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L374) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_ATTACK — [L388–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L388-L397)

`SNETPC_ATTACK () : emTarCrow(CROW_MOB), dwTarID(0), dwAniSel(0), dwFlags(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L394) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L394) **sizeof_expression** `sizeof(*this)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L395) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ATTACK`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L396) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L396) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_ATTACK_BRD — [L407–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L407-L415)

`SNETPC_ATTACK_BRD () : emTarCrow(CROW_MOB), dwTarID(0), dwAniSel(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L412) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L412) **sizeof_expression** `sizeof(*this)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L413) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ATTACK_BRD`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L414) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L414) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_ATTACK_CANCEL — [L423–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L423-L427)

`SNETPC_ATTACK_CANCEL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L425) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L425) **sizeof_expression** `sizeof(*this)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L426) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ATTACK_CANCEL`


### SNETPC_ATTACK_CANCEL_BRD — [L433–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L433-L437)

`SNETPC_ATTACK_CANCEL_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L435) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L435) **sizeof_expression** `sizeof(*this)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L436) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ATTACK_CANCEL_BRD`


### SNETPC_ATTACK_AVOID — [L448–455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L448-L455)

`SNETPC_ATTACK_AVOID () : emTarCrow(CROW_MOB), dwTarID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L452) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L452) **sizeof_expression** `sizeof(*this)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L453) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ATTACK_AVOID`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L454) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L454) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_ATTACK_AVOID_BRD — [L464–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L464-L471)

`SNETPC_ATTACK_AVOID_BRD () : emTarCrow(CROW_MOB), dwTarID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L468) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L468) **sizeof_expression** `sizeof(*this)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L469) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ATTACK_AVOID_BRD`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L470) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L470) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_ATTACK_DAMAGE — [L484–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L484-L493)

`SNETPC_ATTACK_DAMAGE () : emTarCrow(CROW_MOB), dwTarID(0), nDamage(0), dwDamageFlag( DAMAGE_TYPE_NONE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L490) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L490) **sizeof_expression** `sizeof(*this)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L491) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ATTACK_DAMAGE`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L492) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L492) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_DEFENSE_SKILL_ACTIVE — [L505–514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L505-L514)

`SNETPC_DEFENSE_SKILL_ACTIVE () : emTarCrow(CROW_MOB), dwTarID(0), sNativeID(NATIVEID_NULL()), wLevel(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L508) **call_expression** `NATIVEID_NULL()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L511) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L511) **sizeof_expression** `sizeof(*this)`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L512) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_DEFENSE_SKILL_ACTIVE`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L513) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L513) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_ATTACK_DAMAGE_BRD — [L526–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L526-L535)

`SNETPC_ATTACK_DAMAGE_BRD () : emTarCrow(CROW_MOB), dwTarID(0), nDamage(0), dwDamageFlag(DAMAGE_TYPE_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L532) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L532) **sizeof_expression** `sizeof(*this)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L533) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ATTACK_DAMAGE_BRD`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L534) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L534) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_POSITIONCHK_BRD — [L542–548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L542-L548)

`SNET_POSITIONCHK_BRD () : vPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L545) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L545) **sizeof_expression** `sizeof(*this)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L546) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_POSITIONCHK_BRD`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L547) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L547) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_ACTION_BRD — [L557–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L557-L564)

`SNET_ACTION_BRD () : emAction(GLAT_IDLE), dwFLAG(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L561) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L561) **sizeof_expression** `sizeof(*this)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L562) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ACTION_BRD`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L563) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L563) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_STATE — [L585–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L585-L593)

`SNETPC_UPDATE_STATE () : dwCharGaeaID( GAEAID_NULL ) , dwCharID( GAEAID_NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L589) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L589) **call_expression** `memset (szCharName, 0, sizeof(char) * CHAR_SZNAME)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L589) **sizeof_expression** `sizeof(char)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L590) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L590) **sizeof_expression** `sizeof(*this)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L591) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_STATE`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L592) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L592) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_STATE_BRD — [L601–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L601-L606)

`SNETPC_UPDATE_STATE_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L603) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L603) **sizeof_expression** `sizeof(*this)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L604) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_STATE_BRD`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L605) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L605) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_PASSIVE_BRD — [L613–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L613-L618)

`SNETPC_UPDATE_PASSIVE_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L615) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L615) **sizeof_expression** `sizeof(*this)`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L616) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_PASSIVE_BRD`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L617) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L617) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_EXP — [L627–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L627-L633)

`SNETPC_UPDATE_EXP() : lnNowExp(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L630) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L630) **sizeof_expression** `sizeof(*this)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L631) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_EXP`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L632) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L632) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_MONEY — [L642–648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L642-L648)

`SNETPC_UPDATE_MONEY () : lnMoney(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L645) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L645) **sizeof_expression** `sizeof(*this)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L646) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_MONEY`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L647) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L647) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_SP — [L657–663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L657-L663)

`SNETPC_UPDATE_SP () : wNowSP(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L660) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L660) **sizeof_expression** `sizeof(*this)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L661) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_SP`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L662) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L662) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_LP — [L672–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L672-L678)

`SNETPC_UPDATE_LP () : nLP(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L675) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L675) **sizeof_expression** `sizeof(*this)`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L676) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_LP`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L677) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L677) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_SKP — [L687–693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L687-L693)

`SNETPC_UPDATE_SKP () : dwSkillPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L690) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L690) **sizeof_expression** `sizeof(*this)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L691) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_SKP`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L692) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L692) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_BRIGHT — [L702–708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L702-L708)

`SNETPC_UPDATE_BRIGHT () : nBright(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L705) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L705) **sizeof_expression** `sizeof(*this)`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L706) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_BRIGHT`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L707) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L707) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_BRIGHT_BRD — [L716–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L716-L722)

`SNETPC_UPDATE_BRIGHT_BRD () : nBright(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L719) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L719) **sizeof_expression** `sizeof(*this)`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L720) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_BRIGHT_BRD`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L721) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L721) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_UPDATE_STATS — [L731–737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L731-L737)

`SNETPC_UPDATE_STATS () : wStatsPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L734) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L734) **sizeof_expression** `sizeof(*this)`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L735) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_STATS`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L736) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L736) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNET_PUSHPULL_BRD — [L754–769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L754-L769)

`SNET_PUSHPULL_BRD () : vMovePos(0,0,0) /*push pull skill logic, Juver, 2017/06/04 */ , fSpeed(0.0f) , bSkillMove(false) , bReverseDir(false) /*dash skill logic, Juver, 2017/06/17 */ , bSkillDash(false) , wActionAnim(AN_SUB_00_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L766) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L766) **sizeof_expression** `sizeof(*this)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L767) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PUSHPULL_BRD`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L768) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L768) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_LEVELUP — [L777–781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L777-L781)

`SNETPC_REQ_LEVELUP ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L779) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L779) **sizeof_expression** `sizeof(*this)`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L780) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_LEVELUP`


### SNETPC_REQ_LEVELUP_FB — [L793–802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L793-L802)

`SNETPC_REQ_LEVELUP_FB () : wLevel(0), wStatsPoint(0), dwSkillPoint(0), bInitNowLevel(TRUE), sMapID(NATIVEID_NULL())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L798) **call_expression** `NATIVEID_NULL()`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L800) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L800) **sizeof_expression** `sizeof(*this)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L801) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_LEVELUP_FB`


### SNETPC_REQ_LEVELUP_BRD — [L807–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L807-L811)

`SNETPC_REQ_LEVELUP_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L809) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L809) **sizeof_expression** `sizeof(*this)`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L810) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_LEVELUP_BRD`


### SNETPC_UPDATE_MONEYTYPE — [L819–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L819-L826)

`SNETPC_UPDATE_MONEYTYPE () : lnGold(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L823) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L823) **sizeof_expression** `sizeof(*this)`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L824) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_MONEYTYPE`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L825) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L825) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_STATSUP — [L834–839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L834-L839)

`SNETPC_REQ_STATSUP ()/* :*/ //emStats(EMPOW)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L837) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L837) **sizeof_expression** `sizeof(*this)`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L838) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_STATSUP`


### SNETPC_REQ_STATSUP_FB — [L848–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L848-L854)

`SNETPC_REQ_STATSUP_FB () : /*emStats(EMPOW),*/ wStatsPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L852) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L852) **sizeof_expression** `sizeof(*this)`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L853) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_STATSUP_FB`


### SNETPC_REQ_BUS — [L867–875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L867-L875)

`SNETPC_REQ_BUS () : wPosX(0), wPosY(0), dwNPC_ID(0), dwSTATION_ID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L873) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L873) **sizeof_expression** `sizeof(*this)`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L874) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_BUS`


### SNETPC_REQ_BUS_FB — [L884–889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L884-L889)

`SNETPC_REQ_BUS_FB () : emFB(EMBUS_TAKE_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L887) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L887) **sizeof_expression** `sizeof(*this)`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L888) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_BUS_FB`


### SNETPC_REQ_TAXI — [L904–914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L904-L914)

`SNETPC_REQ_TAXI () : wPosX(0), wPosY(0), dwSelectMap(0), dwSelectStop(0), dwGaeaID(0), vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L912) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L912) **sizeof_expression** `sizeof(*this)`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L913) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_TAXI`


### SNETPC_REQ_TAXI_NPCPOS — [L929–939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L929-L939)

`SNETPC_REQ_TAXI_NPCPOS () : wPosX(0), wPosY(0), dwSelectMap(0), dwSelectStop(0), dwGaeaID(0), vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L937) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L937) **sizeof_expression** `sizeof(*this)`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L938) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_TAXI_NPCPOS`


### SNETPC_REQ_TAXI_NPCPOS_FB — [L954–964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L954-L964)

`SNETPC_REQ_TAXI_NPCPOS_FB () : wPosX(0), wPosY(0), dwSelectMap(0), dwSelectStop(0), dwGaeaID(0), vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L962) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L962) **sizeof_expression** `sizeof(*this)`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L963) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_TAXI_NPCPOS_FB`


### SNETPC_REQ_TAXI_FB — [L973–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L973-L978)

`SNETPC_REQ_TAXI_FB () : emFB(EMTAXI_TAKE_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L976) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L976) **sizeof_expression** `sizeof(*this)`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L977) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_TAXI_FB`


### SNETPC_STORAGE_STATE — [L986–993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L986-L993)

`SNETPC_STORAGE_STATE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L988) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L988) **sizeof_expression** `sizeof(*this)`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L989) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_STORAGE_STATE`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L991) **binary_expression** `i<EMSTORAGE_CHANNEL_SPAN_SIZE`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L991) **for_statement** `for ( int i=0; i<EMSTORAGE_CHANNEL_SPAN_SIZE; ++i )`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L991) **init_declarator** `i=0`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L991) **update_expression** `++i`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L992) **assignment_expression** `bVALID[i] = false`


### SNETPC_PREMIUM_STATE — [L1001–1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1001-L1006)

`SNETPC_PREMIUM_STATE () : bPREMIUM(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1004) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1004) **sizeof_expression** `sizeof(*this)`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1005) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PREMIUM_STATE`


### SNETPC_REQ_FIRECRACKER — [L1014–1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1014-L1019)

`SNETPC_REQ_FIRECRACKER () : vPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1017) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1017) **sizeof_expression** `sizeof(*this)`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1018) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_FIRECRACKER`


### SNETPC_REQ_FIRECRACKER_FB — [L1027–1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1027-L1032)

`SNETPC_REQ_FIRECRACKER_FB () : emFB(EMREQ_FIRECRACKER_FB_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1030) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1030) **sizeof_expression** `sizeof(*this)`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1031) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_FIRECRACKER_FB`


### SNETPC_REQ_FIRECRACKER_BRD — [L1042–1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1042-L1048)

`SNETPC_REQ_FIRECRACKER_BRD () : vPOS(0,0,0), nidITEM(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1046) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1046) **sizeof_expression** `sizeof(*this)`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1047) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_FIRECRACKER_BRD`


### SNETPC_REQ_REVIVE — [L1055–1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1055-L1059)

`SNETPC_REQ_REVIVE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1057) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1057) **sizeof_expression** `sizeof(*this)`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1058) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REVIVE`


### SNETPC_REQ_REVIVE_FB — [L1068–1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1068-L1074)

`SNETPC_REQ_REVIVE_FB () : emFB(EMREQ_REVIVE_FB_FAIL) , bEventRevive(false) /*pvp tyranny, Juver, 2017/08/25 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1072) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1072) **sizeof_expression** `sizeof(*this)`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1073) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REVIVE_FB`


### SNETPC_REQ_GETEXP_RECOVERY — [L1082–1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1082-L1086)

`SNETPC_REQ_GETEXP_RECOVERY ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1084) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1084) **sizeof_expression** `sizeof(*this)`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1085) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_GETEXP_RECOVERY`


### SNETPC_REQ_GETEXP_RECOVERY_FB — [L1097–1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1097-L1104)

`SNETPC_REQ_GETEXP_RECOVERY_FB () : nDecExp ( 0 ) , nReExp ( 0 ) , nDecMoney ( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1102) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1102) **sizeof_expression** `sizeof(*this)`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1103) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_GETEXP_RECOVERY_FB`


### SNETPC_REQ_GETEXP_RECOVERY_NPC — [L1112–1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1112-L1117)

`SNETPC_REQ_GETEXP_RECOVERY_NPC () : dwNPCID( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1115) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1115) **sizeof_expression** `sizeof(*this)`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1116) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_GETEXP_RECOVERY_NPC`


### SNETPC_REQ_GETEXP_RECOVERY_NPC_FB — [L1128–1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1128-L1135)

`SNETPC_REQ_GETEXP_RECOVERY_NPC_FB () : nReExp ( 0 ) , nDecMoney ( 0 ) , dwNPCID( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1133) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1133) **sizeof_expression** `sizeof(*this)`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1134) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_GETEXP_RECOVERY_NPC_FB`


### SNETPC_REQ_RECOVERY — [L1142–1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1142-L1146)

`SNETPC_REQ_RECOVERY ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1144) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1144) **sizeof_expression** `sizeof(*this)`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1145) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_RECOVERY`


### SNETPC_REQ_RECOVERY_FB — [L1157–1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1157-L1163)

`SNETPC_REQ_RECOVERY_FB () : emFB(EMREQ_RECOVERY_FB_FAIL) , nReExp( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1161) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1161) **sizeof_expression** `sizeof(*this)`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1162) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_RECOVERY_FB`


### SNETPC_REQ_RECOVERY_NPC — [L1171–1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1171-L1176)

`SNETPC_REQ_RECOVERY_NPC () : dwNPCID ( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1174) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1174) **sizeof_expression** `sizeof(*this)`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1175) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_RECOVERY_NPC`


### SNETPC_REQ_RECOVERY_NPC_FB — [L1186–1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1186-L1192)

`SNETPC_REQ_RECOVERY_NPC_FB () : emFB(EMREQ_RECOVERY_NPC_FB_FAIL) , nReExp( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1190) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1190) **sizeof_expression** `sizeof(*this)`
- [L1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1191) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_RECOVERY_NPC_FB`


### SNETPC_PLAYERKILLING_ADD — [L1207–1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1207-L1217)

`SNETPC_PLAYERKILLING_ADD () : dwCharID(0) , wSchoolID(0) , bBAD(FALSE) , fTime(0) , bClubBattle(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1214) **assignment_expression** `nmg.dwSize = (DWORD) sizeof(SNETPC_PLAYERKILLING_ADD)`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1214) **cast_expression** `(DWORD) sizeof(SNETPC_PLAYERKILLING_ADD)`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1214) **sizeof_expression** `sizeof(SNETPC_PLAYERKILLING_ADD)`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1215) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PLAYERKILLING_ADD`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1216) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1216) **call_expression** `memset (szName, 0, sizeof(char) * CHAR_SZNAME)`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1216) **sizeof_expression** `sizeof(char)`


### SNETPC_PLAYERKILLING_DEL — [L1226–1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1226-L1231)

`SNETPC_PLAYERKILLING_DEL () : dwCharID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1229) **assignment_expression** `nmg.dwSize = (DWORD) sizeof(SNETPC_PLAYERKILLING_DEL)`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1229) **cast_expression** `(DWORD) sizeof(SNETPC_PLAYERKILLING_DEL)`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1229) **sizeof_expression** `sizeof(SNETPC_PLAYERKILLING_DEL)`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1230) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PLAYERKILLING_DEL`


### SNETPC_INVEN_HAIR_CHANGE — [L1241–1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1241-L1247)

`SNETPC_INVEN_HAIR_CHANGE () : wPosX(0) , wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1245) **assignment_expression** `nmg.dwSize = (DWORD) sizeof(SNETPC_INVEN_HAIR_CHANGE)`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1245) **cast_expression** `(DWORD) sizeof(SNETPC_INVEN_HAIR_CHANGE)`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1245) **sizeof_expression** `sizeof(SNETPC_INVEN_HAIR_CHANGE)`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1246) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_HAIR_CHANGE`


### SNETPC_INVEN_HAIR_CHANGE_FB — [L1257–1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1257-L1263)

`SNETPC_INVEN_HAIR_CHANGE_FB () : emFB(EMINVEN_HAIR_CHANGE_FB_FAIL), dwID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1261) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1261) **sizeof_expression** `sizeof(*this)`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1262) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_HAIR_CHANGE_FB`


### SNETPC_INVEN_HAIR_CHANGE_BRD — [L1270–1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1270-L1275)

`SNETPC_INVEN_HAIR_CHANGE_BRD () : dwID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1273) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1273) **sizeof_expression** `sizeof(*this)`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1274) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_HAIR_CHANGE_BRD`


### SNETPC_INVEN_HAIRSTYLE_CHANGE — [L1286–1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1286-L1293)

`SNETPC_INVEN_HAIRSTYLE_CHANGE () : wPosX(0) , wPosY(0) , wHairStyle(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1291) **assignment_expression** `nmg.dwSize = (DWORD) sizeof(*this)`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1291) **cast_expression** `(DWORD) sizeof(*this)`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1291) **sizeof_expression** `sizeof(*this)`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1292) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_HAIRSTYLE_CHANGE`


### SNETPC_INVEN_HAIRSTYLE_CHANGE_FB — [L1303–1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1303-L1309)

`SNETPC_INVEN_HAIRSTYLE_CHANGE_FB () : emFB(EMINVEN_HAIR_CHANGE_FB_FAIL), dwID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1307) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h#L1307) **sizeof_expression** `sizeof(*this)`
