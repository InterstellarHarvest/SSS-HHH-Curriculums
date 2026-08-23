# HHH Campaign 2 · Core Case 12 — The Living Record

**Case:** `HHH-C2-CASE12`
**Runtime source:** *Hunger, Harvest, & History*, Campaign 2 Level 5
**Setting:** First Garden, Earth, 2387 — **entirely fictional**. The First Garden, the Concord summit,
Dr. Nova, Delegates Kess, Vorn-Shael and Ilreth-Mar, the severed network and every reading in Sources
A to E were written for the game. The real-world material in the packet is Sources F, G and H, four
published peer-reviewed studies about the real world
**Instructional type:** `CORE_CASE`
**Version:** 0.1
**Status:** `DRAFT` — unreleased candidate
**Blueprint:** `hhh/blueprint/HHH_CURRICULUM_BLUEPRINT_v1.0.md`, Core Case 12
**Audit baseline:** `hhh/audit/HHH_MASTER_GAME_AUDIT_v0.1.md`
**Game commit:** `d9fc16baf272cb543c29cbd0c06ec85efad60be8`

The sixth and final Core Case of Campaign 2, and the first HHH case built as an **evidence-status and
scientific-claim audit**. Its culminating product is a **Qualified Evidence-Status Finding** in six
visibly separate parts. Produced against curriculum main
`1db5509724687964023a0f2038e164424f591fe9` and the approved Blueprint.

Roles and page counts: Student 14 · Teacher 7 · Answer Key 5 · Accessible 14.

## Candidate state

| Gate | State |
| --- | --- |
| Package status | `DRAFT` |
| Owner review | `OWNER_REVIEW_NOT_STARTED` |
| Print status | `NOT_RUN` |
| Release record | none — no `history/` directory exists |
| Approval record | none |

This candidate is **unreleased**. No release record, no owner-approval record and no certified-source
commit exists or is claimed. Nothing in this package asserts that owner review has occurred, that a
print gate has been run, or that any byte set has been approved. The registry entry gains an
`editorPackage` pointer and nothing else: it remains `DRAFT` / `OWNER_REVIEW_NOT_STARTED` /
`NOT_RUN`, with no `historyRecord` and no approval date.

Production is **HTML-only**. The canonical sources are the four files under `source/` plus this
README. No generated role HTML, complete-editor HTML, PDF or screenshot is committed for this case.

## Game-baseline note

Three provenance facts govern this case and are recorded **separately**. None may be overwritten with
another.

| Fact | Commit | What it is |
| --- | --- | --- |
| Phase 1 audited game baseline | `9b8545ed6ecf98b337326390400076e36789e056` | the commit the Phase 1 audit examined |
| Case 12 reviewed runtime and evidence baseline | `d9fc16baf272cb543c29cbd0c06ec85efad60be8` | the commit at which both C2 L5 findings were resolved and verified, and the commit this curriculum is authored against |
| Current game repository main | `d0a4104dfa837ab1b44905a460b941022ba108e1` | a documentation-only successor to `d9fc16b` |

**Independently verified for this build.** The complete tree difference between `d9fc16b` and
`d0a4104` is `README.md` alone, and `hhh_campaign_2_data.js` is byte-identical at both commits
(blob `b0fd06db6121ab1c3d5cc08b53306d882ec94723`). The C2 L5 runtime and evidence this case is
authored against is therefore unchanged at current game main. The audited baseline `9b8545e` carries
a *different* `hhh_campaign_2_data.js` blob, which is why it is not interchangeable with either.

The game repository is **read-only** for this work. It was inspected and not modified.

### Blocking dependency closure

The Phase 1 Blueprint carried a Case 12 game-remediation gate. That historical Blueprint state is not
rewritten here. Both blocking findings were resolved and verified before this work began, and this
package **records** that resolution rather than re-performing it.

| Finding | Class | Tracker status | What this package does |
| --- | --- | --- | --- |
| `HHH-GAME-C2L5-001` | `GAME_REMEDIATION_BLOCKS_FINALIZATION` | `RESOLVED_VERIFIED` at `d9fc16b` | Preserves the correction. The whole-slope network is printed everywhere as a deliberately **cultivated, engineered** property of the fictional restoration; the packet states that wild systems vary; broad plant-to-plant transfer is carried in the `DEBATED / GENERALIZATION NOT ESTABLISHED` band with its own certified source. The retired "every healthy garden" generalization appears in no role. |
| `HHH-GAME-C2L5-002` | `GAME_REMEDIATION_BLOCKS_FINALIZATION` | `RESOLVED_VERIFIED` at `d9fc16b` | Preserves the correction and makes it the spine of Task 3. Direct fossil evidence at about 407 Ma carries the `DIRECT FOSSIL EVIDENCE` band; the older origin carries the `INFERRED` band with its own certified source; Figure 1 draws them in visibly different treatments; **no role prints an exact origin date**. |

The shared tracker `hhh/production/data/HHH_GAME_REMEDIATION_DEPENDENCY_TRACKER_v1.0.json` is
**untouched**. Both entries were already complete and correct at the authorized parent.

## Central learning goal

Evaluate a biological claim by separating what science has documented, what direct fossil evidence
shows, what is inferred rather than observed, what is supported only in particular biological
systems, what remains debated because the generalization is not established, and what belongs only to
the fictional First Garden.

**Guiding question.** How should a careful record distinguish what science directly shows, what
evidence supports only in some systems, what scientists still debate, what is inferred, and what
belongs only to the First Garden?

**Blueprint families.** H10 evidence-status convergence (Figure 3 and Task 5) and H4 contribution and
limitation (Task 4).

## The six-band status system

Seven bands are declared; six of them are learner-facing destinations in Task 5 and the seventh marks
the case's own figures.

| Band | What it means | Certified by |
| --- | --- | --- |
| `DOCUMENTED REAL-WORLD SCIENCE` | published findings, reported as findings | Sources F1, and the CMN definition in G |
| `DIRECT FOSSIL EVIDENCE` | preserved in rock and examined directly | Source F2 |
| `INFERRED` | reached from other evidence rather than observed | Source F3 |
| `SUPPORTED IN SOME SYSTEMS` | established in the particular systems the source names | Source H |
| `DEBATED / GENERALIZATION NOT ESTABLISHED` | insufficiently supported, or without published evidence | Source G |
| `FICTIONAL CASE EVIDENCE` | written for the game | Sources A to E |
| `CURRICULUM-ORIGINAL SCHEMATIC` | drawn for these pages | Figures 1 to 4 |

**These are not seven rungs of one ladder, and no role draws or describes them as one.** Fictional is
a *truth-domain* classification, not a low-confidence measurement: it is not weak evidence about the
world, it is not evidence about the world at all. Figure 3 places it in a separate lane behind a
printed divider rather than at the bottom of a confidence order, and Task 5 closes by asking the
learner to say why. `DOCUMENTED REAL-WORLD SCIENCE` and `DIRECT FOSSIL EVIDENCE` overlap conceptually
and are nevertheless kept separately visible wherever deep time is taught, because the
fossil-versus-inference distinction is the thing being learned.

## Source certification

Exactly **four** real, published, peer-reviewed sources support everything this packet claims about
the real world. Every real-world claim printed in any role — the Teacher Edition included — traces to
one of these four. Where the locked design required a claim these four do not support, the claim was
narrowed or removed rather than filled from general knowledge.

| Source | Citation | Verification route |
| --- | --- | --- |
| G | Karst, Jones & Hoeksema, "Positive citation bias and overinterpreted results lead to misinformation on common mycorrhizal networks in forests", *Nature Ecology & Evolution* 7(4): 501–511 (2023), DOI `10.1038/s41559-023-01986-1` | Crossref work record and Europe PMC core record; author list, journal, volume, issue, pages and year read directly |
| H | Merckx, Gomes, Wang, Verbeek, Jacquemyn, Zahn, Gebauer & Bidartondo, "Mycoheterotrophy in the wood-wide web", *Nature Plants* 10(5): 710–718 (2024), DOI `10.1038/s41477-024-01677-0` | Crossref work record and Europe PMC core record; complete eight-author list read directly |
| F2 | Strullu-Derrien, Wightman, McDonnell, Evans, Fercoq, Kenrick, Ferrari & Schornack, "An arbuscular mycorrhiza from the 407-million-year-old Windyfield Chert identified through advanced fluorescence and Raman imaging", *New Phytologist* 249(1): 448–459 (2026), DOI `10.1111/nph.70655` | PubMed record 41222019 and the open-access full text at PMC12676081 (CC BY); abstract and body read for the certified claims |
| F3 | Strullu-Derrien, Selosse, Kenrick & Martin, "The origin and evolution of mycorrhizal symbioses: from palaeomycology to phylogenomics", *New Phytologist* 220(4): 1012–1030 (2018), DOI `10.1111/nph.15076` | Europe PMC core record (PMID 29573278); published summary and section list read directly |

The per-claim certification — what each source supports, what it does not support, and the mandatory
qualification attached to it — lives in `source/task-registry.js` under `realScienceEstate`.

### Audit bibliographic variance for H18 — recorded, not corrected

The frozen Phase 1 audit bibliography identifies its entry **H18** as **"Selosse et al."**

The verified publication metadata for that DOI identifies the article as **Merckx et al.**
M.-A. Selosse is **not** among its eight authors. The DOI, title, journal and year in the frozen audit
are correct; **only the author attribution differs.**

Handling, exactly as the design brief directed:

1. the publication metadata was verified independently, from Crossref and Europe PMC;
2. the **verified** metadata is what the curriculum prints;
3. the discrepancy is recorded here and in `realScienceEstate` as a provenance fact about *this
   case's own source certification*;
4. **the frozen Phase 1 audit is not edited**, and nothing in this package claims or implies that the
   audit was corrected.

This variance is **not a Case 12 activation blocker**. The article the audit intended is unambiguously
identified by its DOI and title, and that article supports the instructional use the audit assigned to
it. The variance is a bibliographic attribution defect in a frozen document, not a defect in the
evidence.

### Declared variance from the design brief

| Item | Handling |
| --- | --- |
| The brief locked a **three-source** minimum core estate (H17, H18, H19) | **One source was added**: Strullu-Derrien et al. 2018. It is genuinely necessary, and the necessity is documented below. |
| The runtime fun fact says "likely more than 450 million years ago, a date scientists infer rather than observe" | The packet certifies that an earlier, inferred chronology exists and how it is reached, and **prints no numeric inferred origin date in any role**, because no source in the certified estate establishes a figure. Figure 1 draws the inferred interval deliberately open-ended and says so in words. |

**Why the fourth source was necessary.** The locked design requires the curriculum to teach that the
earlier origin is *inference* and to keep it visibly separate from the 407 Ma fossil. The three locked
core sources do not support the inference side of that distinction: H17 and H18 address common
mycorrhizal networks rather than deep-time chronology, and H19 establishes the fossil and states that
the geological record is sparse but does not set out the phylogenetic basis of the earlier chronology.
Without a fourth certified source the packet would have had to drop the inference half of Task 3,
which the locked design forbids, or assert it from general knowledge, which the brief forbids. This
review is the minimal addition that closes the gap: same lead author as the certified fossil source,
same journal, peer-reviewed, and carrying a dedicated section on the limits of palaeontological versus
genetic approaches. It is used for exactly one purpose and no other claim rests on it. **Adding it to
Case 12's certified estate does not amend the frozen audit bibliography, and nothing here claims that
it does.**

## Structure

Eight numbered Student tasks, in Blueprint order.

| Task | Title | Keyed |
| --- | --- | --- |
| 1 | Build the Case Vocabulary | yes |
| 2 | Set the Claim Question | **no** |
| 3 | Separate Fossil Evidence from Inference | yes |
| 4 | Measure What Each Source Can Establish | yes |
| 5 | Build the Evidence-Status Convergence | yes |
| 6 | Test the Strong Network Claims | yes |
| 7 | Issue the Qualified Evidence-Status Finding | yes |
| 8 | Transfer the Source-Status Rule | yes |

### Task 2 is deliberately not keyed

It records provisional thinking taken after the fictional dossier and deliberately **before** the
real-science brief, when the learner has not yet been shown what documented, supported-in-some-systems,
debated, inferred and fossil each mean. Keying it would turn a record of honest starting points into a
hidden multiple-choice item and would penalise the exact gap the sequence exists to expose. It is
**omitted from the Answer Key without renumbering**, is addressed there by an explicit printed note
saying so and why, and every later Answer Key section keeps its Student task number and exact visible
title. The Teacher Guide carries the guidance for reading it diagnostically.

### CER is deliberately not used

Recorded as **`CER_NOT_USED — STRUCTURAL_MISMATCH`**.

There is no single homogeneous evidence pool supporting a single homogeneous claim. A
Claim/Evidence/Reasoning stack asks a learner to gather evidence behind one claim; the reasoning this
case assesses is the **preservation of distinct evidence and status categories**. Filling one Evidence
box with a fossil, a dispute, a system-specific result and a fictional scan is precisely the collapse
the case exists to prevent. The Qualified Evidence-Status Finding instead keeps six separately titled,
separately bordered parts — documented, direct fossil, supported in some systems, debated, fictional,
and a final qualified synthesis — each scored on its own status. No role renders the shared canonical
CER component and no role declares a CER contract.

### No exact-match word bank

All seven definitions are printed on the learner page beside the applied statements, so Task 1 is
application rather than constrained recall and the shared exact-match word-bank contract does not
apply. Six of the seven terms are slotted; **symbiosis is deliberately not slotted**, because it is the
term Figure 2 and Part 1 of the culminating finding are organised by, and it is applied and scored
there. The Answer Key records that decision rather than leaving it to be read as an omission. Terms are
printed in **alphabetical order by displayed term** in both learner editions.

### The sixty-minute classroom route

The Teacher procedure states the assessed route explicitly and times every step. Task 8 and the
optional Ilreth-Mar card sit outside it as extension; Task 8 remains keyed and is scored whenever it
is assigned. Any shortened route is a modified assessment route and must state what is no longer
assessed.

### Role page counts

Student 14 · Teacher 7 · Answer Key 5 · Accessible 14. Teacher holds its seven contract functions on
seven pages, and the Answer Key holds five.

**The learner counts are materially above the design brief's targets of approximately 8 and 10, and
that is flagged here rather than hidden.** Every page was measured, not estimated: each role was
rendered in the editor and each page's content height read directly, then the editions were
repaginated from those measurements. The counts are what the locked design produces.

Three things drive them. First, the dossier is large: nine printed source cards per learner edition,
one of which (Source F) carries three separately statused blocks, plus four figures — roughly half as
much source material again as the eight-page precedent case. Second, **a task is never split across a
page**, and this case's eight tasks are individually large because the locked architecture requires
them to be: an eight-source contribution-and-limitation matrix, a ten-claim status convergence, a
six-statement fossil-and-inference sort, and a six-part culminating finding. Several adjacent task
pairs come to just over one page together and therefore take two. Third, Accessible response areas are
never smaller than their Student counterparts, which is a contract obligation rather than a choice.

Content was tightened before repaginating — the source-status notice, the Teacher prose and the Answer
Key notes were all trimmed, internal padding was reduced, and the culminating finding was rebuilt as a
two-column grid so it fits one page. **Nothing was compressed merely to reach a target**: no type size
was reduced below the established body size, no response field was shrunk to buy space, and no
identity component was altered. Reaching 8 and 10 from here would require removing assessed content or
shrinking response areas, and both are refused. If the PMO wants the learner editions closer to the
targets, the decision to make is which locked obligation to reduce, and that is a PMO decision rather
than an implementation one.

## Figures

Four deterministic HTML and CSS figures. **No generative imagery is used as a source for any
scientific or data relationship and none is present. No geographic map is created.** Every figure
declares `data-evidence-layer="curriculum-model"`, prints `SOURCE STATUS · CURRICULUM-ORIGINAL
SCHEMATIC`, carries a full narrative accessible description, names the sources it was drawn from,
works in grayscale, uses direct labels rather than colour alone, and contains no production metadata.

| Figure | What it does |
| --- | --- |
| 1 · Direct evidence and inference through deep time | An **open, dashed** inferred band labelled `INFERRED · NO DATE ESTABLISHED`, a **solid, closed** direct-fossil band carrying 407.1 ± 2.2 Ma, and a documented present-day band. The edge convention is stated in words inside the figure, so nothing depends on seeing the line style. **No invented first-mycorrhiza date is drawn.** |
| 2 · The established partnership and the stronger network claim | Two separately bordered panels split by a printed divider reading `THESE ARE TWO DIFFERENT CLAIMS`. The stronger panel carries **two** statuses side by side — supported in some systems, and debated — and does not merge them. |
| 3 · Where each claim lands | The central H10 figure. Claims fan out into six distinct destination fields, laid out as a fan rather than a ranked ladder, with the fictional field in its own lane behind a printed divider reading `A DIFFERENT KIND OF CLAIM`. No confidence percentage, no vertical ranking, no arrow from fictional to documented. |
| 4 · The First Garden network, before and after | Labelled `FICTIONAL VISUALIZATION`, drawn as an engineered schematic, with the word *cultivated* inside the frame and a printed rule stating it is not a diagram of any real soil. |

## The no-game dossier

Campaign 2 curriculum is complete without playing the game. Every assessed task is performable from the
printed pages alone; nothing is held back for players, and no task depends on a line that appears only
in play. Eight strands are printed in both learner editions: five reproduce the runtime-required C2 L5
clues, and three are the real-science brief, which has no runtime counterpart.

**Delegate Ilreth-Mar remains optional and unassessed.** The runtime insight source is retained in both
learner editions as clearly marked optional context under the printed label `OPTIONAL CONTEXT - NOT
ASSESSED`, inside a `[data-optional-context]` container, and is **deliberately not elevated** to a
sixth required curriculum strand. No task obligation, Answer Key exemplar, acceptable-variation note or
rubric criterion depends on it, and no keyed response is reachable only through it. A learner who
ignores it entirely can complete every scored obligation. The scoped validator enforces this in both
directions.

No runtime clue tag, node id, location id, dialogue route, level identifier or source-code path appears
in any printable material in any role.

## Standards

| Status | Standard |
| --- | --- |
| Directly assessed | `C3 D3.2.6-8` · `CCSS RH.6-8.8` · `CCSS RH.6-8.9` |
| Supporting | `CCSS WHST.6-8.1` |
| Contextual | Life science — symbiosis and evolution |

**No NGSS performance expectation is claimed at any status.** The case uses real biological research as
material to evaluate; no task asks a learner to construct a scientific explanation of a natural
phenomenon, develop or use a model of a natural system, or analyse and interpret scientific data. A
case is not a science case because science appears in it. Claiming a direct NGSS performance
expectation here would require a task architecture that actually assesses one, and separate PMO
authorization.

## Declared Accessible adaptations

Accessible was designed **in parallel with Student**, not afterward. It reduces repetition, never
reasoning. Every difference falls into one of four declared classes — parity, declared-reduction,
chunking, accessible-only — enumerated subpart by subpart in `editionResponseContract`.

| Adaptation | Class | Effect |
| --- | --- | --- |
| Task 1 definitions repeated beside each statement | accessible-only | removes a memory load, not the application |
| Task 3 statements and dates supplied | parity | the classification is the assessed work in both editions |
| Task 4 Source A row modelled, four contribution cells prefilled | declared-reduction | eleven of sixteen cells completed; **every limitation cell remains the learner's** |
| Task 5 one fictional and one direct-fossil claim pre-placed | declared-reduction | eight of ten placements remain; every contested placement is the learner's |
| Task 6 verdict options and reason frames supplied | declared-reduction | every verdict and reason is still written; the corrected restatement is unframed |
| Task 7 status-specific frames on Parts 1 to 5, plus an out-of-case worked example | chunking / accessible-only | **Part 6 carries no frame** and is written independently |
| Bullets and short evidence phrases accepted throughout | accessible-only | widens response form, not content; the Answer Key's acceptance language matches |

**All six parts of the culminating finding are parity obligations.** No Accessible response area is
smaller than its Student counterpart for the same independent writing obligation, and the Answer Key is
never narrower than the Accessible prompt.

## Semantic regression contract

Bounded, closed protections against the eight collapses this case is actually at risk of. They are
**deliberately not a claim of semantic completeness**: each is a closed negative class plus a positive
structural marker the packet must carry, with negative controls the validator must reject and positive
controls it must permit.

1. **First Garden → wild universal** — the fictional engineered network asserted as proof of a general natural network.
2. **Mycorrhiza exists → universal CMN sharing** — established symbiosis asserted as proof of broad interplant exchange.
3. **Debated → nothing happens** — dispute asserted to mean transfer never occurs.
4. **407 Ma → exact origin** — direct fossil evidence asserted to be the origin date.
5. **Inference → direct observation** — the older origin presented as fossil evidence.
6. **Fictional repair → real treatment proof** — cross-zone inoculation asserted as an established real-world intervention.
7. **Optional game evidence → required curriculum evidence** — Ilreth-Mar silently becoming necessary for a scored answer.
8. **Case 12 → Capstone lifecycle** — Case 12 records asserting future Capstone or later-unit state.

## Capstone firewall

The Program Capstone is **out of scope** and this case consumes none of it. Case 12 does not teach or
assess the identity or motive of whoever composes the overwrite, the C2 L6 confrontation, the ARS or
Virel political story, the final archival choices, archive disclosure ethics, a Campaign 2-wide
evidence ledger, a cross-case synthesis of Cases 07 to 12, or the Svalbard material reserved for the
Capstone. The case points onward narratively and investigates nothing that lies there.

**Case 12 asserts nothing about the Capstone's lifecycle.** No artifact in this package mentions
`HHH-C2-CAPSTONE`, reserves a future `displayOrder`, or claims that any later unit remains a planned
reservation. The scoped validator owns Case 12 and the preservation of earlier released cases only; it
contains no forward-looking assertion, and it says so where a future author will read it.

## Preservation

This candidate adds files under `hhh/campaign-2/case-12-the-living-record/`. Outside that unit
directory it touches **exactly four paths**, and every one of them is Case 12-specific:

1. `shared/implementation/case-registry.v2.json` — one line adding the `editorPackage` pointer to the
   pre-existing Case 12 planned entry. No other registry entry moved, and Case 12's own lifecycle
   fields are unchanged.
2. `apps/curriculum-editor/tests/validate_hhh_case12_the_living_record.py` — this case's own scoped
   validator, newly added.
3. `apps/curriculum-editor/tests/browser-harness.html` — registration of the case in the two existing
   audited per-case eligibility maps, one Accessible and one Student. No prior-case entry was changed.
4. `apps/curriculum-editor/tests/validate_static.py` — the Case 12 scoped-validator chaining, following
   the Cases 07 to 11 pattern exactly, with those invocations unaltered.

Nothing else outside the unit is touched. This candidate changes no released HHH case, no SSS source,
no HHH Campaign 1 unit or Synthesis, no shared contract, no shared schema, no shared rendering code, no
shared validator other than those named above, no Blueprint, no Phase 1 audit, no static inventory, no
game-remediation tracker, and nothing in the HHH game repository. Cases 07 to 11 are byte-preserved.
The Program Capstone remains a planned registry reservation with no `editorPackage`, no history record
and no approval; **this candidate asserts nothing about its lifecycle.**

`shared/validation/validate_hhh_activation.py` is **not modified**: Case 12's `EXPECTED_UNITS` row and
its two `EXPECTED_DEPENDENCIES` entries already existed at the authorized parent, and adding the
`editorPackage` pointer moves the entry from planned to operational under rules that validator already
owns.
