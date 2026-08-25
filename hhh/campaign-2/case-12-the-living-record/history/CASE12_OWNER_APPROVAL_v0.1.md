# Core Case 12 — The Living Record — Owner Approval v0.1

**Case ID:** `HHH-C2-CASE12`
**Runtime title:** The Living Record
**Curriculum version:** 0.1
**Owner:** Nate / Owner
**Approval date:** 2026-08-24

The sixth and final Core Case of Campaign 2, and the first HHH case built as an
**evidence-status and scientific-claim audit**. Its culminating product is a **Qualified
Evidence-Status Finding** in six visibly separate parts, each scored on its own evidence
status, with the final synthesis scored on whether it holds those statuses apart rather
than averaging them into one confidence.

## Owner statement

The owner gave **one statement**, and that one statement covered both gates. It is
recorded here exactly as given and is deliberately **not** split into two invented
per-gate quotations:

> All approved including printing.

**Recorded exactly as given.** Its approved interpretation is only that:

- owner on-screen / content / visual review passed;
- owner print review passed.

One owner statement covered both gates. **No second owner quotation exists, and none is
manufactured here.** Earlier HHH cases were approved with two separate per-gate owner
statements; Case 12 was not, and no per-gate token phrase was invented to make this case
resemble them. Any per-gate approval token attributed to the owner of this case would be a
fabrication, and none appears anywhere in this release.

**No print method is asserted.** The owner supplied no browser, printer, printer model,
print scale, paper type, paper size, colour or grayscale physical-print mode, print
setting, PDF workflow or other print-environment detail, and none is asserted anywhere in
this release. No setting is inferred from any instruction the owner may have been given.
The engineering colour and grayscale render measurements recorded in the release record
are a separate internal measurement on the validation machine and are **not** a
description of the owner's review or print environment.

## Owner-approved printable baseline

```text
5d3d8fe87f220d2d5c63e257e57bff5048d1c5b0
```

This is the exact commit the owner reviewed and approved, including printing. It is the
printable baseline for this release.

Release conversion changes no printable source. `content.html`, `presentation.css` and
`layout-overrides.json` are byte-identical to that commit, and only `task-registry.js`
moves, in its two lifecycle keys, neither of which renders. The complete released
four-source byte set therefore **cannot** exist at the printable baseline: the released
`task-registry.js` bytes are created by release conversion, so the commit whose tree first
carries all four released hashes is the release-conversion commit. The two commit
identities are recorded separately and deliberately throughout, and conflating them is the
error this section exists to prevent.

## Owner-approved source hashes

These are the four source hashes **before** release conversion, at `5d3d8fe`.

| Source | SHA-256 at `5d3d8fe` |
| --- | --- |
| `content.html` | `41a438ecdc3d0eb911e1a455562436d037a8e5dfcba9c3c63df3392d1c996e4e` |
| `presentation.css` | `6630647e7f9c8a611f3c496b9ed17cc626502db8d59db933a6171489587543c4` |
| `task-registry.js` | `761cf89b083095b8a58bee5d7a8e925745255ef91ac8183ff3595e1d348ec459` |
| `layout-overrides.json` | `4bec64bbc2627072356849fa01320381b7f48d46df783490f5f8b52bda175ff7` |

The first, second and fourth are the released certified hashes unchanged. Only
`task-registry.js` is restamped by release conversion, to carry the two lifecycle keys, so
its **released** hash differs from its **owner-approved** hash:

| `task-registry.js` | SHA-256 |
| --- | --- |
| **Owner-approved** (at `5d3d8fe`) | `761cf89b083095b8a58bee5d7a8e925745255ef91ac8183ff3595e1d348ec459` |
| **Released** (after lifecycle stamp) | `59681b7462075cdaec62d83f1dc653a95599d824bce4a0e0c9046f9bd88a1a55` |

It is therefore **not** true, and is not claimed here, that the complete released
four-source byte set existed at the owner-approved baseline.

The restamp moves **exactly two of the registry's 1,125 leaves**, proven by whole-object
comparison against the blob read from `5d3d8fe`: `status` `DRAFT` → `APPROVED_STABLE` and
`ownerReviewStatus` `OWNER_REVIEW_NOT_STARTED` → `OWNER_REVIEW_PASS`. Key sets and
top-level key order are identical, and neither leaf renders on any printable page.

## No bundle is claimed

**No owner-approved bundle exists and none is claimed.** The release-history schema
requires no bundle field, so none is recorded. No bundle file is referenced by this
record, and no bundle is treated as release evidence. Implementation tooling is not
evidence of owner bundle approval.

## Gates

| Gate | Result | Owner evidence |
| --- | --- | --- |
| On-screen owner visual and content review | **PASS** | the single statement `All approved including printing.` |
| Owner print review | **PASS** | the same single statement `All approved including printing.` |

**No canonical PDF was produced, approved, or required.** Production is HTML-only. Any PDF
exported from a browser is noncanonical and carries no accessibility guarantee. PDF
generation is not a project release gate, and the engineering print harness that renders
PDFs on the validation machine is a parity measurement, not an owner-approved artifact.

## Classroom pages approved

| Role | Pages |
| --- | --- |
| Student Mission | 12 |
| Teacher Guide | 7 |
| Answer Key | 5 |
| Accessible Mission | 12 |
| **Total** | **36** |

Eight visible instructional tasks. Task 2 is deliberately non-keyable and is omitted from
the Answer Key without renumbering.

## Review and remediation provenance

Seven linear commits, zero merges. Case 12 carried a longer pre-approval line than any
earlier Campaign 2 case, through **four** separate defect classes and **five** independent
gates. The sequence is recorded here in full so the approval cannot be misread — in
particular, **the original candidate did not pass its independent review, and neither did
the first remediation.**

| # | Stage | Commit | Outcome |
| --- | --- | --- | --- |
| 1 | Original implementation candidate | `2457a8f21cdcdbc81c56c324ba71143ad4817d75` | Authored against curriculum main `1db5509` and runtime baseline `d9fc16b`. |
| 2 | Independent implementation review | — | **`CASE12_INDEPENDENT_REVIEW_REMEDIATION_REQUIRED`.** Did **not** pass. Returned under PMO rulings A to D as findings R0 to R8. |
| 3 | Bounded remediation | `aecf17b95bb35473256b09587ef448af9a2a4444` | Closed R0 to R8. Correction only: the eight-task design, the six-part finding, `CER_NOT_USED`, the seven-band architecture, the four figures, the Capstone firewall and the `d9fc16b` provenance were unchanged. |
| 4 | Independent remediation verification | — | **`CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_FAILED`.** Did **not** return a clean PASS. It confirmed R0 to R8 closed but found **one remaining major defect**: Teacher Guide p7's strand-navigation table gave stale learner page references in **both** learner columns. |
| 5 | Teacher page-reference micro-remediation | `cdfb74b356f732be1eea225805adb68e9a9188af` | Corrected all eight strand references and added a structural guard that derives each strand's page from the authored learner structure, per edition independently, rather than restating the table. |
| 6 | Independent Teacher-reference verification | — | **PASS** — **`CASE12_TEACHER_REFERENCE_INDEPENDENT_VERIFICATION_PASS`** against `cdfb74b`. |
| 7 | Owner visual defect report | — | **`CASE12-OWNER-VISUAL-01`.** The owner reported that Case 12's printable page sat against the left edge of the Curriculum Editor preview workspace while every released HHH case centres it. |
| 8 | Centring correction | `8d0ac09786d2a692670ccbdca98147987e5848d5` | Removed Case 12's `.workspace { display: block; }` override so the case inherits the shared centred-column layout. Printable geometry untouched. |
| 9 | Shared page-chrome correction | `a2bb9331c6f880919271b881c1c8a1939084cf58` | Owner-authorised follow-up covering two further divergences from the same cause. Case 12's `presentation.css` had been written fresh rather than adopting the shared HHH page-chrome block: it painted a cool `#f3f5f7` workspace instead of the shared parchment `#dedad3`, and it declared `padding` on `.page-frame` using the same margin variables the shared shell already applies as an absolute inset, so **every printable margin was applied twice** and the content band measured **624 × 840 px instead of the canonical 720 × 936 px**. No validator had asserted the printable block size, which is why the doubled margin survived three reviews. |
| 10 | Correct-geometry recomposition | `fb562e6d482394a2cc88bf5003f1e7de001fe764` | Recomposed the hand-authored page containers against the band that is actually there. Student 14 → 12 and Accessible 15 → 12 as content-neutral repagination; Teacher 7 and Answer Key 5 were re-derived independently and returned the pages already authored as the minimum for each role. Nothing was rewritten, shortened, resized or reordered to achieve it. |
| 11 | Independent recomposition verification | — | **PASS** — **`CASE12_CORRECT_GEOMETRY_RECOMPOSITION_INDEPENDENT_REVIEW_PASS`** against `fb562e6`. |
| 12 | Final owner-readiness micro-remediation | `5d3d8fe87f220d2d5c63e257e57bff5048d1c5b0` | Two bounded corrections. The four Student Task 6 reason cells rendered at 84.9 × 48.0 px for a prompt asking for a verdict, its reason and the source letter it rests on — smaller than the Accessible cells carrying the identical obligation — and were sized from that obligation to 137.8 × 61.4 px, with Accessible raised in step to 141.1 × 65.3 px. The README's recomposition paragraph had also overclaimed on Teacher's behalf and was corrected to state per role what the recomposition did. |
| 13 | Final independent verification | — | **PASS** — **`CASE12_FINAL_OWNER_READINESS_INDEPENDENT_VERIFICATION_PASS`** against `5d3d8fe`. |
| 14 | Owner review, on screen and in print | — | **PASS** — `All approved including printing.` |

**Disposition tokens.** **Five independent gates, five exact disposition strings.** Every
one of them is recorded verbatim above:

| Stage | Disposition string | Returned against |
| --- | --- | --- |
| 2 · Independent implementation review | `CASE12_INDEPENDENT_REVIEW_REMEDIATION_REQUIRED` | `2457a8f` |
| 4 · Independent remediation verification | `CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_FAILED` | `aecf17b` |
| 6 · Independent Teacher-reference verification | `CASE12_TEACHER_REFERENCE_INDEPENDENT_VERIFICATION_PASS` | `cdfb74b` |
| 11 · Independent recomposition verification | `CASE12_CORRECT_GEOMETRY_RECOMPOSITION_INDEPENDENT_REVIEW_PASS` | `fb562e6` |
| 13 · Final independent verification | `CASE12_FINAL_OWNER_READINESS_INDEPENDENT_VERIFICATION_PASS` | `5d3d8fe` |

Stage 7 additionally carries a recorded defect identifier, `CASE12-OWNER-VISUAL-01`. That is an
**owner-reported defect identifier, not an independent review disposition**, and it is deliberately
kept out of the disposition set above rather than added to it for symmetry.

These are the **exact strings the respective reviews returned**. They are not reconstructed,
inferred or newly composed labels.

**Two of the five are failures, and they stay failures.** `CASE12_INDEPENDENT_REVIEW_REMEDIATION_REQUIRED` on the original candidate and
`CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_FAILED` on the first remediation are both recorded as what they were. Stage 4 in particular is
**not** rewritten as a pass: the bounded remediation `aecf17b` closed R0 to R8, its independent
verification found the remaining Teacher-page-reference MAJOR and returned `CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_FAILED`, and **that
failure is what caused** the Teacher-reference micro-remediation `cdfb74b`, which then earned
`CASE12_TEACHER_REFERENCE_INDEPENDENT_VERIFICATION_PASS`. The chronology is failure → remediation → later PASS, in that order.

**A correction of this record's own history.** Earlier drafts of this release denied that Stage 4
had returned a disposition string at all. That denial was false: `CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_FAILED`
was the review's terminal verdict, and the final independent release reviewer recovered it from
the original independent-review report. The absence of a disposition string from a working
context is not evidence that none was recorded — it is a positive historical claim, and no
Case 12 surface makes it any more.

**The original candidate did not pass.** `2457a8f` was returned requiring remediation.
Nothing in this release may be read as a claim that it passed its independent review.

**The first remediation did not fully pass either.** `aecf17b` closed every ruling it was
authorised to close, and the verification that followed still found one remaining major
defect. That defect — cross-role page references left behind by earlier repagination — had
been validated by nothing in the repository, and closing it is what `cdfb74b` did.

**Three of the four defect classes were invisible to every validator in the repository at
the time.** The stale cross-role page references, the left-aligned preview workspace and
the doubled printable margins each passed every structural, static and browser check that
existed when they shipped. Each now has its own scoped guard, and this record states the
gap rather than quietly closing it.

**No post-owner independent review exists.** None was commissioned for Case 12 and none is
claimed here. The owner approved `5d3d8fe` after the final independent PASS.

## Game provenance

Three facts, recorded separately, none overwritten with another.

| Fact | Commit |
| --- | --- |
| Phase 1 audited game baseline | `9b8545ed6ecf98b337326390400076e36789e056` |
| Case 12 reviewed runtime/evidence baseline | `d9fc16baf272cb543c29cbd0c06ec85efad60be8` |
| Current game repository main at release | `d0a4104dfa837ab1b44905a460b941022ba108e1` |

Both C2 L5 blocking findings, `HHH-GAME-C2L5-001` and `HHH-GAME-C2L5-002`, were already
`RESOLVED_VERIFIED` at `d9fc16b` before this curriculum work began; the package records and
preserves those corrections rather than re-performing them. The task registry's `gameCommit`
remains `d9fc16b` and is **not** re-pinned to `d0a4104` merely because that is current game
main: the complete tree difference between the two is `README.md` alone, the C2 L5 runtime
data is byte-identical at both, and re-pinning would assert a review that did not happen.
The game repository is **read-only** for this release and was not modified.

## Post-review change control

**No commit existed after the owner-approved printable baseline before release conversion
began.** `5d3d8fe87f220d2d5c63e257e57bff5048d1c5b0` was the branch tip when this conversion
started. Release conversion verified, before changing any byte, that local `main`,
`origin/main` and the live `refs/heads/main` on the origin all named
`1db5509724687964023a0f2038e164424f591fe9`; that the branch
`case/hhh-c2-case-12-the-living-record` named `5d3d8fe`; that the ancestry was exactly
`1db5509 → 2457a8f → aecf17b → cdfb74b → 8d0ac09 → a2bb933 → fb562e6 → 5d3d8fe`; that no
reference in the repository carried a descendant of `5d3d8fe`; that the branch was unpushed
and unmerged; and that the feature worktree was clean with no tracked modification, no
untracked file and no stash.

That is release-conversion engineering verification. It is deliberately **not** described
as an independent review disposition.

The only post-approval change is the release lifecycle stamp, which is non-rendering
metadata.
