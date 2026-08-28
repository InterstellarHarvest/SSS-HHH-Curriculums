# Program Capstone — The Source — Owner Approval v0.1

**Unit ID:** `HHH-C2-CAPSTONE`
**Display label:** Program Capstone
**Title:** The Source
**Instructional type:** `CAPSTONE`
**Curriculum version:** 0.1
**Owner:** Nate / Owner
**Approval date:** 2026-08-27

## Owner statement

**No verbatim owner statement is recorded for this unit.**

The project record carries the owner's gate results, set out below, and carries no
quoted owner sentence. None has been composed to fill the gap. The absence of a
quotation is recorded here as a fact about the record — not as evidence that the
owner said nothing, and not as a defect in the approval.

## Gates

| Gate | Result |
| --- | --- |
| On-screen review, all four roles | **PASS** |
| Physical print review | **PASS** |

The owner reviewed the rendered packet on screen through the local Curriculum
Editor served from the exact baseline below, across all four roles, and separately
completed a physical print review of that same baseline. The owner reports both
gates as **PASS** on 2026-08-27.

**No further print method is recorded.** This record deliberately states no scale
setting, no printer, and no colour or grayscale mode for the physical print,
because the owner stated none and no such detail is independently established for
this unit elsewhere in the project record. The project's standing instruction that
physical printing is performed from the browser print dialog at 100% / Actual Size
is a general production rule, not a claim about what this owner did.

**No canonical PDF was produced, approved, or required.** Production is HTML-only.
Any PDF exported from a browser is noncanonical and carries no accessibility
guarantee. PDF generation is not a project release gate.

## Owner-approved printable baseline

```text
bd019e47a600e5695ef4c9bde448d4089b92d14d
```

This is the exact commit the owner reviewed and approved. It is the printable
baseline for this release.

Release conversion changes no printable source. `content.html`,
`presentation.css` and `layout-overrides.json` are byte-identical to that commit,
and only `task-registry.js` moves, in its two lifecycle keys, neither of which
renders. The commit whose tree first carries the released certified source bytes
is therefore the release-conversion commit rather than the printable baseline, and
the two are recorded separately and deliberately, following the Campaign 1
Synthesis and Core Case 07 to 12 precedent.

## Owner-approved source hashes

| Source | SHA-256 |
| --- | --- |
| `content.html` | `6663544af30e9aceff360485829cd7364a7c42c66f1de9720fabff82edfbd3d7` |
| `presentation.css` | `f51f34b697e4a97ae7556516cf753ebebd2e98b98693e748a0335a05b09c9c28` |
| `task-registry.js` | `66f6d41106cac0a65ebc06e752ecc805954f56671ec4200437086c697e38bc18` |
| `layout-overrides.json` | `2c84b11eb89130b40ea377b965d03f9fbe914fc852f823d1106637dfaa8c30e2` |

The first, second and fourth are the released certified hashes unchanged. Only
`task-registry.js` is restamped by release conversion, to carry the two lifecycle
keys; its released certified hash is
`5cbe8be0a6830d8a811a76065cd7268b619ba23d50ede27a81f08e61d14c42e0`.

## Classroom pages approved

| Role | Pages |
| --- | --- |
| Student Mission | 11 |
| Teacher Guide | 8 |
| Answer Key | 5 |
| Accessible Mission | 13 |
| **Total** | **37** |

Six visible instructional tasks, all keyed.

## Review and correction provenance

The commit first built as a candidate and the commit the owner approved are **not**
the same commit for this unit. The sequence is recorded here so the approval cannot
be misread.

1. The candidate was authored at
   `7033cde72342b887ae406f959bf9c529bf061d84`, as a seven-task Capstone.
2. An independent review produced bounded findings, remediated at
   `15c58bb5cf7e95d90f3248e9506bbd00907caf70`: an Answer Key cross-reference named
   the wrong statement; a Case 07 contribution asserted that the forger's signature
   style is perfection, contradicting the released Case 07 method that surface
   neatness is never the authenticity test; a charter/ruling interval did not
   reconcile with the released Case 11 dated rail; a printable level label used
   compact runtime shorthand; a validator exemption covered an entire note class;
   and the transfer response areas were small for the reasoning expected.
3. **The owner then revised the architecture from seven tasks to six**, retiring the
   separate evidence/uncertainty/value lane task and its four-lane organizer, at
   `e52257fb9c1934db198ffb503d9a2c2b34210cfd`.
4. A fresh independent review found stale seven-task and four-figure residue left
   by that revision. It was cleared at
   `bd019e47a600e5695ef4c9bde448d4089b92d14d`: the final task's printed subparts
   became 6a to 6d, a false forward reference to the retired task was removed, the
   figure range became Figures 1 to 3, the Teacher task count became six, retired
   lane vocabulary was replaced with direct language, and the dead lane CSS was
   removed after proving it changed no rendered geometry.
5. The owner reviewed and approved that commit.

The three commits after the original candidate, linear and with zero merges:

| # | Commit | Subject |
| --- | --- | --- |
| 1 | `15c58bb5cf7e95d90f3248e9506bbd00907caf70` | Remediate the Program Capstone candidate against independent review |
| 2 | `e52257fb9c1934db198ffb503d9a2c2b34210cfd` | Adopt the owner-approved six-task Capstone architecture |
| 3 | `bd019e47a600e5695ef4c9bde448d4089b92d14d` | Clear the seven-task and four-figure residue left by the owner revision |

## Post-review change control

**No commit exists after the owner-approved printable baseline before release
conversion begins.** `bd019e4` was the branch tip when this conversion started.

The only post-approval change is the release lifecycle stamp, which is
non-rendering metadata: `status` and `ownerReviewStatus` in `task-registry.js`, the
package and shared-registry lifecycle fields, and the two history records.

## Integration state

**Not integrated.** This approval covers the release candidate on the
implementation branch `agent/hhh-c2-capstone-implementation` only. Local `main`,
`origin/main` and live `refs/heads/main` all remain
`2e94479ed0bca3772548c0299f5ec5cb8bb5d57b`, and the branch is unpushed. No
integration to `main` is claimed by this record or by the release record.
