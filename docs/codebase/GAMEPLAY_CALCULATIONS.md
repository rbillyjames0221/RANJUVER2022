# Gameplay calculations — verified equations and implementation anchors

All line references are to import snapshot e1ba48e. Paths below are relative to `RanSource/Lib_Client/G-Logic`. Numeric casts, integer division and ordering matter; constants are configurable (GLogicData.cpp/GLogicDataLoad.cpp). Do not equate a compiled default with the value actually loaded from RanClient.

## Hit and shock — GLogicEx.cpp:19–70, GLogixExPC.cpp:1158–1175

- GLSPACEGAP compares attacker and defender brightness with environment brightness.
- GLHITRATE = clamp(100 + hit − avoid + brightnessAdjustment, 20, 99), with brightness adjustment array {-10, 0, 10}.
- CHECKHIT rejects null/unresolved target, then applies low-SP penalty: int(hitRate × (1 − fLOWSP_HIT_DROP)); returns hitRate >= RANDOM_POS × 100. The penalty is applied after GLHITRATE's clamp.
- CHECKSHOCK rejects if defenderLevel − attackerLevel < −5 or damage < attackerLevel + 6. Critical shock uses 5 versus a random percentage; ordinary uses 1.
- GLDEFENSE multiplies defense by brightness-indexed {0.8, 1.0, 1.2}, then casts to int. Verify enum order at its declaration.

## Character damage — GLogixExPC.cpp:1178–1517

CALCDAMAGE selects CALCDAMAGE_20060328 for the listed regional/GS/released preprocessor flags; otherwise CALCDAMAGE_2004. Both implementations must be kept distinct.

20060328 path:
1. Resolve actor, reject missing target, return 1 for ignore-damage. Load defense, body and item defense, target level/state damage, resistance, attacker weapon grade and item critical/crushing bonuses.
2. Start from m_gdDAMAGE_SKILL. Skill type and charm/weapon data change damage bounds; magic clears ordinary defense and uses magic damage reduction/reflection values. Physical long range clears reflection rates in its branch. Read exact branches at lines 1264–1352.
3. Cap resistance at 699. Weather multiplier from WEATHER_ELEMENT_POW. nVAR = abs(int(skillVar × weatherPower)). gradeFactor = weaponGrade / fDAMAGE_GRADE_K. Add WORD(nVAR + bound × gradeFactor) to damage bounds, then subtract WORD(bound × resistance × 0.01 × resistFactor). Preserve unsigned WORD casts and branch-specific changes.
4. Multiply low/high bounds by m_fDamageRate; external force is int(RANDOM_POS × positive levelDifference / 10). Clamp level difference to −5..5 for critical calculation.
5. Integer HP percent = (currentHP × 100) / maxHP, floored to at least 10. Critical percentage = 1000 / hpPercent − 10 + clampedLevelDifference + int(itemCriticalRate × 100); clamp to 0..dwCRITICAL_MAX. Crushing blow chance is capped at dwCRUSHING_BLOW_MAX and tested independently.
6. Roll damage = int(low + (high − low) × RANDOM_POS) + externalForce. If int(rolled × (1 − fLOW_SEED_DAMAGE) − defense) > 0, result = rolled − defense; otherwise int(rolled × fLOW_SEED_DAMAGE × RANDOM_POS). Multiply by target state damage and truncate.
7. Defense factor = clamp(1 − bodyDefense × itemDefense / fDAMAGE_DEC_RATE, 0, 1). Apply and truncate. Apply critical/crushing percentages in the original branch order (do not assume additive rates).
8. Reduction amount = int((damage × reductionRate × targetLevel) / maxLevel). Reflection uses an independent random rate and same level-normalized structure. Defense-skill branch and flags remain in source at 1488–1498.
9. Clamp result <=1 to 1 and clear critical/crushing flags; divide by dwDivCount when >1 (post-clamp integer division). Evaluate shock and return damage flags. Preserve this order; post-division minimum is not asserted here.

NPC damage uses GLCROWLOGIC::CHECKHIT / CALCDAMAGE in GLogicExNPC.cpp:132–359; do not reuse player formulas without comparing it. The older CALCDAMAGE_2004 starts at line 1521.

## Maximum HP/MP/SP — GLogixExPC.cpp:1861–1877

- HPmax = WORD(STR × class.fHP_STR + itemHP + passiveHP); then WORD(HPmax × (1 + passiveHPRate + activeHPRate) × confrontationPointRate).
- MPmax uses SPI, class.fMP_SPI, item/passive MP and MP rates; SPmax uses STA, class.fSP_STA, item/passive SP and SP rates.
- SUM_ADDITION (247+), SUM_ITEM (389+), SUM_PASSIVE (718+), INIT_DATA (1098+), UPDATE_DATA (1880+) are the aggregation and periodic recalculation entry points.

## Experience and leveling

GLogicEx.cpp:72–135:
- Attack EXP = max(0, int(bonusExp × GETEXP_RATE(attackerLevel, defenderLevel) × min(damage/maxHP, 1))). Do not assume a zero-HP guard exists.
- Kill EXP = max(0, int(bonusExp × GETEXP_RATE × fKILL_EXP_RATE)).
- Death loss/recovery/recovery-money tables use index min(level/10, DIE_DECEXP_NUM−1).
- GLNEEDEXP/GLNEEDEXP2 use distinct tables and return zero if level >= MAX_LEVEL.

GLCharEx.cpp:1990–2105, 2111+: eligible party members must exist, share land, have valid body, and be within fPARTYEXPRANGE. Index is max(memberCount−1, 0); shared pool uses the lowest member level, configured party percentage, optional school factor and summon division by 3. Member EXP = int(pool × memberLevel / float(totalLevels)), then subtract int(memberEXP × (memberLevel−lowestLevel) × fPARTYEXP_S), apply per-member slot item multiplier, clamp negative to zero. Attack EXP has additional region-dependent cafe branches. Mob kill also triggers quest/activity and conditional CP. Solo path uses individual level and multiplier.

GLogixExPC.cpp:3129–3271: level eligibility depends on XP and distinct Extreme/non-Extreme caps. Level-up subtracts current level requirement, increments level, adds class-specific stat/skill points, recalculates data, fills HP/MP/SP. Single-stat increments check configured maximum and decrement remaining point; bulk overload adds stats and subtracts GetTotal(), with upstream validation to be traced separately.

## Skill delay, status and weather — GLogicEx.cpp:137–194

- Status success test: randomPercent < fACTRATE − fACTRATE × 0.01 × resistance × 0.6 + nSTATEBLOW_LEVEL[clamped(levelDifference + base)].
- SKILLDELAY = float(skillGrade × skillLevel) / float(characterLevel) + delay.
- Inactive weather power = 1. Fire/stone: rain 0.8, leaves 1.2; ice/mad: leaves 0.8, snow 1.2; electric/stun: snow 0.8, rain 1.2; poison/curse 1.0. Independent if branches mean the later applicable condition wins. WEATHER_BLOW_POW converts state to element.

## Enchantment — GLogixExPC.cpp:3816–3907

Damage/defense grades have wGRADE_MAX, resistance grades wGRADE_MAX_REGI. No-fail item bypasses failure/reset/destruction logic and turns anti-disappear off. For grade >= GRADE_NORMAL, success uses fGRADE_RATE[grade]; on failure, roll reset using fGRADE_RESET_RATE, then optional damage/defense destruction using fGRADE_TERMINATE_RATE if enabled. Anti-disappear can be consumed instead of destruction. Return FALSE on failure; successful branch increments the selected damage, defense or elemental resistance grade. Probability values come from game constants, not assumed percentages.

## Timed state — GLChar.cpp:3952–4095

Frame elapsed time increments age, skill delay and continuous-damage age. At its interval, a continuous-damage record builds SSKILLACT with nVAR_HP = int(−fVar) and registers it if valid, resets age to zero. Check every 1.0 seconds for source skill fact still present. Death timer clears at 4.0s. Vehicle booster increments charge timer to configured limit and decrements active timer to zero, transitioning states. Block-back-damage timer clears at configured duration. These are elapsed-time thresholds, not fixed per-frame values.

## Additional formulas and verification

Generated pages include the exact static calculation/condition statements across all source files (inventory, skill effects, PvP, rankings, item generation, movement, networking, rendering, editor logic). The equations here were specifically reviewed; an indexed expression is not a complete semantic proof. Verify RNG macro implementation, active data, server build flags, numeric overflow, truncation, zero denominators and distribution with test vectors before porting or changing balance.
