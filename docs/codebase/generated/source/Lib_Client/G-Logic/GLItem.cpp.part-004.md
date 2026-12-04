# RanSource/Lib_Client/G-Logic/GLItem.cpp — part 4

[Back to file index](GLItem.cpp.md)

- [L2633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2633) **cast_expression** `(int) GETOptVALUE(EMR_OPT_MP)`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2635) **return_statement** `return nMP;`


### SITEMCUSTOM::GETADDSP — [L2638–2657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2638-L2657)

`int SITEMCUSTOM::GETADDSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2640) **call_expression** `GLItemMan::GetInstance()`
- [L2640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2640) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2640) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2641) **if_statement** `if ( !pITEM )`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2641) **return_statement** `return 0;`
- [L2641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2641) **unary_expression** `!pITEM`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2642) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2644) **init_declarator** `nSP(0)`
- [L2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2646) **binary_expression** `addon<ITEM::SSUIT::ADDON_SIZE`
- [L2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2646) **for_statement** `for ( DWORD addon=0; addon<ITEM::SSUIT::ADDON_SIZE; ++addon )`
- [L2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2646) **init_declarator** `addon=0`
- [L2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2646) **update_expression** `++addon`
- [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2648) **binary_expression** `sSUIT.sADDON[addon].emTYPE==EMADD_SP`
- [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2648) **if_statement** `if ( sSUIT.sADDON[addon].emTYPE==EMADD_SP )`
- [L2650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2650) **assignment_expression** `nSP += sSUIT.sADDON[addon].nVALUE`
- [L2654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2654) **assignment_expression** `nSP += (int) GETOptVALUE(EMR_OPT_SP)`
- [L2654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2654) **call_expression** `GETOptVALUE(EMR_OPT_SP)`
- [L2654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2654) **cast_expression** `(int) GETOptVALUE(EMR_OPT_SP)`
- [L2656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2656) **return_statement** `return nSP;`


### SITEMCUSTOM::GETADDPA — [L2659–2668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2659-L2668)

`int SITEMCUSTOM::GETADDPA () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2661) **call_expression** `GLItemMan::GetInstance()`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2661) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2661) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2662) **if_statement** `if ( !pITEM )`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2662) **return_statement** `return 0;`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2662) **unary_expression** `!pITEM`
- [L2664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2664) **init_declarator** `nMelee = 0`
- [L2665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2665) **call_expression** `GETOptVALUE(EMR_OPT_MELEE)`
- [L2665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2665) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_MELEE)`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2666) **assignment_expression** `nMelee += int(fVALUE)`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2666) **binary_expression** `fVALUE!=0.0f`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2666) **call_expression** `int(fVALUE)`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2666) **if_statement** `if ( fVALUE!=0.0f )`
- [L2667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2667) **return_statement** `return nMelee;`


### SITEMCUSTOM::GETADDMA — [L2671–2704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2671-L2704)

`int SITEMCUSTOM::GETADDMA () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2673) **call_expression** `GLItemMan::GetInstance()`
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2673) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2673) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2674) **if_statement** `if ( !pITEM )`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2674) **return_statement** `return 0;`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2674) **unary_expression** `!pITEM`
- [L2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2675) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2677) **init_declarator** `wMaDAMAGE(0)`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2679) **binary_expression** `i<ITEM::SSUIT::ADDON_SIZE`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2679) **for_statement** `for ( int i=0; i<ITEM::SSUIT::ADDON_SIZE; ++i )`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2679) **init_declarator** `i=0`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2679) **update_expression** `++i`
- [L2681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2681) **init_declarator** `&sADDON = sSUIT.sADDON[i]`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2682) **binary_expression** `sADDON.emTYPE==EMADD_MA`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2682) **if_statement** `if ( sADDON.emTYPE==EMADD_MA )`
- [L2684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2684) **assignment_expression** `wMaDAMAGE += sADDON.nVALUE`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2688) **call_expression** `GETOptVALUE(EMR_OPT_DAMAGE)`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2688) **init_declarator** `fRATE = GETOptVALUE(EMR_OPT_DAMAGE)`
- [L2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2689) **call_expression** `GETOptVALUE(EMR_OPT_ATTACK_VOL)`
- [L2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2689) **init_declarator** `fRATE2 = GETOptVALUE(EMR_OPT_ATTACK_VOL)`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2690) **call_expression** `GETOptVALUE(EMR_OPT_ENERGY)`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2690) **init_declarator** `fRATE3 = GETOptVALUE(EMR_OPT_ENERGY)`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2691) **binary_expression** `fRATE!=0`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2691) **if_statement** `if ( fRATE!=0 )`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2693) **assignment_expression** `wMaDAMAGE = INT( ( wMaDAMAGE + fRATE2 )*(100.0f+fRATE)*0.01f)`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2693) **binary_expression** `( wMaDAMAGE + fRATE2 )*(100.0f+fRATE)`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2693) **binary_expression** `( wMaDAMAGE + fRATE2 )*(100.0f+fRATE)*0.01f`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2693) **binary_expression** `100.0f+fRATE`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2693) **binary_expression** `fRATE2!=0`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2693) **binary_expression** `wMaDAMAGE + fRATE2`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2693) **call_expression** `INT( ( wMaDAMAGE + fRATE2 )*(100.0f+fRATE)*0.01f)`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2693) **if_statement** `if ( fRATE2!=0 )`
- [L2694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2694) **assignment_expression** `wMaDAMAGE = INT(wMaDAMAGE*(100.0f+fRATE)*0.01f)`
- [L2694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2694) **binary_expression** `100.0f+fRATE`
- [L2694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2694) **binary_expression** `wMaDAMAGE*(100.0f+fRATE)`
- [L2694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2694) **binary_expression** `wMaDAMAGE*(100.0f+fRATE)*0.01f`
- [L2694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2694) **call_expression** `INT(wMaDAMAGE*(100.0f+fRATE)*0.01f)`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2698) **assignment_expression** `wMaDAMAGE += INT (fRATE2)`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2698) **binary_expression** `fRATE2!=0`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2698) **call_expression** `INT (fRATE2)`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2698) **if_statement** `if ( fRATE2!=0 )`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2701) **assignment_expression** `wMaDAMAGE += INT (fRATE3)`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2701) **binary_expression** `fRATE3!=0`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2701) **call_expression** `INT (fRATE3)`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2701) **if_statement** `if ( fRATE3!=0 )`
- [L2703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2703) **return_statement** `return wMaDAMAGE;`


### SITEMCUSTOM::GETADDSA — [L2706–2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2706-L2715)

`int SITEMCUSTOM::GETADDSA () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2708) **call_expression** `GLItemMan::GetInstance()`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2708) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2708) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2709) **if_statement** `if ( !pITEM )`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2709) **return_statement** `return 0;`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2709) **unary_expression** `!pITEM`
- [L2711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2711) **init_declarator** `nMessile = 0`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2712) **call_expression** `GETOptVALUE(EMR_OPT_SHOOTING)`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2712) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_SHOOTING)`
- [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2713) **assignment_expression** `nMessile += int(fVALUE)`
- [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2713) **binary_expression** `fVALUE!=0.0f`
- [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2713) **call_expression** `int(fVALUE)`
- [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2713) **if_statement** `if ( fVALUE!=0.0f )`
- [L2714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2714) **return_statement** `return nMessile;`


### SITEMCUSTOM::GETADDENERGY — [L2718–2727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2718-L2727)

`int SITEMCUSTOM::GETADDENERGY() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2720) **call_expression** `GLItemMan::GetInstance()`
- [L2720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2720) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2720) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2721) **if_statement** `if ( !pITEM )`
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2721) **return_statement** `return 0;`
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2721) **unary_expression** `!pITEM`
- [L2723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2723) **init_declarator** `nEnergy = 0`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2724) **call_expression** `GETOptVALUE(EMR_OPT_ENERGY)`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2724) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_ENERGY)`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2725) **assignment_expression** `nEnergy += int(fVALUE)`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2725) **binary_expression** `fVALUE!=0.0f`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2725) **call_expression** `int(fVALUE)`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2725) **if_statement** `if ( fVALUE!=0.0f )`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2726) **return_statement** `return nEnergy;`


### SITEMCUSTOM::GETINCHP — [L2729–2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2729-L2746)

`float SITEMCUSTOM::GETINCHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2731) **call_expression** `GLItemMan::GetInstance()`
- [L2731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2731) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2731) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2732) **if_statement** `if ( !pITEM )`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2732) **return_statement** `return 0;`
- [L2732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2732) **unary_expression** `!pITEM`
- [L2733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2733) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2735) **init_declarator** `fINC(0)`
- [L2738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2738) **binary_expression** `sSUIT.sVARIATE.emTYPE==EMVAR_HP`
- [L2738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2738) **if_statement** `if ( sSUIT.sVARIATE.emTYPE==EMVAR_HP )`
- [L2740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2740) **assignment_expression** `fINC += sSUIT.sVARIATE.fVariate`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2743) **assignment_expression** `fINC += GETOptVALUE(EMR_OPT_HP_INC)`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2743) **call_expression** `GETOptVALUE(EMR_OPT_HP_INC)`
- [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2745) **return_statement** `return fINC;`


### SITEMCUSTOM::GETINCMP — [L2748–2765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2748-L2765)

`float SITEMCUSTOM::GETINCMP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2750) **call_expression** `GLItemMan::GetInstance()`
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2750) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2750) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2751) **if_statement** `if ( !pITEM )`
- [L2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2751) **return_statement** `return 0;`
- [L2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2751) **unary_expression** `!pITEM`
- [L2752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2752) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2754) **init_declarator** `fINC(0)`
- [L2757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2757) **binary_expression** `sSUIT.sVARIATE.emTYPE==EMVAR_MP`
- [L2757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2757) **if_statement** `if ( sSUIT.sVARIATE.emTYPE==EMVAR_MP )`
- [L2759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2759) **assignment_expression** `fINC += sSUIT.sVARIATE.fVariate`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2762) **assignment_expression** `fINC += GETOptVALUE(EMR_OPT_MP_INC)`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2762) **call_expression** `GETOptVALUE(EMR_OPT_MP_INC)`
- [L2764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2764) **return_statement** `return fINC;`


### SITEMCUSTOM::GETINCSP — [L2767–2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2767-L2784)

`float SITEMCUSTOM::GETINCSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2769) **call_expression** `GLItemMan::GetInstance()`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2769) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2769) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2770) **if_statement** `if ( !pITEM )`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2770) **return_statement** `return 0;`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2770) **unary_expression** `!pITEM`
- [L2771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2771) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2773) **init_declarator** `fINC(0)`
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2776) **binary_expression** `sSUIT.sVARIATE.emTYPE==EMVAR_SP`
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2776) **if_statement** `if ( sSUIT.sVARIATE.emTYPE==EMVAR_SP )`
- [L2778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2778) **assignment_expression** `fINC += sSUIT.sVARIATE.fVariate`
- [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2781) **assignment_expression** `fINC += GETOptVALUE(EMR_OPT_SP_INC)`
- [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2781) **call_expression** `GETOptVALUE(EMR_OPT_SP_INC)`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2783) **return_statement** `return fINC;`


### SITEMCUSTOM::GETINCAP — [L2786–2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2786-L2803)

`float SITEMCUSTOM::GETINCAP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2788) **call_expression** `GLItemMan::GetInstance()`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2788) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2788) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2789) **if_statement** `if ( !pITEM )`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2789) **return_statement** `return 0;`
- [L2789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2789) **unary_expression** `!pITEM`
- [L2790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2790) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2792) **init_declarator** `fINC(0)`
- [L2795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2795) **binary_expression** `sSUIT.sVARIATE.emTYPE==EMVAR_AP`
- [L2795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2795) **if_statement** `if ( sSUIT.sVARIATE.emTYPE==EMVAR_AP )`
- [L2797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2797) **assignment_expression** `fINC += sSUIT.sVARIATE.fVariate`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2800) **assignment_expression** `fINC += GETOptVALUE(EMR_OPT_HMS_INC)`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2800) **call_expression** `GETOptVALUE(EMR_OPT_HMS_INC)`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2802) **return_statement** `return fINC;`


### SITEMCUSTOM::GETRESIST_FIRE — [L2805–2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2805-L2820)

`WORD SITEMCUSTOM::GETRESIST_FIRE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2807) **call_expression** `GLItemMan::GetInstance()`
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2807) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2807) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2808) **if_statement** `if ( !pITEM )`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2808) **return_statement** `return 0;`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2808) **unary_expression** `!pITEM`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2809) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2811) **init_declarator** `nRESIST = sSUIT.sResist.nFire`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2813) **call_expression** `GETOptVALUE(EMR_OPT_RESIST)`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2813) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_RESIST)`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2814) **binary_expression** `fVALUE!=0.0f`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2814) **if_statement** `if ( fVALUE!=0.0f )`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2816) **assignment_expression** `nRESIST = int(nRESIST+fVALUE)`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2816) **binary_expression** `nRESIST+fVALUE`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2816) **call_expression** `int(nRESIST+fVALUE)`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2819) **binary_expression** `nRESIST + GETGRADE_RESIST_FIRE()`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2819) **call_expression** `GETGRADE_RESIST_FIRE()`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2819) **return_statement** `return nRESIST + GETGRADE_RESIST_FIRE();`


### SITEMCUSTOM::GETRESIST_ICE — [L2822–2837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2822-L2837)

`WORD SITEMCUSTOM::GETRESIST_ICE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2824) **call_expression** `GLItemMan::GetInstance()`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2824) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2824) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2825) **if_statement** `if ( !pITEM )`
- [L2825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2825) **return_statement** `return 0;`
- [L2825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2825) **unary_expression** `!pITEM`
- [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2826) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2828) **init_declarator** `nRESIST = sSUIT.sResist.nIce`
- [L2830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2830) **call_expression** `GETOptVALUE(EMR_OPT_RESIST)`
- [L2830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2830) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_RESIST)`
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2831) **binary_expression** `fVALUE!=0.0f`
- [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2831) **if_statement** `if ( fVALUE!=0.0f )`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2833) **assignment_expression** `nRESIST = int(nRESIST+fVALUE)`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2833) **binary_expression** `nRESIST+fVALUE`
- [L2833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2833) **call_expression** `int(nRESIST+fVALUE)`
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2836) **binary_expression** `nRESIST + GETGRADE_RESIST_ICE()`
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2836) **call_expression** `GETGRADE_RESIST_ICE()`
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2836) **return_statement** `return nRESIST + GETGRADE_RESIST_ICE();`


### SITEMCUSTOM::GETRESIST_ELEC — [L2839–2854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2839-L2854)

`WORD SITEMCUSTOM::GETRESIST_ELEC () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2841) **call_expression** `GLItemMan::GetInstance()`
- [L2841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2841) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2841) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2842) **if_statement** `if ( !pITEM )`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2842) **return_statement** `return 0;`
- [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2842) **unary_expression** `!pITEM`
- [L2843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2843) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2845) **init_declarator** `nRESIST = sSUIT.sResist.nElectric`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2847) **call_expression** `GETOptVALUE(EMR_OPT_RESIST)`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2847) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_RESIST)`
- [L2848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2848) **binary_expression** `fVALUE!=0.0f`
- [L2848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2848) **if_statement** `if ( fVALUE!=0.0f )`
- [L2850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2850) **assignment_expression** `nRESIST = int(nRESIST+fVALUE)`
- [L2850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2850) **binary_expression** `nRESIST+fVALUE`
- [L2850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2850) **call_expression** `int(nRESIST+fVALUE)`
- [L2853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2853) **binary_expression** `nRESIST + GETGRADE_RESIST_ELEC()`
- [L2853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2853) **call_expression** `GETGRADE_RESIST_ELEC()`
- [L2853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2853) **return_statement** `return nRESIST + GETGRADE_RESIST_ELEC();`


### SITEMCUSTOM::GETRESIST_POISON — [L2856–2871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2856-L2871)

`WORD SITEMCUSTOM::GETRESIST_POISON () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2858) **call_expression** `GLItemMan::GetInstance()`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2858) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2858) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2859) **if_statement** `if ( !pITEM )`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2859) **return_statement** `return 0;`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2859) **unary_expression** `!pITEM`
- [L2860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2860) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2862) **init_declarator** `nRESIST = sSUIT.sResist.nPoison`
- [L2864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2864) **call_expression** `GETOptVALUE(EMR_OPT_RESIST)`
- [L2864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2864) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_RESIST)`
- [L2865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2865) **binary_expression** `fVALUE!=0.0f`
- [L2865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2865) **if_statement** `if ( fVALUE!=0.0f )`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2867) **assignment_expression** `nRESIST = int(nRESIST+fVALUE)`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2867) **binary_expression** `nRESIST+fVALUE`
- [L2867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2867) **call_expression** `int(nRESIST+fVALUE)`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2870) **binary_expression** `nRESIST + GETGRADE_RESIST_POISON()`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2870) **call_expression** `GETGRADE_RESIST_POISON()`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2870) **return_statement** `return nRESIST + GETGRADE_RESIST_POISON();`


### SITEMCUSTOM::GETRESIST_SPIRIT — [L2873–2888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2873-L2888)

`WORD SITEMCUSTOM::GETRESIST_SPIRIT () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2875) **call_expression** `GLItemMan::GetInstance()`
- [L2875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2875) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2875) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2876) **if_statement** `if ( !pITEM )`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2876) **return_statement** `return 0;`
- [L2876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2876) **unary_expression** `!pITEM`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2877) **init_declarator** `&sSUIT = pITEM->sSuitOp`
- [L2879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2879) **init_declarator** `nRESIST = sSUIT.sResist.nSpirit`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2881) **call_expression** `GETOptVALUE(EMR_OPT_RESIST)`
- [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2881) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_RESIST)`
- [L2882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2882) **binary_expression** `fVALUE!=0.0f`
- [L2882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2882) **if_statement** `if ( fVALUE!=0.0f )`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2884) **assignment_expression** `nRESIST = int(nRESIST+fVALUE)`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2884) **binary_expression** `nRESIST+fVALUE`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2884) **call_expression** `int(nRESIST+fVALUE)`
- [L2887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2887) **binary_expression** `nRESIST + GETGRADE_RESIST_SPIRIT()`
- [L2887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2887) **call_expression** `GETGRADE_RESIST_SPIRIT()`
- [L2887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2887) **return_statement** `return nRESIST + GETGRADE_RESIST_SPIRIT();`


### SITEMCUSTOM::GET_STAT_POW — [L2890–2899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2890-L2899)

`WORD SITEMCUSTOM::GET_STAT_POW() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2892) **call_expression** `GLItemMan::GetInstance()`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2892) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2892) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2893) **if_statement** `if ( !pITEM )`
- [L2893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2893) **return_statement** `return 0;`
- [L2893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2893) **unary_expression** `!pITEM`
- [L2895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2895) **init_declarator** `wPow = 0`
- [L2896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2896) **call_expression** `GETOptVALUE(EMR_OPT_POWER)`
- [L2896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2896) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_POWER)`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2897) **assignment_expression** `wPow += WORD(fVALUE)`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2897) **binary_expression** `fVALUE!=0.0f`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2897) **call_expression** `WORD(fVALUE)`
- [L2897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2897) **if_statement** `if ( fVALUE!=0.0f )`
- [L2898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2898) **return_statement** `return wPow;`


### SITEMCUSTOM::GET_STAT_VIT — [L2902–2911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2902-L2911)

`WORD SITEMCUSTOM::GET_STAT_VIT() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2904) **call_expression** `GLItemMan::GetInstance()`
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2904) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2904) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2905) **if_statement** `if ( !pITEM )`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2905) **return_statement** `return 0;`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2905) **unary_expression** `!pITEM`
- [L2907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2907) **init_declarator** `wVit = 0`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2908) **call_expression** `GETOptVALUE(EMR_OPT_VITALITY)`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2908) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_VITALITY)`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2909) **assignment_expression** `wVit += WORD(fVALUE)`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2909) **binary_expression** `fVALUE!=0.0f`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2909) **call_expression** `WORD(fVALUE)`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2909) **if_statement** `if ( fVALUE!=0.0f )`
- [L2910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2910) **return_statement** `return wVit;`


### SITEMCUSTOM::GET_STAT_INT — [L2914–2923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2914-L2923)

`WORD SITEMCUSTOM::GET_STAT_INT() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2916) **call_expression** `GLItemMan::GetInstance()`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2916) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2916) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2917) **if_statement** `if ( !pITEM )`
- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2917) **return_statement** `return 0;`
- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2917) **unary_expression** `!pITEM`
- [L2919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2919) **init_declarator** `wInt = 0`
- [L2920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2920) **call_expression** `GETOptVALUE(EMR_OPT_SPIRIT)`
- [L2920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2920) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_SPIRIT)`
- [L2921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2921) **assignment_expression** `wInt += WORD(fVALUE)`
- [L2921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2921) **binary_expression** `fVALUE!=0.0f`
- [L2921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2921) **call_expression** `WORD(fVALUE)`
- [L2921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2921) **if_statement** `if ( fVALUE!=0.0f )`
- [L2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2922) **return_statement** `return wInt;`


### SITEMCUSTOM::GET_STAT_DEX — [L2926–2935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2926-L2935)

`WORD SITEMCUSTOM::GET_STAT_DEX() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2928) **call_expression** `GLItemMan::GetInstance()`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2928) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2928) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2929) **if_statement** `if ( !pITEM )`
- [L2929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2929) **return_statement** `return 0;`
- [L2929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2929) **unary_expression** `!pITEM`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2931) **init_declarator** `wDex = 0`
- [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2932) **call_expression** `GETOptVALUE(EMR_OPT_DEXTERITY)`
- [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2932) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_DEXTERITY)`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2933) **assignment_expression** `wDex += WORD(fVALUE)`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2933) **binary_expression** `fVALUE!=0.0f`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2933) **call_expression** `WORD(fVALUE)`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2933) **if_statement** `if ( fVALUE!=0.0f )`
- [L2934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2934) **return_statement** `return wDex;`


### SITEMCUSTOM::GET_STAT_STM — [L2938–2947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2938-L2947)

`WORD SITEMCUSTOM::GET_STAT_STM() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2940) **call_expression** `GLItemMan::GetInstance()`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2940) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2940) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2941) **if_statement** `if ( !pITEM )`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2941) **return_statement** `return 0;`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2941) **unary_expression** `!pITEM`
- [L2943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2943) **init_declarator** `wStm = 0`
- [L2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2944) **call_expression** `GETOptVALUE(EMR_OPT_STAMINA)`
- [L2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2944) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_STAMINA)`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2945) **assignment_expression** `wStm += WORD(fVALUE)`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2945) **binary_expression** `fVALUE!=0.0f`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2945) **call_expression** `WORD(fVALUE)`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2945) **if_statement** `if ( fVALUE!=0.0f )`
- [L2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2946) **return_statement** `return wStm;`


### SITEMCUSTOM::GET_HP_POTION — [L2950–2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2950-L2959)

`int SITEMCUSTOM::GET_HP_POTION() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2952) **call_expression** `GLItemMan::GetInstance()`
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2952) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2952) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2953) **if_statement** `if ( !pITEM )`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2953) **return_statement** `return 0;`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2953) **unary_expression** `!pITEM`
- [L2955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2955) **init_declarator** `nHpPotion = 0`
- [L2956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2956) **call_expression** `GETOptVALUE(EMR_OPT_HP_REC)`
- [L2956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2956) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_HP_REC)`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2957) **assignment_expression** `nHpPotion += int(fVALUE)`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2957) **binary_expression** `fVALUE!=0.0f`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2957) **call_expression** `int(fVALUE)`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2957) **if_statement** `if ( fVALUE!=0.0f )`
- [L2958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2958) **return_statement** `return nHpPotion;`


### SITEMCUSTOM::GET_MP_POTION — [L2962–2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2962-L2971)

`int SITEMCUSTOM::GET_MP_POTION() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2964) **call_expression** `GLItemMan::GetInstance()`
- [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2964) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2964) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2965) **if_statement** `if ( !pITEM )`
- [L2965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2965) **return_statement** `return 0;`
- [L2965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2965) **unary_expression** `!pITEM`
- [L2967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2967) **init_declarator** `nMpPotion = 0`
- [L2968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2968) **call_expression** `GETOptVALUE(EMR_OPT_MP_REC)`
- [L2968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2968) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_MP_REC)`
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2969) **assignment_expression** `nMpPotion += int(fVALUE)`
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2969) **binary_expression** `fVALUE!=0.0f`
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2969) **call_expression** `int(fVALUE)`
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2969) **if_statement** `if ( fVALUE!=0.0f )`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2970) **return_statement** `return nMpPotion;`


### SITEMCUSTOM::GET_SP_POTION — [L2974–2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2974-L2983)

`int SITEMCUSTOM::GET_SP_POTION() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2976) **call_expression** `GLItemMan::GetInstance()`
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2976) **call_expression** `GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2976) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem(sNativeID)`
- [L2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2977) **if_statement** `if ( !pITEM )`
- [L2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2977) **return_statement** `return 0;`
- [L2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2977) **unary_expression** `!pITEM`
- [L2979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2979) **init_declarator** `nSpPotion = 0.0f`
- [L2980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2980) **call_expression** `GETOptVALUE(EMR_OPT_SP_REC)`
- [L2980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2980) **init_declarator** `fVALUE = GETOptVALUE(EMR_OPT_SP_REC)`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2981) **assignment_expression** `nSpPotion += int(fVALUE)`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2981) **binary_expression** `fVALUE!=0.0f`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2981) **call_expression** `int(fVALUE)`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2981) **if_statement** `if ( fVALUE!=0.0f )`
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2982) **return_statement** `return nSpPotion;`


### SITEM_LOBY::SITEM_LOBY — [L2986–3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L2986-L3020)

`SITEM_LOBY::SITEM_LOBY () : sNativeID(false) , nidDISGUISE(false) , lnGenNum(0) , wTurnNum(1) , cGenType(EMGEN_DEFAULT) , cChnID(0) , cFieldID(0) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , cOptTYPE1(0) // 공격력 , cOptTYPE2(0) // 기저항 , cOptTYPE3(0) , cOptTYPE4(0) , nOptVALUE1(0) // 공격력 % , nOptVALUE2(0) // 기저항 % , nOptVALUE3(0) , nOptVALUE4(0) /*item color, Juver, 2018/01/04 */ , wColor1(ITEMCOLOR_WHITE) , wColor2(ITEMCOLOR_WHITE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### SITEM_LOBY::SITEM_LOBY — [L3022–3055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3022-L3055)

`SITEM_LOBY::SITEM_LOBY ( SNATIVEID sNID ) : sNativeID(sNID) , nidDISGUISE(false) , lnGenNum(0) , wTurnNum(1) , cGenType(EMGEN_DEFAULT) , cChnID(0) , cFieldID(0) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , cOptTYPE1(0) // 공격력 , cOptTYPE2(0) // 기저항 , cOptTYPE3(0) , cOptTYPE4(0) , nOptVALUE1(0) // 공격력 % , nOptVALUE2(0) // 기저항 % , nOptVALUE3(0) , nOptVALUE4(0) /*item color, Juver, 2018/01/04 */ , wColor1(ITEMCOLOR_WHITE) , wColor2(ITEMCOLOR_WHITE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### SITEM_LOBY::operator == — [L3057–3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3057-L3060)

`bool SITEM_LOBY::operator == ( const SITEM_LOBY &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3059) **call_expression** `memcmp(this,&value,sizeof(SITEM_LOBY))`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3059) **return_statement** `return !memcmp(this,&value,sizeof(SITEM_LOBY));`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3059) **sizeof_expression** `sizeof(SITEM_LOBY)`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3059) **unary_expression** `!memcmp(this,&value,sizeof(SITEM_LOBY))`


### SITEM_LOBY::operator != — [L3062–3065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3062-L3065)

`bool SITEM_LOBY::operator != ( const SITEM_LOBY &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3064) **binary_expression** `0!=memcmp(this,&value,sizeof(SITEM_LOBY))`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3064) **call_expression** `memcmp(this,&value,sizeof(SITEM_LOBY))`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3064) **return_statement** `return 0!=memcmp(this,&value,sizeof(SITEM_LOBY));`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3064) **sizeof_expression** `sizeof(SITEM_LOBY)`


### SITEM_LOBY::Assign — [L3067–3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3067-L3101)

`void SITEM_LOBY::Assign ( const SITEMCUSTOM &sItemCustom )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3069) **assignment_expression** `sNativeID = sItemCustom.sNativeID`
- [L3070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3070) **assignment_expression** `nidDISGUISE = sItemCustom.nidDISGUISE`
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3072) **assignment_expression** `lnGenNum = sItemCustom.lnGenNum`
- [L3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3073) **assignment_expression** `wTurnNum = sItemCustom.wTurnNum`
- [L3074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3074) **assignment_expression** `cGenType = sItemCustom.cGenType`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3075) **assignment_expression** `cChnID = sItemCustom.cChnID`
- [L3077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3077) **assignment_expression** `cFieldID = sItemCustom.cFieldID`
- [L3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3079) **assignment_expression** `cDAMAGE = sItemCustom.cDAMAGE`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3080) **assignment_expression** `cDEFENSE = sItemCustom.cDEFENSE`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3081) **assignment_expression** `cRESIST_FIRE = sItemCustom.cRESIST_FIRE`
- [L3082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3082) **assignment_expression** `cRESIST_ICE = sItemCustom.cRESIST_ICE`
- [L3083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3083) **assignment_expression** `cRESIST_ELEC = sItemCustom.cRESIST_ELEC`
- [L3084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3084) **assignment_expression** `cRESIST_POISON = sItemCustom.cRESIST_POISON`
- [L3085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3085) **assignment_expression** `cRESIST_SPIRIT = sItemCustom.cRESIST_SPIRIT`
- [L3087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3087) **assignment_expression** `cOptTYPE1 = sItemCustom.cOptTYPE1`
- [L3088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3088) **assignment_expression** `cOptTYPE2 = sItemCustom.cOptTYPE2`
- [L3089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3089) **assignment_expression** `cOptTYPE3 = sItemCustom.cOptTYPE3`
- [L3090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3090) **assignment_expression** `cOptTYPE4 = sItemCustom.cOptTYPE4`
- [L3092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3092) **assignment_expression** `nOptVALUE1 = sItemCustom.nOptVALUE1`
- [L3093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3093) **assignment_expression** `nOptVALUE2 = sItemCustom.nOptVALUE2`
- [L3094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3094) **assignment_expression** `nOptVALUE3 = sItemCustom.nOptVALUE3`
- [L3095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3095) **assignment_expression** `nOptVALUE4 = sItemCustom.nOptVALUE4`
- [L3098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3098) **assignment_expression** `wColor1 = sItemCustom.wColor1`
- [L3099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3099) **assignment_expression** `wColor2 = sItemCustom.wColor2`


### SITEMCLIENT::GETGRADE_EFFECT — [L3103–3116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3103-L3116)

`BYTE SITEMCLIENT::GETGRADE_EFFECT () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3105) **call_expression** `GETGRADE()`
- [L3105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3105) **init_declarator** `cGRADE = GETGRADE()`
- [L3107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3107) **binary_expression** `cGRADE==0`
- [L3107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3107) **if_statement** `if ( cGRADE==0 )`
- [L3107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3107) **return_statement** `return 0;`
- [L3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3110) **binary_expression** `cGRADE <= 9`
- [L3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3110) **if_statement** `if( cGRADE <= 9 )`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3112) **assignment_expression** `cGRADE = 1 + (cGRADE-1)/2`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3112) **binary_expression** `(cGRADE-1)/2`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3112) **binary_expression** `1 + (cGRADE-1)/2`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3112) **binary_expression** `cGRADE-1`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3112) **return_statement** `return cGRADE = 1 + (cGRADE-1)/2;`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3115) **assignment_expression** `cGRADE = cGRADE - 4`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3115) **binary_expression** `cGRADE - 4`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3115) **return_statement** `return cGRADE = cGRADE - 4;`


### SETPUTONITEMS_BYBUF — [L3118–3257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3118-L3257)

`BOOL SETPUTONITEMS_BYBUF ( SITEMCUSTOM *pPutOnItems, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3120) **call_expression** `ByteStream.IsEmpty()`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3120) **if_statement** `if ( ByteStream.IsEmpty() )`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3120) **return_statement** `return TRUE;`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3126) **binary_expression** `ByteStream >> dwVersion`
- [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3127) **binary_expression** `ByteStream >> dwSize`
- [L3128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3128) **binary_expression** `ByteStream >> dwNum`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3131) **binary_expression** `i<dwNum`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3131) **for_statement** `for ( DWORD i=0; i<dwNum; i++ )`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3131) **init_declarator** `i=0`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3131) **update_expression** `i++`
- [L3133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3133) **binary_expression** `i>=SLOT_TSIZE`
- [L3133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3133) **break_statement** `break;`
- [L3133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3133) **if_statement** `if ( i>=SLOT_TSIZE )`
- [L3137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3137) **binary_expression** `dwVersion==0x0100`
- [L3137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3137) **if_statement** `if ( dwVersion==0x0100 )`
- [L3140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3140) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3140) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3140) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3141) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3141) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3141) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3143) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3145) **binary_expression** `dwVersion==0x0101`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3145) **if_statement** `if ( dwVersion==0x0101 )`
- [L3148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3148) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3148) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3148) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3149) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3149) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3149) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3151) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3153) **binary_expression** `dwVersion==0x0102`
- [L3153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3153) **if_statement** `if ( dwVersion==0x0102 )`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3156) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3156) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3156) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3157) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3157) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3157) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3159) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3161) **binary_expression** `dwVersion==0x0103`
- [L3161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3161) **if_statement** `if ( dwVersion==0x0103 )`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3164) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3164) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3164) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3165) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3165) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3165) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3167) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3169) **binary_expression** `dwVersion==0x0104`
- [L3169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3169) **if_statement** `if ( dwVersion==0x0104 )`
- [L3172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3172) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3172) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3172) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3173) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3173) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3173) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3175) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3177) **binary_expression** `dwVersion==0x0105`
- [L3177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3177) **if_statement** `if ( dwVersion==0x0105 )`
- [L3180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3180) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3180) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3180) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3181) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3181) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3181) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3183) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3185) **binary_expression** `dwVersion==0x0106`
- [L3185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3185) **if_statement** `if ( dwVersion==0x0106 )`
- [L3188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3188) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3188) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3188) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3189) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3189) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3189) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3191) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3193) **binary_expression** `dwVersion==0x0107`
- [L3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3193) **if_statement** `if ( dwVersion==0x0107 )`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3196) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3196) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3196) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3197) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3197) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3197) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3199) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3201) **binary_expression** `dwVersion==0x0108`
- [L3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3201) **if_statement** `if ( dwVersion==0x0108 )`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3204) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3204) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3204) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3205) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3205) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3205) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3207) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3209) **binary_expression** `dwVersion==0x0109`
- [L3209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3209) **if_statement** `if ( dwVersion==0x0109 )`
- [L3212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3212) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3212) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3212) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3213) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3213) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3213) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3215) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3217) **binary_expression** `dwVersion==0x0110`
- [L3217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3217) **if_statement** `if ( dwVersion==0x0110)`
- [L3220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3220) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3220) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3220) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3221) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3221) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3221) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3223) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3226) **binary_expression** `dwVersion==0x0111`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3226) **if_statement** `if ( dwVersion==0x0111)`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3229) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3229) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3229) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3230) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3230) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3230) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3232) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3235) **binary_expression** `dwVersion==0x0112`
- [L3235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3235) **if_statement** `if ( dwVersion==0x0112)`
- [L3238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3238) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3238) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3238) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3239) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3239) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3239) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3241) **call_expression** `pPutOnItems[i].Assign ( sItemCustomOld )`
- [L3244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3244) **binary_expression** `dwVersion==SITEMCUSTOM::VERSION`
- [L3244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3244) **if_statement** `if ( dwVersion==SITEMCUSTOM::VERSION )`
- [L3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3246) **binary_expression** `dwSize==sizeof(SITEMCUSTOM)`
- [L3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3246) **call_expression** `GASSERT(dwSize==sizeof(SITEMCUSTOM))`
- [L3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3246) **sizeof_expression** `sizeof(SITEMCUSTOM)`
- [L3247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3247) **binary_expression** `(LPBYTE)&sItemCustom`
- [L3247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3247) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustom, sizeof(SITEMCUSTOM) )`
- [L3247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3247) **sizeof_expression** `sizeof(SITEMCUSTOM)`
- [L3249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3249) **assignment_expression** `pPutOnItems[i] = sItemCustom`
- [L3256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3256) **return_statement** `return TRUE;`


### SETPUTONITEMS_BYBUF — [L3260–3408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3260-L3408)

`BOOL SETPUTONITEMS_BYBUF ( SITEM_LOBY *pPutOnItems, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3262) **call_expression** `ByteStream.IsEmpty()`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3262) **if_statement** `if ( ByteStream.IsEmpty() )`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3262) **return_statement** `return TRUE;`
- [L3268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3268) **binary_expression** `ByteStream >> dwVersion`
- [L3269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3269) **binary_expression** `ByteStream >> dwSize`
- [L3270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3270) **binary_expression** `ByteStream >> dwNum`
- [L3273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3273) **binary_expression** `i<dwNum`
- [L3273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3273) **for_statement** `for ( DWORD i=0; i<dwNum; i++ )`
- [L3273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3273) **init_declarator** `i=0`
- [L3273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3273) **update_expression** `i++`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3275) **binary_expression** `i>=SLOT_TSIZE`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3275) **break_statement** `break;`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3275) **if_statement** `if ( i>=SLOT_TSIZE )`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3279) **binary_expression** `dwVersion==0x0100`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3279) **if_statement** `if ( dwVersion==0x0100 )`
- [L3282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3282) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3282) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3282) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3283) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3283) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3283) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3285) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3286) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3288) **binary_expression** `dwVersion==0x0101`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3288) **if_statement** `if ( dwVersion==0x0101 )`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3291) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3291) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3291) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3292) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3292) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3292) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3294) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3295) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3297) **binary_expression** `dwVersion==0x0102`
- [L3297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3297) **if_statement** `if ( dwVersion==0x0102 )`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3300) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3300) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3300) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3301) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3301) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3301) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3303) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3304) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3306) **binary_expression** `dwVersion==0x0103`
- [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3306) **if_statement** `if ( dwVersion==0x0103 )`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3309) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3309) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3309) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3310) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3310) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3310) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3312) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3313) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3315) **binary_expression** `dwVersion==0x0104`
- [L3315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3315) **if_statement** `if ( dwVersion==0x0104 )`
- [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3318) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3318) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3318) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3319) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3319) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3319) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3321) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3322) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3324) **binary_expression** `dwVersion==0x0105`
- [L3324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3324) **if_statement** `if ( dwVersion==0x0105 )`
- [L3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3327) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3327) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3327) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3328) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3328) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3328) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3330) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3331) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3333) **binary_expression** `dwVersion==0x0106`
- [L3333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3333) **if_statement** `if ( dwVersion==0x0106 )`
- [L3336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3336) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3336) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3336) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3337) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3337) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3337) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3339) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3340) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3342) **binary_expression** `dwVersion==0x0107`
- [L3342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3342) **if_statement** `if ( dwVersion==0x0107 )`
- [L3345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3345) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3345) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3345) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3346) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3346) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3346) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3348) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3349) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3351) **binary_expression** `dwVersion==0x0108`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3351) **if_statement** `if ( dwVersion==0x0108 )`
- [L3354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3354) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3354) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3354) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3355) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3355) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3355) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3357) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3358) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3360) **binary_expression** `dwVersion==0x0109`
- [L3360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3360) **if_statement** `if ( dwVersion==0x0109 )`
- [L3363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3363) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3363) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3363) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3364) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3364) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3364) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3366) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3367) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3369) **binary_expression** `dwVersion==0x0110`
- [L3369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3369) **if_statement** `if ( dwVersion==0x0110 )`
- [L3372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3372) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3372) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3372) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3373) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3373) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3373) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3375) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3376) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3378) **binary_expression** `dwVersion==0x0111`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3378) **if_statement** `if ( dwVersion==0x0111 )`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3381) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3381) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3381) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3382) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3382) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3382) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3384) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3385) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3387) **binary_expression** `dwVersion==0x0112`
- [L3387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3387) **if_statement** `if ( dwVersion==0x0112 )`
- [L3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3390) **binary_expression** `dwSize==sizeof(sItemCustomOld)`
- [L3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3390) **call_expression** `GASSERT(dwSize==sizeof(sItemCustomOld))`
- [L3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3390) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3391) **binary_expression** `(LPBYTE)&sItemCustomOld`
- [L3391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3391) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustomOld, sizeof(sItemCustomOld) )`
- [L3391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3391) **sizeof_expression** `sizeof(sItemCustomOld)`
- [L3393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3393) **call_expression** `sItemCustom.Assign ( sItemCustomOld )`
- [L3394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3394) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3396) **binary_expression** `dwVersion==SITEMCUSTOM::VERSION`
- [L3396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3396) **if_statement** `if ( dwVersion==SITEMCUSTOM::VERSION )`
- [L3398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3398) **binary_expression** `dwSize==sizeof(SITEMCUSTOM)`
- [L3398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3398) **call_expression** `GASSERT(dwSize==sizeof(SITEMCUSTOM))`
- [L3398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3398) **sizeof_expression** `sizeof(SITEMCUSTOM)`
- [L3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3399) **binary_expression** `(LPBYTE)&sItemCustom`
- [L3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3399) **call_expression** `ByteStream.ReadBuffer ( (LPBYTE)&sItemCustom, sizeof(SITEMCUSTOM) )`
- [L3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3399) **sizeof_expression** `sizeof(SITEMCUSTOM)`
- [L3400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3400) **call_expression** `pPutOnItems[i].Assign ( sItemCustom )`
- [L3407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3407) **return_statement** `return TRUE;`


### CItemDrop::IsTakeItem — [L3411–3432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3411-L3432)

`bool CItemDrop::IsTakeItem ( DWORD dwPartyID, DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3413) **init_declarator** `bhold(false)`
- [L3415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3415) **switch_statement** `switch ( emGroup )`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3417) **case_statement** `case EMGROUP_ONE`
- [L3418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3418) **assignment_expression** `bhold = true`
- [L3418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3418) **binary_expression** `dwHoldGID==GAEAID_NULL`
- [L3418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3418) **if_statement** `if ( dwHoldGID==GAEAID_NULL )`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3419) **assignment_expression** `bhold = true`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3419) **binary_expression** `dwHoldGID==dwGaeaID`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3419) **if_statement** `if ( dwHoldGID==dwGaeaID )`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3420) **break_statement** `break;`
- [L3422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3422) **case_statement** `case EMGROUP_PARTY`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3423) **assignment_expression** `bhold = true`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3423) **binary_expression** `dwHoldGID==PARTY_NULL`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3423) **if_statement** `if ( dwHoldGID==PARTY_NULL )`
- [L3424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3424) **assignment_expression** `bhold = true`
- [L3424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3424) **binary_expression** `dwHoldGID==dwPartyID`
- [L3424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3424) **if_statement** `if ( dwHoldGID==dwPartyID )`
- [L3425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3425) **break_statement** `break;`
- [L3427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3427) **case_statement** `case EMGROUP_GUILD`
- [L3428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3428) **break_statement** `break;`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3431) **return_statement** `return bhold;`


### CItemDrop::IsDropOut — [L3434–3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3434-L3437)

`bool CItemDrop::IsDropOut()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3436) **binary_expression** `GLCONST_CHAR::wMAXITEM_AGE < fAge`
- [L3436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3436) **return_statement** `return ( GLCONST_CHAR::wMAXITEM_AGE < fAge );`


### CItemDrop::Update — [L3439–3464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3439-L3464)

`void CItemDrop::Update ( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3441) **assignment_expression** `fAge += fElapsedTime`
- [L3445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3445) **binary_expression** `dwHoldGID!=GAEAID_NULL`
- [L3445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3445) **if_statement** `if ( dwHoldGID!=GAEAID_NULL )`
- [L3447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3447) **binary_expression** `GLCONST_CHAR::wMAXITEM_HOLD < fAge`
- [L3447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3447) **if_statement** `if ( GLCONST_CHAR::wMAXITEM_HOLD < fAge )`
- [L3449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3449) **switch_statement** `switch ( emGroup )`
- [L3451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3451) **case_statement** `case EMGROUP_ONE`
- [L3452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3452) **assignment_expression** `dwHoldGID = GAEAID_NULL`
- [L3453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3453) **break_statement** `break;`
- [L3455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3455) **case_statement** `case EMGROUP_PARTY`
- [L3456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3456) **assignment_expression** `dwHoldGID = PARTY_NULL`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3457) **break_statement** `break;`
- [L3459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3459) **case_statement** `case EMGROUP_GUILD`
- [L3460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3460) **break_statement** `break;`


### CItemClientDrop::IsCollision — [L3466–3471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3466-L3471)

`bool CItemClientDrop::IsCollision ( const D3DXVECTOR3 &vFromPt, const D3DXVECTOR3 &vTargetPt ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3468) **call_expression** `COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, vMax, vMin )`
- [L3468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3468) **init_declarator** `bCol = COLLISION::IsCollisionLineToAABB ( vFromPt, vTargetPt, vMax, vMin )`
- [L3470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3470) **binary_expression** `FALSE != bCol`
- [L3470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3470) **return_statement** `return FALSE != bCol;`


### CItemClientDrop::IsCollision — [L3473–3478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3473-L3478)

`bool CItemClientDrop::IsCollision ( CLIPVOLUME &cv ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3475) **call_expression** `COLLISION::IsCollisionVolume ( cv, vMax, vMin )`
- [L3475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3475) **init_declarator** `bCol = COLLISION::IsCollisionVolume ( cv, vMax, vMin )`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3477) **binary_expression** `FALSE != bCol`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3477) **return_statement** `return FALSE != bCol;`


### CItemClientDrop::RenderItem — [L3480–3488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3480-L3488)

`HRESULT CItemClientDrop::RenderItem ( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX &matWld, D3DMATERIALQ* pMaterials )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3482) **if_statement** `if ( pSimMesh )`
- [L3484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3484) **call_expression** `pSimMesh->RenderItem ( pd3dDevice, matWld, pMaterials )`
- [L3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3487) **return_statement** `return S_OK;`


### SITEMCUSTOM::isExistStat — [L3490–3498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3490-L3498)

`BOOL SITEMCUSTOM::isExistStat( BYTE _ctype, short _cval )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3492) **binary_expression** `cOptTYPE1 == _ctype`
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3492) **binary_expression** `cOptTYPE1 == _ctype && nOptVALUE1 == _cval`
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3492) **binary_expression** `nOptVALUE1 == _cval`
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3492) **if_statement** `if ( cOptTYPE1 == _ctype && nOptVALUE1 == _cval )`
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3492) **return_statement** `return TRUE;`
- [L3493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3493) **binary_expression** `cOptTYPE2 == _ctype`
- [L3493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3493) **binary_expression** `cOptTYPE2 == _ctype && nOptVALUE2 == _cval`
- [L3493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3493) **binary_expression** `nOptVALUE2 == _cval`
- [L3493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3493) **if_statement** `if ( cOptTYPE2 == _ctype && nOptVALUE2 == _cval )`
- [L3493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3493) **return_statement** `return TRUE;`
- [L3494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3494) **binary_expression** `cOptTYPE3 == _ctype`
- [L3494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3494) **binary_expression** `cOptTYPE3 == _ctype && nOptVALUE3 == _cval`
- [L3494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3494) **binary_expression** `nOptVALUE3 == _cval`
- [L3494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3494) **if_statement** `if ( cOptTYPE3 == _ctype && nOptVALUE3 == _cval )`
- [L3494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3494) **return_statement** `return TRUE;`
- [L3495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3495) **binary_expression** `cOptTYPE4 == _ctype`
- [L3495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3495) **binary_expression** `cOptTYPE4 == _ctype && nOptVALUE4 == _cval`
- [L3495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3495) **binary_expression** `nOptVALUE4 == _cval`
- [L3495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3495) **if_statement** `if ( cOptTYPE4 == _ctype && nOptVALUE4 == _cval )`
- [L3495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3495) **return_statement** `return TRUE;`
- [L3497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L3497) **return_statement** `return FALSE;`


## Call-name cross-reference candidates
