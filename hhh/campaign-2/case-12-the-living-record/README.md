# HHH Campaign 2 · Core Case 12 — The Living Record

**Case:** `HHH-C2-CASE12`
**Runtime source:** *Hunger, Harvest, & History*, Campaign 2 Level 5
**Setting:** First Garden, Earth, 2387 — **entirely fictional**. The First Garden, the Concord summit,
Dr. Nova, Delegates Kess, Vorn-Shael and Ilreth-Mar, the severed network and every reading in Sources
A to E were written for the game. The real-world material in the packet is Sources F, G and H, four
published peer-reviewed studies about the real world
**Instructional type:** `CORE_CASE`
**Version:** 0.1
**Status:** `APPROVED_STABLE` — released v0.1, owner-approved 2026-08-24
**Blueprint:** `hhh/blueprint/HHH_CURRICULUM_BLUEPRINT_v1.0.md`, Core Case 12
**Audit baseline:** `hhh/audit/HHH_MASTER_GAME_AUDIT_v0.1.md`
**Game commit:** `d9fc16baf272cb543c29cbd0c06ec85efad60be8`

The sixth and final Core Case of Campaign 2, and the first HHH case built as an **evidence-status and
scientific-claim audit**. Its culminating product is a **Qualified Evidence-Status Finding** in six
visibly separate parts. Produced against curriculum main
`1db5509724687964023a0f2038e164424f591fe9` and the approved Blueprint.

Roles and page counts: Student 12 · Teacher 7 · Answer Key 5 · Accessible 12.

## Release state

| Gate | State |
| --- | --- |
| Package status | `APPROVED_STABLE` |
| Owner review | `OWNER_REVIEW_PASS` |
| Print status | `PASS` |
| Approval date | 2026-08-24 |
| Owner | Nate / Owner |
| Release record | [`history/release-v0.1.json`](history/release-v0.1.json) |
| Approval record | [`history/CASE12_OWNER_APPROVAL_v0.1.md`](history/CASE12_OWNER_APPROVAL_v0.1.md) |

The owner gave **one statement**, and that one statement covered both gates:

> All approved including printing.

Recorded exactly as given, in the approval record, the release record and here. Its approved
interpretation is only that the owner's on-screen/content/visual review passed and that the owner's
print review passed. It is deliberately **not** split into two invented per-gate quotations, and no
per-gate approval token is attributed to the owner of this case. **No print method is asserted** — the
owner supplied no browser, printer, printer model, print scale, paper type, paper size, colour or
grayscale physical-print mode, print setting or PDF workflow, and none is inferred anywhere in this
release.

### The owner-approved printable baseline is not the certified-source commit

**Owner-approved printable baseline:** `5d3d8fe87f220d2d5c63e257e57bff5048d1c5b0`

That is the exact commit the owner reviewed and approved, including printing. Release conversion moves
**no printable byte**: `content.html`, `presentation.css` and `layout-overrides.json` are
byte-identical to it. Only `task-registry.js` is restamped, in exactly two of its 1,125 leaves —
`status` `DRAFT` → `APPROVED_STABLE` and `ownerReviewStatus` `OWNER_REVIEW_NOT_STARTED` →
`OWNER_REVIEW_PASS` — and neither leaf renders on any printable page.

Because the released `task-registry.js` bytes are **created by release conversion**, the complete
released four-source byte set cannot exist at the printable baseline. The commit whose tree first
carries all four released hashes is the release-conversion commit, and that is what the release
record's `canonicalSourceApprovalCommit`, `originalReleaseApprovalCommit` and
`formerArtifactRecoveryCommit` name. The two commit identities are separate facts throughout this
release and are never equated.

| Source | Owner-approved at `5d3d8fe` | Released |
| --- | --- | --- |
| `content.html` | `41a438ec…` | unchanged |
| `presentation.css` | `6630647e…` | unchanged |
| `layout-overrides.json` | `4bec64bb…` | unchanged |
| `task-registry.js` | `761cf89b…` | `59681b74…` — lifecycle stamp only |

**Certified-source commit:** `329fd821a43930515037c4cc939eefae10cc3652`

That is the release-conversion commit, and it is **proven, not assumed**, to be the first commit in
the Case 12 line whose tree carries all four released hashes: the original candidate and the next four
commits carry 0 of 4, the recomposition `fb562e6` carries 2 of 4, the owner-approved printable
baseline `5d3d8fe` carries 3 of 4, and `329fd82` carries 4 of 4.

Production is **HTML-only**. The canonical sources are the four files under `source/` plus this
README and the two records under `history/`. No generated role HTML, complete-editor HTML, PDF or
screenshot is committed for this case. **No canonical PDF exists, is required or is approved**, and no
owner-approved bundle exists or is claimed; the engineering print harness that renders PDFs on the
validation machine is a parity measurement, not a release artifact.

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
| F2 | Strullu-Derrien, Wightman, McDonnell, Gareth Evans, Fercoq, Kenrick, Ferrari & Schornack, "An arbuscular mycorrhiza from the 407-million-year-old Windyfield Chert identified through advanced fluorescence and Raman imaging", *New Phytologist* 249(1): 448–459 (2026), DOI `10.1111/nph.70655` | PubMed record 41222019 and the open-access full text at PMC12676081 (CC BY); abstract and body read for the certified claims |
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
| The runtime fun fact says "likely more than 450 million years ago, a date scientists infer rather than observe" | The packet certifies **how deep-time inference is constructed when the fossil record is sparse**, and **prints no numeric inferred origin date in any role**, because no source in the certified estate establishes a figure. Figure 1 draws the inferred interval deliberately open-ended and says so in words. |
| The candidate additionally printed the proposition *the partnership is older than the oldest fossil that preserves it* | **Withdrawn.** The certified estate supports the method of reconstruction, not that comparative-age statement. Every role now prints the method claim instead, the 2018 review carries the proposition on its limitation side, and `deepTimeBoundary.inferredSide.withdrawnClaim` records the withdrawal. |

**Why the fourth source was necessary, and exactly what it is allowed to do.** The locked design
requires the curriculum to teach that deep-time reconstruction is *inference* and to keep it visibly
separate from the 407 Ma fossil. The three locked core sources do not support the inference side of
that distinction: H17 and H18 address common mycorrhizal networks rather than deep time, and H19
establishes the fossil and states that the geological record is sparse but does not set out the
phylogenetic basis of the reconstruction. Without a fourth certified source the packet would have had
to drop the inference half of Task 3, which the locked design forbids, or assert it from general
knowledge, which the brief forbids. This review is the minimal addition that closes the gap: same lead
author as the certified fossil source, same journal, peer-reviewed, and carrying a dedicated section
on the limits of palaeontological versus genetic approaches.

**Its role is narrowly locked to one proposition class: how deep-time inference is constructed when
the fossil record is sparse.** It may support that the fossil record is sparse and incomplete, that a
chronology cannot be read from one specimen alone, that researchers combine palaeontological evidence
with calibrated phylogenetic trees and phylogenomic or genomic evidence, and that the resulting
reconstruction is inference rather than direct observation. **It is not used to print or certify the
proposition that the partnership is older than the oldest fossil that preserves it**, and no role
prints that proposition. No other claim in the packet rests on this source. **Adding it to Case 12's
certified estate does not amend the frozen audit bibliography, and nothing here claims that it
does.**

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

**That sequence is now identical in both learner editions and is asserted structurally.** The
Accessible edition previously placed Task 2 *after* the real-science brief and below Figure 2, so the
learner was shown the two-claims figure — which qualifies the very question Task 2 asks — before
recording an initial position. Task 2 now sits after the optional-context card that closes the
fictional dossier and before the first real-science source card in both editions, and the scoped
validator asserts that ordering from the markup anchors (the optional-context container, the first card
carrying a real-world evidence layer, the two real-science figures) rather than from page numbers.

### No learner-facing grading commentary

Under `CONTENT_ORDERING_AND_ACCESSIBLE_FLOW v1.0.2`, read strictly, **the teacher controls grading**,
so no Student or Accessible surface explains a task's assessment status. The learner pages carry
instructional use — *there is no right answer here*, *this card is optional*, *nothing on these pages
depends on it* — and nothing about scoring. The formal diagnostic and not-assessed statuses live in the
task registry, the Teacher Edition and internal metadata. A closed negative class in the scoped
validator scans **rendered learner text only**, so production-only metadata that legitimately records
those statuses is untouched.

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

Student 12 · Teacher 7 · Answer Key 5 · Accessible 12. Teacher holds its seven contract functions on
seven pages, and the Answer Key holds five.

**These counts are a measured result, not a target.** Every page in every role was rendered in the
editor at print geometry and its content height read directly from the browser.

**The geometry these counts were composed against was corrected first.** The case had been declaring
padding on `.page-frame` using the same margin variables the shared editor shell already applies as an
absolute inset, so every printable margin was applied twice: the content band measured **624 × 840 px**
inside a 1 in effective inset instead of the canonical **720 × 936 px** inside 0.5 in. The duplication
was removed at `a2bb933`, but the page containers had been hand-composed against the wrong band and
were left carrying 141–588 px of unused height each. This pass recomposed them against the corrected
720 × 936 band. Nothing was rewritten, shortened, resized or reordered to achieve it. What that means
is not identical across the four roles, so it is stated per role:

| Role | What the recomposition did to it |
| --- | --- |
| Student | **Content-neutral repagination.** The ordered block sequence is byte-identical and only the page containers those blocks sit in changed; the page-derived `data-persist-id` prefixes on editable paragraphs were re-derived from the result. |
| Accessible | **Content-neutral repagination**, on exactly the same terms. |
| Answer Key | Instructional content is unchanged **except** the `div.task-block` separation wrapper recorded below, which was already approved as a defect fix rather than a recomposition. |
| Teacher | Instructional content is unchanged **except** the page-derived strand-navigation references, which were updated to point at the recomposed learner pages. Sources D, F, G and H moved; the strand table now reads D → Student 4 · Accessible 3, F → 5 · 5, G → 6 · 6 and H → 6 · 6. These are page references, not instructional claims, but they are not page containers either, so they are recorded here as a change to Teacher content. |

The measured fill after recomposition, against the corrected **936 px** content band:

| Role | Pages | Was | Fullest page | Tightest reserve | Largest reserve |
| --- | --- | --- | --- | --- | --- |
| Student | 12 | 14 | `student-record-07` 869 px | **67 px** | 476 px (`student-record-01`) |
| Teacher | 7 | 7 | `teacher-guide-05` 802 px | **134 px** | 358 px (`teacher-guide-06`) |
| Answer Key | 5 | 5 | `answer-key-03` 775 px | **161 px** | 446 px (`answer-key-02`) |
| Accessible | 12 | 15 | `accessible-record-10` 824 px | **112 px** | 480 px (`accessible-record-12`) |

For scale, the released HHH Campaign 2 cases measured on the same machine and the same corrected
geometry ship tightest reserves of 11.7 px (Case 09), 0.0 px (Case 10) and 0.2 px (Case 11). Case 12's
tightest page carries roughly four and a half lines of body text of clearance, so no page in this
release is packed near the boundary that earlier pagination work correctly refused.

### Why Teacher and Answer Key did not move

Both were re-derived independently, not carried over. Under the corrected band a search over every
legal page boundary returns the seven Teacher pages and the five Answer Key pages **already authored**,
at exactly the boundaries already authored, as the minimum for each role. Teacher cannot reach six: no
two adjacent contract functions fit on one page together. The Answer Key cannot reach four: every
four-page arrangement leaves a page with 51 px or less. Seven and five are therefore measured results
here in the same sense the learner counts are, and the seven-function Teacher architecture is intact.

### How the learner editions were recomposed

Blocks were never split, reordered or edited. A task is never divided across a page, a figure never
leaves the source card it is drawn from, and no section heading is left at the foot of a page without
the material it introduces — except where the authored design already did so deliberately, at *the
real-science brief · part 1*, whose heading and directions close the Task 2 page exactly as before.

| Role | Old → new |
| --- | --- |
| Student | 14 → 12. Sources D and E, the optional card and Task 2 now share a page; Source F and Figure 1 share a page; the part-2 heading, Sources G and H share a page; Figure 2 opens the Task 3 page. |
| Accessible | 15 → 12. Source B and Figure 4 join the part-2 heading and Sources C and D; Source E, the optional card and Task 2 share a page; the real-science heading, Source F and Figure 1 share a page; the part-2 heading, Sources G and H and Figure 2 share a page; Figure 3 joins the Task 4 page. |

The Accessible edition is no longer the longer of the two learner editions by three pages. Under the
wrong band it needed 15 because Accessible blocks are individually taller and almost nothing paired;
at 936 px the same blocks pair, and the edition holds the same supports, the same response areas and
the same task order on 12 pages. Every declared support, the independent culmination, the Task 2 before
real-science evidence rule and the optional-card placement are unchanged.

### Response areas: one enlarged, the rest deliberately not

The corrected band frees roughly 1,200 px across the Student edition and 1,400 px across the Accessible
edition. Under `BALANCED_PAGE_FILL_AND_VERTICAL_RHYTHM v1.0.2` that surplus is spent, in order, on task
separation, then on genuinely undersized multi-line work areas, then on internal padding, and what
remains is preserved as intentional reserve.

The first two steps applied; internal padding was not touched, and what remained is preserved as
reserve. **Every response area in this case is sized from the response its prompt asks for, not from
the space left on the page** — that is the stated rule at the head of the response section in
`presentation.css`. Correcting the page geometry changed how much paper is left over; it did not change
what any prompt asks a learner to write. Enlarging a field because more paper exists would be the fill
tactic the amendment prohibits, and no field was enlarged on that basis.

**One field was undersized against its own prompt, and it was corrected.** Student Task 6 asks for a
verdict *and* the reason *and* the source letter the verdict rests on, and the Answer Key exemplars for
it run to two sentences. The four `t6-r*` reason cells rendered at **84.9 × 48.0 px** — narrower and
shorter than the Accessible cells carrying the identical obligation, at 141.1 × 51.8 px. That is the
amendment's second step, not the fill tactic it prohibits: the field was smaller than the response its
own prompt asks for, independently of how much paper page 10 had left. The reason column is now sized
from that obligation rather than from what the statement column leaves over, and the cells render at
**137.8 × 61.4 px**. Accessible Task 6 was raised in step, to 141.1 × **65.3 px**, so the Accessible
edition remains at least as usable as the Student edition for the same obligation in both dimensions.
The verdict cells are untouched at 33.8 × 28.8 px, because a one-word classification is what they ask
for. `student-record-10` still closes with 410 px of reserve and `accessible-record-10` with 112 px, so
neither page was filled to its boundary. No other response area, `minPx` floor or `maxPx` ceiling was
changed, and no prompt, statement, verdict option or Answer Key exemplar was touched.

The separation clause did apply, and found a real defect. The Answer Key pairs Tasks 1 and 3 on page 1
and Tasks 5 and 6 on page 3, and in both places the second task heading sat **2.1 px** below the
previous task's closing note — two numbered tasks running straight into one another. The case already
declared the separation value for this, `.task-block`, but never used the class, so the rule was dead.
Each second task is now wrapped in `div.task-block`, exactly as Case 11 wraps the identical Answer Key
pair. The separation has to sit on a wrapper rather than on the heading: the shared protected printable
components own `.task-heading` spacing with `!important`, and the shell replaces the authored heading
placeholder with its own generated element, so no case rule can reach the heading. Measured effect,
+9.4 px on each of the two pages: `answer-key-01` 739.8 → 749.2 px, `answer-key-03` 765.7 → 775.1 px.

### Remaining reserve, and why it is structural

`student-record-01` and `accessible-record-01` carry 476 px and 454 px. These are the orientation
pages: student identification, the mission title block, the guiding question and the seven-band
source-status notice, with no response area on them. Released HHH Accessible first pages carry 397 px
(Case 11), 444 px (Case 10) and 511 px (Case 09) of the same reserve.

The remaining large reserves — Student pages 10 and 12, Accessible pages 9 and 12 — are each a single
numbered task on its own page. **A task is never split across a page**, and this case's tasks are
individually large: an eight-source contribution-and-limitation matrix, a ten-claim status convergence,
a six-part culminating finding. No two consecutive tasks fit on one 936 px page together, so each takes
one. Filling those pages would mean splitting a task or enlarging a response beyond what its prompt
asks. Both are refused.

**The learner counts now sit close to the design brief's targets of approximately 8 and 10, reached
without removing assessed content, shrinking a response area, reducing a type size or deleting a
scaffold.** Closing the remaining gap would require reducing a locked obligation, which is a PMO
decision rather than an implementation one.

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

**Delegate Ilreth-Mar remains optional and, in the teacher-facing record, unassessed.** The runtime
insight source is retained in both learner editions as clearly marked optional context under the
printed label `OPTIONAL CONTEXT - NOT REQUIRED`, inside a `[data-optional-context]` container, telling
the learner the instructional fact — the card is optional and nothing on those pages depends on it —
and no grading policy. The formal not-assessed status lives in the Teacher Edition and the task
registry, where the teacher who controls grading reads it. The card is **deliberately not elevated**
to a sixth required curriculum strand. No task obligation, Answer Key exemplar, acceptable-variation note or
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
| Task 4 Source A row modelled, four contribution cells prefilled | declared-reduction | **ten of sixteen cells** completed by the learner — three contribution cells and seven limitation cells; **every limitation cell except the worked example's remains the learner's** |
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
5. **Inference → direct observation** — the reconstructed earlier history presented as fossil evidence.
6. **Fictional repair → real treatment proof** — cross-zone inoculation asserted as an established real-world intervention.
7. **Optional game evidence → required curriculum evidence** — Ilreth-Mar silently becoming necessary for a scored answer.
8. **Case 12 → Capstone lifecycle** — Case 12 records asserting future Capstone or later-unit state.

### Two guards were repaired against reproduced false negatives

A closed class only protects what it actually reaches. Two did not, and both were rebuilt.

**`fossilAgeAsOrigin` now covers every predicate it declares.** The class named *origin, began, begun,
first appeared, first evolved, first arose, started, came into being*, but a fossil-context carve-out
re-stated a **shorter** copy of that list, so any collapse reached through *began*, *begun*, *first
arose*, *started* or *came into being* was silently exempted whenever a fossil word appeared in the
same sentence. The origin register is now declared **once**, as `ORIGIN_PREDICATE`, and is both the
class predicate and the only such list; the carve-out is gone, because a sentence that merely dates
the specimen carries no origin predicate and never reached the class in the first place. Three new
negative controls — *began*, *first arose*, *started* — are rejected, and the shipped package still
passes.

**Block-level guards no longer accept a disclaimer from an unrelated sentence.** The 407 fossil-context
guard skipped any block containing a bare `not` anywhere in it; it now skips only a **declared**
exemption container (`data-semantic-exemption`, `data-tested-claim`, `data-fictional-data`) or a narrow
refusal/misconception register. The whole-slope engineered-network guard tested the **whole block** for
a fiction qualifier; it now tests a bounded local unit — the sentence carrying the claim plus its
immediate neighbours — which is where a reader actually meets the qualifier. Both reproduced
false-negative forms are now rejected by their own mutation controls, and the legitimate shipped
content, whose qualifier genuinely sits in the neighbouring sentence of the same note, still passes.

These remain **bounded closed-class protections and no claim of semantic completeness is made.**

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

## Review and remediation provenance

Seven linear commits, zero merges. Case 12 carried a longer pre-approval line than any earlier
Campaign 2 case, through **four** separate defect classes and **five** independent gates. It is
recorded in full here, and in the approval record, so the release cannot be misread as a clean
one-pass story — **the original candidate did not pass its independent review, and neither did the
first remediation.**

| # | Stage | Commit | Outcome |
| --- | --- | --- | --- |
| 1 | Original implementation candidate | `2457a8f` | Authored against curriculum main `1db5509` and runtime baseline `d9fc16b`. |
| 2 | Independent implementation review | — | **`CASE12_INDEPENDENT_REVIEW_REMEDIATION_REQUIRED`** — did **not** pass; returned under PMO rulings A to D as findings R0 to R8. |
| 3 | Bounded remediation | `aecf17b` | Closed R0 to R8. Correction only; the case architecture was unchanged. |
| 4 | Independent remediation verification | — | **`CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_FAILED`** — not a clean pass; one remaining major defect: Teacher p7's strand-navigation table gave stale learner page references in both columns. |
| 5 | Teacher page-reference micro-remediation | `cdfb74b` | Corrected all eight references and added a guard that derives each strand's page from the authored learner structure, per edition independently. |
| 6 | Independent Teacher-reference verification | — | **PASS** — **`CASE12_TEACHER_REFERENCE_INDEPENDENT_VERIFICATION_PASS`** against `cdfb74b`. |
| 7 | Owner visual defect report | — | **`CASE12-OWNER-VISUAL-01`** — the printable page sat against the left edge of the editor preview workspace while every released HHH case centres it. |
| 8 | Centring correction | `8d0ac09` | Removed the case's `.workspace { display: block; }` override so it inherits the shared centred column. Printable geometry untouched. |
| 9 | Shared page-chrome correction | `a2bb933` | Owner-authorised follow-up. Same root cause: the case's `presentation.css` was written fresh rather than adopting the shared HHH chrome block. Cool `#f3f5f7` workspace instead of the shared parchment `#dedad3`, and `padding` declared on `.page-frame` over the shell's own absolute margin inset, so **every printable margin was applied twice** and the band measured **624 × 840 px** instead of **720 × 936 px**. |
| 10 | Correct-geometry recomposition | `fb562e6` | Recomposed the hand-authored page containers against the band that is actually there. Student 14 → 12, Accessible 15 → 12 as content-neutral repagination; Teacher 7 and Answer Key 5 re-derived independently and returned the pages already authored. |
| 11 | Independent recomposition verification | — | **PASS** — **`CASE12_CORRECT_GEOMETRY_RECOMPOSITION_INDEPENDENT_REVIEW_PASS`** against `fb562e6`. |
| 12 | Final owner-readiness micro-remediation | `5d3d8fe` | Student Task 6 reason cells sized from their own prompt, 84.9 × 48.0 → 137.8 × 61.4 px, Accessible raised in step to 141.1 × 65.3 px; README recomposition paragraph corrected where it had overclaimed on Teacher's behalf. |
| 13 | Final independent verification | — | **PASS** — **`CASE12_FINAL_OWNER_READINESS_INDEPENDENT_VERIFICATION_PASS`** against `5d3d8fe`. |
| 14 | Owner review, on screen and in print | — | **PASS** — `All approved including printing.` |

**Five independent gates, five exact disposition strings** — all recorded verbatim in the table
above and in the approval record: `CASE12_INDEPENDENT_REVIEW_REMEDIATION_REQUIRED` (stage 2), `CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_FAILED` (stage 4), `CASE12_TEACHER_REFERENCE_INDEPENDENT_VERIFICATION_PASS` (stage 6), `CASE12_CORRECT_GEOMETRY_RECOMPOSITION_INDEPENDENT_REVIEW_PASS`
(stage 11) and `CASE12_FINAL_OWNER_READINESS_INDEPENDENT_VERIFICATION_PASS` (stage 13). These are the exact strings the reviews returned, not
reconstructed or inferred labels. Stage 7's `CASE12-OWNER-VISUAL-01` is an **owner-reported defect
identifier, not an independent review disposition**, and is deliberately kept out of that set.

**Two of the five are failures, and they stay failures.** Stage 4 is not rewritten as a pass: the
bounded remediation `aecf17b` closed R0 to R8, its independent verification found the remaining
Teacher-page-reference MAJOR and returned `CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_FAILED`, and **that failure is what caused** the
Teacher-reference micro-remediation `cdfb74b`, which then earned `CASE12_TEACHER_REFERENCE_INDEPENDENT_VERIFICATION_PASS`. Failure → remediation →
later PASS, in that order. Earlier drafts of this release stated that Stage 4 had no exact token in
the available record; that was false, and the token has been restored from the original
independent-review report. No post-owner independent review was commissioned and none is claimed.

**Three of the four defect classes were invisible to every validator in the repository at the time.**
The stale cross-role page references, the left-aligned preview workspace and the doubled printable
margins each passed every structural, static and browser check that existed when they shipped. Each
now has its own guard in `apps/curriculum-editor/tests/validate_hhh_case12_the_living_record.py`, and
this release records the gaps rather than quietly closing them.

## Release validation

Measured at the release state on the validation machine, not assumed.

| Validator | Result |
| --- | --- |
| `apps/curriculum-editor/tests/validate_hhh_case12_the_living_record.py` | **PASS 594/594**, including 84 mutation controls (168 assertions: each protection asserted to hold on the real package and to fail on its own deliberate defect). See *Scoped-validator measurements* below for what each earlier figure was measured at, and for the assertion names that were retired |
| `apps/curriculum-editor/tests/validate_static.py --skip-mutation-tests` | **PASS 833/833** — unchanged from the owner-approved printable baseline, with an identical assertion-name set. This case was already chained into the static suite by the original candidate, so release conversion gained, lost and changed no static assertion |
| `shared/validation/validate_release_integrity.py` | **PASS 1051/1051** across 27 registered cases, all **27 fully certified**. Pre-conversion: 1021/1021 with 26 of 27 certified — Case 12 was then an uncertified `DRAFT`, and certifying it is what this release does |
| `shared/validation/validate_canonical_case_structure.py` | **PASS**, 27 cases, zero failures, 124 commit references checked (121 before; the increase is this release's own pins), 25 artifact recoveries, 25 artifact hashes, 15 prior-approved-release entries |
| `shared/validation/validate_hhh_activation.py` | **PASS**, 15 units, 14 editor-ready, 21 tracked game dependencies, 9 required blocking findings — unchanged, because activation tracks editor readiness rather than release lifecycle |
| `shared/validation/validate_layout_overrides.py` | **PASS**, 27 cases; Accessible 384 eligible / 701 locked, Student 296 eligible / 862 locked — unchanged, as `layout-overrides.json` is byte-identical |
| `apps/curriculum-editor/tests/test_hhh_operational_validation.py` | **PASS 27/27** |
| `apps/curriculum-editor/tests/test_corrective_release_lifecycle.py` | **PASS 39/39** — Case 12 is a first release, not a corrective reissue |
| `apps/curriculum-editor/tests/test_server_lifecycle.py` | **PASS 11/11** |
| `apps/curriculum-editor/tests/test_authoring_service.py` | **PASS 13/13** |
| `shared/validation/run_curriculum_browser_harness.py` | **PASS 2811/2811**, 0 JavaScript errors, assertion-name set identical to the owner-approved printable baseline |
| `apps/curriculum-editor/tests/run_pdf_tests.py` | **PASS 652/652**, assertion-name set identical to the baseline; Case 12 measures Student 12, Teacher 7, Answer Key 5, Accessible 12 at Letter with no trailing or blank page. **Engineering parity measurement only** — the PDFs are noncanonical, uncommitted, and did not stand in for the owner's print gate |
| Release-history schema | **PASS** — `history/release-v0.1.json` validates against `shared/implementation/case-release-history.schema.v1.json` with zero errors and no undeclared field, asserted directly by this case's scoped validator because the static suite's generic schema loop is still SSS-bound |
| `git diff --check` | clean across the whole release line |

### Scoped-validator measurements

Each figure below names the commit it is reproducible at, because the release line has three
commits and only one of them produces each number.

| Measured at | Scoped validator |
| --- | --- |
| `2457a8f` original candidate | 294/294 |
| `aecf17b` bounded remediation | 328/328 |
| `cdfb74b` Teacher-reference micro-remediation | 353/353 |
| `8d0ac09` centring correction | 354/354 |
| `fb562e6` correct-geometry recomposition | 361/361 |
| `5d3d8fe` owner-approved printable baseline | 363/363 |
| `329fd82` release conversion | **not reproducible** — at this commit the release record still carries its unresolved pin placeholders and the provisional `acceptedValidation` stub, so the validator cannot complete the release-record contract (it raises `KeyError` on an `acceptedValidation` entry the stub does not yet hold). Reproduced in a throwaway worktree at `329fd82`, not assumed. `329fd82` is the certified-source commit; it is **not** a validated 540/540 candidate |
| `b55e76e` pin resolution | **540/540** — the first commit at which the full release-state contract is measurable |
| `1336f6f` disposition-provenance correction | 561/561 |
| current tip | **594/594** |

**Five candidate-lifecycle assertion NAMES were retired and replaced**, and saying otherwise
would be imprecise. They were `the candidate is unreleased in the package`, `…in the task
registry`, `…in the shared registry`, `no history directory, release record or approval record
exists`, and `no owner review, print pass or certified byte set is claimed anywhere`. Each has a
released-state counterpart that asserts the same gate in the other direction — `the release is
recorded in the package` / `…in the task registry` / `…in the shared registry`, `the history
directory holds exactly the release record and the approval record` together with `exactly one
Case 12 release record exists in the tree`, and the whole release-record certification block.
Later passes retired a further handful of names as their subjects grew: `the one recorded
independent disposition survives in both records exactly` and `the four recorded dispositions are
preserved and none is denied` became five-disposition assertions once the fifth string was
restored.

**No instructional protection was removed at any step.** The semantic, strand-navigation,
source-status band, fossil-versus-inference, Capstone-firewall, CER, Accessible-parity, figure,
real-science-estate, optional-evidence, Answer-Key and grading guards all survive at their
baseline counts. The growth from 363 to 594 is release-state and release-truthfulness coverage.

Regression against released units, re-run after release conversion: Case 07 **PASS 671/671**, Case 08
**PASS 919/919**, Case 09 **PASS 1066/1066**, Case 10 **PASS 1602/1602**, Case 11 **PASS 706/706** —
each identical to its measurement at the owner-approved printable baseline, and each byte-preserved.

**Printable parity is measured, not asserted.** `content.html`, `presentation.css` and
`layout-overrides.json` are byte-identical to `5d3d8fe`, compared against that commit's own blobs.
`task-registry.js` differs in exactly two of its 1,125 leaves, proven by whole-object comparison with
identical key sets and identical top-level key order. All four role DOM hashes and all four role page
counts are identical at both trees, and the print harness returns the same 12 / 7 / 5 / 12 in both. The
only difference release conversion makes anywhere in the editor is its own non-printing authoring
status chip, which sits outside every `.page` element and is never printed.

**The SSS mutation suites were not run.** They are out of scope under the proportional validation
policy in `AGENTS.md`: this release changes no validation logic outside this case's own scoped
validator, no shared curriculum architecture, no shared rendering code and no release-integrity
behaviour, and those suites temporarily rewrite frozen SSS sources and cost hours. The omission is
recorded rather than silently assumed.

**Browser-runner environment.** This machine's `ms-playwright` cache does not hold the chromium
revision the installed Playwright build expects, so the stock invocation cannot launch. The
repository's harness was run **unmodified** from a temporary untracked scratchpad wrapper that only
defaults the launch channel to the locally installed browser; no repository tooling was changed and
the wrapper is not committed. This is an environment condition, not a Case 12 result, and it says
nothing about the owner's review or print environment.

## Preservation

Across its complete release line this case adds files under
`hhh/campaign-2/case-12-the-living-record/`. Outside that unit directory it touches **exactly four
paths**, and every one of them is Case 12-specific. **Release conversion itself adds no new
outside-unit path**:

1. `shared/implementation/case-registry.v2.json` — the `HHH-C2-CASE12` entry only. The original
   candidate added its `editorPackage` pointer; release conversion converted the same entry to the
   released lifecycle. Its identity, `displayOrder` 14, `displayLabel`, title, instructional type,
   version, editor shell and central workflow are all preserved, and no other registry entry moved.
2. `apps/curriculum-editor/tests/validate_hhh_case12_the_living_record.py` — this case's own scoped
   validator, newly added.
3. `apps/curriculum-editor/tests/browser-harness.html` — registration of the case in the two existing
   audited per-case eligibility maps, one Accessible and one Student. No prior-case entry was changed.
4. `apps/curriculum-editor/tests/validate_static.py` — the Case 12 scoped-validator chaining, added by
   the **original candidate** following the Cases 07 to 11 pattern exactly, with those invocations
   unaltered. Because the chaining was already there, **this release needed no chaining commit and
   makes no change to `validate_static.py` at all.**

Nothing else outside the unit is touched. This release changes no released HHH case, no SSS source,
no HHH Campaign 1 unit or Synthesis, no shared contract, no shared schema, no shared rendering code, no
shared validator other than those named above, no Blueprint, no Phase 1 audit, no static inventory, no
game-remediation tracker, and nothing in the HHH game repository. Cases 07 to 11 are byte-preserved.
The Program Capstone remains a planned registry reservation with no `editorPackage`, no history record
and no approval; **this release asserts nothing about its lifecycle.**

`shared/validation/validate_hhh_activation.py` is **not modified**: Case 12's `EXPECTED_UNITS` row and
its two `EXPECTED_DEPENDENCIES` entries already existed at the authorized parent, and adding the
`editorPackage` pointer moves the entry from planned to operational under rules that validator already
owns.
