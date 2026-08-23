# Core Case 11 — The Bloom That Needed Poison — Owner Approval v0.1

**Case ID:** `HHH-C2-CASE11`
**Runtime title:** The Bloom That Needed Poison
**Curriculum version:** 0.1
**Owner:** Nate / Owner
**Approval date:** 2026-08-23

The fifth released unit of Campaign 2, and the first HHH case built as a **fictional record
and policy audit** rather than a historical one. Its culminating product is a **TAA
Policy-Record Finding** in two visibly separate parts: an in-world finding about which
record best explains a policy change, and a separate statement of what real radiation
research does and does not prove about a case that was written.

## Owner statement

The owner gave **one statement**, and that one statement covered both gates. It is
recorded here exactly as given and is deliberately **not** split into two invented
per-gate quotations:

> approved, including print.

**Recorded exactly as given.** Its approved interpretation is only that:

- owner on-screen / content / visual review passed;
- owner print review passed.

One owner statement covered both gates. **No second owner quotation exists, and none is
manufactured here.** Earlier HHH cases were approved with two separate per-gate owner
statements; Case 11 was not, and no per-gate token phrase was invented to make this case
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
1f335a6ecc5cc6cb770a4b39e69737f094a5a7e0
```

This is the exact commit the owner reviewed and approved, including print. It is the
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

These are the four source hashes **before** release conversion, at `1f335a6`.

| Source | SHA-256 at `1f335a6` |
| --- | --- |
| `content.html` | `5ea13b55cfd1b0868e033e3943878d638e6411e46b022af866455039f53f386b` |
| `presentation.css` | `7ab8d0763b6d7db2a3be418b1fad0b3b339137f629fb04d98f1746bc32fe5f3a` |
| `task-registry.js` | `e0a8fc412831ca13ac51efbc30d30835263a0e2aa2c3f687e2e16b3febb3089a` |
| `layout-overrides.json` | `48c04563bcc9eeadd26c01e26f36d0c712121cf79627f8349d816250c1b92b20` |

The first, second and fourth are the released certified hashes unchanged. Only
`task-registry.js` is restamped by release conversion, to carry the two lifecycle keys, so
its **released** hash differs from its **owner-approved** hash:

| `task-registry.js` | SHA-256 |
| --- | --- |
| **Owner-approved** (at `1f335a6`) | `e0a8fc412831ca13ac51efbc30d30835263a0e2aa2c3f687e2e16b3febb3089a` |
| **Released** (after lifecycle stamp) | `bec4dcfdb06d9b9f6bcfaa2b26d1ef40c6184579a5cff2470efa37b989a7041a` |

It is therefore **not** true, and is not claimed here, that the complete released
four-source byte set existed at the owner-approved baseline.

## No bundle is claimed

**No owner-approved bundle exists and none is claimed.** The release-history schema
requires no bundle field, so none is recorded. No bundle file is referenced by this
record, and no bundle is treated as release evidence. Implementation tooling is not
evidence of owner bundle approval.

## Gates

| Gate | Result | Owner evidence |
| --- | --- | --- |
| On-screen owner visual and content review | **PASS** | the single statement `approved, including print.` |
| Owner print review | **PASS** | the same single statement `approved, including print.` |

**No canonical PDF was produced, approved, or required.** Production is HTML-only. Any PDF
exported from a browser is noncanonical and carries no accessibility guarantee. PDF
generation is not a project release gate.

## Classroom pages approved

| Role | Pages |
| --- | --- |
| Student Mission | 8 |
| Teacher Guide | 7 |
| Answer Key | 4 |
| Accessible Mission | 10 |
| **Total** | **29** |

Eight visible instructional tasks. Task 2 is deliberately non-keyable and is omitted from
the Answer Key without renumbering.

## Review and remediation provenance

Two linear commits, zero merges, each reviewed before the next was authorised. The
sequence is recorded here so the approval cannot be misread — in particular, the original
candidate did **not** pass its independent review.

| # | Stage | Outcome |
| --- | --- | --- |
| 1 | `876140e1418809c9355590252efcca56d2b73388` | Original implementation candidate. |
| 2 | Independent implementation review | `CASE11_IMPLEMENTATION_INDEPENDENT_REVIEW_BLOCKED` — one material blocker. |
| 3 | `1f335a6ecc5cc6cb770a4b39e69737f094a5a7e0` | Bounded print remediation closing that blocker. |
| 4 | Independent remediation verification | `CASE11_IMPLEMENTATION_INDEPENDENT_REVIEW_PASS` against `1f335a6`. |
| 5 | Owner review, on screen and in print | **PASS** — `approved, including print.` |

**The one material blocker.** The independent implementation review returned
`CASE11_IMPLEMENTATION_INDEPENDENT_REVIEW_BLOCKED`. Answer Key page 4 had malformed HTML
nesting: a stray unmatched `</div>` closed `.page-frame` early, which placed the
publication footer at the top of the printed page, outside the frame.

**The remediation.** `1f335a6ecc5cc6cb770a4b39e69737f094a5a7e0` removed exactly the stray
closing `div`, recomputed the content source hash, restored tag balance, restored Answer
Key page 4 footer containment, produced a full 29-page print pass in colour and grayscale,
and preserved all previously passing instructional findings.

**The verification.** The independent remediation verification confirmed those closures
independently. Its disposition was `CASE11_IMPLEMENTATION_INDEPENDENT_REVIEW_PASS`.

**The original candidate did not pass.** `876140e` carried the blocker. Nothing in this
release may be read as a claim that the original candidate passed its independent review.

**No further independent disposition exists.** No post-owner independent review was
commissioned for Case 11 and none is claimed here. The owner approved `1f335a6` after that
independent PASS.

## External game-documentation dependency closure

This is an **external documentation dependency**, not a C2 L4 runtime change, and it is
recorded separately from the case's runtime evidence baseline.

| Fact | Commit |
| --- | --- |
| Phase 1 audited game baseline | `9b8545ed6ecf98b337326390400076e36789e056` |
| Case 11 reviewed runtime/evidence baseline | `d9fc16baf272cb543c29cbd0c06ec85efad60be8` |
| Current game repository main after the README correction | `d0a4104dfa837ab1b44905a460b941022ba108e1` |

`HHH-DOC-C2L4-001` was the standing nonblocking documentation dependency: the game README
still described this case using the retired "radiation hormesis" framing while the shipped
runtime is the fictional karreth / Universal Shielding Protocol case. The correction
candidate `d0a4104dfa837ab1b44905a460b941022ba108e1` removed that stale description, its
independent review disposition was
`CASE11_GAME_README_CORRECTION_INDEPENDENT_REVIEW_PASS`, and it was fast-forward
integrated into game main.

**The change touched `README.md` only.** Every non-README tracked game object, including
the C2 L4 runtime data, remained byte-identical. Therefore:

- the audited baseline remains `9b8545e`;
- the Case 11 runtime/evidence `gameCommit` remains `d9fc16b` and is **not** re-pinned to
  `d0a4104` merely because game main advanced through a documentation-only commit;
- `d0a4104` is the current game repository main at release, and is recorded **only** as
  the external documentation closure — never as an audited baseline and never as this
  case's runtime-evidence baseline.

`HHH-GAME-C2L4-001` was **not** remediated in the runtime and remains handled by the
curriculum's science qualification, exactly as the audit asked. The game repository is
read-only for this release.

## Post-review change control

**No commit existed after the owner-approved printable baseline before release conversion
began.** `1f335a6ecc5cc6cb770a4b39e69737f094a5a7e0` was the branch tip when this conversion
started. Release conversion verified, before changing any byte, that local `main`,
`origin/main` and the live `refs/heads/main` on the origin all named
`a25df261a9db0d0e8f4b0001a4bba3796bcaa0dc`; that the implementation branch
`agent/hhh-c2-case11-implementation` named `1f335a6`; that the ancestry was exactly
`a25df261 → 876140e → 1f335a6`; that no reference in the repository carried a descendant
of `1f335a6`; and that the feature worktree was clean with no tracked modification, no
untracked file and no stash.

That is release-conversion engineering verification. It is deliberately **not** described
as an independent review disposition.

The only post-approval change is the release lifecycle stamp, which is non-rendering
metadata.
