# HHH Campaign 2 · Program Capstone — The Source

**Unit:** `HHH-C2-CAPSTONE`
**Runtime source:** *Hunger, Harvest, & History*, Campaign 2 Level 6
**Setting:** the ARS Chamber, Concord space, 2389 — **entirely fictional**. The Agricultural Regression
Study, its delegate, Virel, the Concord registry, the five forged records and the three final archive
entries were all written for the game. This unit contains **no real-world source material at all**, and
it makes no real-world factual claim.
**Instructional type:** `CAPSTONE`
**Version:** 0.1
**Status:** `DRAFT` — implementation candidate, not released, no owner review started
**Blueprint:** `hhh/blueprint/HHH_CURRICULUM_BLUEPRINT_v1.0.md`, Program Capstone
**Audit baseline:** `hhh/audit/HHH_MASTER_GAME_AUDIT_v0.1.md`
**Capstone runtime pin:** `d9fc16baf272cb543c29cbd0c06ec85efad60be8`

The closing unit of the HHH program. It is **not Case 13** and not another diagnosis worksheet: its
culminating product is a **TAA Final Archive Deliberation** in six visibly separate parts, ending in a
decision that has **no correct answer**. Produced against curriculum main
`2e94479ed0bca3772548c0299f5ec5cb8bb5d57b`.

Roles and page counts: Student 12 · Teacher 8 · Answer Key 6 · Accessible 15.

## Lifecycle state

| Gate | State |
| --- | --- |
| Package status | `DRAFT` |
| Owner review | `OWNER_REVIEW_NOT_STARTED` |
| Print status | `NOT_RUN` |
| Release record | none — a DRAFT candidate has no release history |

This unit has **no `history/` directory and no release or approval record**, and must not be given one
until an owner review and an owner print pass have actually happened. Its registry reservation carries
`editorPackage` and remains `DRAFT`.

## Three provenance facts, kept apart

| Fact | Commit |
| --- | --- |
| Phase 1 audited game baseline | `9b8545ed6ecf98b337326390400076e36789e056` |
| Capstone reviewed runtime and evidence baseline | `d9fc16baf272cb543c29cbd0c06ec85efad60be8` |
| Current game repository main | `d0a4104dfa837ab1b44905a460b941022ba108e1` |

Current game main is a **documentation-only direct child** of the reviewed runtime baseline and changes
no Capstone gameplay or data. The reviewed runtime commit is the pin. None of the three may be
overwritten with another. `HHH-GAME-C2L6-001` was `RESOLVED_VERIFIED` before this work began; this unit
does not modify the game, does not reopen the audit, and leaves the remediation tracker untouched.

## What is deliberately different about this unit

**Canonical CER is not used.** The deliberation assesses six obligations that must stay separately
visible — provenance, cross-case synthesis, fair representation of the opposing thesis, evidence /
interpretation / value separation, uncertainty, and the justified decision. A single
Claim/Evidence/Reasoning stack would collapse them and would imply that one homogeneous evidence pool
settles one academically correct claim. See `cerDecision` in the task registry.

**No outcome is keyed.** The three runtime entries — `THE CHAIN MUST END`, `THE CHAIN MUST HOLD`,
`THE RECORD, NOT THE VERDICT` — are presented, keyed and scored as equals. The Answer Key supplies
three full-credit models at the same reasoning floor and states that it has no preferred entry. The
analytic rubric contains no criterion naming an outcome. Nothing is styled, ordered or coloured to
imply a preference, in any role or in grayscale.

**Three source categories, never merged.** Fictional Capstone evidence (Sources A–F) · prior-case
recap material (the Case 07 method card and five intervention recaps, curriculum-authored from released
packages) · curriculum-original schematics (Figures 1–4). Interpretation and values appear throughout
and are deliberately **not** a source category.

**The opposition's best evidence is required, not optional.** Source F, the Virel viewport, is optional
insight evidence in gameplay. Both learner editions print it, because fair representation of the
opposing thesis is an assessed criterion and the opposition's strongest support cannot be optional.

**No real-world analogy is carried.** The runtime's closing seed-vault analogy is excluded from every
learner edition and named only in one Teacher-only instructional boundary note, which quotes no
time-sensitive figure. See `svalbardBoundary` in the task registry.

## No-game completeness

The unit is completely teachable without gameplay. Both learner editions carry the full Capstone source
set, the five-forgery recap ledger, the Case 07 method card, the Virel evidence and the three archive
entries with what each protects and costs. **No assessed answer depends on gameplay-only evidence**, and
no learner needs an earlier packet or needs to remember one. There is no direct-launch mode, no injected
save, no teacher level selector and no shortcut, and the Teacher Guide says so.

## Preservation

Campaign 2 Cases 07 to 12 are frozen and are byte-unchanged by this unit. Their sources, histories,
validators, approval records, pins and page geometry are untouched, and the deferred Case 12 validator
observations `N-01` and `N-02` remain `DEFERRED_VALIDATION_MAINTENANCE`.

## Canonical sources

- [`source/case-package.json`](source/case-package.json)
- [`source/content.html`](source/content.html)
- [`source/presentation.css`](source/presentation.css)
- [`source/task-registry.js`](source/task-registry.js)
- [`source/layout-overrides.json`](source/layout-overrides.json)

Generated role HTML, editable copies, PDFs and rendered validation output are temporary and are not
committed.

## Validation

Unit-scoped guards live in
[`apps/curriculum-editor/tests/validate_hhh_capstone_the_source.py`](../../../apps/curriculum-editor/tests/validate_hhh_capstone_the_source.py).
