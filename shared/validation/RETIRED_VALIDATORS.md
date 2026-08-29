# Retired validators

A validator that no longer describes this repository is retired, not left in place to
crash. This file is the record of why. Git history remains the forensic recovery
mechanism for every entry below; nothing here needs to be restored to the working tree
to be recovered.

---

## `validate_repository_cleanup_audit.py`

**Retired:** 2026-08-06, in the Campaign 2 finalization maintenance pass.
**Last commit before retirement:** `c79bdc1f5b69bee9efb86998b375c5583542764f`
**Recover with:** `git show c79bdc1^:shared/validation/validate_repository_cleanup_audit.py`

### Former purpose

A baseline-anchored, no-change control for the repository cleanup audit. It asserted
that the working tree still matched the frozen inventory taken at
`66b4d5514d55aa4ce9972bea46227d7362d10ce3` — 477 tracked files, no baseline file
deleted, moved or modified, and Campaign 2 Case 04 `NOT_STARTED` in three manifests. It
was written to guard a *proposal*: `PROPOSED_CLEANUP_PLAN_v1` authorized no deletions at
all, and this validator existed to prove none had happened.

### Why it is retired

1. **Its inputs were intentionally retired.** It reads five files. One
   (`CLEANUP_OWNER_REVIEW_CHECKLIST_v1.md`) was never committed at any commit. The other
   four — `CURRICULUM_EDITOR_LEGACY_WORKFLOW_INVENTORY_v1.json`,
   `phase2-protected-artifacts.v1.json`, `CURRICULUM_EDITOR_CUTOVER_v1.json` and
   `CUTOVER_VALIDATION_RESULTS.json` — existed at the audit baseline and were deleted in
   `34cbe28`, the canonical case-structure migration. The frozen cleanup plan listed them
   as RETAIN, but `CANONICAL_CASE_STRUCTURE_MIGRATION_v1.md` records that the 2026-08-01
   owner decision "supersedes that earlier conservative proposal wherever they conflict",
   and `CANONICAL_CASE_STRUCTURE_OWNER_APPROVAL_v1.md` closes that the approval "does not
   restore any retired or generated artifact". **The missing inputs are intentional. They
   must not be restored.**

2. **It could not pass even if every input were restored.** It is a no-change assertion
   against a baseline that no longer describes this repository. It requires 477 tracked
   files; the tree it was retired from tracks 244. It requires that no baseline file was deleted, moved or
   modified; the approved migration moved or deleted 377 paths. It requires Campaign 2
   Case 04 to be `NOT_STARTED`; Case 04 is released at v1.1, `APPROVED_STABLE`.

3. **It was superseded by name.** `CANONICAL_CASE_STRUCTURE_MIGRATION_v1.json`
   `validatorRetirement[1]` retires "Phase 2 protected-inventory, reconciliation, package
   builder, binding audit, and cutover validator" — this workflow — and names its
   replacement: "schema v2 closed models, source hashes, compact histories, registry
   discovery, and structure/static gates".

4. **It was not part of the validation contract.** Nothing executed it. The root README
   validation workflow excluded it, `validate_static.py` never chained it, and the only
   live reference was its own self-listing in its `AUDIT_ADDITIONS` set. A prior audit had
   already classified it "Retired legacy-cleanup audit utility | NOT CURRENT / not counted."

### What replaces it

Nothing needs to. Its one live question — *has anything been deleted or altered that
should not have been?* — is now answered by mechanisms anchored to the current repository
rather than to a superseded snapshot:

- `validate_canonical_case_structure.py` — canonical layout, forbidden directories, no
  stored generated HTML, no tracked PDFs, across every registered case in every campaign.
- `validate_release_integrity.py` — every approved release certifies source that its
  pinned commit actually contains, and retained prior records are unmodified since the
  commit that wrote them.
- `validate_static.py` — package/registry/schema agreement and tracked-artifact controls.

### Surviving references

The two frozen snapshots that still named this file — `shared/cleanup/PROPOSED_CLEANUP_PLAN_v1.json`
and `shared/cleanup/REPOSITORY_INVENTORY_v1.json` — were themselves retired in the final
tracked-repository minimization (see below). `CANONICAL_CASE_STRUCTURE_MIGRATION_v1` supersedes
them and is retained.

---

## SSS visual-family validators (8 files)

`validate_sss_visual_control_family.py`, `validate_sss_visual_cutaway_family.py`,
`validate_sss_visual_evidence_family.py`, `validate_sss_visual_intervention_family.py`,
`validate_sss_visual_mechanism_family.py`, `validate_sss_visual_specification_family.py`,
`validate_sss_visual_telemetry_family.py`, `validate_sss_visual_timeline_family.py`

**Retired:** 2026-08-29, in the final tracked-repository minimization.
**Last commit before retirement:** `fd5c9a553388ba232c22d28259680284e397ef89`
**Recover with:** `git show fd5c9a5:shared/validation/validate_sss_visual_<name>_family.py`

### Former purpose

Per-family gates for the SSS visual-modernization program: each asserted that one visual
family (control, cutaway, evidence, intervention, mechanism, specification, telemetry,
timeline) had been modernized to its accepted rendered specification.

### Why they are retired

The visual-modernization program is complete: 36 of 36 inventory items closed, the final
finding `C1C1-GS01` accepted and classified `VALIDATED`. These are completed
implementation-era gates for a finished campaign, not frozen-estate validation. Nothing
executed them — no workflow, no README, and `validate_static.py` never chained them.

### What replaces them

`shared/validation/run_curriculum_browser_harness.py` enforces the repo-wide rendered
rules that survived the program — including the zero-tint rendered rule and per-page fit
in every role in both colour and grayscale — across all registered cases. The accepted
final findings remain recorded in
`sss/audit/final/SSS_FINAL_VISUAL_MODERNIZATION_PLAN_v1.0.md`.

---

## `validate_sss_rendered_surface_system.py`

**Retired:** 2026-08-29, in the final tracked-repository minimization.
**Last commit before retirement:** `fd5c9a553388ba232c22d28259680284e397ef89`
**Recover with:** `git show fd5c9a5:shared/validation/validate_sss_rendered_surface_system.py`

### Former purpose

The governing-system gate of the visual-modernization desktop-browser handoff, paired with
`sss/audit/final/SSS_VISUAL_MODERNIZATION_DESKTOP_BROWSER_HANDOFF_v1.0.md`.

### Why it is retired

It and its handoff formed a closed historical pair carrying the `C1C1-GS01` lineage. That
lineage — accepted implementation `f53fe15…`, prerequisite `6a121a5…`, terminal
classification `VALIDATED`, canonical registration 2375 — is preserved verbatim in the
retained `SSS_FINAL_VISUAL_MODERNIZATION_PLAN_v1.0.md`. The handoff was retired with it;
no current workflow, runtime, validator or governing document depends on either.

### What replaces it

`run_curriculum_browser_harness.py`, which is the live rendered-surface gate.

---

## Corrective-release / final-remediation cluster

Validators: `validate_canonical_case_structure_corrective.py`,
`validate_sss_final_corrective_candidates.py`, `validate_final_quality_contract.py`
(+ `_v2`, `_v3`), `validate_final_accessibility_contract.py` (+ `_v2`).

Remediation scripts (all of `shared/remediation/`):
`apply_sss_final_remediation.py` (+ `_v2` … `_v5`),
`transition_sss_final_corrective_candidates.py`, `repair_misplaced_page_frame_blocks.py`,
`reflow_teacher_editions.py`, `normalize_load_announcements.py`,
`patch_curriculum_browser_harness_lifecycle.py`,
`classify_sss_final_response_controls.py`, and the two narrative records
`SSS_FINAL_ACCESSIBILITY_WAVE_v1.0.md` and
`SSS_FINAL_CORRECTIVE_CANDIDATE_TRANSITION_v1.0.md`.

**Retired:** 2026-08-29, in the final tracked-repository minimization.
**Last commit before retirement:** `fd5c9a553388ba232c22d28259680284e397ef89`
**Recover with:** `git show fd5c9a5:shared/remediation/<name>.py` (or `shared/validation/<name>.py`)

### Former purpose

The SSS final correctness-remediation program: source-rewriting apply/repair/reflow
passes, the corrective-candidate lifecycle transition, and the cross-edition quality and
audit-specific accessibility contracts that gated them.

### Why they are retired

The program is complete. All thirteen SSS packages are released `APPROVED_STABLE` at their
corrective versions (owner-approved 2026-08-10, physical print PASS), and HHH is
`HHH_PROGRAM_COMPLETE_AND_FROZEN`. Their only live consumer was
`.github/workflows/sss-final-remediation.yml`, which was itself replaced by
`.github/workflows/frozen-estate-validation.yml`. These scripts mutate curriculum sources
by design, and `transition_sss_final_corrective_candidates.py` demotes released packages
back to `DRAFT`; keeping them armed against a frozen estate is a hazard, not a safety net.

### What replaces them

The read-only frozen-estate gate: `validate_canonical_case_structure.py`,
`validate_release_integrity.py`, `validate_layout_overrides.py`,
`validate_hhh_activation.py`, `validate_static.py --skip-mutation-tests`, and
`run_curriculum_browser_harness.py`, all run under `contents: read` with
`git diff --exit-code` proving no source was altered.

### Explicitly retained

`shared/validation/corrective_release_lifecycle.py` is **not** retired despite its name.
It is the live release-history lifecycle contract, imported by
`validate_canonical_case_structure.py`, `validate_release_integrity.py`,
`validate_static.py` and the per-case Campaign 2 validators. Its unit test
`apps/curriculum-editor/tests/test_corrective_release_lifecycle.py` is chained by
`validate_static.py` and is likewise retained.

---

## Frozen pre-migration cleanup snapshots

`shared/cleanup/PROPOSED_CLEANUP_PLAN_v1.json` / `.md` and
`shared/cleanup/REPOSITORY_INVENTORY_v1.json` / `.md`

**Retired:** 2026-08-29, in the final tracked-repository minimization.
**Last commit before retirement:** `fd5c9a553388ba232c22d28259680284e397ef89`
**Recover with:** `git show fd5c9a5:shared/cleanup/<name>`

### Why they are retired

Both are snapshots frozen at the pre-migration baseline `66b4d55`. The plan is marked
"PROPOSAL ONLY — NO DELETIONS AUTHORIZED" and the inventory enumerates a tree that no
longer exists. `CANONICAL_CASE_STRUCTURE_MIGRATION_v1` records that the 2026-08-01 owner
decision supersedes that earlier conservative proposal wherever they conflict, and the
2026-08-29 owner instruction supersedes blanket retention-for-traceability entirely.

### What replaces them

The retained approved migration set: `CANONICAL_CASE_STRUCTURE_MIGRATION_v1.json` / `.md`,
`CANONICAL_CASE_STRUCTURE_OWNER_APPROVAL_v1.md`, and
`CANONICAL_CASE_STRUCTURE_OWNER_REVIEW_v1.md`.
