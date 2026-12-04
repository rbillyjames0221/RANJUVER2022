# Gameplay calculations: preserve server authority and exact arithmetic

This section summarizes **specific formula paths documented against source**; it is not a replacement for the full implementation, regional preprocessor variants or server-config values. Before migrating any calculation, compare exact source with tests, not just human-readable formula. Do not let a renderer change rebalance gameplay.

## Existing sources

- RanSource/Lib_Client/G-Logic/GLogicEx.cpp:19–194 — brightness gap, hit rate, EXP, skill delay, element/weather.
- GLogixExPC.cpp:1158–1517,1521+ — player hit and new/old damage variants, defense, reflect, crit, crushing.
- GLogixExPC.cpp:1861–1877,3129–3271,3816–3907 — HP/MP/SP, level, enchantment.
- GLogicExNPC.cpp:132–359 — NPC hit/damage, **different** from player path.
- GLCharEx.cpp:1990–2105,2111+ — party distribution and solo EXP.
- GLChar.cpp:3952–4095 — server character clocks/timers.
- GLInventory.cpp:146–284 — inventory occupancy/insertion.
- Lib_Engine/Meshs/DxSkinAniControl.cpp:57–135,218–287 — layered animation key/timing math.

## Deterministic rules and boundaries

| Rule | Preserved logic | Edge/baseline test |
|---|---|---|
| Hit rate | clamp(100+hit-avoid+brightnessAdjustment,20,99), adjustment {-10,0,10}; low-SP penalty applies **after** clamp | brightness enum order, low-SP, random endpoint |
| Shock | rejects particular attacker/defender level gaps and damage thresholds; critical vs ordinary shock probabilities differ | levels +/-5, damage cutoff |
| Defense | brightness factor {0.8,1.0,1.2} multiplied and truncated to int | float→int, enum ordering |
| Damage entry | CALCDAMAGE dispatches 20060328 vs 2004 by preprocessor/regional flags | compile matrix, identical fixture |
| New damage bounds | skill/weapon/magic branches, weatherPower, gradeFactor=weaponGrade/fDAMAGE_GRADE_K, resistance capped 699 | 0/699/700 resistance, negative skill variation, item modifiers |
| Crit | hpPercent=int(currentHP*100/maxHP), floored to 10; crit chance 1000/hpPercent-10+clamped level difference+int(itemCritRate*100), clamped | current/max HP, guard zero max before migrated independent calculation |
| Crushing | separate independent capped random chance | crit and crushing simultaneously |
| Defense reduction | factor clamp(1-bodyDefense*itemDefense/fDAMAGE_DEC_RATE,0,1), truncate | multiplication order, negatives |
| Reflection/reduction | level-normalized integer operations and branch-specific rates | level=0, target source-specific behavior |
| Damage endpoint | clamp <=1 to 1, then divide by dwDivCount if >1; exact order matters | division after clamp, zero divisor policy |
| Attack EXP | max(0,int(bonusEXP*GETEXP_RATE*min(damage/maxHP,1))) | all truncations and damage<0 |
| Kill EXP | max(0,int(bonusEXP*GETEXP_RATE*fKILL_EXP_RATE)) | level boundary, multiplier |
| Party EXP | eligible members same map/valid body/within range; pool uses lowest level, member index, school/summon modifiers, level-weighted distribution and negative clamp | 1,2,N party, same/different maps, distance boundary |
| HP/MP/SP max | WORD(attribute*class coefficient + item + passive), then WORD(base*(1+passiveRate+activeRate)*confrontRate) | unsigned WORD casts, rounding, bonuses |
| Skill delay | float(grade*skillLevel)/float(characterLevel) + delay | char level zero handling, float precision |
| Weather element | no weather=1; fire/stone rain .8 leaves 1.2; ice/mad leaves .8 snow 1.2; electric/stun snow .8 rain 1.2; poison/curse 1 | overlapping state order and condition branches |
| Enchant | success rate, reset/destruction/no-fail/anti-disappear branches; grade caps wGRADE_MAX and wGRADE_MAX_REGI | RNG, no-fail, destroy and consume |
| Timed effects | elapsed time accumulators; continuous damage interval; death timer clears after 4.0 s; vehicle booster state timed | server dt jitter, >1s dt, pause/reconnect |
| Inventory | items occupy half-open [x,x+w) × [y,y+h); first valid insertion; source loops differ by axis in some methods | non-square items and edge/capacity tests |

The exact damage computation also contains weapon/skill, magic defense/reflection, RNG, body defense, target state, low-seed damage, level external force, reduction/reflection flags and integer sequence. Never simplify the original to a new formula. Full source-level derivation is in [GAMEPLAY_CALCULATIONS](../codebase/GAMEPLAY_CALCULATIONS.md).

## Parity testing specification

1. Build original server configuration matrix: preprocessor defines, regional flags, class data, loaded configuration version, item and skill tables, SQL state, random source.
2. Capture deterministic inputs with RNG seed/sequence or injected random stream: full actor stats/gear/weather/state, target, skill, damage, tile/land, party and event state.
3. Record **all intermediate values** (type and bit-width, truncation and cast points, branch taken, output flags), not only last damage number.
4. Execute native original code and any proposed portable reuse against identical vectors, including extremes, invalid inputs, endianness/packing and 32/64-bit builds.
5. Assert exact integer output where wire/server state requires it; for visual interpolation use justified epsilons only.
6. On divergence, keep server authoritative; mark ported prediction DISABLED, report fixture/branch/code references; do not change server balance to make new client pass.

## Source-level discrepancy to preserve as a test

The existing ENGINE_UI_MATH analysis notes a potential discrepancy in GLInventory::FindInsrtable vs ValidCheckInsrt where loop indices use different width/height axis orders. This is a **review candidate, not a proven bug**. Create rectangular item test vectors before any 'fix'. Missing guard assumptions for maxHP=0 or characterLevel=0 must also be verified rather than filled with invented behavior.

## How Godot uses results

- Godot UI displays confirmed damage, buffs, money, XP and item/quest outcomes from server snapshots/ACKs.
- Native client or Godot may calculate estimated bars, casting previews and predicted animation only; reconciles with authoritative results.
- Network transform quantization and renderer coordinate conversions are independent from game-rule arithmetic; map coordinates back exactly at protocol edge.

References: [gameplay equations](../codebase/GAMEPLAY_CALCULATIONS.md), [feature map](../codebase/GAMEPLAY_SYSTEMS.md), [engine/UI math](../codebase/ENGINE_UI_MATH.md), original C++ under RanSource/Lib_Client/G-Logic.
