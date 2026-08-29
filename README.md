# SSS-HHH Curriculums

Shared curriculum repository for **Space Sprout Sleuth (SSS)** and **Hunger, Harvest, & History (HHH)**.

Canonical released SSS Campaign 1 Cases 01–07 and Campaign 2 Cases 01–06: `APPROVED_STABLE`

SSS Campaign 1 contains seven released curriculum-sequenced cases. Cases 01–05 are the five core cases. Case 06, **First Contact Protocol** (runtime `alien1`), is the first-contact bonus case. Case 07, **The Gift** (runtime `alien2`; former source-development label `Case 6b`), is the approved Campaign 1 culmination.

SSS Campaign 2 is complete. All six cases are produced, owner-approved, print-approved and released. Each was reissued as a corrective v1.1 following the Campaign 2 completion audit and again as v1.2 by the final system release of 2026-08-10; the v1.0, v1.1 and v1.2 records are all retained, and every superseded record is unmodified. Case 03, **The Wrong Color of Light** (runtime `wrong_color_light`), was the first produced Campaign 2 package; it keeps its runtime case number and is not renumbered as Campaign 2 Case 01.

| Case | Title | Version | Student | Teacher | Answer Key | Accessible |
|---:|---|---:|---:|---:|---:|---:|
| 01 | Heavy Hands | 1.2 | 5 | 9 | 4 | 8 |
| 02 | The Missing Dance | 1.2 | 6 | 8 | 4 | 8 |
| 03 | The Wrong Color of Light | 1.2 | 5 | 8 | 4 | 8 |
| 04 | The Silent Grove | 1.2 | 6 | 8 | 4 | 8 |
| 05 | Too Clean a Room | 1.2 | 7 | 9 | 5 | 7 |
| 06 | The First Garden | 1.2 | 6 | 7 | 5 | 7 |

HHH is complete and frozen: 15 released units across Campaigns 1 and 2, beginning with the Case 00 Archive Orientation and ending with the Campaign 2 Program Capstone, **The Source**. Campaign 1 closes with a Synthesis unit, so the HHH set is not all cases.

The registry holds 28 released curriculum units: 13 SSS cases and 15 HHH units. That is 224 unit/role/presentation states.

## Canonical production workflow

The registered package and its package-controlled files are the only active source. For the registered SSS and HHH curriculum, launch the central Curriculum Editor from the repository root:

```bash
python3 apps/curriculum-editor/serve.py
```

Open <http://127.0.0.1:8000/apps/curriculum-editor/>. The Curriculum, Campaign, and Case selectors are scoped: the Case menu lists exactly the cases registered under the selected campaign. The editor owns instructional editing, response entry, display settings, role switching, clean browser printing, editable-copy export, and worksheet export.

The four document roles are Student, Teacher, Answer Key, and Accessible. Grayscale is a Boolean display/print/export presentation toggle available for every role. It never changes role identity, page count, autosave scope, or the normal role filename.

Editable copies and role worksheets are generated on demand. PDFs, generated role HTML, editable-copy HTML, validation screenshots, and routine validation output are not committed. Prior release artifacts remain recoverable from Git using each case’s compact `history/release-vX.json` record.

## Architecture

Current cases follow:

```text
case-XX-slug/
├── README.md
├── source/
│   ├── case-package.json
│   ├── content.html
│   ├── presentation.css
│   ├── task-registry.js
│   └── optional referenced source files
├── assets/                  optional and referenced only
└── history/                 APPROVED_STABLE only
    ├── release-vX.json
    └── optional owner-approval record
```

Unreleased native cases require the README and canonical `source/` files but do not receive release history until `APPROVED_STABLE`. Native releases explicitly record when no former generated artifacts ever existed.

Key implementation records:

- `shared/implementation/case-registry.v2.json`
- `shared/implementation/case-package.schema.v2.json`
- `shared/implementation/case-registry.schema.v2.json`
- `shared/implementation/CURRICULUM_EDITOR_ARCHITECTURE_v1.0.md`
- `shared/implementation/REPOSITORY_CURRICULUM_LIBRARY_ARCHITECTURE.md`
- `shared/cleanup/CANONICAL_CASE_STRUCTURE_OWNER_APPROVAL_v1.md`

## Validation

SSS and HHH are both complete and frozen. Validation is now a read-only frozen-estate check:
it proves the released estate still validates, and it never rewrites curriculum sources.

```bash
python3 shared/validation/validate_canonical_case_structure.py
python3 shared/validation/validate_release_integrity.py
python3 shared/validation/validate_layout_overrides.py
python3 shared/validation/validate_hhh_activation.py
python3 apps/curriculum-editor/tests/test_server_lifecycle.py
python3 apps/curriculum-editor/tests/test_hhh_operational_validation.py
python3 apps/curriculum-editor/tests/validate_static.py --skip-mutation-tests
```

`validate_static.py` chains the canonical-structure, release-integrity, layout-override and
HHH-activation validators, the per-case Campaign 2 and HHH case validators, the release-history
lifecycle tests, and the authoring-service tests. The server-lifecycle and HHH operational suites
are not chained: each stays a separate command and a separate CI step.
`--skip-mutation-tests` omits the six SSS mutation suites, which temporarily rewrite case
sources and are a special-purpose release tool rather than a frozen-estate check; omit the flag
only in an isolated tree with no other validator running.

`validate_release_integrity.py` proves that every approved release's `canonicalSourceApprovalCommit`
really contains the source blobs its record certifies, so it requires full Git history
(`fetch-depth: 0` in CI). Several historical releases shipped with a pin that did not, because
every other validator compared the record to the package and never the record to the commit.

Browser validation is separate because it requires installed Chromium/Chrome:

```bash
python3 shared/validation/run_curriculum_browser_harness.py
```

It renders all role/presentation states and its screenshot smoke check in a temporary directory.
A full validation run must not leave generated repository files behind.

PDF and physical print remain `OWNER-MANUAL-VALIDATION` and are not an automated gate.
`apps/curriculum-editor/tests/run_pdf_tests.py` and `tests/pdf-harness.html` are retained and can
be run on demand; a PDF-specific failure is not a blocker and curriculum must not be altered to
satisfy one.

CI runs this same read-only set as [`.github/workflows/frozen-estate-validation.yml`](.github/workflows/frozen-estate-validation.yml).

Retired validators are recorded in [`shared/validation/RETIRED_VALIDATORS.md`](shared/validation/RETIRED_VALIDATORS.md), which states why each was retired and how to recover it from Git.

## Governing documents

Production work follows the current Curriculum Bible, Visual Style Guide and amendments, repository architecture, package schemas, and case package/history records. Versioned historical documents remain historical context. The canonical case-structure migration record supersedes the retired cleanup proposals; Git history remains the recovery mechanism for retired planning and audit snapshots.

## SSS final system release

The SSS correctness-remediation and visual-modernization programs are complete. All thirteen
registered SSS cases are `APPROVED_STABLE` at their final versions (Campaign 1 Cases 01 and 03 at
v1.2, Cases 02 and 04–07 at v1.1; Campaign 2 Cases 01–06 at v1.2), owner-approved 2026-08-10
with physical print PASS at 100% / Actual Size. Every superseded release and owner-approval
record is retained byte-identical and indexed through `priorApprovedReleases`.

The visual-modernization inventory is 36 of 36 complete with zero findings remaining. That
program's accepted SSS-only canonical browser registration was 2375; the current harness covers
all 28 registered units. Production is HTML-only: there is no canonical project PDF
artifact and no PDF release gate, and manually produced PDFs remain noncanonical and require
their own accessibility review before distribution.
