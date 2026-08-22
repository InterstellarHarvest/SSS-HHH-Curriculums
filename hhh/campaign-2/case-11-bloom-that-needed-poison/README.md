# HHH Campaign 2 · Core Case 11 — The Bloom That Needed Poison

**Case:** `HHH-C2-CASE11`
**Runtime source:** *Hunger, Harvest, & History*, Campaign 2 Level 4
**Setting:** Concord space, 2301 — **entirely fictional**. The karreth, the Concord, the Universal
Shielding Protocol, Concord Vault 7, Dr. Nova, Regulator Vess and every date, reading and record in
Sources A to E were written for the game. The only real-world material in the packet is Source F,
two published peer-reviewed studies about real organisms on Earth
**Instructional type:** `CORE_CASE`
**Version:** 0.1
**Status:** `DRAFT` — unreleased candidate
**Blueprint:** `hhh/blueprint/HHH_CURRICULUM_BLUEPRINT_v1.0.md`, Core Case 11
**Audit baseline:** `hhh/audit/HHH_MASTER_GAME_AUDIT_v0.1.md`
**Game commit:** `d9fc16baf272cb543c29cbd0c06ec85efad60be8`

The fifth unit of Campaign 2, and the first HHH case built as a **fictional record and policy
audit** rather than a historical one. Its culminating product is a **TAA Policy-Record Finding** in
two visibly separate parts: an in-world finding about which record best explains a policy change,
and a separate statement of what real radiation research does and does not prove about a case that
was written. Produced against curriculum main
`a25df261a9db0d0e8f4b0001a4bba3796bcaa0dc` and the approved Blueprint.

## Candidate state

| Gate | State |
| --- | --- |
| Package status | `DRAFT` |
| Owner review | `OWNER_REVIEW_NOT_STARTED` |
| Print status | `NOT_RUN` |
| Release record | none — no `history/` directory exists |
| Approval record | none |

**This candidate is unreleased.** No owner visual review has been performed, no physical print test
has been run, and no approval or release record exists. Nothing in this package may be read as a
claim that either gate has been met.

Production is HTML-only. No canonical PDF artifact exists, PDF generation is not a release gate, and
any PDF exported from the browser is noncanonical and carries no accessibility guarantee.

## Game-baseline note

The Phase 1 Master Game Audit read C2 L4 at game commit
`9b8545ed6ecf98b337326390400076e36789e056` and raised two findings against it. The audited game
commit and the current game commit are **two distinct facts** and are recorded separately in the
task registry; neither is overwritten with the other.

| Finding | Class | What this package does |
| --- | --- | --- |
| `HHH-GAME-C2L4-001` | `CURRICULUM_QUALIFICATION_REQUIRED` | Carried in full. The game's fun fact can sound stronger than settled science when it describes a melanized fungus as converting gamma radiation into usable energy. The packet prints the documented results as results and the energy-harvesting idea inside a separately bordered block declaring `data-evidence-layer="real-interpretation"` and the visible status `RESEARCH INTERPRETATION · NOT SETTLED`, quoting the authors' own hedging. **No C2 L4 runtime remediation is required for this curriculum build.** |
| `HHH-DOC-C2L4-001` | `NONBLOCKING_POLISH` | **Not fixed here.** The game README still describes Campaign 2 using "radiation hormesis" while the shipped runtime is the fictional karreth case. That is handled separately under PMO control. The curriculum does not depend on the README wording: no role quotes it, no role uses the phrase, and the case is described from the runtime and the audit's own static content inventory instead. |

The game repository is read-only for this work. The game is not modified, the game audit is not
reopened, no game remediation is initiated, and the shared remediation tracker is untouched.

## Central learning goal

Evaluate conflicting fictional policy records by corroborating observation, telemetry, archived
testimony and chronology, then distinguish what real-world radiation research can illuminate by
analogy from what it cannot establish about the fictional case.

**Guiding question.** Which record best explains why the Universal Shielding Protocol changed, and
what can real radiation biology help us understand without turning the karreth story into real
science?

**The correct in-world record** is the **Diagnosis Record**: the bloom was being harmed by the
universal Protocol, investigators determined that it required radiation, and the Protocol was later
amended to grant an exemption. It is best supported because two independent case sources report the
amendment, because the bio-scan and the telemetry together exclude every other explanation inside
the case, and because the chronology holds — diagnosis 2299, amendment 2300.

## The two-layer truth system

This case holds two truth domains. They may be compared. They may **never** be merged.

| Programmatic value | Visible status | What it covers |
| --- | --- | --- |
| `fictional-case` | `FICTIONAL CASE EVIDENCE` | Sources A to E and everything inside them. Sublabels: `IN-WORLD OBSERVATION`, `IN-WORLD TELEMETRY`, `FICTIONAL ARCHIVE PLAYBACK`, `FICTIONAL TESTIMONY`, `FICTIONAL POLICY RECORD` |
| `real-documented` | `DOCUMENTED REAL-WORLD SCIENCE` | Source F — the two published studies |
| `real-interpretation` | `RESEARCH INTERPRETATION · NOT SETTLED` | The marked energy-harvesting block inside Source F |
| `curriculum-model` | `CURRICULUM-ORIGINAL SCHEMATIC` | Figures 1 to 4 |

**The non-merger rule, printed in both learner editions.** Real research can help a learner compare
mechanisms or decide what to ask. It cannot prove that the karreth exist, that the Concord exists,
that the case chronology happened, that the Protocol changed, that any fictional testimony is
authentic, or that the fictional mechanism is real biology. Fictional case evidence can settle a
question inside the case and can never establish a fact about the real world.

**The title boundary.** "Needed poison" is the game's phrase for a story. Both learner editions
print that ionizing radiation is not generally beneficial, harmless or biologically required, and
that no value in the fictional case is a real-world dose.

## Source certification

Exactly **two** real-world sources support everything this packet claims about the real world.
Nothing else in the packet is a claim about the real world at all.

| Source | Certified for | Limit |
| --- | --- | --- |
| Dadachova, Bryan, Huang, Moadel, Schweitzer, Aisen, Nosanchuk & Casadevall, "Ionizing Radiation Changes the Electronic Properties of Melanin and Enhances the Growth of Melanized Fungi", *PLOS ONE* 2(5): e457, 23 May 2007, DOI `10.1371/journal.pone.0000457` | The three species studied (*Cryptococcus neoformans*, *Cladosporium sphaerospermum*, *Wangiella dermatitidis*) in melanized strains and melanin-free mutants; the change in melanin's measured electronic properties including the roughly four-fold rise in electron-transfer capacity; the growth and carbon-uptake differences under the stated exposure of about 500 times background; and that the authors raised the possibility of melanin participating in energy capture | **The energy-harvesting reading is the authors' own cautious suggestion, not a result.** They write that they "cautiously suggest" melanin *may* confer such an ability and state the need for further investigation to ascertain the mechanism. Radiosynthesis is not taught as a settled pathway. The paper certifies nothing about dose thresholds, nothing about organisms it did not study, and nothing whatever about the karreth |
| Cox & Battista, "*Deinococcus radiodurans* — the consummate survivor", *Nature Reviews Microbiology* 3(11): 882–892, November 2005, DOI `10.1038/nrmicro1264` | That the organism endures ionizing radiation which can produce hundreds of DNA double-strand breaks; that it compensates by limiting DNA degradation and restricting fragment diffusion so genetic integrity is preserved and repair proteins work more efficiently; and that the review itself states relatively little is known about the biochemical basis | Used for **one bounded contrast only**: radiation resistance is not radiation dependency, and survival is not a metabolic requirement. Not a source for radiation hormesis, for dose thresholds, or for other organisms |

### Declared variance from the design brief's illustrative list

The locked design's illustrative description of *Deinococcus* survival mechanisms included
oxidative-damage protection. The cited review's own abstract supports DNA repair, limiting DNA
degradation and restricting fragment diffusion, and does **not** state the oxidative-damage account;
the protein-oxidation perspective belongs to later literature this packet does not consult. No
learner-facing claim of oxidative-damage protection is therefore made anywhere, and the Teacher
Guide records in print that this packet certifies no claim from that literature. Adding the point
would require a second certified source, which is a PMO decision rather than an implementation one.
Both hard rules the design locks — resistance is not dependency, and resistance is not a metabolic
requirement — are carried in full.

## Structure

Eight numbered tasks, in the locked order, identical across all four roles.

| # | Title | Family |
| --- | --- | --- |
| 1 | Build the Case Vocabulary | vocabulary |
| 2 | Set the Record Question | provisional framing |
| 3 | Separate the Evidence Layers | H10 source-status matrix |
| 4 | Reconstruct the Policy Timeline | H11 policy chronology |
| 5 | Audit the Ratification Record | H9 provenance and corroboration |
| 6 | Test the Competing Records | H9 competing-record comparison |
| 7 | Issue the Policy-Record Finding | culminating product, Part A |
| 8 | Draw the Analogy Boundary | culminating product, Part B |

### Task 2 is deliberately not keyed

It records a provisional record question and a provisional reading, taken before the real-science
brief arrives and before anything is settled. There is no correct answer to it and none is supplied.
The Answer Key addresses it explicitly with a printed note rather than omitting it silently, and
omits its heading without renumbering; every later Answer Key section keeps its Student number and
exact visible title.

### CER is deliberately not used

Canonical CER is explicitly declined. A claim–evidence–reasoning structure risks collapsing the two
truth layers into one, which is the single failure this case exists to prevent: a learner reaching
for the real research as evidence for the in-world claim. The Policy-Record Finding keeps Part A and
Part B in two separately titled, separately bordered blocks, and Part A's five obligations stay
separately visible and separately scored. No role renders the shared canonical CER component and no
role declares a CER contract.

### No exact-match word bank

All seven definitions are printed beside the applied statements, so Task 1 is application rather
than constrained recall and the shared exact-match word-bank contract does not apply. Six terms are
slotted; *analogy* is deliberately not slotted in Task 1 because it is used and scored in Task 8,
and the Answer Key records that decision rather than leaving it to read as an omission.

### The sixty-minute classroom route

Approximately sixty minutes **in total**: launch (3), the required source reading (9), all eight
tasks (46) and the close (2). The reading sits inside the sixty minutes rather than being an
allowance added to them, and the printed procedure adds up to sixty on its own. Gameplay is not
inserted into the route.

### Role page counts

Roles and page counts: Student 8 · Teacher 7 · Answer Key 4 · Accessible 10.

Those are the locked targets, met exactly. Zero overflow in every role, in colour and in
grayscale.

## Figures

Four deterministic HTML/CSS figures. No generative imagery is used as a data source and none is
present. **No geographic map is created.**

| # | Figure | What it does, and what it deliberately does not do |
| --- | --- | --- |
| 1 | Fictional vault mechanism schematic | Five numbered stages from the shielded vault to the failing bloom. Prints `FICTIONAL VISUALIZATION · NOT TO SCALE` and states that it diagrams a story rather than any Earth organism |
| 2 | Policy chronology rail | Six dated stops, plus one separately labelled `DISPUTED PLACEMENT` band carrying the Ratification Record's claim **in the same chrome as the rail**, so nothing about the styling reveals whether the claim holds. Prints that every date is fictional and that the figure does not answer where the claim belongs |
| 3 | Competing-record comparison | Three candidate records in identical chrome with the sources that can test each. Prints that each card carries a claim rather than a finding and that it does not say which one survives |
| 4 | Analogy boundary panel | Two columns, `WHAT REAL RESEARCH DOCUMENTS` against `WHAT IT DOES NOT ESTABLISH ABOUT KARRETH`, printed as *kinds* of statement rather than case-specific answers, so it frames Task 8 without supplying it |

## The no-game dossier

Campaign 2 curriculum is complete without playing the game. Every assessed task can be performed
from the packet alone.

| Packet source | Runtime status |
| --- | --- |
| A · karreth bio-scan | runtime-required |
| B · vault telemetry cross-reference | runtime-required |
| C · Nova archive playback | runtime-required |
| D · Regulator Vess statement | runtime-required |
| E · Ratification Record | **runtime optional/insight — elevated to curriculum-required** |
| F · real-science analogy brief | not in the runtime at all |
| Figure 3's three candidate record cards | printed in both learner editions |

**The elevation is a curriculum requirement only.** The locked H9 provenance and H11 chronology work
depends on the Ratification Record, and a player can finish the runtime level without ever having
found it, so the packet supplies it in full and makes it required. Nothing about the game is
rewritten and no runtime gate is asserted to change.

The corridor viewport survey remains optional and **unassessed** and is deliberately not reproduced.
The Pattern interject is campaign narrative, is unassessed, and is not reproduced.

## Standards

| Standard | Status |
| --- | --- |
| C3 D3.2.6-8 — evaluate the credibility of a source by determining its relevance and intended use | Directly assessed |
| CCSS RH.6-8.8 — distinguish among fact, opinion, and reasoned judgment in a text | Directly assessed |
| C3 D2.His.14.6-8 — explain multiple causes and effects of events and developments in the past | Supporting |
| CCSS WHST.6-8.1 — write arguments focused on discipline-specific content | Supporting |

Radiobiology is **contextual support only** and is claimed at no standards status.
**No NGSS performance expectation is claimed at any status.** The case uses real radiation research
as material to evaluate; no task asks a learner to construct a scientific explanation, model a
natural system or analyse scientific data. Do not inflate this list.

## Declared Accessible adaptations

Five scored differences, and only five. All five parts of Part A and both columns of Part B are
parity obligations.

| Task | Adaptation | Why it is not a leak |
| --- | --- | --- |
| 3 | The source column is supplied for all four rows and the schematic row is worked in full | The reduced row is the one that establishes nothing on its own; source attribution is bookkeeping rather than assessed reasoning |
| 4 | Two of four attribution rows supplied | The corroborated pair for the amendment is still the learner's, and Part C — the hinge of the case — is untouched |
| 5 | The provenance row is worked as an example | It establishes a fact about the document rather than about its claim; the chronology and corroboration conflict is still the learner's to find |
| 6 | One believable-half cell modelled, on the Falsified Exemption | It belongs to a record that fails, and it is its believable half rather than its failure, so no rejection and no choice is supplied |
| 8 | A worked example using desert plants and a novel | It uses no content from this case at all, so the move is modelled with none of the assessed answer supplied |

## Semantic regression contract

Five **closed** negative classes guard the five collapses this case must not permit:
`realResearchProvesKarreth`, `fictionalValueAsRealMeasurement`, `radiosynthesisSettled`,
`toleranceIsDependency` and `appearanceProvesAuthenticity`. Each is anchored to a named subject
register and requires an affirmative, unnegated predicate; none enumerates synonyms for an open
concept. Every class ships with negative controls it must flag and positive controls it must not.

**This guard makes no claim of semantic completeness.** It is a defence against five known
misconceptions, not a proof that every possible bad paraphrase has been caught. The positive
structural requirements — checked against markup rather than prose — are what carry the audit
obligation, and manual cross-role review remains required.

Registered exemptions are concept-scoped rather than blanket: `teacher-misconception` (Teacher),
`answer-key-tested-claim` and `answer-key-floor` (Answer Key), plus two structural selectors,
`[data-fictional-data]` and `[data-record-claim]`.

## Validation

| Validator | Result |
| --- | --- |
| `apps/curriculum-editor/tests/validate_hhh_case11_bloom_that_needed_poison.py` | **PASS 558/558**, including 15 mutation controls (30 assertions: each protection is asserted to hold on the real package and to fail on its own deliberate defect) |
| `apps/curriculum-editor/tests/validate_static.py --skip-mutation-tests` | **PASS 815/815** |
| `shared/validation/validate_hhh_activation.py` | **PASS**, 15 units, 13 editor-ready |
| `shared/validation/validate_canonical_case_structure.py` | **PASS**, 26 cases, no failures |
| `shared/validation/validate_layout_overrides.py` | **PASS**, 26 cases |
| `shared/validation/validate_release_integrity.py` | **PASS 988/988** across 26 registered cases |
| `shared/validation/run_curriculum_browser_harness.py` | **PASS 2790/2790**, zero JavaScript errors |

Regression against released units: HHH Cases 04, 05, 06, C1 Synthesis, 07, 08, 09 and 10 all pass
unchanged, and the shared operational test suite passes 27/27.

**Browser-harness note.** The stock runner could not launch on this machine: no bundled
`chrome-headless-shell` exists for the installed Playwright build. That is an environment
limitation, not a harness timeout and not a Case 11 defect. The repository's own runner was
imported unmodified from a temporary local wrapper that defaults the launch channel to system
Chrome; the wrapper is not committed. No repository tooling was changed to obtain the result.

### Two registration edits outside the unit

Activating a package-backed case requires two entries in the browser harness's audited
per-case eligibility maps, one Accessible and one Student. The harness holds those literally on
purpose, and a case absent from them silently receives zero resize-eligibility, layout-panel and
invalid-default coverage — the defect its own comment records. Cases 07 to 10 each added their
own pair in exactly the same way; this candidate adds `"HHH-C2-CASE11": 15` to both.

## Preservation

This candidate adds one new unit, one registry field and two per-case entries in the browser
harness's eligibility maps. It changes no released HHH case, no SSS source, no shared contract, no
shared validator, no shared rendering code and nothing in the HHH game repository. Cases 07 to 10
are byte-preserved.
