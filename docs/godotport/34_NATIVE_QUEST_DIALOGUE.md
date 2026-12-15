# Native quest and NPC dialogue catalogs

## Verified scope

The complete supplied quest and NPC dialogue definition corpus now has bounded,
source-backed binary readers. Every one of the **882 QST files** and **313 NTK
files** consumed its exact original payload through EOF. The readers preserve
objectives, conditions, rewards, text, IDs, and action metadata. They do not
execute quest progression, evaluate player eligibility, send NPC requests, or
grant rewards.

Measured against the supplied `RanClient/RAN EP7/data/glogic` files:

| Content | Decoded count |
| --- | ---: |
| Original files, including `quest.lst` | 1,196 |
| Original bytes | 5,021,443 |
| Quest files | 882 |
| Quest steps | 2,443 |
| Active quest registry rows | 722 |
| NPC dialogue files | 313 |
| Dialogue pages | 4,667 |
| Conditional dialogue cases | 5,002 |
| Choices | 9,759 |
| Unsupported or structurally incomplete supplied files | 0 |

`quest.lst` supplies native quest IDs. A QST file does **not** contain its own
quest ID, and a numeric filename must not be treated as an ID. The registry
assigns ID **0** to `00001S.qst`, “Student's Registration”. All 722 registry
references resolve. Another 160 decoded QST files are not in that registry;
they remain available as unregistered source definitions rather than invented
active quests. The registry SHA-256 is
`bb7b9dc1c7806cee4d6d8784a30a922fb524e95e4731b07ce8c66c1369b3574e`.

## Source proof and supported layouts

The serialization authority is the supplied original C++:

| Implementation | Relevant source |
| --- | --- |
| File framing and byte substitution | `RanSource/Lib_Engine/Common/SerialFile.*`, `basestream.*`, `ByteCrypt*` |
| Quest body and reward ordering | `RanSource/Lib_Client/G-Logic/GLQuest.cpp` |
| Quest IDs and registry duplicate policy | `RanSource/Lib_Client/G-Logic/GLQuestMan.cpp` |
| Start conditions and block size | `RanSource/Lib_Client/G-Logic/GLQuestStart.cpp` |
| Objectives and generated quest items | `RanSource/Lib_Client/G-Logic/GLQuestStep.cpp`, `GLQuestGenItem.cpp` |
| Raw Win32 reward layouts | `RanSource/Lib_Client/G-Logic/GLItem.h` |
| Dialogue graph and nested records | `RanSource/Lib_Client/NpcTalk/NpcDialogueSet.cpp`, `NpcDialogue.cpp`, `NpcDialogueCase.cpp`, `NpcTalkControl.cpp`, `NpcTalk.cpp`, `NpcTalkCondition.cpp` |
| Entry page and choice transitions | `RanSource/Lib_ClientUI/Interface/DialogueWindow.cpp` |

QST uses the 132-byte native `default` serial header followed by `OLD`
byte substitution, including its DWORD version. NTK uses the same header,
then a plain WORD version, then `NPCTALK` substitution for the rest. No
network authentication or encryption capability is implied by these codecs.

The supplied QST versions are:

| Version | Files |
| --- | ---: |
| `0001` | 11 |
| `0005` | 11 |
| `0008` | 85 |
| `0009` | 7 |
| `0010` | 14 |
| `0011` | 1 |
| `0012` | 2 |
| `0014` | 4 |
| `0015` | 691 |
| `0016` | 5 |
| `0201` | 4 |
| `0202` | 47 |

Their steps span 11 versions. Historical reward structures include 40-, 48-,
56-, 64-, 72-, and 80-byte layouts; original member values and all padding
bytes are retained in each record. Legacy DWORD colors and current WORD
colors remain distinct. Old files without a serialized start condition,
required level, or map transition retain `null` for that absent field.
The decoder does not synthesize modern defaults or execute the C++ `Assign`
conversion that turns old reward records into runtime inventory objects.

All supplied NTK files use `CNpcDialogueSet 0203`, with dialogue/case version
3, talk-control version 2, `SNpcTalk 0200`, and condition `0010`. Global talk
indices reproduce `AssignTalkGlobID`: ascending native page ID, original
case order, then ascending talk ID. The serialized order is also preserved.
`CDialogueWindow::nSTARTINDEX` is explicitly **1**. All supplied files have
that entry page. A future file missing page 1 remains flagged; the decoder
does not select some other page.

Direct page targets exist only for native actions 1, 3, and 4. Basic action
15 exposes the random-page candidates before the first `UINT_MAX`, as the
original handler does. Other basic actions retain their exact action number
and named metadata. A browser may inspect those definitions without
executing them. Quest-start choices refer to the `quest_start_ids` array;
quest-step choices use `action_param1` for quest ID and `action_param2` for
the zero-based step, as the original request handlers specify.

## Catalogs and reproducible build

Implementation:

- `RanPort/Converters/quest_data.py`: quest, objective, raw reward, and registry readers.
- `RanPort/Converters/dialogue_data.py`: NPC graph, choice, and condition readers.
- `RanPort/Converters/narrative_catalog.py`: immutable source loading, catalog joins, and gap reports.
- `RanPort/tests/test_narrative_data.py`: regression tests using complete source files.
- `RanPort/tests/fixtures/narrative_source_files.json`: 18 complete, original, compressed source files, including encrypted payloads and exact SHA-256 identities.

Build after the item, skill, crowd, and world catalogs to resolve their IDs:

```sh
GIT_SSL_CAINFO="$REQUESTS_CA_BUNDLE" GIT_LFS_SKIP_SMUDGE=1 \
  python -m RanPort.Converters.narrative_catalog --fetch \
  --client 'RanClient/RAN EP7' --out RanGodot/generated
```

`--fetch` requests only explicit narrative paths, in batches of at most 128.
The reader enforces a maximum of 1,500 files and 32 MiB of declared source
bytes before fetching. It reads SHA-256/size-verified LFS objects directly;
the working tree's original pointers remain untouched. Without `--fetch`,
the command uses verified objects already in the local cache. `--related`
can name another directory containing existing related catalogs.

Generated outputs:

| Path under `RanGodot/generated` | Contract |
| --- | --- |
| `quest_catalog.json` | 882 index entries plus the 722-row registry; entry `native_ids`, title, description, start fields, flags, area, step count, source hash, and `data` path |
| `dialogue_catalog.json` | 313 index entries; owner `npc_ids`, counts, native feature flags, entry page metadata, source hash, and `data` path |
| `narrative/quests/*.json` | Complete selected quest data, objectives, raw rewards, and reference results |
| `narrative/dialogues/*.json` | Complete selected page/case/choice graph, raw conditions, original indices, and target page IDs |
| `narrative_report.json` | Every original source hash, all corpus counts, related catalog hashes, unsupported records, and source gaps |

There are 1,195 individual definition JSONs. The two indexes together are
about 1.1 MB; selected definition files can be loaded on demand instead of
loading the entire roughly 26 MB output into the UI. Generated definition
filenames hash the **source path**, because different original files can
have identical bytes but distinct registered IDs or NPC owners. Every index
entry has been checked against its data file's source, hash, and IDs.
Exports using the browser must include the two indexes and both nested
`generated/narrative` JSON directories.

Example ownership: crow **196616**, Grocery Merchant, resolves
`npc_1_shop1.ntk`, which has 36 pages, 36 cases, and 147 choices. The decoded
native quest 0 has six steps; its “Collecting the Bread” objective references
that merchant ID, with its original reward definition preserved separately.

## Original data gaps preserved

The absence of structural decoder errors does not make the supplied data
internally consistent. The report currently finds:

| Reference kind | Resolved uses | Missing target uses |
| --- | ---: | ---: |
| Crow | 2,209 | 7 |
| Item | 9,076 | 685 |
| Map | 423 | 3 |
| Quest in active registry | 4,131 | 342 |
| Skill | 41 | 3 |

An additional **8** quest-step uses point outside the referenced quest's
serialized step range. The report groups **567** unresolved target keys
by kind, native ID, optional step, and status. Counts cover the complete
supplied corpus, including unregistered quests and conditional branches;
they are not counts of failures encountered in a gameplay session. A related
catalog that was not supplied is reported as `CATALOG_NOT_AVAILABLE`, not
as a missing source target.

Restricting the audit to the 722 registered QST definitions gives 4,200
resolved uses and six missing targets: entrance-confirmation quests
2032/2034/2036 reference absent map **254**, and entrance-test quests
2033/2035/2037 reference absent crow **2883584**. The latter have a “Little
Hooligan” objective label, but that is not evidence that the distinct,
present crow ID 0 should be substituted. The remaining missing references
come from unregistered definitions and dialogue branches.

Crow metadata links 259 of the 313 dialogue files; those graphs contain
9,382 resolved uses, 339 missing-target uses, and five out-of-range step
uses. The other 54 graphs remain searchable source files without inventing
an NPC owner. These figures still include all conditional branches, not just
the branch a particular character would see.

The out-of-range checks follow `GLQUEST::GetSTEP`, which returns null when
`index >= step_count`, and the server's `GLChar::MsgReqQuestStepNpcTalk`,
which rejects that null step. For example, `npc_seniorman.ntk` requests
step 1 for the single-step entrance quests 2033/2035/2037; ninja dialogue
requests steps 2 or 3 of the single-step quest 3007. These are source
relationships to reconcile, not missing quest steps to fabricate.

All nonempty crow dialogue references resolve to a decoded NTK file.
There are **11** choices pointing to absent pages. For example,
`NPC_3_Medic_1.ntk`, page 3/case 0/talk 1, targets missing page 12. These
references remain visible and do not generate replacement dialogue.

Five NTK files have an invalid serialized one-byte `commission` feature flag:

| File | Raw byte |
| --- | ---: |
| `cap.ntk` | 118 |
| `casefile.ntk` | 118 |
| `guild.ntk` | 118 |
| `voteshop.ntk` | 118 |
| `zwnurse.ntk` | 112 |

The original `CNpcDialogueSet` constructor omits initializing that member.
The reader preserves the raw byte and emits `features.commission = null`
with an `invalid_feature_flags` record. It does not interpret a nonzero
uninitialized byte as permission to expose an action. Conditions and
structural presence flags still require their exact native boolean values.

The native condition handler has behavior that a later runtime port must
review explicitly. `CNpcDialogue::FindConditionSatisfied` searches matching
conditional cases in source order, then falls back to the first case without
a condition. `SNpcTalkCondition::DoTEST` does not use serialized `m_bEnable`;
its item check tests possession without the stored quantity; and its
action-point comparison uses `m_nBright`, as its elemental comparison does.
The reader preserves the serialized fields and does not silently “correct”
those handlers. The server also distinguishes a spawned NPC entity ID from
its native crow definition ID and validates quest requests against that
entity's talk graph. Catalog `npc_ids` must not be sent as fabricated live
NPC entity IDs.

Text is embedded in these files. No external quest/dialogue localization
table is substituted. English content displays directly; the corpus also
contains legacy Korean/Chinese bytes, including unused default objective
labels. Current output explicitly uses `cp1252` and marks
`text_encoding_verified = false`; all 15,336 non-ASCII serialized strings
retain their original bytes and payload offsets. Correct original ANSI
locale selection and translated text parity remain unverified. The binary
reader never discards or silently translates those bytes.

## Validation and remaining runtime work

```sh
python -m unittest RanPort.tests.test_narrative_data RanPort.tests.test_corpus -v
```

The nine narrative tests cover the complete encrypted source fixtures,
all 12 actual QST versions, native quest/page ID zero, registry case matching,
duplicate insertion policy, original dialogue global indices, known broken
references, historical/current reward layouts, invalid commission bytes,
truncation, trailing data, unknown versions, excessive counts, invalid start
block size, duplicate pages, missing versus unavailable targets, and
independent bindings for byte-identical source files. Together with the
corpus suite, **14 tests pass**.

The full source run additionally verifies exact EOF for every QST/NTK and
checks all 1,195 index-to-data links. Every output keeps
`native_simulation_implemented = false` and
`original_runtime_parity_verified = false`.

Still required for gameplay: original condition evaluation against
authoritative character state; choice availability and all native handlers;
quest start/step/fail/complete/give-up behavior; timers, party rules,
generated quest-item drops, map events and relocation; server validation,
inventory/currency/experience/reward application; persisted state;
localization parity; and original-versus-Godot behavior tests. Read-only
catalog browsing is a separate, bounded UI increment and does not complete
those handlers.
