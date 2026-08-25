#!/usr/bin/env python3
"""Case-scoped protections for HHH Campaign 2 Core Case 12 — The Living Record.

These assertions guard the boundaries this case exists to get right, plus the
cross-edition parity the shared operational walk does not reach into. They are
driven by the contract blocks the task registry declares — ``sourceStatusContract``,
``runtimeDependency``, ``deepTimeBoundary``, ``networkClaimAudit``,
``firstGardenBoundary``, ``realScienceEstate``, ``cerDecision``, ``noGameRoute``,
``timedRoute``, ``editionResponseContract``, ``accessibleAdaptations``,
``semanticInvariants``, ``answerKeyReachability``, ``figureContract`` and
``standards`` — rather than by literal paragraph locks, so ordinary rewording stays
possible while the meaning stays protected.

This case is an EVIDENCE-STATUS AND SCIENTIFIC-CLAIM AUDIT, not a mycology lesson.
It declares seven source-status bands, and they are NOT seven rungs of one ladder:

  * ``real-documented``    — DOCUMENTED REAL-WORLD SCIENCE
  * ``real-fossil``        — DIRECT FOSSIL EVIDENCE
  * ``real-inferred``      — INFERRED
  * ``real-some-systems``  — SUPPORTED IN SOME SYSTEMS
  * ``real-debated``       — DEBATED / GENERALIZATION NOT ESTABLISHED
  * ``fictional-case``     — FICTIONAL CASE EVIDENCE (Sources A to E)
  * ``curriculum-model``   — CURRICULUM-ORIGINAL SCHEMATIC (Figures 1 to 4)

``fictional-case`` is a TRUTH-DOMAIN classification, not a low-confidence scientific
measurement. Five of the bands answer "how much has the real world shown us"; the
sixth does not answer that question at all.

THREE DISTINCT GAME PROVENANCE FACTS are asserted separately here and none may be
silently overwritten with another: the Phase 1 audited baseline, this case's reviewed
runtime and evidence baseline, and current game repository main.

The audit dependencies this case carries — both ``GAME_REMEDIATION_BLOCKS_FINALIZATION``,
both ``RESOLVED_VERIFIED`` at the reviewed runtime baseline before this work began:

* ``HHH-GAME-C2L5-001`` — broad common-mycorrhizal-network transfer asserted as settled.
  The curriculum PRESERVES the correction: the whole-slope network is an engineered
  property of the fictional restoration, wild systems vary, and broad interplant
  transfer sits in the debated band with its own certified source.
* ``HHH-GAME-C2L5-002`` — fossil chronology overstated. The curriculum PRESERVES the
  correction: about 407 Ma is direct fossil evidence, the older origin is inference,
  and NO ROLE PRINTS AN ORIGIN DATE AT ALL.

This package does not modify the game, does not reopen the game audit, does not
initiate remediation, and leaves the shared remediation tracker untouched.

DESIGN NOTE — the shape of the semantic guard, and its limits.

This case has eight high-risk collapses, and each gets one CLOSED class:

  * ``firstGardenAsWildProof``       — the fictional engineered network asserted as
    proof of a general natural network;
  * ``symbiosisAsUniversalSharing``  — established symbiosis asserted as proof that
    plants broadly exchange water, nutrients or signals through CMNs;
  * ``debatedMeansNever``            — an unestablished generalization asserted to mean
    transfer never occurs;
  * ``fossilAgeAsOrigin``            — the direct fossil age asserted to be the origin;
  * ``inferenceAsObservation``       — the older inference presented as direct evidence;
  * ``fictionalRepairAsTreatment``   — cross-zone inoculation asserted as an established
    real-world intervention or result;
  * ``optionalEvidenceRequired``     — the optional Ilreth-Mar context becoming necessary
    for a scored answer;
  * ``case12AssertsCapstoneLifecycle`` — Case 12 artifacts asserting future Capstone or
    later-unit lifecycle state.

Every class is CLOSED: a small finite negative vocabulary, anchored to a named subject
register, requiring an affirmative and unnegated predicate. None enumerates synonyms
for an open concept, and none polices an ordinary verb.

**This guard makes no claim of semantic completeness.** It is a defence against eight
known collapses, not a proof that every possible bad paraphrase has been detected. An
unseen paraphrase can pass it. Ordinary cross-role parity, source-status and manual
review remain required, and the positive structural requirements below — checked
against markup rather than prose — are what carry the audit obligation.

Every semantic guard ships with NEGATIVE CONTROLS it must flag and POSITIVE CONTROLS
it must not, and the package itself is the standing positive control.

DERIVED-NAVIGATION RULE. The Teacher Guide's no-game digest tells a teacher which learner
page carries each assessed strand, and a stale entry sends a class to the wrong page. Those
eight page numbers are therefore treated as DERIVED FACTS about the learner editions rather
than as Teacher prose: each strand is located by its stable ``data-source-id``, the page it
lands on is read off the authored page sequence for that edition and cross-checked against
that page's own ``aria-label``, and the Teacher table is required to agree. Student and
Accessible are derived independently, so one edition repaginating alone is caught rather
than masked by the other column. Nothing here restates the expected numbers a second time;
a validator that compared its own copy of the table to the table would detect nothing.

FORWARD-COUPLING RULE. This validator owns Case 12 and the preservation of EARLIER
released cases. It deliberately asserts NOTHING about the lifecycle of the Program
Capstone or of any later unit: their activation is their own release's business, and a
forward-looking assertion here would fail a future release for no Case 12 reason. That
is the defect class that had to be removed from the Case 09 and Case 10 scoped
validators before Case 11 could activate, and it is not recreated here.

Usage:
    python3 apps/curriculum-editor/tests/validate_hhh_case12_the_living_record.py
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
UNIT = ROOT / "hhh/campaign-2/case-12-the-living-record"
SOURCE = UNIT / "source"
REGISTRY_FILE = ROOT / "shared/implementation/case-registry.v2.json"
TRACKER_FILE = ROOT / "hhh/production/data/HHH_GAME_REMEDIATION_DEPENDENCY_TRACKER_v1.0.json"
STATIC_SUITE = ROOT / "apps/curriculum-editor/tests/validate_static.py"
BROWSER_HARNESS = ROOT / "apps/curriculum-editor/tests/browser-harness.html"
SHARED_COMPONENT_STYLES = ROOT / "shared/implementation/editor-shell/v1.0/curriculum-components.css"
LAYOUT_SCHEMA = ROOT / "shared/implementation/layout-overrides.schema.v1.json"

CASE_ID = "HHH-C2-CASE12"
DISPLAY_ORDER = 14
DISPLAY_LABEL = "12 - The Living Record"
TITLE = "The Living Record"
UNIT_PATH = "hhh/campaign-2/case-12-the-living-record"
EDITOR_PACKAGE = f"{UNIT_PATH}/source/case-package.json"
SCOPED_VALIDATOR_NAME = "validate_hhh_case12_the_living_record.py"
OWNER = "Nate / Owner"
LEARNER_ROLES = ("student", "accessible")
ALL_ROLES = ("student", "teacher", "answer", "accessible")
ROLE_PAGES = {"student": 12, "teacher": 7, "answer": 5, "accessible": 12}
ROLE_LABELS = {"student": "Student", "teacher": "Teacher", "answer": "Answer Key",
               "accessible": "Accessible"}

# THREE DISTINCT GAME PROVENANCE FACTS.
GAME_COMMIT = "d9fc16baf272cb543c29cbd0c06ec85efad60be8"
AUDITED_GAME_COMMIT = "9b8545ed6ecf98b337326390400076e36789e056"
CURRENT_GAME_MAIN = "d0a4104dfa837ab1b44905a460b941022ba108e1"
BLOCKING_FINDINGS = ("HHH-GAME-C2L5-001", "HHH-GAME-C2L5-002")

BANDS = {"real-documented", "real-fossil", "real-inferred", "real-some-systems",
         "real-debated", "fictional-case", "curriculum-model"}
BAND_LABELS = {
    "real-documented": "DOCUMENTED REAL-WORLD SCIENCE",
    "real-fossil": "DIRECT FOSSIL EVIDENCE",
    "real-inferred": "INFERRED",
    "real-some-systems": "SUPPORTED IN SOME SYSTEMS",
    "real-debated": "DEBATED",
    "fictional-case": "FICTIONAL CASE EVIDENCE",
    "curriculum-model": "CURRICULUM-ORIGINAL SCHEMATIC",
}
FICTIONAL_LABELS = ("A", "B", "C", "D", "E")
REAL_DOIS = ("10.1038/s41559-023-01986-1", "10.1038/s41477-024-01677-0",
             "10.1111/nph.70655", "10.1111/nph.15076")
ESTATE_IDS = ("karst-2023", "merckx-2024", "strullu-derrien-2026", "strullu-derrien-2018")
FIGURE_SELECTORS = ("[data-deep-time-contract]", "[data-two-claims-contract]",
                    "[data-status-convergence-contract]", "[data-first-garden-contract]")
KEYED_TASKS = ("1", "3", "4", "5", "6", "7", "8")
NON_KEYED_TASK = "2"
TASK_TITLES = {
    "1": "Build the Case Vocabulary",
    "2": "Set the Claim Question",
    "3": "Separate Fossil Evidence from Inference",
    "4": "Measure What Each Source Can Establish",
    "5": "Build the Evidence-Status Convergence",
    "6": "Test the Strong Network Claims",
    "7": "Issue the Qualified Evidence-Status Finding",
    "8": "Transfer the Source-Status Rule",
}
FINDING_PARTS = ("1", "2", "3", "4", "5", "6")

# --- TEACHER STRAND NAVIGATION ---------------------------------------------------
# The Teacher Guide's no-game digest tells a teacher which learner page carries each
# assessed strand. Those page numbers are DERIVED FACTS about the learner editions,
# never independent prose, so they are checked against the authored learner structure
# itself. Restating the eight expected numbers here and comparing them to the table
# would only prove the validator agrees with its own copy; the strand is located by its
# stable ``data-source-id`` instead, and the page it lands on is read off the authored
# page sequence. Both learner roles are derived separately, so an edition that
# repaginates on its own cannot hide behind the other one's column.
STRAND_SOURCE_IDS = {
    "A": {"student": "garden-condition", "accessible": "garden-condition-accessible"},
    "B": {"student": "soil-network-scan", "accessible": "soil-network-scan-accessible"},
    "C": {"student": "kess-reading", "accessible": "kess-reading-accessible"},
    "D": {"student": "chemistry-survey", "accessible": "chemistry-survey-accessible"},
    "E": {"student": "live-record", "accessible": "live-record-accessible"},
    "F": {"student": "deep-time-record", "accessible": "deep-time-record-accessible"},
    "G": {"student": "network-dispute", "accessible": "network-dispute-accessible"},
    "H": {"student": "network-counterperspective",
          "accessible": "network-counterperspective-accessible"},
}
DIGEST_TABLE = 'section.page[data-role="teacher"] table.digest-table'
# Separator-agnostic: the middot is presentation, and normalise() folds it to a space.
PRINTED_ON = re.compile(r"\bStudent\s+(\d+)\b.*?\bAccessible\s+(\d+)\b", re.I)
STRAND_ROW_LETTER = re.compile(r"^([A-H])\b")
DECLARED_PAGE = re.compile(r"\bpage\s+(\d+)\s+of\s+(\d+)\b", re.I)
SOURCE_FILES = (("content", "content.html"), ("presentation", "presentation.css"),
                ("taskRegistry", "task-registry.js"), ("layoutOverrides", "layout-overrides.json"))
OUTSIDE_UNIT_PATHS = ("shared/implementation/case-registry.v2.json",
                      f"apps/curriculum-editor/tests/{SCOPED_VALIDATOR_NAME}",
                      "apps/curriculum-editor/tests/browser-harness.html",
                      "apps/curriculum-editor/tests/validate_static.py")

# --- RELEASE STATE ---------------------------------------------------------------
# Case 12 is RELEASED. The candidate-state lifecycle assertions this validator carried
# were CONVERTED into released-state obligations rather than deleted: every gate the
# candidate checked in one direction is still checked, in the other.
RELEASE_SCHEMA = ROOT / "shared/implementation/case-release-history.schema.v1.json"
HISTORY = UNIT / "history"
RELEASE_RECORD = HISTORY / "release-v0.1.json"
OWNER_APPROVAL_RECORD = HISTORY / "CASE12_OWNER_APPROVAL_v0.1.md"
RELEASE_RECORD_PATH = f"{UNIT_PATH}/history/release-v0.1.json"
APPROVAL_RECORD_PATH = f"{UNIT_PATH}/history/CASE12_OWNER_APPROVAL_v0.1.md"
APPROVAL_DATE = "2026-08-24"
# The exact byte set the owner reviewed and printed. It is NOT the certified-source commit:
# the released task-registry.js bytes are created by release conversion, so the release
# pins name the release-conversion commit. Conflating the two is the error these checks
# exist to prevent.
OWNER_PRINTABLE_BASELINE = "5d3d8fe87f220d2d5c63e257e57bff5048d1c5b0"
# The Case 12 review line, recorded verbatim so a later edit cannot quietly invent a
# disposition that never happened or drop one that did. THE ORIGINAL CANDIDATE DID NOT
# PASS, AND NEITHER DID THE FIRST REMEDIATION.
ORIGINAL_CANDIDATE_COMMIT = "2457a8f21cdcdbc81c56c324ba71143ad4817d75"
REMEDIATION_COMMIT = "aecf17b95bb35473256b09587ef448af9a2a4444"
TEACHER_REFERENCE_COMMIT = "cdfb74b356f732be1eea225805adb68e9a9188af"
CENTRING_COMMIT = "8d0ac09786d2a692670ccbdca98147987e5848d5"
PAGE_CHROME_COMMIT = "a2bb9331c6f880919271b881c1c8a1939084cf58"
RECOMPOSITION_COMMIT = "fb562e6d482394a2cc88bf5003f1e7de001fe764"
REVIEW_LINE_COMMITS = (ORIGINAL_CANDIDATE_COMMIT, REMEDIATION_COMMIT,
                       TEACHER_REFERENCE_COMMIT, CENTRING_COMMIT, PAGE_CHROME_COMMIT,
                       RECOMPOSITION_COMMIT, OWNER_PRINTABLE_BASELINE)
# ONE owner statement, covering BOTH gates. Case 12 was not approved with two per-gate
# statements, and manufacturing a second quotation would be a fabrication.
OWNER_STATEMENT = "All approved including printing."
# Per-gate approval tokens that were NEVER uttered by the owner for this case. They are
# listed here only so the validator can prove they appear nowhere in the release records.
FABRICATED_OWNER_TOKENS = ("CASE12_OWNER_SCREEN_REVIEW_PASS", "CASE12_OWNER_PRINT_PASS",
                           "CASE12_OWNER_REVIEW_APPROVED", "CASE12_PRINT_REVIEW_APPROVED")
# FIVE INDEPENDENT GATES, FIVE EXACT DISPOSITION STRINGS. They are historical facts,
# recorded verbatim, and none is a reconstructed, inferred or newly composed label.
#
# TWO EARLIER DRAFTS OF THIS RELEASE GOT THIS WRONG IN THE SAME WAY, and the assertions
# below exist so a third cannot. The first recognised the original candidate's disposition
# alone and denied that the other three PASS strings existed. The second restored those but
# then asserted that the STAGE 4 remediation verification had no exact token - also false,
# the token having been recovered from the original independent-review report. THE SHARED
# DEFECT WAS TREATING THE ABSENCE OF A STRING FROM A WORKING CONTEXT AS EVIDENCE THAT NO
# STRING WAS RECORDED. That is a positive historical claim, not a safe default.
INDEPENDENT_DISPOSITION = "CASE12_INDEPENDENT_REVIEW_REMEDIATION_REQUIRED"
REMEDIATION_FAILED_DISPOSITION = "CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_FAILED"
TEACHER_REFERENCE_DISPOSITION = "CASE12_TEACHER_REFERENCE_INDEPENDENT_VERIFICATION_PASS"
RECOMPOSITION_DISPOSITION = "CASE12_CORRECT_GEOMETRY_RECOMPOSITION_INDEPENDENT_REVIEW_PASS"
FINAL_READINESS_DISPOSITION = "CASE12_FINAL_OWNER_READINESS_INDEPENDENT_VERIFICATION_PASS"
# Every independent disposition this case really carries, paired with the commit its review
# was returned against. A string outside this map is an invention; one inside it that goes
# missing is an erasure. Both are defects, and both are asserted against.
RECORDED_DISPOSITION_COMMITS = {
    INDEPENDENT_DISPOSITION: ORIGINAL_CANDIDATE_COMMIT,
    REMEDIATION_FAILED_DISPOSITION: REMEDIATION_COMMIT,
    TEACHER_REFERENCE_DISPOSITION: TEACHER_REFERENCE_COMMIT,
    RECOMPOSITION_DISPOSITION: RECOMPOSITION_COMMIT,
    FINAL_READINESS_DISPOSITION: OWNER_PRINTABLE_BASELINE,
}
RECORDED_DISPOSITIONS = set(RECORDED_DISPOSITION_COMMITS)
# The two that are FAILURES. They are recorded as failures and may never be restated as
# passes: the chronology this case has to preserve is failure, then remediation, then the
# later PASS.
FAILURE_DISPOSITIONS = (INDEPENDENT_DISPOSITION, REMEDIATION_FAILED_DISPOSITION)
# Closed negative class: the exact shapes of the two false claims independent review caught.
# Only the no-token claim is prohibited - the substantive description of what each review
# verified is untouched. The stage-4 clause is now part of the class, because the statement
# that stage 4 had no token is false.
NO_TOKEN_CLAIM = re.compile(
    r"no token phrase (?:is|was) recorded"
    r"|no recorded token"
    r"|no exact (?:independent )?disposition string"
    r"|no token (?:string|phrase)s? (?:exists?|was recorded|were recorded)"
    r"|recorded as dispositions rather than (?:as )?token strings"
    r"|only one (?:independent )?disposition token"
    r"|no exact token in the available record"
    r"|genuinely (?:tokenless|lacks an exact token)"
    r"|tokenless (?:gate|stage|disposition)", re.I)
OWNER_VISUAL_DEFECT = "CASE12-OWNER-VISUAL-01"
# Disposition-shaped tokens only. The owner-approval record's own FILENAME starts
# CASE12_OWNER_APPROVAL_, and every record surface legitimately names it, so a bare
# CASE12_* scan would flag the file this validator requires to exist. FAILED and REQUIRED
# are in the alternation so an invented FAILURE token is caught as readily as an invented
# pass one.
DISPOSITION_TOKEN = re.compile(
    r"CASE12_[A-Z0-9_]*(?:REVIEW|PASS|BLOCKED|VERIFICATION|FAILED|REQUIRED)[A-Z0-9_]*")
# The printable sources the owner approved. Release conversion may not move a byte of them;
# only task-registry.js is restamped, and only in its lifecycle leaves.
FROZEN_PRINTABLE_SOURCES = {
    "content.html": "41a438ecdc3d0eb911e1a455562436d037a8e5dfcba9c3c63df3392d1c996e4e",
    "presentation.css": "6630647e7f9c8a611f3c496b9ed17cc626502db8d59db933a6171489587543c4",
    "layout-overrides.json": "4bec64bbc2627072356849fa01320381b7f48d46df783490f5f8b52bda175ff7",
}
# The only two task-registry leaves release conversion is permitted to move.
RELEASE_LIFECYCLE_LEAVES = {"status": ("DRAFT", "APPROVED_STABLE"),
                            "ownerReviewStatus": ("OWNER_REVIEW_NOT_STARTED", "OWNER_REVIEW_PASS")}
PENDING_TOKEN_PATTERN = re.compile(r"COMMIT_[A-Z]_PENDING|PENDING|TBD|XXX|PLACEHOLDER")
COMMIT_PATTERN = re.compile(r"^[a-f0-9]{40}$")
RESOLVED_COMMIT_FIELDS = ("originalReleaseApprovalCommit",
                          "canonicalSourceApprovalCommit",
                          "formerArtifactRecoveryCommit")
PATH_TOKEN = re.compile(r"[A-Za-z0-9_./-]+\.(?:json|py|html|css|js)\b")
# Stable leading markers, so these two notes are located by what they claim rather than by
# an index a later edit could silently shift.
FOOTPRINT_NOTE_MARKER = "PRESERVATION IS PROVEN BY DIFF SCOPE"
CHAINING_NOTE_MARKER = "THE CASE 12 SCOPED VALIDATOR WAS ALREADY CHAINED INTO validate_static.py"
# Closed negative class. Case 12's scoped validator was chained into the static suite by the
# ORIGINAL CANDIDATE, so this release adds no chaining commit; the risk here is a record
# that claims the case is currently unchained, or that quietly claims a chaining commit
# this release never made.
UNCHAINED_CLAIM = re.compile(r"\bnot chained\b|\bis(?:\s+currently)?\s+unchained\b", re.I)
TWO_PATH_CLAIM = re.compile(r"exactly two paths|only two paths|two paths outside", re.I)
HARNESS_UNMODIFIED_CLAIM = re.compile(
    r"browser[- ]harness\.html is unmodified|browser harness is unmodified"
    r"|the browser harness[^.]{0,80}\bare unmodified\b", re.I)
# The measured static-suite total at the released state. It is unchanged from the
# owner-approved printable baseline, because this release chains nothing new.
STATIC_COUNT_AT_RELEASE = "833/833"
# Word-anchored on purpose: a bare substring scan would match hexadecimal inside a commit
# pin or a source hash and report a paper size that nobody wrote. The owner supplied NO
# print-environment detail, so none of these may appear in an owner-facing surface.
# BROWSER NAMES THAT ARE ALSO ORDINARY ENGLISH IN THIS CASE'S OWN DEFECT VOCABULARY.
#
# Case 12's history is about the shared HHH PAGE CHROME its presentation.css failed to
# adopt, and about a page sitting against the LEFT EDGE of the preview workspace. A bare
# "chrome" or "edge" scan therefore flags the truthful record; but dropping the word
# entirely, or narrowing "edge" to "microsoft edge", would let an invented owner claim such
# as "The owner reviewed it in Edge." straight through. Both are disambiguated by CONTEXT
# rather than by deletion: the ordinary compound uses are excluded and every other
# occurrence is read as the browser.
BROWSER_CHROME = r"(?<!page )(?<!page-)(?<!editor )(?<!shell )\bchrome\b"
# "edge" is the browser unless it is one of the ordinary geometric uses: a named side
# ("left edge", "right edge", "top/bottom edge"), a possessed edge ("page edge", "frame
# edge"), or an edge OF something ("the edge of the page"). Anything else - "in Edge",
# "from Edge", "Microsoft Edge", "Edge's print dialog" - is the browser and is rejected.
BROWSER_EDGE = (r"(?<!left )(?<!right )(?<!top )(?<!bottom )(?<!page )(?<!page-)(?<!frame )"
                r"(?<!outer )(?<!inner )(?<!leading )(?<!trailing )\bedge\b(?!\s+of\b)")
PRINT_METHOD_PATTERNS = (r"\b100\s?%", r"\bactual size\b", r"\bletter paper\b", r"\bA4\b",
                         r"\bduplex\b", BROWSER_CHROME, BROWSER_EDGE,
                         r"\bsafari\b", r"\bfirefox\b",
                         r"\blaserjet\b", r"\binkjet\b", r"\bfit to page\b",
                         r"\bprint scale of\b", r"\bat \d+\s?% scale\b")

# Lifecycle tokens and production metadata that may never reach a printable page.
BANNED_PRINTABLE = (
    r"\bDRAFT\b", r"\bVALIDATION_BUILD\b", r"\bOWNER_GATE_OPEN\b", r"\bOWNER_REVIEW",
    r"\bAPPROVED_STABLE\b", r"\bREADY_TO_MERGE\b", r"owner review", r"\bgit\b",
    r"\bcommit\b", r"\bbranch\b", r"\bmerge (?:instructions?|request|to main|into main)\b",
    r"validation status", r"\b(?=[a-f0-9]{7,40}\b)(?=[a-f]*\d)[a-f0-9]{7,40}\b",
)
# Runtime implementation identifiers that are never printable classroom content.
BANNED_RUNTIME_IDENTIFIERS = (
    r"\bC2L5\b", r"\bgarden_ailing\b", r"\bnetwork_severed\b", r"\bfungal_named\b",
    r"\bchemistry_islands\b", r"\blive_forgery\b", r"\bskeptic_convinced\b",
    r"\bterraced_garden\b", r"\bsoil_zone\b", r"\bsummit_pavilion\b",
    r"hhh_campaign_2_data", r"\bclueTag\b", r"\bdisfavoredStart\b", r"\bpatternInterject\b",
)
# Capstone material this case may not teach or assess.
CAPSTONE_MATERIAL = (
    r"\bthe saboteur\b", r"\bwho (?:is )?(?:writing|composing) the overwrite\b",
    r"\bsource of the forgeries\b", r"\bSvalbard\b", r"\bARS\b", r"\bVirel\b",
    r"\bquarantine the archive\b", r"\barchive disclosure\b",
)
PROPOSITION_SPLIT = re.compile(r"(?<=[.;!?])\s+")
DECIMAL_GUARD = re.compile(r"(\d)\.(\d)")
PARAGRAPH_TAGS = ("p", "li", "td", "th", "dd", "figcaption", "caption", "h3", "h4", "span")


class Results:
    def __init__(self) -> None:
        self.assertions: list[dict] = []
        self.passed = 0

    def check(self, name: str, ok: bool, detail: object = "") -> bool:
        self.assertions.append({"name": name, "status": "PASS" if ok else "FAIL",
                                **({"detail": str(detail)[:1400]} if not ok and detail != "" else {})})
        if ok:
            self.passed += 1
        return ok


def normalise(text: str) -> str:
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2014", " - ").replace("\u2013", "-").replace("\u00a0", " ")
    text = text.replace("\u2212", "-").replace("\u00b7", " ").replace("\u00b1", "+/-")
    return re.sub(r"\s+", " ", text).strip()


def _prose(text: str) -> str:
    return normalise(text).lower()


def propositions(text: str) -> list[str]:
    guarded = DECIMAL_GUARD.sub("\\1\u0001\\2", normalise(text))
    parts = [p.replace("\u0001", ".").strip() for p in PROPOSITION_SPLIT.split(guarded)]
    return [p for p in parts if p]


def registry_object(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    body = raw.split("=", 1)[1].strip()
    if body.endswith(";"):
        body = body[:-1]
    return json.loads(body)


def load() -> tuple[dict, dict, dict, BeautifulSoup]:
    package = json.loads((SOURCE / "case-package.json").read_text(encoding="utf-8"))
    registry = registry_object(SOURCE / "task-registry.js")
    layout = json.loads((SOURCE / "layout-overrides.json").read_text(encoding="utf-8"))
    soup = BeautifulSoup((SOURCE / "content.html").read_text(encoding="utf-8"), "html.parser")
    return package, registry, layout, soup


def pages_for(soup: BeautifulSoup, role: str) -> list:
    return soup.select(f'section.page[data-role="{role}"]')


def role_text(soup: BeautifulSoup, role: str) -> str:
    return normalise(" ".join(p.get_text(" ", strip=True) for p in pages_for(soup, role)))


def role_raw(soup: BeautifulSoup, role: str) -> str:
    """Role text with whitespace collapsed but punctuation intact.

    normalise() folds the middot, so anything checked against the task-reference or
    status-label separator must be read before normalisation.
    """
    return re.sub(r"\s+", " ",
                  " ".join(p.get_text(" ", strip=True) for p in pages_for(soup, role))).strip()


# ── The eight closed semantic classes ────────────────────────────────────────────
# Each is (subject register, affirmative predicate). A class fires only when BOTH
# match the SAME proposition and no declared qualifier or negation is present in it.
NEGATION = re.compile(
    r"\b(not|never|cannot|can't|does not|do not|is not|are not|no role|neither|nor|"
    r"without|refuse|refuses|refused|do without|would be wrong|wrongly|mistake|"
    r"misconception|overstat\w*|overcorrect\w*|unestablished|insufficient\w*)\b", re.I)
FICTION_QUALIFIER = re.compile(
    r"\b(fiction\w*|in-world|in the (?:story|case)|inside the (?:story|case)|written for (?:a|the) game|"
    r"invented|engineer\w*|cultivat\w*|built|wove|woven|restorer\w*|restoration|"
    r"on purpose|by design|deliberate\w*|first garden|for a story|the case's own)\b", re.I)
INFERENCE_QUALIFIER = re.compile(
    r"\b(infer\w*|worked out|calibrated|phylogen\w*|genomic|reasoned|rather than (?:observed|seen)|"
    r"not an observation)\b", re.I)
FOSSIL_MARKER = re.compile(
    r"\b(fossil|chert|preserved|specimen|rock|windyfield|rhynie|arbuscule|arbuscules|aglaophyton|"
    r"dat(?:e|es|ed|ing)|age of|radiometric|direct fossil)\b", re.I)
IN_STORY_QUALIFIER = re.compile(
    r"\b(fiction\w*|in-world|in the (?:story|case)|inside the (?:story|case)|"
    r"written for (?:a|the) game|invented|for a story|not a claim about the world)\b", re.I)
# Withholding language for the Capstone scan: a firewall stating what it does NOT teach
# is enforcing the firewall, not breaching it.
WITHHOLDING = re.compile(
    r"\b(nothing about|none of|not (?:taught|assessed|investigated|reproduced)|"
    r"neither taught|does not (?:teach|assess)|withheld|reserved for)\b", re.I)
# The debate concept needs its OWN disclaimer set. "insufficiently supported" and
# "unestablished" are its SUBJECT REGISTER, so the global NEGATION list would let the
# collapse through by treating the subject as its own disclaimer.
DEBATE_NEGATION = re.compile(
    r"\b(not the same as|does not mean|do not mean|is not|are not|no role|refuse\w*|"
    r"misconception|wrongly|overcorrect\w*|would be wrong|does not say|do not say|"
    r"does not show|does not establish)\b", re.I)
SOME_SYSTEMS_QUALIFIER = re.compile(
    r"\b(in (?:some|particular|those|these) systems|mycoheterotroph\w*|the systems)\b", re.I)
# The origin register of the ``fossilAgeAsOrigin`` class, declared ONCE. It is the
# class predicate, and nothing else may restate a shorter copy of it: the previous form
# repeated an abbreviated list inside a fossil-context carve-out, so every proposition
# reached through began / begun / first arose / started / came into being was silently
# exempted whenever a fossil word appeared anywhere in the same sentence.
ORIGIN_PREDICATE = re.compile(
    r"\b(origin|began|begun|first (?:appeared|evolved|arose)|started|"
    r"came into (?:being|existence))\b", re.I)
# A block that QUOTES or REFUSES the fossil-as-origin collapse is not asserting it.
# This is deliberately a narrow refusal/misconception register rather than the global
# negation list: a bare unrelated "not" elsewhere in a long block must not disable the
# guard for a collapse asserted in a different sentence of that block.
REFUSAL_CONTEXT = re.compile(
    r"\b(refuse\w*|do not credit|misconception|watch for|would be wrong|wrongly|"
    r"redirect|overstat\w*|dates the fossil|dates the rock|the age of the (?:chert|fossil)|"
    r"not the (?:origin|beginning)|is not (?:when|the origin|the beginning))\b", re.I)

# CONTENT_ORDERING_AND_ACCESSIBLE_FLOW v1.0.2, read strictly: the teacher controls
# grading, so no learner-facing surface explains a task's assessment status. A closed
# negative class - it polices grading-POLICY commentary, never the instructional facts
# a learner does need ("there is no right answer", "optional", "not required",
# "nothing on these pages depends on it"), which stay permitted by construction.
GRADING_COMMENTARY = re.compile(
    r"\b(not scored|unscored|ungraded|not graded|no marks|not marked|"
    r"not assessed|unassessed|is not being assessed|for participation only|"
    r"participation only|does not count towards? (?:your |the )?(?:grade|score|mark)|"
    r"excluded from (?:correctness )?scoring|will not be (?:scored|graded|marked))\b", re.I)
# The five real-world evidence layers. The first card carrying any of them is the
# start of the real-science brief.
REAL_SCIENCE_LAYERS = ("real-documented", "real-fossil", "real-inferred",
                       "real-some-systems", "real-debated")
# The comparative-age proposition this case may not print or certify. The certified
# estate supports the METHOD of deep-time reconstruction, not this statement.
WITHDRAWN_DEEP_TIME_CLAIM = re.compile(
    r"older than (?:the|its|any) (?:oldest )?fossil|"
    r"(?:partnership|symbiosis|mycorrhizas?) (?:is|was|are|were) older than|"
    r"began earlier than any fossil", re.I)
# The verified F2 author list. "Genoveva Evans" was a metadata error in the candidate.
F2_AUTHORS = ("Strullu-Derrien", "Wightman", "McDonnell", "Gareth Evans", "Fercoq",
              "Kenrick", "Ferrari", "Schornack")
F2_RETIRED_GIVEN_NAME = re.compile(r"\bGenoveva\b", re.I)


CONCEPTS = {
    "firstGardenAsWildProof": (
        re.compile(r"\b(first garden|the garden'?s? (?:web|network)|cross-zone inoculation|the graft)\b", re.I),
        re.compile(r"\b(proves?|proven|demonstrates?|establishes?|shows? that|means? that)\b"
                   r"[^.]{0,90}\b(real|wild|forest|forests|ecosystem|ecosystems|nature|natural soil)\b", re.I)),
    "symbiosisAsUniversalSharing": (
        re.compile(r"\b(mycorrhiza|mycorrhizas|mycorrhizae|mycorrhizal|symbiosis|the partnership)\b", re.I),
        re.compile(r"\b(so|therefore|which means|means? that|proves?|shows? that|establishes?)\b"
                   r"[^.]{0,90}\b(every|all)\s+plants?\b[^.]{0,60}"
                   r"\b(shares?|sharing|exchanges?|transfers?|connected)\b", re.I)),
    "debatedMeansNever": (
        re.compile(r"\b(debated|not established|insufficiently supported|unsupported|"
                   r"no published evidence|the dispute|the review found)\b", re.I),
        re.compile(r"\b(so|therefore|which means|means? that|proves?|shows? that)\b"
                   r"[^.]{0,90}\b(never|nothing is transferred|no transfer|"
                   r"does not (?:happen|occur)|do not (?:happen|occur))\b", re.I)),
    "fossilAgeAsOrigin": (
        re.compile(r"\b407\b", re.I),
        ORIGIN_PREDICATE),
    "inferenceAsObservation": (
        re.compile(r"\b(inferred|inference|earlier (?:origin|chronology)|older than the oldest fossil)\b", re.I),
        re.compile(r"\b(fossil evidence shows?|the fossil shows?|directly (?:observed|shown|shows?)|"
                   r"we (?:can )?see it|observed directly|preserved in rock)\b", re.I)),
    "fictionalRepairAsTreatment": (
        re.compile(r"\b(cross-zone inoculation|inoculation|the graft|grafting)\b", re.I),
        re.compile(r"\b(is|are)\s+(?:an?\s+)?(?:established|proven|standard|accepted|real-world)\b"
                   r"|\b(restores?|repairs?|works?)\b[^.]{0,60}\b(real|forest|forests|ecosystem|ecosystems)\b", re.I)),
}
CONCEPT_QUALIFIERS = {
    "firstGardenAsWildProof": (NEGATION, IN_STORY_QUALIFIER),
    "symbiosisAsUniversalSharing": (NEGATION, SOME_SYSTEMS_QUALIFIER),
    "debatedMeansNever": (DEBATE_NEGATION,),
    "fossilAgeAsOrigin": (NEGATION,),
    "inferenceAsObservation": (NEGATION, INFERENCE_QUALIFIER),
    "fictionalRepairAsTreatment": (NEGATION, IN_STORY_QUALIFIER),
}


def exempt_concepts(node) -> set[str]:
    """Concepts an ancestor of this node declares an exemption for."""
    allowed: set[str] = set()
    cur = node
    while cur is not None and getattr(cur, "get", None):
        if cur.get("data-semantic-exemption") or cur.get("data-tested-claim") \
                or cur.get("data-fictional-data") or cur.get("data-optional-context"):
            allowed |= set(CONCEPTS) | {"optionalEvidenceRequired"}
        cur = cur.parent
    return allowed


def semantic_hits(soup: BeautifulSoup, roles=ALL_ROLES) -> list[tuple[str, str, str]]:
    """(role, concept, proposition) for every unexempted firing."""
    hits: list[tuple[str, str, str]] = []
    for role in roles:
        for page in pages_for(soup, role):
            for node in page.find_all(PARAGRAPH_TAGS):
                if node.find(PARAGRAPH_TAGS):
                    continue  # scan leaf-level paragraph containers only
                allowed = exempt_concepts(node)
                text = node.get_text(" ", strip=True)
                if not text:
                    continue
                for prop in propositions(text):
                    for concept, (subject, predicate) in CONCEPTS.items():
                        if concept in allowed:
                            continue
                        if not (subject.search(prop) and predicate.search(prop)):
                            continue
                        # No fossil-context carve-out. The class fires only when an
                        # ORIGIN_PREDICATE is present, and a sentence that merely dates
                        # the specimen carries no origin predicate, so the carve-out
                        # bought nothing and cost the predicates it failed to repeat.
                        if any(q.search(prop) for q in CONCEPT_QUALIFIERS[concept]):
                            continue
                        hits.append((role, concept, prop))
    return hits


BLOCK_TAGS = ("p", "li", "td", "th", "dd", "figcaption", "caption")


def blocks_for(soup: BeautifulSoup, roles=ALL_ROLES):
    """Whole block-level containers, with their full text, per role."""
    for role in roles:
        for page in pages_for(soup, role):
            for node in page.find_all(BLOCK_TAGS):
                text = node.get_text(" ", strip=True)
                if text:
                    yield role, node, normalise(text)


# ── Predicates reused by the mutation controls ───────────────────────────────────
def p_no_semantic_collapse(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    return not semantic_hits(soup)


def _declared_exempt(node) -> bool:
    """True when this node sits inside a declared semantic-exemption container."""
    for ancestor in [node, *node.parents]:
        if getattr(ancestor, "get", None) and (
                ancestor.get("data-semantic-exemption")
                or ancestor.get("data-tested-claim")
                or ancestor.get("data-fictional-data")):
            return True
    return False


def p_every_407_is_a_fossil_age(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """Every printed 407 sits in a block that also names the fossil evidence.

    Read at block level, not per sentence: a figure band carries its status label and
    its age in sibling spans, and a note carries its qualifier in the sentence before.

    A block that QUOTES or REFUSES the collapse is not asserting it, but the exemption
    is tied to a DECLARED exemption container or to the narrow refusal/misconception
    register - never to a bare unrelated "not" somewhere else in a long block, which
    is how this guard previously let an unqualified 407 through.
    """
    for role, node, text in blocks_for(soup):
        if "407" not in text:
            continue
        if FOSSIL_MARKER.search(text):
            continue
        if _declared_exempt(node) or REFUSAL_CONTEXT.search(text):
            continue
        return False
    return True


def p_no_origin_date_printed(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """No role prints a numeric date for the ORIGIN of mycorrhizal symbiosis.

    The only figure the certified estate supports is the fossil age. Any other
    'N million years' token is an origin date the packet cannot support.
    """
    for role in ALL_ROLES:
        text = normalise(role_text(soup, role))
        for match in re.finditer(r"(\d[\d,.]*)\s*(?:\+/-\s*[\d.]+\s*)?million\s+years", text, re.I):
            if not match.group(1).startswith("407"):
                return False
    return True


WHOLE_SLOPE = re.compile(r"\b(whole slope|entire slope|across the (?:whole|entire) slope|"
                         r"one continuous (?:web|network)|continuous system)\b", re.I)


def p_whole_slope_network_is_engineered(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """Every learner-facing whole-slope claim carries a cultivated/engineered qualifier
    IN ITS OWN LOCAL CONTEXT.

    The bounded local unit is the sentence carrying the claim plus its immediate
    neighbours, because the qualifier legitimately sits in the neighbouring sentence of
    the same note or figure caption, which is where a reader meets it. Testing the whole
    block instead let a fiction qualifier in an unrelated sentence at the other end of a
    long note validate an otherwise universal wild-network claim.
    """
    for role, node, text in blocks_for(soup, LEARNER_ROLES):
        if not WHOLE_SLOPE.search(text):
            continue
        props = propositions(text)
        for index, prop in enumerate(props):
            if not WHOLE_SLOPE.search(prop):
                continue
            window = " ".join(props[max(0, index - 1):index + 2])
            if not FICTION_QUALIFIER.search(window):
                return False
    return True


def p_debated_is_not_a_refutation(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """Both learner editions print the rule that debated does not mean refuted."""
    for role in LEARNER_ROLES:
        text = _prose(role_text(soup, role))
        if "does not mean" not in text and "not the same as" not in text:
            return False
        if "never happens" not in text and "transfer never" not in text \
                and "never occurs" not in text:
            return False
    return True


def p_both_overcorrections_are_tested(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """Task 6 supplies at least one overgeneralization AND one overcorrection to reject."""
    audit = registry.get("networkClaimAudit", {})
    if "bothOvercorrectionsRule" not in audit:
        return False
    for role in LEARNER_ROLES:
        text = _prose(role_text(soup, role))
        if "overstated" not in text or "overcorrected" not in text:
            return False
    return True


def p_optional_context_stays_optional(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """Ilreth-Mar is inside [data-optional-context], labelled, and absent from the Answer Key.

    The learner-facing label states the INSTRUCTIONAL fact - the card is optional, and
    nothing in the required work depends on it - and carries no grading-policy
    commentary. The formal not-assessed status lives in the Teacher Edition and the task
    registry, which this predicate still requires. Removing the words "NOT ASSESSED"
    from the learner page weakens nothing: the firewall below is unchanged.
    """
    marker = re.compile(r"ilreth", re.I)
    for role in LEARNER_ROLES:
        containers = [n for p in pages_for(soup, role) for n in p.select("[data-optional-context]")]
        if not containers:
            return False
        if not any("OPTIONAL CONTEXT - NOT REQUIRED" in c.get_text(" ", strip=True).upper()
                   for c in containers):
            return False
        if not any("nothing on these pages depends on it"
                   in _prose(c.get_text(" ", strip=True)) for c in containers):
            return False
        if any(GRADING_COMMENTARY.search(c.get_text(" ", strip=True)) for c in containers):
            return False
        for page in pages_for(soup, role):
            for node in page.find_all(PARAGRAPH_TAGS):
                if node.find(PARAGRAPH_TAGS):
                    continue
                if marker.search(node.get_text(" ", strip=True)) and not any(
                        c in node.parents or c is node for c in containers):
                    return False
    # The Answer Key must be able to NAME the optional card in order to refuse a
    # response that rests on it. It may do so only inside a declared refusal floor.
    for page in pages_for(soup, "answer"):
        for node in page.find_all(PARAGRAPH_TAGS):
            if node.find(PARAGRAPH_TAGS):
                continue
            if marker.search(node.get_text(" ", strip=True)) and not any(
                    a.get("data-semantic-exemption") for a in [node, *node.parents]
                    if getattr(a, "get", None)):
                return False
    dep = registry.get("runtimeDependency", {}).get("optionalRuntimeSourceNotElevated", {})
    return dep.get("curriculumStatus") == "OPTIONAL_UNASSESSED"



def p_learner_roles_carry_no_grading_commentary(soup: BeautifulSoup, registry: dict,
                                                package: dict) -> bool:
    """No Student or Accessible surface explains a task's grading status.

    Only RENDERED learner text is scanned, so the formal assessment status held in the
    task registry, the Teacher Edition and internal metadata is untouched - which is
    where it belongs, because the teacher controls grading.
    """
    for role in LEARNER_ROLES:
        if GRADING_COMMENTARY.search(role_text(soup, role)):
            return False
    return True


def _page_index(soup: BeautifulSoup, role: str, node) -> int:
    pages = pages_for(soup, role)
    for index, page in enumerate(pages):
        if node is page or page in node.parents:
            return index
    return -1


def p_task_two_precedes_the_real_science_brief(soup: BeautifulSoup, registry: dict,
                                               package: dict) -> bool:
    """In BOTH learner roles Task 2 sits after the fictional dossier and before the
    first real-science source card, in document order and on an earlier page.

    Asserted structurally rather than against historical page numbers: the anchors are
    the optional-context container that closes the fictional dossier, the first card
    carrying a real-world evidence layer, and the two real-science figures.
    """
    for role in LEARNER_ROLES:
        sequence = [n for page in pages_for(soup, role) for n in page.descendants
                    if getattr(n, "get", None)]
        task_two = next((n for n in sequence
                         if n.get("data-shell-task-heading") == NON_KEYED_TASK), None)
        optional = [n for n in sequence if n.get("data-optional-context")]
        real_cards = [n for n in sequence
                      if n.get("data-evidence-layer") in REAL_SCIENCE_LAYERS]
        real_figures = [n for n in sequence if n.get("data-deep-time-contract")
                        or n.get("data-two-claims-contract")]
        if task_two is None or not optional or not real_cards or not real_figures:
            return False
        order = {id(n): i for i, n in enumerate(sequence)}
        if order[id(task_two)] < max(order[id(n)] for n in optional):
            return False
        first_real = min(order[id(n)] for n in real_cards + real_figures)
        if order[id(task_two)] > first_real:
            return False
        first_real_node = next(n for n in real_cards + real_figures
                               if order[id(n)] == first_real)
        if _page_index(soup, role, task_two) >= _page_index(soup, role, first_real_node):
            return False
    return True


def p_f2_author_attribution_is_verified(soup: BeautifulSoup, registry: dict,
                                        package: dict) -> bool:
    """The 2026 fossil source carries its verified eight-author list, Gareth Evans
    included, and the candidate's retired given name appears nowhere in the package."""
    source = next((s for s in registry.get("realScienceEstate", {}).get("sources", [])
                   if s.get("id") == "strullu-derrien-2026"), None)
    if source is None:
        return False
    citation = normalise(source.get("citation", ""))
    if any(author not in citation for author in F2_AUTHORS):
        return False
    if source.get("doi") != "10.1111/nph.70655":
        return False
    pages = normalise(source.get("volumeIssuePages", ""))
    if "249(1)" not in pages or "448" not in pages or "459" not in pages:
        return False
    blobs = [json.dumps(registry, ensure_ascii=False), json.dumps(package, ensure_ascii=False),
             str(soup), (UNIT / "README.md").read_text(encoding="utf-8")]
    if any(F2_RETIRED_GIVEN_NAME.search(blob) for blob in blobs):
        return False
    return "Gareth Evans" in role_text(soup, "teacher")


def p_withdrawn_deep_time_claim_is_not_certified(soup: BeautifulSoup, registry: dict,
                                                 package: dict) -> bool:
    """The comparative-age proposition is neither printed nor certified anywhere, and
    the method claim that replaced it is present in its own right.

    The certified estate supports HOW deep-time inference is constructed when the fossil
    record is sparse. It does not support "the partnership is older than the oldest
    fossil that preserves it", so no role asserts that, the 2018 review lists it on its
    limitation side, and the deep-time boundary records the withdrawal.
    """
    inferred = registry.get("deepTimeBoundary", {}).get("inferredSide", {})
    printed = _prose(inferred.get("printedClaim", ""))
    if not printed or WITHDRAWN_DEEP_TIME_CLAIM.search(printed):
        return False
    if any(marker not in printed for marker in ("reconstruct", "calibrated", "genomic", "inference")):
        return False
    if "withdrawnClaim" not in inferred:
        return False
    for role, node, text in blocks_for(soup):
        if not WITHDRAWN_DEEP_TIME_CLAIM.search(text):
            continue
        if _declared_exempt(node) or REFUSAL_CONTEXT.search(text):
            continue
        return False
    source = next((s for s in registry.get("realScienceEstate", {}).get("sources", [])
                   if s.get("id") == "strullu-derrien-2018"), None)
    if source is None:
        return False
    if any(WITHDRAWN_DEEP_TIME_CLAIM.search(str(claim)) for claim in source.get("supports", [])):
        return False
    if not any(WITHDRAWN_DEEP_TIME_CLAIM.search(str(claim))
               for claim in source.get("doesNotSupport", [])):
        return False
    scope = _prose(source.get("additionToEstate", {}).get("scopeLimit", ""))
    return "how deep-time inference is constructed when the fossil record is sparse" in scope


def p_deep_time_method_distinction_is_taught(soup: BeautifulSoup, registry: dict,
                                             package: dict) -> bool:
    """Both learner editions still teach the sparse-record / reconstruction / inference
    distinction that replaced the withdrawn comparative-age proposition."""
    for role in LEARNER_ROLES:
        text = _prose(role_text(soup, role))
        if "only part of the history" not in text:
            return False
        if "reconstruct" not in text and "rebuil" not in text:
            return False
        if "inference" not in text:
            return False
        if "calibrated" not in text or "genom" not in text:
            return False
    return True


# The shared editor shell — not the case — owns where a printable page sits inside the
# preview workspace: curriculum-components.css lays the pages out as a centred column on
# screen, and the editor shell switches that to block flow for print. A case that
# redeclares `.workspace { display: ... }` silently disables the inherited centring
# (`align-items` is inert on a block container) and the page drifts to the workspace's
# left edge. Case 12 shipped exactly that defect (CASE12-OWNER-VISUAL-01).
#
# The guard is a closed negative class plus a positive structural marker, not an open
# blacklist of ways to move a box. The negative class is the small set of properties that
# can actually displace the page horizontally; the positive marker is the shared rule that
# must still be there to inherit from. Both are required, so the assertion cannot pass by
# the shared rule quietly disappearing.
# The rule boundary is matched as ZERO WIDTH. Consuming the previous rule's closing brace
# would make two adjacent rules that both match the same target regex mutually exclusive:
# the first match eats the `}` the second one needs to anchor on, and the second rule is
# never seen. A case that declared `.page-frame` twice in a row could therefore hide a
# margin-doubling declaration in the second copy, which is precisely the defect these
# patterns exist to refuse.
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.S)


def css_rules(text: str) -> str:
    """CSS with comments removed, ready for rule scanning.

    Comments are stripped FIRST because the selector these patterns capture is everything
    between the previous rule and the next brace, which includes any comment written above
    the rule. A commented rule would then never compare equal to its own selector, and a
    comment that merely contained an ``@`` would make the at-rule filter skip the real rule
    underneath it -- silently disabling the guard on exactly the declaration it protects.
    """
    return CSS_COMMENT.sub("", text)


RULE_BOUNDARY = r"(?:^|(?<=[},]))\s*"
RULE_BODY = re.compile(RULE_BOUNDARY + r"([^{}]*?)\{([^{}]*)\}", re.S)
WORKSPACE_RULE = re.compile(RULE_BOUNDARY + r"([^{}]*?\.workspace[^{}]*?)\{([^{}]*)\}", re.S)
PAGE_RULE = re.compile(RULE_BOUNDARY + r"([^{}]*?\.page(?![\w-])[^{}]*?)\{([^{}]*)\}", re.S)
PAGE_FRAME_RULE = re.compile(RULE_BOUNDARY + r"([^{}]*?\.page-frame[^{}]*?)\{([^{}]*)\}", re.S)
# The shared shell positions .page-frame absolutely at the margin insets. A case that adds
# padding there applies every margin a second time: Case 12 shipped that too, and the
# printable block measured 624x840 instead of the canonical 720x936.
FRAME_DOUBLING_PROPERTIES = ("padding", "padding-left", "padding-right", "padding-top",
                             "padding-bottom", "padding-inline", "padding-block",
                             "inset", "top", "right", "bottom", "left", "position")
# Closed class: the properties that can move a page horizontally within its container.
DISPLACING_PROPERTIES = ("display", "justify-content", "justify-items", "place-content",
                         "place-items", "align-items", "margin", "margin-left",
                         "margin-right", "margin-inline", "margin-inline-start",
                         "margin-inline-end", "transform", "translate", "position",
                         "left", "right", "inset", "inset-inline", "float")


def _declared_properties(body: str) -> set:
    return {d.split(":", 1)[0].strip().lower()
            for d in body.split(";") if ":" in d}


def p_case_does_not_override_shared_page_centring(soup: BeautifulSoup, registry: dict,
                                                  package: dict) -> bool:
    case_css = css_rules((SOURCE / "presentation.css").read_text(encoding="utf-8"))
    # Negative class — the case declares no `.workspace` rule that displaces the page,
    # and pins no horizontal offset onto `.page` itself.
    for pattern, banned in ((WORKSPACE_RULE, DISPLACING_PROPERTIES),
                           (PAGE_RULE, DISPLACING_PROPERTIES),
                           (PAGE_FRAME_RULE, FRAME_DOUBLING_PROPERTIES)):
        for selector, body in pattern.findall(case_css):
            if "@" in selector:
                continue
            if _declared_properties(body) & set(banned):
                return False
    # Positive structural marker — the shared centred-column layout still exists to inherit.
    shared_css = css_rules(SHARED_COMPONENT_STYLES.read_text(encoding="utf-8"))
    shared_rules = [body for selector, body in WORKSPACE_RULE.findall(shared_css)
                    if "@" not in selector and selector.strip() == ".workspace"]
    if not shared_rules:
        return False
    declared = " ".join(shared_rules).replace(" ", "")
    if not ("display:flex" in declared and "flex-direction:column" in declared
            and "align-items:center" in declared):
        return False
    # The shared shell must still absolutely position the page frame, or there would be
    # nothing supplying the margin insets the case no longer declares.
    shell_css = css_rules(
        (ROOT / "shared/implementation/editor-shell/v1.0/editor-shell.css").read_text(encoding="utf-8"))
    frame_insets = [body for selector, body in PAGE_FRAME_RULE.findall(shell_css)
                    if "@" not in selector]
    shared_frame = [body for selector, body in PAGE_FRAME_RULE.findall(shared_css)
                    if "@" not in selector]
    if not (any("position:absolute" in b.replace(" ", "") for b in shared_frame)
            and any("--margin-left" in b for b in frame_insets)):
        return False
    # Screen centring is only half of the inherited behaviour. The shared shell also
    # switches the workspace out of the centred flex column and into block flow for print,
    # and a case that inherits the screen rule while the print rule quietly disappeared
    # would still render wrongly on paper. Both halves are required.
    print_blocks = re.findall(r"@media\s+print\s*\{((?:[^{}]|\{[^{}]*\})*)\}", shell_css, re.S)
    return any(any(selector.strip() == ".workspace" and "display:block" in body.replace(" ", "")
                   for selector, body in WORKSPACE_RULE.findall(block))
               for block in print_blocks)


def p_printable_band_is_margined_once(soup: BeautifulSoup, registry: dict,
                                      package: dict) -> bool:
    """The printable page frame is the canonical 720 x 960 px, derived from the tokens.

    Not a recorded measurement and not a page-count constant: the frame is COMPUTED from the
    page-size and margin tokens the case declares, so it moves if either token moves and it
    cannot agree with a stale note. The failure it exists to catch is the one Case 12
    shipped -- every margin applied a second time, which gave a 624 x 864 frame and a
    624 x 840 content band instead of 720 x 960 and 720 x 936 -- so the case is also
    required to add no inset of its own on top of the shared one. The content band is the
    frame less the shared publication footer, which this sheet does not size, so the frame
    is the largest part of that geometry the case itself is answerable for.
    """
    case_css = css_rules((SOURCE / "presentation.css").read_text(encoding="utf-8"))
    tokens = {}
    for selector, body in RULE_BODY.findall(case_css):
        if selector.strip() != ":root":
            continue
        for declaration in body.split(";"):
            if ":" not in declaration:
                continue
            name, value = declaration.split(":", 1)
            tokens[name.strip()] = value.strip()
    try:
        page_w, page_h = (_inches(tokens["--page-w"]), _inches(tokens["--page-h"]))
        insets = [_inches(tokens[f"--margin-{side}"])
                  for side in ("top", "right", "bottom", "left")]
    except (KeyError, ValueError):
        return False
    if page_w != 8.5 or page_h != 11 or set(insets) != {0.5}:
        return False
    # The shared shell applies each margin exactly once, as an absolute inset. The case
    # adding any inset or padding of its own on the same box would apply them twice; the
    # frame guard above already refuses that, and this is the arithmetic it protects.
    frame_w = round((page_w - insets[1] - insets[3]) * 96)
    frame_h = round((page_h - insets[0] - insets[2]) * 96)
    return (frame_w, frame_h) == (720, 960)


def _inches(value: str) -> float:
    value = value.strip()
    if not value.endswith("in"):
        raise ValueError(value)
    return float(value[:-2])


def p_no_capstone_lifecycle_assertion(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """No Case 12 artifact asserts Capstone or later-unit lifecycle state."""
    # The curriculum artifacts a future release would freeze. The package README and
    # this validator legitimately DISCUSS the firewall in prose and are not scanned for
    # the identifier they exist to talk about; the assertion below is about what the
    # shipped curriculum asserts, not about what its documentation may mention.
    blobs = [json.dumps(registry), json.dumps(package), str(soup)]
    for blob in blobs:
        if "HHH-C2-CAPSTONE" in blob:
            return False
        if re.search(r"displayOrder\D{0,4}1[5-9]\b", blob):
            return False
        if re.search(r"(?:capstone|later units?)[^.]{0,80}\b(remains?|stays?)\b[^.]{0,40}"
                     r"\b(DRAFT|planned|reservation)\b", blob, re.I):
            return False
    return True


def p_capstone_material_is_not_taught(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """No printable role teaches or assesses reserved Capstone instructional material."""
    for role, node, text in blocks_for(soup):
        if NEGATION.search(text) or WITHHOLDING.search(text):
            continue  # the firewall stating what it withholds is not teaching it
        for pattern in CAPSTONE_MATERIAL:
            if re.search(pattern, text, re.I):
                return False
    return True


def p_provenance_facts_stay_separate(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """The three game commits are distinct and each is recorded in its own field."""
    dep = registry.get("runtimeDependency", {})
    trio = (dep.get("auditedGameCommit"), dep.get("reviewedRuntimeCommit"), dep.get("currentGameMain"))
    if trio != (AUDITED_GAME_COMMIT, GAME_COMMIT, CURRENT_GAME_MAIN):
        return False
    if len(set(trio)) != 3:
        return False
    return registry.get("gameCommit") == GAME_COMMIT


def p_estate_is_closed_and_certified(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """Exactly the four certified publications, each with its DOI and its two-sided use."""
    estate = registry.get("realScienceEstate", {})
    sources = estate.get("sources", [])
    if [s.get("id") for s in sources] != list(ESTATE_IDS):
        return False
    for s in sources:
        if s.get("doi") not in REAL_DOIS:
            return False
        if not s.get("supports") or not s.get("doesNotSupport"):
            return False
        if not s.get("verificationRoute") or not s.get("mandatoryQualification"):
            return False
    return "estateClosureRule" in estate


def p_h18_variance_is_recorded_not_corrected(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """The H18 attribution variance is recorded, the frozen audit is not claimed corrected."""
    src = next((s for s in registry.get("realScienceEstate", {}).get("sources", [])
                if s.get("id") == "merckx-2024"), None)
    if src is None or src.get("auditAttributionStatus") != "AUDIT_ATTRIBUTION_VARIANCE_RECORDED":
        return False
    var = src.get("auditAttributionVariance", {})
    if var.get("auditAttribution") != "Selosse et al.":
        return False
    if "Merckx" not in str(var.get("verifiedAttribution", "")):
        return False
    if var.get("activationImpact") != "NOT_A_BLOCKER":
        return False
    handling = _prose(str(var.get("handling", "")))
    if "not edited" not in handling or "audit was corrected" not in handling:
        return False
    readme = _prose((UNIT / "README.md").read_text(encoding="utf-8"))
    return ("selosse et al" in readme and "merckx" in readme
            and "is not edited" in readme and "not a case 12 activation blocker" in readme)


def p_cer_is_not_used(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    decision = registry.get("cerDecision", {})
    if decision.get("decision") != "CER_NOT_USED" or decision.get("reasonCode") != "STRUCTURAL_MISMATCH":
        return False
    for selector in decision.get("prohibitedSelectors", []):
        if soup.select(selector):
            return False
    return True


def p_finding_keeps_six_separate_parts(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """The culminating product renders six separately marked parts in both learner editions."""
    for role in LEARNER_ROLES:
        parts = [n.get("data-finding-part")
                 for p in pages_for(soup, role) for n in p.select("[data-finding-part]")]
        if sorted(parts) != sorted(FINDING_PARTS):
            return False
    return True


def p_answer_key_omits_task_two_without_renumbering(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    keyed = [n.get("data-shell-task-heading")
             for p in pages_for(soup, "answer") for n in p.select("[data-shell-task-heading]")]
    if sorted(keyed) != sorted(KEYED_TASKS):
        return False
    return "Task 2" in role_text(soup, "answer") and "not keyed" in _prose(role_text(soup, "answer"))


def learner_page_of_strand(soup: BeautifulSoup, role: str, source_id: str) -> int | None:
    """The 1-based printed page of the learner page that actually carries ``source_id``.

    Derived from the authored page sequence for that role, then cross-checked against the
    page's own ``aria-label`` declaration so that a reordered edition cannot keep a stale
    position quietly. Returns ``None`` when the strand is absent, appears on more than one
    page of the edition, or the two derivations disagree.
    """
    found: int | None = None
    for index, page in enumerate(pages_for(soup, role), start=1):
        if page.select_one(f'[data-source-id="{source_id}"]') is None:
            continue
        if found is not None:
            return None
        declared = DECLARED_PAGE.search(page.get("aria-label") or "")
        if declared is None or int(declared.group(1)) != index:
            return None
        found = index
    return found


def teacher_strand_references(soup: BeautifulSoup) -> dict[str, tuple[int, int]]:
    """``{strand letter: (student page, accessible page)}`` exactly as the Teacher prints it.

    The parser FAILS CLOSED. A navigation table is only readable when every one of its
    body rows is a recognised strand row carrying both learner references, and no strand
    letter appears twice. Skipping an unparsable row would let a ninth, unrecognised
    navigation row ride along unchecked, and overwriting a repeated letter would let a
    duplicated strand row hide a wrong reference behind a correct one regardless of which
    order the two appeared in. Either shape returns ``{}``, which the navigation assertion
    rejects because it no longer covers A to H.
    """
    table = soup.select_one(DIGEST_TABLE)
    if table is None:
        return {}
    references: dict[str, tuple[int, int]] = {}
    for row in table.select("tbody tr"):
        header = row.find("th", attrs={"scope": "row"})
        cells = row.find_all("td")
        if header is None or not cells:
            return {}
        letter = STRAND_ROW_LETTER.match(normalise(header.get_text(" ", strip=True)))
        printed = PRINTED_ON.search(normalise(cells[-1].get_text(" ", strip=True)))
        if letter is None or printed is None:
            return {}
        if letter.group(1) in references:
            return {}
        references[letter.group(1)] = (int(printed.group(1)), int(printed.group(2)))
    return references


def p_teacher_strand_navigation_is_accurate(soup: BeautifulSoup, registry: dict,
                                            package: dict) -> bool:
    """Every Teacher 'Printed on' reference equals the learner page that carries the strand.

    A teacher navigating from this table must land on the page the strand is really on, in
    whichever edition their class is holding.
    """
    references = teacher_strand_references(soup)
    if sorted(references) != sorted(STRAND_SOURCE_IDS):
        return False
    for letter, ids in STRAND_SOURCE_IDS.items():
        actual = (learner_page_of_strand(soup, "student", ids["student"]),
                  learner_page_of_strand(soup, "accessible", ids["accessible"]))
        if None in actual or actual != references[letter]:
            return False
    return True


def _table_fill_heights(css: str) -> tuple[dict, dict]:
    """Student and Accessible `min-height`, in inches, per declared `.table-response.*-cell`.

    A closed class derived from what the sheet actually declares rather than from a listed
    set of cell names, so a cell family authored later is compared the moment it exists.
    """
    student: dict[str, float] = {}
    accessible: dict[str, float] = {}
    for selector, body in RULE_BODY.findall(css):
        selector = selector.strip()
        if "@" in selector:
            continue
        match = re.fullmatch(r"(\.accessible\s+)?\.table-response\.([a-z0-9-]+)", selector)
        height = re.search(r"min-height:\s*([\d.]+)in", body)
        if not match or not height:
            continue
        (accessible if match.group(1) else student)[match.group(2)] = float(height.group(1))
    return student, accessible


def p_accessible_is_never_smaller(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    """No Accessible response is smaller than its Student counterpart for the same obligation."""
    layout = package.get("__layout__") or json.loads(
        (SOURCE / "layout-overrides.json").read_text(encoding="utf-8"))
    acc = {a["persistId"][1:]: a for a in layout["areas"]}
    stu = {a["persistId"][1:]: a for a in layout["student"]["areas"]}
    for key, s in stu.items():
        a = acc.get(key)
        if a is None:
            return False
        if a["minPx"] < s["minPx"] or a["maxPx"] < s["maxPx"]:
            return False
    # A locked Student table cell is not an eligible area, so its size lives in the case
    # stylesheet rather than in the layout registry. The obligation is the same there: the
    # Accessible cell may be taller, never shorter. The width half matters too -- the Task 6
    # reason column is sized from what that response asks for, and the rule that sizes it is
    # scoped to Student precisely so it cannot narrow the Accessible column, which reaches
    # the same width through its sentence frame.
    css = css_rules(package.get("__css__")
                    or (SOURCE / "presentation.css").read_text(encoding="utf-8"))
    student_cells, accessible_cells = _table_fill_heights(css)
    if not student_cells:
        return False
    for name, height in student_cells.items():
        if name in accessible_cells and accessible_cells[name] < height:
            return False
    for selector, body in RULE_BODY.findall(css):
        if "@" in selector or ".claim-test" not in selector:
            continue
        if "width" in _declared_properties(body) and 'data-role="student"' not in selector:
            return False
    return True


def p_printable_carries_no_production_metadata(soup: BeautifulSoup, registry: dict, package: dict) -> bool:
    for role in ALL_ROLES:
        text = role_text(soup, role)
        for pattern in BANNED_PRINTABLE + BANNED_RUNTIME_IDENTIFIERS:
            if re.search(pattern, text):
                return False
    return True


# --- RELEASE-STATE PREDICATES ----------------------------------------------------
# These take the same (soup, registry, package) signature as every other predicate in
# this file, so the mutation loop drives them unchanged. Mutation controls cannot rewrite
# files on disk, so the record-reading predicates accept an injected substitute through
# reserved package keys. A real package never carries them, so the standing positive
# control always reads the real records from disk.
def _release_record_text(pkg: dict):
    if "__releaseRecordText__" in pkg:
        return pkg["__releaseRecordText__"]
    return RELEASE_RECORD.read_text(encoding="utf-8") if RELEASE_RECORD.is_file() else None


def _approval_record_text(pkg: dict):
    if "__approvalRecordText__" in pkg:
        return pkg["__approvalRecordText__"]
    return (OWNER_APPROVAL_RECORD.read_text(encoding="utf-8")
            if OWNER_APPROVAL_RECORD.is_file() else None)


def _readme_text(pkg: dict):
    if "__readmeText__" in pkg:
        return pkg["__readmeText__"]
    return (UNIT / "README.md").read_text(encoding="utf-8")


def _record_prose(text: str) -> str:
    """Normalise a hand-written record for PROSE-PHRASE matching only.

    Release records are hand-written Markdown and hand-written JSON strings, so a required
    phrase is routinely broken across a line wrap or interrupted by ``**`` emphasis or a
    backtick. Matching raw substrings would test the author's line breaks rather than the
    claim. Exact-quotation checks - the owner statement, the fabricated per-gate tokens,
    the commit pins - deliberately do NOT use this and stay byte-exact.
    """
    return re.sub(r"\s+", " ", text.replace("**", "").replace("`", "").replace("\\n", " ")).lower()


def _source_hashes_on_disk(pkg: dict):
    if "__sourceHashesOnDisk__" in pkg:
        return pkg["__sourceHashesOnDisk__"]
    return {key: hashlib.sha256((SOURCE / name).read_bytes()).hexdigest()
            for key, name in SOURCE_FILES}


def _note_by_marker(record: dict, marker: str):
    """The one migration note that opens with this marker, or None if not exactly one."""
    hits = [n for n in record.get("migrationNotes", []) if n.startswith(marker)]
    return hits[0] if len(hits) == 1 else None


def _outside_unit_paths(text: str) -> set:
    """Repository file paths named in a record surface that lie outside this unit."""
    return {token for token in PATH_TOKEN.findall(text)
            if "/" in token and not token.startswith(UNIT_PATH)}


def _blob_hash(commit: str, relative: str):
    """SHA-256 of one path's blob at one commit, or None if it is not there."""
    try:
        return hashlib.sha256(subprocess.run(
            ["git", "show", f"{commit}:{relative}"],
            cwd=ROOT, check=True, capture_output=True).stdout).hexdigest()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def p_released_lifecycle(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """The release carries APPROVED_STABLE, OWNER_REVIEW_PASS and real release records."""
    return (pkg["status"] == "APPROVED_STABLE" and reg["status"] == "APPROVED_STABLE"
            and reg["ownerReviewStatus"] == "OWNER_REVIEW_PASS"
            and pkg["approval"]["status"] == "APPROVED"
            and pkg["approval"]["printStatus"] == "PASS"
            and pkg["approval"].get("owner") == OWNER
            and pkg["approval"].get("date") == APPROVAL_DATE
            and pkg.get("releaseHistory") == RELEASE_RECORD_PATH
            and _release_record_text(pkg) is not None
            and _approval_record_text(pkg) is not None)


def p_release_record_valid(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """A release record exists, is schema-valid and carries no placeholder pin."""
    raw = _release_record_text(pkg)
    if raw is None or PENDING_TOKEN_PATTERN.search(raw):
        return False
    try:
        record = json.loads(raw)
    except json.JSONDecodeError:
        return False
    if not all(COMMIT_PATTERN.fullmatch(str(record.get(field, "")))
               for field in RESOLVED_COMMIT_FIELDS):
        return False
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import validate_static as _vs
    schema = json.loads(RELEASE_SCHEMA.read_text(encoding="utf-8"))
    return not _vs.schema_errors(record, schema) and set(record) <= set(schema["properties"])


def p_release_source_hashes_agree(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """The release record's source hashes match the package's and the bytes on disk."""
    raw = _release_record_text(pkg)
    if raw is None:
        return False
    record = json.loads(raw)
    return record["sourceHashes"] == pkg["sourceHashes"] == _source_hashes_on_disk(pkg)


def p_printable_baseline_preserved(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """The three frozen printable sources still carry their owner-approved bytes."""
    on_disk = _source_hashes_on_disk(pkg)
    return (on_disk["content"] == FROZEN_PRINTABLE_SOURCES["content.html"]
            and on_disk["presentation"] == FROZEN_PRINTABLE_SOURCES["presentation.css"]
            and on_disk["layoutOverrides"] == FROZEN_PRINTABLE_SOURCES["layout-overrides.json"])


def p_release_conversion_is_lifecycle_only(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """Only the two non-rendering lifecycle leaves moved since the owner-approved baseline."""
    raw = _blob_registry_text(OWNER_PRINTABLE_BASELINE)
    if raw is None:
        return False
    baseline = _leaf_map(raw)
    released = _leaf_map(reg)
    if set(baseline) != set(released):
        return False
    moved = {k: (baseline[k], released[k]) for k in released if baseline[k] != released[k]}
    return moved == {k: v for k, v in RELEASE_LIFECYCLE_LEAVES.items()}


def _blob_registry_text(commit: str):
    """The task registry object as it stood at one commit, or None if unreadable."""
    try:
        raw = subprocess.run(
            ["git", "show", f"{commit}:{UNIT_PATH}/source/task-registry.js"],
            cwd=ROOT, check=True, capture_output=True).stdout.decode("utf-8")
        return json.loads(re.sub(r"^\s*window\.[A-Z0-9_]+\s*=\s*", "", raw).rstrip().removesuffix(";"))
    except (subprocess.CalledProcessError, FileNotFoundError, json.JSONDecodeError):
        return None


def _leaf_map(node, prefix=""):
    """Every scalar leaf of a nested object, keyed by its full path."""
    found = {}
    if isinstance(node, dict):
        for key, value in node.items():
            found.update(_leaf_map(value, f"{prefix}.{key}" if prefix else key))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            found.update(_leaf_map(value, f"{prefix}[{index}]"))
    else:
        found[prefix] = node
    return found


def p_owner_statement_not_fabricated(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """The one exact owner statement survives and no per-gate token is invented."""
    scanned = (_approval_record_text(pkg), _release_record_text(pkg), _readme_text(pkg))
    if any(text is None for text in scanned):
        return False
    if any(token in text for text in scanned for token in FABRICATED_OWNER_TOKENS):
        return False
    return all(OWNER_STATEMENT in text for text in scanned)


def p_no_owner_print_method(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """No print environment detail is attributed to the owner."""
    text = _approval_record_text(pkg)
    if text is None:
        return False
    return not any(re.search(pattern, text, re.I) for pattern in PRINT_METHOD_PATTERNS)


def p_game_provenance_not_conflated(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """Current game main never stands in for the reviewed or audited baseline.

    Case 12's registry legitimately RECORDS current game main as its own separate fact, so
    the test is not that the commit is absent - it is that it never occupies one of the two
    baseline positions, in the registry or in the package.
    """
    runtime = reg.get("runtimeDependency", {})
    if len({AUDITED_GAME_COMMIT, GAME_COMMIT, CURRENT_GAME_MAIN}) != 3:
        return False
    if (reg.get("gameCommit") != GAME_COMMIT
            or runtime.get("reviewedRuntimeCommit") != GAME_COMMIT
            or runtime.get("auditedGameCommit") != AUDITED_GAME_COMMIT
            or runtime.get("currentGameMain") != CURRENT_GAME_MAIN):
        return False
    baseline_positions = (reg.get("gameCommit"), runtime.get("reviewedRuntimeCommit"),
                          runtime.get("auditedGameCommit"))
    if CURRENT_GAME_MAIN in baseline_positions:
        return False
    return CURRENT_GAME_MAIN not in json.dumps(pkg)


def p_chaining_recorded_truthfully(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """The static suite really invokes this validator, and every record surface says so."""
    raw = _release_record_text(pkg)
    if raw is None or not STATIC_SUITE.is_file():
        return False
    static_source = STATIC_SUITE.read_text(encoding="utf-8")
    # The claim is only true if the chaining is actually there: the scoped validator has to
    # be invoked AND its result has to be asserted, not merely run and discarded.
    if SCOPED_VALIDATOR_NAME not in static_source:
        return False
    if not re.search(r"hhh_case12\s*=\s*subprocess\.run", static_source):
        return False
    if not re.search(r"results\.check\([^)]*hhh_case12\.returncode == 0", static_source):
        return False
    record = json.loads(raw)
    chaining_entry = record["acceptedValidation"].get("caseScopedValidatorChaining", "")
    chaining_note = _note_by_marker(record, CHAINING_NOTE_MARKER)
    if not chaining_entry or chaining_note is None:
        return False
    # No surface may assert the unchained state as current.
    if any(UNCHAINED_CLAIM.search(text) for text in (chaining_entry, chaining_note)):
        return False
    # Positive structural markers, so deleting a false claim is not enough on its own. The
    # chaining commit for THIS case is the original candidate, not a release commit, and the
    # note has to say so and carry the measured static total it was verified against.
    return ("chained" in _record_prose(chaining_entry)
            and ORIGINAL_CANDIDATE_COMMIT in chaining_note
            and STATIC_COUNT_AT_RELEASE in chaining_note)


def p_preservation_footprint_truthful(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """Both footprint surfaces name the real four outside-unit paths, and only those."""
    raw = _release_record_text(pkg)
    if raw is None:
        return False
    record = json.loads(raw)
    preservation = record["acceptedValidation"].get("preservation", "")
    footprint_note = _note_by_marker(record, FOOTPRINT_NOTE_MARKER)
    if not preservation or footprint_note is None:
        return False
    for surface in (preservation, footprint_note):
        if TWO_PATH_CLAIM.search(surface) or HARNESS_UNMODIFIED_CLAIM.search(surface):
            return False
        if "four paths" not in _record_prose(surface):
            return False
        # Exactly the measured footprint: nothing omitted, nothing invented.
        if _outside_unit_paths(surface) != set(OUTSIDE_UNIT_PATHS):
            return False
    return True


def p_review_line_recorded_truthfully(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """The failed stages of this case's review line survive in the owner approval record."""
    approval = _approval_record_text(pkg)
    release = _release_record_text(pkg)
    if approval is None or release is None:
        return False
    if not all(commit in approval for commit in REVIEW_LINE_COMMITS):
        return False
    if INDEPENDENT_DISPOSITION not in approval or INDEPENDENT_DISPOSITION not in release:
        return False
    if not all(token in approval and token in release for token in RECORDED_DISPOSITIONS):
        return False
    prose = _record_prose(approval)
    # The original candidate did not pass, and the first remediation did not fully pass.
    return ("did not pass" in prose
            and "one remaining major defect" in prose
            and OWNER_VISUAL_DEFECT in approval)


def p_no_invented_disposition(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """No independent disposition token is invented beyond the four that were recorded."""
    scanned = (_approval_record_text(pkg), _release_record_text(pkg), _readme_text(pkg))
    if any(text is None for text in scanned):
        return False
    combined = "".join(scanned)
    return set(DISPOSITION_TOKEN.findall(combined)) <= RECORDED_DISPOSITIONS


def p_recorded_dispositions_preserved(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """All five disposition strings survive, and no surface denies that any of them exists.

    A release record that erases a real disposition is as false as one that invents a fake
    one, and this case's records were caught making the first error TWICE - first denying
    the three PASS strings, then denying the stage-4 FAILED string. Both directions are
    checked here: each of the five exact strings must be present in the approval record and
    the release record, and the closed no-token claim class must appear on no surface.
    """
    approval, release, readme = (_approval_record_text(pkg), _release_record_text(pkg),
                                 _readme_text(pkg))
    if approval is None or release is None:
        return False
    for token in RECORDED_DISPOSITIONS:
        if token not in approval or token not in release:
            return False
    return not any(NO_TOKEN_CLAIM.search(text) for text in (approval, release, readme))


def p_failure_dispositions_stay_failures(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """Neither failed gate is quietly restated as a pass.

    The chronology this case must preserve is failure, then remediation, then the later
    PASS. Rewriting the stage-4 verification as a pass would erase the reason the Teacher
    reference micro-remediation exists at all, so the FAILED string must be present and the
    pass-shaped variants of both failure strings must be absent everywhere.
    """
    approval, release, readme = (_approval_record_text(pkg), _release_record_text(pkg),
                                 _readme_text(pkg))
    if approval is None or release is None:
        return False
    combined = approval + release + readme
    for token in FAILURE_DISPOSITIONS:
        if token not in approval or token not in release:
            return False
        for suffix in ("_PASS", "_PASSED", "_APPROVED"):
            if token.rsplit("_", 1)[0] + suffix in combined:
                return False
    # The failure has to be readable as the cause of what followed it, not as an isolated
    # note: the record names the remediation commit it produced.
    return TEACHER_REFERENCE_COMMIT[:7] in approval and REMEDIATION_COMMIT[:7] in approval


def p_no_future_lifecycle_coupling(soup: BeautifulSoup, reg: dict, pkg: dict) -> bool:
    """Neither release record asserts a Capstone or later-unit lifecycle state."""
    release_raw, approval_raw = _release_record_text(pkg), _approval_record_text(pkg)
    if release_raw is None or approval_raw is None:
        return False
    combined = release_raw + approval_raw
    return ("HHH-C2-CAPSTONE" not in combined
            and not re.search(r"displayOrder\s*1[5-9]", combined))


def main() -> int:  # noqa: C901 - one flat assertion sequence, deliberately readable
    results = Results()
    package, registry, layout, soup = load()
    shared = json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))
    tracker = json.loads(TRACKER_FILE.read_text(encoding="utf-8"))
    entry = next(c for cur in shared["curricula"] if cur["id"] == "HHH"
                 for camp in cur["campaigns"] for c in camp["cases"] if c["id"] == CASE_ID)

    # --- IDENTITY AND RELEASED LIFECYCLE --------------------------------------
    # Release conversion turned the candidate-state lifecycle assertions below into
    # released-state obligations. NOTHING WAS DELETED: every gate the candidate checked in
    # one direction is still checked, in the other.
    results.check("the package declares this case's identity",
                  package["id"] == CASE_ID and package["curriculum"] == "HHH"
                  and package["campaign"] == "campaign-2"
                  and package["instructionalType"] == "CORE_CASE"
                  and package["title"] == TITLE)
    results.check("the task registry declares the same identity and runtime level",
                  registry["case"] == CASE_ID and registry["runtimeId"] == "C2L5"
                  and registry["title"] == TITLE and registry["displayLabel"] == DISPLAY_LABEL)
    results.check("the registry entry names this package and this display order",
                  entry.get("editorPackage") == EDITOR_PACKAGE
                  and entry["displayOrder"] == DISPLAY_ORDER
                  and entry["displayLabel"] == DISPLAY_LABEL and entry["title"] == TITLE)
    results.check("the release is recorded in the package",
                  package["status"] == "APPROVED_STABLE"
                  and package.get("releaseHistory") == RELEASE_RECORD_PATH
                  and package["approval"] == {"date": APPROVAL_DATE, "owner": OWNER,
                                              "status": "APPROVED", "printStatus": "PASS"},
                  package.get("approval"))
    results.check("the release is recorded in the task registry",
                  registry["status"] == "APPROVED_STABLE"
                  and registry["ownerReviewStatus"] == "OWNER_REVIEW_PASS"
                  and registry["version"] == "0.1",
                  json.dumps({"status": registry["status"],
                              "ownerReviewStatus": registry["ownerReviewStatus"]}))
    results.check("the release is recorded in the shared registry",
                  entry["status"] == "APPROVED_STABLE" and entry["packageStatus"] == "APPROVED"
                  and entry["historyRecord"] == RELEASE_RECORD_PATH
                  and entry["approval"] == {"date": APPROVAL_DATE, "owner": OWNER,
                                            "status": "APPROVED", "printStatus": "PASS"},
                  json.dumps(entry))
    results.check("the shared registry and the package name the same release record",
                  entry["historyRecord"] == package.get("releaseHistory") == RELEASE_RECORD_PATH,
                  json.dumps({"registry": entry.get("historyRecord"),
                              "package": package.get("releaseHistory")}))
    results.check("the history directory holds exactly the release record and the approval record",
                  HISTORY.is_dir()
                  and sorted(q.name for q in HISTORY.iterdir() if q.name != ".DS_Store")
                  == ["CASE12_OWNER_APPROVAL_v0.1.md", "release-v0.1.json"],
                  sorted(q.name for q in HISTORY.iterdir()) if HISTORY.is_dir() else "no history/")
    results.check("exactly one Case 12 release record exists in the tree",
                  [q.name for q in UNIT.rglob("release-*.json")] == ["release-v0.1.json"],
                  [str(q.relative_to(UNIT)) for q in UNIT.rglob("release-*.json")])
    results.check("the unit directory holds only README.md, source/ and history/",
                  sorted(q.name for q in UNIT.iterdir() if q.name != ".DS_Store")
                  == ["README.md", "history", "source"],
                  sorted(q.name for q in UNIT.iterdir()))
    results.check("the release added no generated artifact, published role HTML or PDF",
                  not [q for q in UNIT.rglob("*")
                       if q.suffix.lower() in {".pdf", ".png", ".jpg", ".jpeg", ".svg", ".docx"}
                       or (q.suffix.lower() == ".html" and q.name != "content.html")],
                  [str(q.relative_to(UNIT)) for q in UNIT.rglob("*")
                   if q.suffix.lower() in {".pdf", ".png", ".jpg", ".jpeg", ".svg", ".docx"}
                   or (q.suffix.lower() == ".html" and q.name != "content.html")])
    results.check("the released lifecycle is carried consistently across all three surfaces",
                  p_released_lifecycle(soup, registry, package))
    results.check("exactly one HHH-C2-CASE12 identity exists in the shared registry",
                  [c["id"] for cur in shared["curricula"] if cur["id"] == "HHH"
                   for camp in cur["campaigns"] for c in camp["cases"]].count(CASE_ID) == 1)
    results.check("every earlier HHH unit is still released and pointed at its history record",
                  all(c["status"] == "APPROVED_STABLE" and "historyRecord" in c
                      for cur in shared["curricula"] if cur["id"] == "HHH"
                      for camp in cur["campaigns"] for c in camp["cases"]
                      if c["displayOrder"] < DISPLAY_ORDER))
    # This validator owns Case 12 and the preservation of EARLIER released cases. It
    # deliberately makes no assertion about the lifecycle of the Capstone or any later
    # unit; a forward-looking assertion here would fail a future release for no Case 12
    # reason. That defect class is not recreated.
    results.check("no Capstone or later-unit lifecycle state is asserted by this case",
                  p_no_capstone_lifecycle_assertion(soup, registry, package))
    results.check("no reserved Capstone instructional material is taught or assessed",
                  p_capstone_material_is_not_taught(soup, registry, package))

    # --- SOURCE HASHES AND ROLE STRUCTURE -------------------------------------
    for key, filename in SOURCE_FILES:
        digest = hashlib.sha256((SOURCE / filename).read_bytes()).hexdigest()
        results.check(f"{filename} matches its declared source hash",
                      package["sourceHashes"][key] == digest, filename)
    for role, count in ROLE_PAGES.items():
        results.check(f"{role} renders exactly {count} pages in the DOM",
                      len(pages_for(soup, role)) == count, len(pages_for(soup, role)))
        results.check(f"{role} page count agrees across package and task registry",
                      package["rolePageStructure"][role]["pageCount"] == count
                      and registry["roles"][role] == count)
    results.check("the case leaves page centring and print flow to the shared editor-shell layout",
                  p_case_does_not_override_shared_page_centring(soup, registry, package))
    results.check("the printable page frame is 720 x 960 px, every margin applied once",
                  p_printable_band_is_margined_once(soup, registry, package))
    # The two guards above are the only defence against the structural defects this case
    # shipped, and both read CSS through the rule scanner. These check the SCANNER itself
    # against the two shapes that used to slip past it, so the guards cannot be quietly
    # disarmed by how a future rule happens to be written rather than by what it declares.
    adjacent = css_rules(".page-frame { position: absolute; }"
                         ".page-frame { padding: var(--margin-left); }")
    results.check("a second .page-frame rule declared straight after the first is scanned",
                  len(PAGE_FRAME_RULE.findall(adjacent)) == 2,
                  PAGE_FRAME_RULE.findall(adjacent))
    commented = css_rules("/* deliberately not an @media rule */\n"
                          ".workspace { display: block; }")
    found = [(selector.strip(), body.strip())
             for selector, body in WORKSPACE_RULE.findall(commented)]
    results.check("a rule introduced by a comment containing an at-sign is still scanned",
                  found == [(".workspace", "display: block;")], found)
    readme_counts = " \u00b7 ".join(f"{ROLE_LABELS[r]} {ROLE_PAGES[r]}" for r in ALL_ROLES)
    results.check("the README declares the role page counts exactly once and correctly",
                  (UNIT / "README.md").read_text(encoding="utf-8").count(
                      f"Roles and page counts: {readme_counts}.") == 1, readme_counts)
    results.check("every declared asset selector resolves in the content",
                  all(soup.select(a["selector"]) for a in package["assets"] if "selector" in a),
                  [a["id"] for a in package["assets"] if "selector" in a and not soup.select(a["selector"])])

    # --- THE RELEASE RECORD ---------------------------------------------------
    # The release record is only trustworthy if it agrees with the package it describes,
    # resolves every commit pin to a real SHA, and can be shown to describe a tree that
    # actually carries the bytes it claims. Checking the record against itself would
    # prove nothing.
    results.check("the shared release-history schema exists for the direct validation below",
                  RELEASE_SCHEMA.is_file(), str(RELEASE_SCHEMA))
    release = json.loads(RELEASE_RECORD.read_text(encoding="utf-8"))
    release_raw = RELEASE_RECORD.read_text(encoding="utf-8")
    release_text = json.dumps(release)
    approval_text = OWNER_APPROVAL_RECORD.read_text(encoding="utf-8")
    readme_text = (UNIT / "README.md").read_text(encoding="utf-8")
    results.check("release record identity, version, owner and date match the package",
                  (release["schemaVersion"], release["caseId"], release["curriculumVersion"],
                   release["status"], release["approvalDate"], release["owner"])
                  == (1, CASE_ID, package["version"], "APPROVED_STABLE",
                      package["approval"]["date"], package["approval"]["owner"]),
                  json.dumps({k: release.get(k) for k in
                              ("schemaVersion", "caseId", "curriculumVersion", "status",
                               "approvalDate", "owner")}))
    results.check("the release record, the package and the shared registry agree on owner and date",
                  release["owner"] == package["approval"]["owner"] == entry["approval"]["owner"] == OWNER
                  and release["approvalDate"] == package["approval"]["date"]
                  == entry["approval"]["date"] == APPROVAL_DATE,
                  json.dumps({"record": [release["owner"], release["approvalDate"]],
                              "package": package["approval"], "registry": entry["approval"]}))
    results.check("release record source hashes match the certified package hashes",
                  release["sourceHashes"] == package["sourceHashes"],
                  json.dumps({"release": release["sourceHashes"],
                              "package": package["sourceHashes"]}))
    results.check("release record page counts match the package, the task registry and 12/7/5/12",
                  release["rolePageCounts"] == ROLE_PAGES == registry["roles"]
                  == {role: package["rolePageStructure"][role]["pageCount"] for role in ALL_ROLES},
                  json.dumps(release["rolePageCounts"]))
    for field in RESOLVED_COMMIT_FIELDS:
        results.check(f"release record {field} is a resolved 40-character commit",
                      bool(COMMIT_PATTERN.fullmatch(str(release.get(field, "")))),
                      release.get(field))
    results.check("no pending or placeholder token survives anywhere in the release record",
                  not PENDING_TOKEN_PATTERN.search(release_raw),
                  sorted(set(PENDING_TOKEN_PATTERN.findall(release_raw))))
    results.check("no pending or placeholder token survives in the owner approval record",
                  not PENDING_TOKEN_PATTERN.search(approval_text),
                  sorted(set(PENDING_TOKEN_PATTERN.findall(approval_text))))
    results.check("the release record carries measured validation rather than the provisional stub",
                  release["acceptedValidation"].get("status") == "PASS"
                  and "caseScopedValidator" in release["acceptedValidation"],
                  release["acceptedValidation"].get("status"))
    certified = release["canonicalSourceApprovalCommit"]
    blobs = {key: _blob_hash(certified, f"{UNIT_PATH}/source/{filename}")
             for key, filename in SOURCE_FILES}
    results.check("the certified-source commit really carries the released source bytes",
                  blobs == release["sourceHashes"], json.dumps(blobs))
    results.check("the working tree still carries the released source bytes",
                  {key: hashlib.sha256((SOURCE / filename).read_bytes()).hexdigest()
                   for key, filename in SOURCE_FILES} == release["sourceHashes"])
    results.check("every commit pin in the release record resolves to a real commit",
                  all(subprocess.run(["git", "cat-file", "-e", f"{release[field]}^{{commit}}"],
                                     cwd=ROOT, capture_output=True).returncode == 0
                      for field in RESOLVED_COMMIT_FIELDS),
                  json.dumps({f: release[f] for f in RESOLVED_COMMIT_FIELDS}))
    results.check("the release record is schema-valid and carries no placeholder pin",
                  p_release_record_valid(soup, registry, package))
    results.check("the release record hashes agree with the package and the bytes on disk",
                  p_release_source_hashes_agree(soup, registry, package))

    # --- THE PRINTABLE BASELINE IS A SEPARATE FACT ----------------------------
    # The commit the owner reviewed and printed is NOT the certified-source commit. The
    # released task-registry.js bytes are created by release conversion, so the release
    # pins name the release-conversion commit. Equating the two would be the error.
    results.check("the owner approval record names the owner-approved printable baseline",
                  OWNER_PRINTABLE_BASELINE in approval_text)
    results.check("the release record preserves the printable baseline separately from the certified commit",
                  OWNER_PRINTABLE_BASELINE in release_text and certified != OWNER_PRINTABLE_BASELINE,
                  json.dumps({"printableBaseline": OWNER_PRINTABLE_BASELINE,
                              "certifiedSourceCommit": certified}))
    results.check("the README preserves the printable baseline separately from the certified commit",
                  OWNER_PRINTABLE_BASELINE in readme_text and certified in readme_text)
    results.check("the owner approval record separates the owner-approved from the released task-registry hash",
                  release["sourceHashes"]["taskRegistry"] in approval_text
                  and FROZEN_PRINTABLE_SOURCES["content.html"] in approval_text
                  and "not true, and is not claimed here" in _record_prose(approval_text))

    # --- PRINTABLE PARITY AGAINST THE OWNER BASELINE --------------------------
    # Release conversion is only legitimate if it moved no printable byte. This is proven
    # against the owner-approved commit's own blobs, not against the record's claim.
    baseline_blobs = {filename: _blob_hash(OWNER_PRINTABLE_BASELINE,
                                           f"{UNIT_PATH}/source/{filename}")
                      for filename in FROZEN_PRINTABLE_SOURCES}
    for filename, expected in FROZEN_PRINTABLE_SOURCES.items():
        live = hashlib.sha256((SOURCE / filename).read_bytes()).hexdigest()
        results.check(f"{filename} is byte-identical to the owner-approved printable baseline",
                      live == expected == baseline_blobs[filename],
                      json.dumps({"baseline": baseline_blobs[filename], "released": live}))
    results.check("the three frozen printable sources still carry their owner-approved bytes",
                  p_printable_baseline_preserved(soup, registry, package))
    # task-registry.js is the one source release conversion may restamp, and only in the two
    # lifecycle leaves. Whole-object comparison, so a quiet instructional edit hidden behind
    # an identical leaf count cannot pass.
    baseline_registry = _blob_registry_text(OWNER_PRINTABLE_BASELINE)
    baseline_leaves = _leaf_map(baseline_registry) if baseline_registry is not None else {}
    released_leaves = _leaf_map(registry)
    results.check("the task registry key set is unchanged from the owner-approved baseline",
                  bool(baseline_leaves) and set(baseline_leaves) == set(released_leaves),
                  json.dumps({"onlyBaseline": sorted(set(baseline_leaves) - set(released_leaves))[:20],
                              "onlyReleased": sorted(set(released_leaves) - set(baseline_leaves))[:20]}))
    results.check("the task registry top-level key order is unchanged from the owner-approved baseline",
                  baseline_registry is not None and list(baseline_registry) == list(registry),
                  json.dumps({"baseline": list(baseline_registry or {})[:8],
                              "released": list(registry)[:8]}))
    moved = {k: (baseline_leaves.get(k), released_leaves.get(k))
             for k in released_leaves if baseline_leaves.get(k) != released_leaves.get(k)}
    results.check("only the two non-rendering lifecycle leaves moved in the task registry",
                  moved == {k: v for k, v in RELEASE_LIFECYCLE_LEAVES.items()},
                  json.dumps(moved))
    results.check("no instructional, source, page, response or game task-registry leaf moved",
                  all(k in RELEASE_LIFECYCLE_LEAVES for k in moved), sorted(moved))
    results.check("the release conversion is provably lifecycle-only",
                  p_release_conversion_is_lifecycle_only(soup, registry, package))
    for leaf, (_, released_value) in RELEASE_LIFECYCLE_LEAVES.items():
        results.check(f"the {leaf} lifecycle value renders on no printable page",
                      not any(released_value.lower() in role_text(soup, role).lower()
                              for role in ALL_ROLES),
                      released_value)
    # The printable DOM itself is unchanged by release conversion, in every role.
    baseline_content = None
    try:
        baseline_content = subprocess.run(
            ["git", "show", f"{OWNER_PRINTABLE_BASELINE}:{UNIT_PATH}/source/content.html"],
            cwd=ROOT, check=True, capture_output=True).stdout.decode("utf-8")
    except (subprocess.CalledProcessError, FileNotFoundError):
        baseline_content = None
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import validate_static as _vs  # noqa: E402
    live_dom = {role: _vs.role_dom_hash(soup, role) for role in ALL_ROLES}
    baseline_dom = ({role: _vs.role_dom_hash(BeautifulSoup(baseline_content, "html.parser"), role)
                     for role in ALL_ROLES} if baseline_content is not None else {})
    results.check("all four role DOM hashes are identical to the owner-approved printable baseline",
                  bool(baseline_dom) and baseline_dom == live_dom,
                  json.dumps({"baseline": baseline_dom, "released": live_dom}))
    results.check("all four role page counts are identical to the owner-approved printable baseline",
                  baseline_content is not None
                  and {role: len(pages_for(BeautifulSoup(baseline_content, "html.parser"), role))
                       for role in ALL_ROLES} == ROLE_PAGES,
                  json.dumps(ROLE_PAGES))
    results.check("the release record carries the frozen role DOM baselines",
                  set(release["frozenNonAccessibleDomBaselines"]) == {"student", "teacher", "answer", "note"}
                  and all(re.fullmatch(r"[a-f0-9]{64}",
                                       release["frozenNonAccessibleDomBaselines"][role])
                          for role in ("student", "teacher", "answer")))
    results.check("the frozen role DOM baselines match the released content.html",
                  all(release["frozenNonAccessibleDomBaselines"][role] == live_dom[role]
                      for role in ("student", "teacher", "answer")),
                  json.dumps(live_dom))
    results.check("the recorded Accessible DOM hash matches the released content.html",
                  live_dom["accessible"] in release["frozenNonAccessibleDomBaselines"]["note"],
                  live_dom["accessible"])

    # --- THE OWNER GATE, RECORDED EXACTLY AND ONCE ----------------------------
    # The owner gave ONE statement covering BOTH gates. Splitting it into two per-gate
    # quotations, or inventing a token phrase for either gate, would be a fabrication.
    for label, text in (("owner approval record", approval_text),
                        ("release record", release_text),
                        ("README", readme_text)):
        results.check(f"the {label} preserves the exact owner statement verbatim",
                      OWNER_STATEMENT in text, OWNER_STATEMENT)
    results.check("the owner approval record quotes the single owner statement exactly once",
                  approval_text.count(f"> {OWNER_STATEMENT}") == 1,
                  approval_text.count(f"> {OWNER_STATEMENT}"))
    for label, text in (("owner approval record", approval_text),
                        ("release record", release_text),
                        ("README", readme_text)):
        leaked = [token for token in FABRICATED_OWNER_TOKENS if token in text]
        results.check(f"the {label} invents no per-gate owner quotation", not leaked, leaked)
    results.check("no record claims the owner gave two separate statements",
                  all("two separate statements" not in text.lower()
                      and "two owner statements" not in text.lower()
                      for text in (approval_text, release_text, readme_text)))
    for label, text in (("owner approval record", approval_text),
                        ("release record", release_text)):
        results.check(f"the {label} states that one statement covered both gates",
                      "covered both gates" in _record_prose(text), label)
    results.check("the owner approval record states both gates and the approval date",
                  APPROVAL_DATE in approval_text and OWNER in approval_text
                  and "**PASS**" in approval_text, APPROVAL_DATE)
    results.check("the exact owner statement survives with no fabricated per-gate token",
                  p_owner_statement_not_fabricated(soup, registry, package))

    # --- NO OWNER PRINT METHOD, NO PDF, NO BUNDLE -----------------------------
    owner_facing = (("release record acceptedPrintStatus", release["acceptedPrintStatus"]),
                    ("release record migration notes", json.dumps(release["migrationNotes"])),
                    ("owner approval record", approval_text))
    for label, text in owner_facing:
        leaked = [pattern for pattern in PRINT_METHOD_PATTERNS if re.search(pattern, text, re.I)]
        results.check(f"the {label} asserts no owner print method", not leaked, leaked)
    results.check("no invented owner print method appears in the approval record",
                  p_no_owner_print_method(soup, registry, package))
    # THE DETECTOR ITSELF IS TESTED, not just applied. Its two context-disambiguated terms
    # are the ones this case's own history uses in their ordinary English sense, so both
    # directions are controlled: the truthful phrases must pass, and an invented owner claim
    # built from the same word must not. Narrowing either term until the ordinary phrase
    # passes is exactly how the guard would decay into a no-op.
    def _print_method_flagged(sample: str) -> bool:
        return any(re.search(pattern, sample, re.I) for pattern in PRINT_METHOD_PATTERNS)

    detector_allowed = (
        "left edge of the Curriculum Editor preview workspace",
        "right edge of the page",
        "page edge",
        "the edge of the page",
        "adopting the shared HHH page-chrome block",
    )
    detector_rejected = (
        "The owner reviewed it in Edge.",
        "The owner printed from Edge.",
        "The owner used Microsoft Edge.",
        "Printed using Edge's print dialog.",
        "The owner reviewed it in Chrome.",
        "The owner used Google Chrome.",
        "The owner printed from Safari.",
        "The owner used Firefox.",
        "The owner printed at 100% on letter paper.",
    )
    for sample in detector_allowed:
        results.check(f"the print-method detector permits the ordinary phrase: {sample}",
                      not _print_method_flagged(sample), sample)
    for sample in detector_rejected:
        results.check(f"the print-method detector rejects the invented claim: {sample}",
                      _print_method_flagged(sample), sample)
    for label, text in (("release record", release_text),
                        ("owner approval record", approval_text)):
        results.check(f"the {label} states that no owner print method is asserted",
                      "no browser, printer" in _record_prose(text), label)
    # Both "chrome" and "edge" are ordinary English in this case's own defect vocabulary, so
    # both are disambiguated by context rather than dropped or narrowed away.
    browser_name_pattern = re.compile(
        BROWSER_CHROME + r"|\bsafari\b|\bfirefox\b|" + BROWSER_EDGE, re.I)
    engineering_tooling_entries = {"browser", "browserRunnerEnvironment", "rolePageCountsAndFit",
                                   "printableParity", "pdfPrintHarness"}
    named_tooling = sorted(key for key, value in release["acceptedValidation"].items()
                           if isinstance(value, str) and browser_name_pattern.search(value))
    results.check("only declared engineering entries name a browser anywhere in the record",
                  set(named_tooling) <= engineering_tooling_entries, named_tooling)
    for key in named_tooling:
        value = release["acceptedValidation"][key]
        results.check(f"acceptedValidation.{key} declares its browser as engineering measurement, "
                      "not the owner's environment",
                      "not a description of the owner" in value or "not the owner's" in value, key)
    results.check("the release record keeps production HTML-only with no canonical PDF",
                  "html-only" in _record_prose(release["artifactPolicy"])
                  and "no canonical pdf artifact exists" in _record_prose(release["acceptedPrintStatus"]))
    results.check("the owner approval record states that no canonical PDF was approved or required",
                  "No canonical PDF was produced, approved, or required" in approval_text)
    results.check("the release record records no former generated artifact, verified not assumed",
                  release["formerArtifacts"]["status"] == "NO_FORMER_GENERATED_ARTIFACTS"
                  and "every path ever committed" in release["formerArtifacts"]["reason"].lower(),
                  release["formerArtifacts"]["status"])
    results.check("the release record claims no owner-approved bundle",
                  "bundle" not in release_text.lower()
                  or "no owner-approved bundle exists and none is claimed" in release_text.lower())
    results.check("the owner approval record claims no owner-approved bundle",
                  "no owner-approved bundle exists and none is claimed" in approval_text.lower())
    results.check("no prior approved release is claimed for a first release",
                  release["priorApprovedReleases"] == [] and release["retiredArtifacts"] == []
                  and "correctiveOf" not in release)

    # --- THE RECORD AGAINST ITS OWN SHARED SCHEMA -----------------------------
    # validate_static.py's generic release-history schema loop is bound to the SSS
    # partition and never reaches an HHH package, so this record would otherwise ship
    # unvalidated against its own schema. This closes that gap for Case 12, reusing the
    # shared helper and the shared schema rather than introducing or modifying either.
    history_schema = json.loads(RELEASE_SCHEMA.read_text(encoding="utf-8"))
    schema_findings = _vs.schema_errors(release, history_schema)
    results.check("the release record validates against case-release-history.schema.v1.json",
                  not schema_findings, schema_findings)
    results.check("the release record declares no field the shared schema does not define",
                  set(release) <= set(history_schema["properties"]),
                  sorted(set(release) - set(history_schema["properties"])))
    results.check("every schema-required release field is present",
                  set(history_schema["required"]) <= set(release),
                  sorted(set(history_schema["required"]) - set(release)))

    # --- THE REVIEW LINE, PRESERVED TRUTHFULLY --------------------------------
    # Case 12 passed through four defect classes and five independent gates. A record that
    # smoothed that into a clean one-pass story would be false, so the failed dispositions
    # are asserted to survive.
    for commit in REVIEW_LINE_COMMITS:
        results.check(f"the owner approval record records the review-line commit {commit[:7]}",
                      commit in approval_text, commit)
    # FIVE INDEPENDENT GATES RETURNED FIVE EXACT DISPOSITION STRINGS, AND TWO EARLIER DRAFTS
    # OF THIS RELEASE DENIED PART OF THAT. Each string is asserted present on the approval
    # record, the release record and the README, and beside the commit its review was
    # returned against, so no draft can regress to claiming a string did not exist.
    for token, commit in sorted(RECORDED_DISPOSITION_COMMITS.items()):
        results.check(f"the recorded disposition {token} survives in the owner approval record",
                      token in approval_text, token)
        results.check(f"the recorded disposition {token} survives in the release record",
                      token in release_text, token)
        results.check(f"{token} is recorded against the commit its review was returned on",
                      commit[:7] in approval_text and commit in approval_text, commit)
    results.check("the README carries all five recorded disposition strings",
                  all(token in readme_text for token in RECORDED_DISPOSITIONS),
                  sorted(token for token in RECORDED_DISPOSITIONS if token not in readme_text))
    results.check("no surface claims a recorded disposition token does not exist",
                  not [label for label, text in (("owner approval record", approval_text),
                                                 ("release record", release_text),
                                                 ("README", readme_text))
                       if NO_TOKEN_CLAIM.search(text)],
                  [NO_TOKEN_CLAIM.search(text).group(0)
                   for text in (approval_text, release_text, readme_text)
                   if NO_TOKEN_CLAIM.search(text)])
    results.check("the five recorded dispositions are preserved and none is denied",
                  p_recorded_dispositions_preserved(soup, registry, package))
    # The two failures stay failures. Restating either as a pass would erase the reason the
    # remediation that followed it exists.
    results.check("neither failure disposition is restated as a pass",
                  p_failure_dispositions_stay_failures(soup, registry, package))
    results.check("the stage-4 failure is recorded as the cause of the Teacher-reference remediation",
                  REMEDIATION_FAILED_DISPOSITION in approval_text
                  and TEACHER_REFERENCE_COMMIT[:7] in approval_text
                  and TEACHER_REFERENCE_DISPOSITION in approval_text)
    # The owner-reported defect identifier is NOT an independent review disposition and is
    # deliberately kept out of the disposition set rather than added to it for symmetry.
    results.check("the owner-reported defect identifier is not counted as a review disposition",
                  OWNER_VISUAL_DEFECT not in RECORDED_DISPOSITIONS
                  and not DISPOSITION_TOKEN.fullmatch(OWNER_VISUAL_DEFECT.replace("-", "_")),
                  OWNER_VISUAL_DEFECT)
    results.check("the original candidate is recorded as not having passed its independent review",
                  ORIGINAL_CANDIDATE_COMMIT in approval_text
                  and "did not pass" in _record_prose(approval_text)
                  and "did not pass" in _record_prose(release_text))
    results.check("the first remediation is recorded as leaving one remaining major defect",
                  REMEDIATION_COMMIT in approval_text
                  and "one remaining major defect" in _record_prose(approval_text)
                  and "one remaining major defect" in _record_prose(release_text))
    results.check("the owner-reported visual defect is recorded with its identifier",
                  OWNER_VISUAL_DEFECT in approval_text and OWNER_VISUAL_DEFECT in release_text,
                  OWNER_VISUAL_DEFECT)
    results.check("the doubled-margin geometry defect is recorded truthfully in both records",
                  all("624 x 840" in _record_prose(text).replace("×", "x")
                      and "720 x 936" in _record_prose(text).replace("×", "x")
                      for text in (approval_text, release_text)))
    results.check("no independent disposition is invented beyond the five that were recorded",
                  p_no_invented_disposition(soup, registry, package),
                  sorted(set(DISPOSITION_TOKEN.findall(
                      approval_text + release_text + readme_text))))
    results.check("no post-owner independent review is claimed for this case",
                  "no post-owner independent review" in _record_prose(approval_text + release_text)
                  and "none is claimed" in _record_prose(approval_text + release_text))
    results.check("the review line is recorded truthfully end to end",
                  p_review_line_recorded_truthfully(soup, registry, package))

    # --- GAME PROVENANCE STAYS THREE DISTINCT FACTS ---------------------------
    results.check("the release record records all three game provenance commits separately",
                  all(c in release_text for c in (AUDITED_GAME_COMMIT, GAME_COMMIT, CURRENT_GAME_MAIN)))
    results.check("the owner approval record records all three game provenance commits separately",
                  all(c in approval_text for c in (AUDITED_GAME_COMMIT, GAME_COMMIT, CURRENT_GAME_MAIN)))
    results.check("current game main is not re-pinned into the task registry or the package",
                  p_game_provenance_not_conflated(soup, registry, package),
                  CURRENT_GAME_MAIN)
    results.check("the records state the runtime/evidence gameCommit was deliberately not re-pinned",
                  all("not re-pinned" in _record_prose(text) or "not advanced" in _record_prose(text)
                      for text in (approval_text, release_text)))
    results.check("no record claims this release modified the game repository",
                  "read-only" in _record_prose(approval_text)
                  and "no game remediation is initiated or claimed" in _record_prose(release_text))

    # --- NO RELEASE METADATA ON A CLASSROOM PAGE ------------------------------
    release_metadata_tokens = ("originalReleaseApprovalCommit", "canonicalSourceApprovalCommit",
                               "formerArtifactRecoveryCommit", "acceptedValidation",
                               "frozenNonAccessibleDomBaselines", "priorApprovedReleases",
                               "acceptedPrintStatus", "APPROVED_STABLE", "OWNER_REVIEW_PASS",
                               OWNER_PRINTABLE_BASELINE, ORIGINAL_CANDIDATE_COMMIT, certified,
                               CURRENT_GAME_MAIN, OWNER_STATEMENT, INDEPENDENT_DISPOSITION,
                               OWNER_VISUAL_DEFECT, *sorted(RECORDED_DISPOSITIONS))
    for role in ALL_ROLES:
        role_body = role_text(soup, role).lower()
        leaked = [token for token in release_metadata_tokens if token.lower() in role_body]
        results.check(f"{role}: no release metadata reaches a printable page", not leaked, leaked)

    # --- RELEASE-RECORD TRUTHFULNESS ------------------------------------------
    # A release record that contradicts the tree it describes is a defect even when every
    # instructional protection passes. Case 11's release line was blocked for exactly that,
    # and the same two claims are checked here against the tree rather than against the
    # record's own word.
    chaining_entry = release["acceptedValidation"].get("caseScopedValidatorChaining", "")
    chaining_note = _note_by_marker(release, CHAINING_NOTE_MARKER)
    footprint_note = _note_by_marker(release, FOOTPRINT_NOTE_MARKER)
    preservation_entry = release["acceptedValidation"].get("preservation", "")
    static_source = STATIC_SUITE.read_text(encoding="utf-8")
    results.check("validate_static.py really invokes the Case 12 scoped validator",
                  SCOPED_VALIDATOR_NAME in static_source
                  and bool(re.search(r"hhh_case12\s*=\s*subprocess\.run", static_source)),
                  SCOPED_VALIDATOR_NAME)
    results.check("validate_static.py asserts the Case 12 scoped validator's result rather than discarding it",
                  bool(re.search(r"results\.check\([^)]*hhh_case12\.returncode == 0", static_source)))
    results.check("exactly one migration note carries the chaining marker",
                  chaining_note is not None,
                  [n[:60] for n in release["migrationNotes"] if n.startswith(CHAINING_NOTE_MARKER)])
    results.check("exactly one migration note carries the preservation-footprint marker",
                  footprint_note is not None,
                  [n[:60] for n in release["migrationNotes"] if n.startswith(FOOTPRINT_NOTE_MARKER)])
    results.check("no release-record surface claims the scoped validator is currently unchained",
                  not [key for key, text in (("caseScopedValidatorChaining", chaining_entry),
                                             ("chaining migration note", chaining_note or ""),
                                             ("whole record", release_text))
                       if UNCHAINED_CLAIM.search(text)],
                  [key for key, text in (("caseScopedValidatorChaining", chaining_entry),
                                         ("chaining migration note", chaining_note or ""),
                                         ("whole record", release_text))
                   if UNCHAINED_CLAIM.search(text)])
    results.check("the chaining migration note names the commit that really chained this case",
                  chaining_note is not None and ORIGINAL_CANDIDATE_COMMIT in chaining_note,
                  (chaining_note or "")[:160])
    results.check("the chaining migration note carries the measured static total it was verified against",
                  chaining_note is not None and STATIC_COUNT_AT_RELEASE in chaining_note)
    results.check("no record claims this release added a chaining commit it did not make",
                  chaining_note is not None
                  and "adds no new outside-unit path" in _record_prose(release_text)
                  and "no chaining commit was needed" in _record_prose(chaining_note))
    results.check("the release record's chaining claim matches the tree",
                  p_chaining_recorded_truthfully(soup, registry, package))
    # The footprint is four paths. Understating it is the defect; padding it with a path
    # this case never touched would be the mirror-image defect, so both are checked.
    for label, surface in (("preservation entry", preservation_entry),
                           ("footprint migration note", footprint_note or "")):
        results.check(f"the {label} claims no two-path outside-unit footprint",
                      not TWO_PATH_CLAIM.search(surface),
                      TWO_PATH_CLAIM.search(surface).group(0) if TWO_PATH_CLAIM.search(surface) else "")
        results.check(f"the {label} does not describe browser-harness.html as unmodified",
                      not HARNESS_UNMODIFIED_CLAIM.search(surface),
                      HARNESS_UNMODIFIED_CLAIM.search(surface).group(0)
                      if HARNESS_UNMODIFIED_CLAIM.search(surface) else "")
        results.check(f"the {label} states the four-path outside-unit footprint",
                      "four paths" in _record_prose(surface))
        results.check(f"the {label} names exactly the four real outside-unit paths",
                      _outside_unit_paths(surface) == set(OUTSIDE_UNIT_PATHS),
                      json.dumps({"named": sorted(_outside_unit_paths(surface)),
                                  "expected": sorted(OUTSIDE_UNIT_PATHS)}))
    results.check("every outside-unit path the release record names really exists in the tree",
                  all((ROOT / path).is_file() for path in OUTSIDE_UNIT_PATHS),
                  [path for path in OUTSIDE_UNIT_PATHS if not (ROOT / path).is_file()])
    results.check("the release record's preservation footprint matches the tree",
                  p_preservation_footprint_truthful(soup, registry, package))

    # --- NO FUTURE LIFECYCLE COUPLING -----------------------------------------
    # Case 10's release line had to be corrected because it froze a forward assertion about
    # a later case. This release asserts nothing about the Capstone or any later unit, and
    # says so where a future author will read it.
    results.check("this release asserts no Capstone or later-unit lifecycle state anywhere",
                  p_no_future_lifecycle_coupling(soup, registry, package),
                  "HHH-C2-CAPSTONE")
    results.check("this release reserves no future displayOrder",
                  not re.search(r"displayOrder\s*1[5-9]", release_text + approval_text))
    # --- THE SEVEN-BAND SOURCE-STATUS SYSTEM ----------------------------------
    contract = registry["sourceStatusContract"]
    declared = {b["id"] for b in contract["bands"]}
    results.check("the contract declares exactly the seven source-status bands",
                  declared == BANDS, sorted(declared))
    results.check("every band carries a printed label, a marker and its own rule",
                  all(b.get("label") and b.get("statusMarker") and b.get("rule")
                      and b.get("covers") for b in contract["bands"]))
    results.check("the contract states that the bands are not one confidence ladder",
                  "notALadderRule" in contract
                  and "truth-domain" in _prose(contract["notALadderRule"])
                  and "not evidence about the real world at all" in _prose(contract["notALadderRule"]))
    layers = {n.get("data-evidence-layer")
              for n in soup.select("[data-evidence-layer]")}
    results.check("every evidence layer used in the markup is a declared band",
                  layers <= BANDS, sorted(layers - BANDS))
    results.check("every declared band except the schematic appears in learner markup",
                  (BANDS - {"curriculum-model"}) <= {
                      n.get("data-evidence-layer")
                      for role in LEARNER_ROLES for p in pages_for(soup, role)
                      for n in p.select("[data-evidence-layer]")} | {"curriculum-model"},
                  sorted(layers))
    for role in LEARNER_ROLES:
        cards = [n for p in pages_for(soup, role) for n in p.select(".dossier-card")]
        results.check(f"{role}: every source card declares a band and prints a SOURCE STATUS line",
                      cards and all(c.get("data-evidence-layer") in BANDS
                                    and c.select_one(".source-status") for c in cards),
                      [c.get("data-source-id") for c in cards
                       if not (c.get("data-evidence-layer") in BANDS and c.select_one(".source-status"))])
        text = role_text(soup, role)
        results.check(f"{role}: every band label is printed in words",
                      all(lab in text for lab in BAND_LABELS.values()),
                      [lab for lab in BAND_LABELS.values() if lab not in text])
        results.check(f"{role}: the fictional band is printed as a different kind of claim",
                      "not evidence about the world at all" in _prose(text)
                      or "not a claim about the world at all" in _prose(text))
        raw = role_raw(soup, role)
        results.check(f"{role}: the five fictional sources are printed and lettered A to E",
                      all(f"{lab} \u00b7 " in raw for lab in FICTIONAL_LABELS),
                      [lab for lab in FICTIONAL_LABELS if f"{lab} \u00b7 " not in raw])

    # --- DEEP-TIME BOUNDARY (HHH-GAME-C2L5-002) -------------------------------
    boundary = registry["deepTimeBoundary"]
    results.check("the deep-time boundary answers the fossil-chronology audit finding",
                  boundary.get("answersAuditFinding") == "HHH-GAME-C2L5-002")
    results.check("the direct side is certified by the fossil source and the inferred side by the review",
                  boundary["directSide"]["certifiedBy"] == "strullu-derrien-2026"
                  and boundary["inferredSide"]["certifiedBy"] == "strullu-derrien-2018")
    results.check("the inferred side forbids a printed number and says why",
                  boundary["inferredSide"]["prohibitedNumber"] is True
                  and "no source in the certified estate supports a specific figure"
                  in _prose(boundary["inferredSide"]["prohibitedNumberRule"]))
    results.check("every printed 407 sits with the fossil evidence that carries it",
                  p_every_407_is_a_fossil_age(soup, registry, package))
    results.check("the withdrawn older-than-the-oldest-fossil proposition is neither "
                  "printed nor certified anywhere",
                  p_withdrawn_deep_time_claim_is_not_certified(soup, registry, package))
    results.check("both learner editions teach the sparse-record, reconstruction and "
                  "inference distinction that replaced it",
                  p_deep_time_method_distinction_is_taught(soup, registry, package))
    results.check("the 2018 review is scoped to how deep-time inference is constructed",
                  "how deep-time inference is constructed when the fossil record is sparse"
                  in _prose(next(x for x in registry["realScienceEstate"]["sources"]
                                 if x["id"] == "strullu-derrien-2018")
                            ["additionToEstate"]["scopeLimit"]))
    results.check("no role prints a numeric origin date for mycorrhizal symbiosis",
                  p_no_origin_date_printed(soup, registry, package))
    for role in LEARNER_ROLES:
        text = _prose(role_text(soup, role))
        results.check(f"{role}: prints what the 407-million-year figure actually dates",
                      "dates the fossil" in text or "age of the fossil" in text
                      or "dates the rock" in text)
        results.check(f"{role}: prints that no exact first-mycorrhiza date is established",
                      "no exact first" in text or "no date is established" in text)
        results.check(f"{role}: prints the inference basis without giving it a date",
                      ("calibrated" in text and "genom" in text)
                      and "worked out" in text or "rather than" in text)
    results.check("Figure 1 renders in both learner editions and separates the two treatments",
                  all(pages_for(soup, r) and any(p.select("[data-deep-time-contract]")
                                                 for p in pages_for(soup, r))
                      for r in LEARNER_ROLES)
                  and all("dashed" in _prose(n.get_text(" ", strip=True))
                          and "solid" in _prose(n.get_text(" ", strip=True))
                          for n in soup.select("figure[data-deep-time-contract]")))

    # --- NETWORK-CLAIM AUDIT (HHH-GAME-C2L5-001) ------------------------------
    audit = registry["networkClaimAudit"]
    results.check("the network-claim audit answers the CMN-generalization audit finding",
                  audit.get("answersAuditFinding") == "HHH-GAME-C2L5-001")
    tested = {c["id"]: c for c in audit["testedClaims"]}
    results.check("the three disputed generalizations are carried in the debated band",
                  all(tested[i]["statusBand"] == "real-debated" and tested[i]["notARefutation"] is True
                      for i in ("claim-widespread", "claim-seedling", "claim-kin")))
    results.check("the counter-perspective claim is carried in the supported-in-some-systems band",
                  tested["claim-mycoheterotroph"]["statusBand"] == "real-some-systems")
    results.check("the First Garden claim is carried in the fictional band",
                  tested["claim-first-garden"]["statusBand"] == "fictional-case")
    results.check("both opposite overcorrections are named as equally wrong",
                  "equally wrong" in _prose(audit["bothOvercorrectionsRule"]))
    results.check("both learner editions print that debated is not a refutation",
                  p_debated_is_not_a_refutation(soup, registry, package))
    results.check("Task 6 requires a learner to reject both overcorrections",
                  p_both_overcorrections_are_tested(soup, registry, package))
    results.check("Figure 2 keeps the two claims in separately bordered panels",
                  all(len(n.select(".tc-panel")) == 2 and n.select(".tc-divider")
                      for n in soup.select("figure[data-two-claims-contract]")))

    # --- FIRST GARDEN BOUNDARY ------------------------------------------------
    garden = registry["firstGardenBoundary"]
    results.check("the in-world finding and the real-world boundary are two separate statements",
                  garden.get("inWorldCorrectFinding") and garden.get("realWorldBoundary")
                  and "demonstrates nothing about wild ecosystems"
                  in _prose(garden["realWorldBoundary"]))
    results.check("every whole-slope network claim is printed as engineered, not natural",
                  p_whole_slope_network_is_engineered(soup, registry, package))
    for role in LEARNER_ROLES + ("teacher",):
        text = _prose(role_text(soup, role))
        results.check(f"{role}: prints that real soils vary",
                      "real soils vary" in text or "wild networks vary" in text
                      or "wild systems vary" in text)
    results.check("the Teacher Guide prints both boundary statements as separate cards",
                  len(soup.select('.page[data-role="teacher"] [data-first-garden-boundary]')) >= 1
                  and "in-world correct finding" in _prose(role_text(soup, "teacher"))
                  and "real-world instructional boundary" in _prose(role_text(soup, "teacher")))
    results.check("Figure 4 is labelled a fictional visualization in both learner editions",
                  all(any("FICTIONAL VISUALIZATION" in n.get_text(" ", strip=True).upper()
                          for n in p.select("[data-first-garden-contract]"))
                      for r in LEARNER_ROLES for p in pages_for(soup, r)
                      if p.select("[data-first-garden-contract]")))

    # --- OPTIONAL EVIDENCE STAYS OPTIONAL -------------------------------------
    results.check("the optional runtime insight source is not elevated to required evidence",
                  p_optional_context_stays_optional(soup, registry, package))
    optional_rule = _prose(registry["noGameRoute"]
                           .get("optionalRuntimeSourceRetainedUnassessed", {}).get("rule", ""))
    results.check("the no-game route records the optional source as retained, printed as "
                  "optional to learners, and not assessed in the teacher-facing record",
                  "optionalRuntimeSourceRetainedUnassessed" in registry["noGameRoute"]
                  and "optional context under the printed label optional context - not required"
                  in optional_rule
                  and "not-assessed status held in the teacher edition" in optional_rule)
    results.check("the answer-key reachability contract forbids resting on the optional source",
                  any(f["id"] == "optional-ilreth-context"
                      for f in registry["answerKeyReachability"]["forbiddenOffRouteEvidence"]))
    results.check("the required curriculum strand count is five, not six",
                  registry["runtimeDependency"]["requiredStrandCount"] == 5
                  and registry["runtimeDependency"]["insightStrandCount"] == 1)

    # --- GAME PROVENANCE AND THE TWO RESOLVED DEPENDENCIES --------------------
    results.check("the three game provenance facts are distinct and separately recorded",
                  p_provenance_facts_stay_separate(soup, registry, package))
    results.check("the runtime-parity verification is recorded for this build",
                  "byte-identical" in _prose(registry["runtimeDependency"]["runtimeParityVerification"])
                  and "hhh_campaign_2_data.js"
                  in registry["runtimeDependency"]["runtimeParityVerification"])
    results.check("the game is not modified and the tracker is left untouched",
                  registry["runtimeDependency"]["gameModificationRequired"] is False
                  and "tracker is left untouched" in _prose(registry["runtimeDependency"]["rule"]))
    for finding_id in BLOCKING_FINDINGS:
        dep = next(d for d in tracker["gameDependencies"] if d["findingId"] == finding_id)
        results.check(f"{finding_id} is resolved and verified at this case's runtime baseline",
                      dep["status"] == "RESOLVED_VERIFIED"
                      and dep["resolution"]["resolvedGameCommit"] == GAME_COMMIT
                      and dep["curriculumUnit"] == CASE_ID
                      and dep["dependencyClass"] == "GAME_REMEDIATION_BLOCKS_FINALIZATION")
        recorded = next(r for r in registry["runtimeDependency"]["resolvedFindings"]
                        if r["findingId"] == finding_id)
        results.check(f"{finding_id} preservation is recorded in the curriculum",
                      recorded["trackerStatus"] == "RESOLVED_VERIFIED"
                      and recorded["resolvedGameCommit"] == GAME_COMMIT
                      and recorded.get("curriculumPreservation"))
    results.check("the retired 'every healthy garden' generalization appears in no role",
                  not re.search(r"every healthy garden", " ".join(role_text(soup, r) for r in ALL_ROLES), re.I))

    # --- THE CERTIFIED REAL-SCIENCE ESTATE ------------------------------------
    results.check("the estate is closed at four certified publications, each two-sided",
                  p_estate_is_closed_and_certified(soup, registry, package))
    results.check("the fourth source records its necessity, scope limit and non-amendment",
                  (lambda s: s and s["additionToEstate"]["necessity"] == "GENUINELY_NECESSARY"
                   and s["additionToEstate"].get("scopeLimit")
                   and "does not amend the frozen" in _prose(s["additionToEstate"]["frozenAuditRule"]))(
                      next((s for s in registry["realScienceEstate"]["sources"]
                            if s["id"] == "strullu-derrien-2018"), None)))
    results.check("the H18 attribution variance is recorded without claiming the audit was corrected",
                  p_h18_variance_is_recorded_not_corrected(soup, registry, package))
    for role in LEARNER_ROLES + ("teacher",):
        text = role_text(soup, role)
        results.check(f"{role}: every certified DOI is printed",
                      all(doi in text for doi in REAL_DOIS),
                      [doi for doi in REAL_DOIS if doi not in text])
    results.check("the Teacher Guide prints the authoritative source list with its closure rule",
                  "Authoritative sources" in role_text(soup, "teacher")
                  and "do not fill the gap" in _prose(role_text(soup, "teacher")))
    results.check("no role attributes the counter-perspective source to Selosse",
                  not re.search(r"Selosse[^.]{0,40}(Mycoheterotrophy|wood-wide web)",
                                " ".join(role_text(soup, r) for r in ALL_ROLES), re.I))

    # --- TASK ARCHITECTURE AND TRACEABILITY -----------------------------------
    tasks = {t["number"]: t for t in registry["tasks"]}
    results.check("exactly eight numbered tasks are declared, in order",
                  [t["number"] for t in registry["tasks"]] == ["1", "2", "3", "4", "5", "6", "7", "8"])
    results.check("the keyed set is exactly 1, 3, 4, 5, 6, 7 and 8",
                  {n for n, t in tasks.items() if t["keyed"]} == set(KEYED_TASKS))
    results.check("Task 2 is the only non-keyed task and records why",
                  tasks[NON_KEYED_TASK]["keyed"] is False
                  and tasks[NON_KEYED_TASK]["pagePlacement"]["answer"] is None
                  and "answer" not in tasks[NON_KEYED_TASK]["editions"]
                  and tasks[NON_KEYED_TASK].get("nonKeyableReason"))
    results.check("every task carries its locked visible title",
                  all(tasks[n]["title"] == TASK_TITLES[n] for n in TASK_TITLES))
    for number, task in tasks.items():
        for role in task["editions"]:
            page_id = task["pagePlacement"][role]
            results.check(f"task {number} names an existing {role} page",
                          bool(soup.select(f'.page[data-role="{role}"][data-page-id="{page_id}"]')),
                          page_id)
        for role in LEARNER_ROLES:
            page_id = task["pagePlacement"][role]
            page = soup.select_one(f'.page[data-page-id="{page_id}"]')
            results.check(f"task {number} renders its heading on the declared {role} page",
                          page is not None and bool(page.select(f'[data-shell-task-heading="{number}"]')))
    results.check("the Answer Key keys every keyed task and omits Task 2 without renumbering",
                  p_answer_key_omits_task_two_without_renumbering(soup, registry, package))
    teacher_text = role_text(soup, "teacher")
    # Task references are checked against RAW text: normalise() folds the middot the
    # reference contract requires, so the separator must be read before normalisation.
    teacher_raw = " ".join(p.get_text(" ", strip=True) for p in pages_for(soup, "teacher"))
    teacher_raw = re.sub(r"\s+", " ", teacher_raw)
    for number, title in TASK_TITLES.items():
        results.check(f"the Teacher procedure names task {number} by number and exact title",
                      f"{number} \u00b7 {title}" in teacher_raw, title)
    refs = soup.select('.page[data-role="teacher"] strong.task-reference')
    ref_texts = [re.sub(r"\s+", " ", r.get_text(" ", strip=True)).strip() for r in refs]
    results.check("every Teacher task reference is bold and carries the full number and title",
                  bool(ref_texts) and all(re.match(r"^[1-8] \u00b7 .+", t) for t in ref_texts),
                  ref_texts[:6])
    results.check("every Teacher task reference names a real task title",
                  all(t.split(" \u00b7 ", 1)[-1] in TASK_TITLES.values() for t in ref_texts),
                  [t for t in ref_texts if t.split(" \u00b7 ", 1)[-1] not in TASK_TITLES.values()])

    # --- CULMINATING PRODUCT AND CER DECISION ---------------------------------
    results.check("canonical CER is not used, and the reason code is recorded",
                  p_cer_is_not_used(soup, registry, package))
    results.check("the culminating product keeps six separately preserved parts",
                  p_finding_keeps_six_separate_parts(soup, registry, package))
    for role in LEARNER_ROLES:
        text = _prose(role_text(soup, role))
        results.check(f"{role}: the finding forbids crossing real and fictional citation",
                      "parts 1 to 4 use" in text and "part 5 uses" in text)
        results.check(f"{role}: the synthesis part forbids averaging the statuses",
                      "hold the five statuses apart" in text or "keep the five statuses apart" in text)
    results.check("the answer key refuses a crossed citation and an averaged synthesis",
                  (lambda t: "refuse a part 1 to 4 response that cites" in t
                   and "single pooled confidence" in t)(_prose(role_text(soup, "answer"))))
    results.check("the reachability contract pins the status-crossing rule",
                  registry["answerKeyReachability"]["statusCrossingRule"]["partsOneToFourRealOnly"] is True
                  and registry["answerKeyReachability"]["statusCrossingRule"]["partFiveFictionalOnly"] is True)
    results.check("the reachability contract forbids a printed origin date in the key",
                  "noOriginDateRule" in registry["answerKeyReachability"])

    # --- ANSWER KEY COMPLETENESS ----------------------------------------------
    answer_pages = pages_for(soup, "answer")
    for number in KEYED_TASKS:
        page = next((p for p in answer_pages if p.select(f'[data-shell-task-heading="{number}"]')), None)
        results.check(f"the Answer Key carries a completed exemplar for task {number}",
                      page is not None and bool(page.select(".answer-block")), number)
    results.check("every Answer Key page carries acceptable-variation guidance",
                  all(p.select(".key-note") for p in answer_pages))
    results.check("the Answer Key prints its refusal floors",
                  "Floors that apply wherever they appear" in role_text(soup, "answer"))
    results.check("the Answer Key states it is never narrower than the Accessible prompt",
                  "never narrower than the accessible prompt" in _prose(role_text(soup, "answer")))

    # --- TEACHER EDITION CONTRACT ---------------------------------------------
    for heading in ("Launch sheet", "Lesson overview", "Standards alignment and claim limits",
                    "Measurable objectives", "Complete teaching procedure", "Formative checks",
                    "Assessment guidance", "Evidence architecture", "Quick classroom rubric",
                    "Complete analytic rubric", "Authoritative sources",
                    "Complete no-game evidence digest", "Classroom and technical fallback"):
        results.check(f"the Teacher Guide carries the required function: {heading}",
                      heading in teacher_text, heading)
    results.check("the analytic rubric carries four named performance levels",
                  all(level in teacher_raw for level in ("4 \u00b7 Secure", "3 \u00b7 Proficient",
                                                        "2 \u00b7 Developing", "1 \u00b7 Beginning")))
    results.check("the analytic rubric assesses the six required criteria",
                  all(c in teacher_text for c in ("Evidence-status accuracy", "Contribution and limitation",
                                                  "Handling scientific disagreement",
                                                  "Direct evidence versus inference",
                                                  "Fiction and real-world boundary",
                                                  "Final qualified synthesis")))
    for misconception in ("wood-wide web is proven everywhere",
                          "completely fake", "407 million years is when",
                          "earlier history is fossil evidence",
                          "First Garden repair proves the same treatment"):
        results.check(f"the Teacher Guide names the misconception: {misconception}",
                      misconception.lower() in _prose(teacher_text), misconception)
    results.check("the Teacher procedure states the assessed route explicitly",
                  "the assessed sixty-minute route" in _prose(teacher_text)
                  and "modified assessment route" in _prose(teacher_text))
    results.check("the Teacher Guide claims no NGSS performance expectation",
                  "no ngss performance expectation is claimed" in _prose(teacher_text))
    results.check("the standards block classifies every claim by status",
                  {s["code"] for s in registry["standards"]["directlyAssessed"]}
                  == {"C3 D3.2.6-8", "CCSS RH.6-8.8", "CCSS RH.6-8.9"}
                  and [s["code"] for s in registry["standards"]["supporting"]] == ["CCSS WHST.6-8.1"]
                  and registry["standards"]["contextual"]
                  and "no ngss performance expectation" in _prose(registry["standards"]["ngss"]))

    # --- LEARNER-FACING GRADING COMMENTARY AND REASONING SEQUENCE --------------
    # CONTENT_ORDERING_AND_ACCESSIBLE_FLOW v1.0.2, read strictly. The teacher controls
    # grading; the learner pages carry instructional use, never assessment policy.
    results.check("no learner role explains a task's grading status",
                  p_learner_roles_carry_no_grading_commentary(soup, registry, package))
    for role in LEARNER_ROLES:
        text = _prose(role_text(soup, role))
        results.check(f"{role}: Task 2 is introduced as having no right answer yet",
                      "there is no right answer" in text)
    results.check("Task 2 follows the fictional dossier and precedes the real-science "
                  "brief in BOTH learner editions",
                  p_task_two_precedes_the_real_science_brief(soup, registry, package))
    for role in LEARNER_ROLES:
        results.check(f"{role}: Task 2 asks for provisional thinking before any real research",
                      "before you read any real research" in _prose(role_text(soup, role)))
    results.check("the 2026 fossil source carries its verified author list including Gareth Evans",
                  p_f2_author_attribution_is_verified(soup, registry, package))

    # --- ACCESSIBLE PARITY -----------------------------------------------------
    contract = registry["editionResponseContract"]
    results.check("every declared subpart difference is one of the four allowed classes",
                  all(s["differenceClass"] in contract["differenceClasses"] for s in contract["subparts"]))
    results.check("every part of the culminating product is a parity obligation",
                  all(s["differenceClass"] == "parity"
                      for s in contract["subparts"] if s["task"] == "7"))
    results.check("the contract records that Accessible is never given less response space",
                  "accessibleNotSmallerRule" in contract)
    results.check("no Accessible response area is smaller than its Student counterpart",
                  p_accessible_is_never_smaller(soup, registry, package))
    declared_adaptations = {a["id"] for a in registry["accessibleAdaptations"]}
    marked = {n.get("data-accessible-adaptation")
              for n in soup.select("[data-accessible-adaptation]")}
    results.check("every marked Accessible adaptation is declared in the registry",
                  marked <= declared_adaptations, sorted(marked - declared_adaptations))
    results.check("every declared reduction is actually marked in the Accessible markup",
                  {a["id"] for a in registry["accessibleAdaptations"]
                   if a["differenceClass"] == "declared-reduction"} <= marked,
                  sorted({a["id"] for a in registry["accessibleAdaptations"]
                          if a["differenceClass"] == "declared-reduction"} - marked))
    results.check("every declared adaptation records why it is not a leak",
                  all(a.get("whyNotALeak") and a.get("declaredIn")
                      for a in registry["accessibleAdaptations"]))
    results.check("the Accessible synthesis part is explicitly unframed",
                  "there is no frame for this part" in _prose(role_text(soup, "accessible")))
    results.check("the Accessible worked example is drawn from outside this case",
                  (lambda n: n is not None and "different subject" in _prose(n.get_text(" ", strip=True)))(
                      soup.select_one('[data-accessible-adaptation="t7-worked-example-out-of-case"]')))
    results.check("the Teacher Guide names the actual Accessible supports present",
                  "Accessible supports actually present in this packet" in teacher_text)
    ids = registry["editionResponseContract"]["identityFields"]
    results.check("both learner editions carry their own identity fields on page one",
                  all(soup.select_one(f'[data-persist-id="{f}"]') for f in ids["student"] + ids["accessible"])
                  and all(soup.select_one(f'.page[data-page-id="student-record-01"] [data-persist-id="{f}"]')
                          for f in ids["student"])
                  and all(soup.select_one(f'.page[data-page-id="accessible-record-01"] [data-persist-id="{f}"]')
                          for f in ids["accessible"]))

    # --- FIGURES ---------------------------------------------------------------
    results.check("exactly four figures are declared and each names its sources",
                  len(registry["figureContract"]["figures"]) == 4
                  and all(f.get("drawnFrom") and f.get("treatmentRule") and f.get("prohibited")
                          for f in registry["figureContract"]["figures"]))
    results.check("no geographic map and no generative imagery is declared or present",
                  registry["figureContract"]["noGeographicMap"] is True
                  and registry["figureContract"]["noGenerativeImagery"] is True
                  and not soup.select('.page img:not(.taa-insignia)'))
    for selector in FIGURE_SELECTORS:
        nodes = soup.select(selector)
        results.check(f"figure {selector} renders in both learner editions",
                      len(nodes) >= 2, len(nodes))
        results.check(f"figure {selector} carries a narrative accessible description",
                      all(len(n.select_one('[role="img"]').get("aria-label", "")) > 300
                          for n in nodes if n.select_one('[role="img"]')),
                      selector)
    for fig in soup.select("figure.case-figure"):
        results.check("every figure declares the schematic band and prints its status",
                      fig.get("data-evidence-layer") == "curriculum-model"
                      and "CURRICULUM-ORIGINAL SCHEMATIC" in fig.get_text(" ", strip=True).upper()
                      and fig.find("figcaption") is not None,
                      fig.get("data-figure-id"))
    convergence_figures = soup.select("figure[data-status-convergence-contract]")
    results.check("the convergence figure is drawn as a fan with a separate fictional lane",
                  len(convergence_figures) >= 2
                  and all(n.select(".cv-lane") and n.select(".cv-divider")
                          and "not six rungs" in _prose(n.get_text(" ", strip=True))
                          for n in convergence_figures))
    results.check("no figure prints a confidence percentage or a ranked ladder",
                  not re.search(r"\b\d{1,3}\s*%\s*(?:confiden|certain)",
                                " ".join(f.get_text(" ", strip=True) for f in soup.select("figure"))))

    # --- LAYOUT, RESPONSES AND PRINTABLE HYGIENE ------------------------------
    for role in LEARNER_ROLES:
        block = layout if role == "accessible" else layout["student"]
        registered = {a["persistId"] for a in block["areas"]} | {l["persistId"] for l in block["lockedAreas"]}
        present = {n.get("data-persist-id")
                   for p in pages_for(soup, role) for n in p.select("[data-response]")}
        results.check(f"{role}: every response is classified as eligible or locked",
                      present == registered, sorted(present ^ registered))
        results.check(f"{role}: every printable selection has a persistent digital control",
                      all(n.get("data-persist-id") for p in pages_for(soup, role)
                          for n in p.select("[data-response]")))
    results.check("no printable page carries lifecycle or production metadata",
                  p_printable_carries_no_production_metadata(soup, registry, package))
    results.check("no printable page carries a runtime implementation identifier",
                  not any(re.search(pat, role_text(soup, r))
                          for r in ALL_ROLES for pat in BANNED_RUNTIME_IDENTIFIERS))
    results.check("the no-game route prohibits printing runtime identifiers",
                  any("clue tag" in _prose(p) for p in registry["noGameRoute"]["prohibited"]))
    results.check("the assessed no-game strands are all printed in both learner editions",
                  registry["noGameRoute"]["assessedStrandCount"] == 8
                  and list(registry["noGameRoute"]["requiredInRoles"]) == list(LEARNER_ROLES))

    # --- TEACHER STRAND NAVIGATION --------------------------------------------
    # Derived from the learner structure, never from a second copy of the numbers.
    strand_refs = teacher_strand_references(soup)
    results.check("the Teacher digest navigates exactly the eight assessed strands A to H",
                  sorted(strand_refs) == sorted(STRAND_SOURCE_IDS),
                  sorted(set(strand_refs) ^ set(STRAND_SOURCE_IDS)))
    for role in LEARNER_ROLES:
        results.check(f"{role}: every assessed strand is carried by exactly one page",
                      all(learner_page_of_strand(soup, role, ids[role]) is not None
                          for ids in STRAND_SOURCE_IDS.values()),
                      [letter for letter, ids in STRAND_SOURCE_IDS.items()
                       if learner_page_of_strand(soup, role, ids[role]) is None])
    for letter, ids in sorted(STRAND_SOURCE_IDS.items()):
        printed = strand_refs.get(letter)
        for column, role in enumerate(LEARNER_ROLES):
            actual = learner_page_of_strand(soup, role, ids[role])
            results.check(
                f"{role}: the Teacher digest sends a teacher to the page Source {letter} "
                f"is actually printed on",
                printed is not None and actual is not None and printed[column] == actual,
                {"teacherSays": None if printed is None else printed[column],
                 "actuallyOn": actual})

    # --- REGISTRATION AND PRESERVATION ----------------------------------------
    static_text = STATIC_SUITE.read_text(encoding="utf-8")
    results.check("this validator is chained into the static suite",
                  SCOPED_VALIDATOR_NAME in static_text
                  and "HHH Campaign 2 Case 12 case-scoped" in static_text)
    results.check("the Cases 07 to 11 static invocations are unaltered",
                  all(f"validate_hhh_case{n}_" in static_text for n in ("07", "08", "09", "10", "11")))
    harness = BROWSER_HARNESS.read_text(encoding="utf-8")
    results.check("both audited browser eligibility maps register this case's measured counts",
                  harness.count(f'"{CASE_ID}": {len(layout["areas"])}') >= 1
                  and harness.count(f'"{CASE_ID}": {len(layout["student"]["areas"])}') >= 1)
    results.check("the registered eligibility counts equal the layout registry",
                  len(layout["areas"]) == 15 and len(layout["student"]["areas"]) == 15,
                  (len(layout["areas"]), len(layout["student"]["areas"])))
    readme = (UNIT / "README.md").read_text(encoding="utf-8")
    results.check("the README declares the exact outside-unit footprint",
                  "exactly four paths" in _prose(readme)
                  and all(p in readme for p in OUTSIDE_UNIT_PATHS))
    readme_flat = re.sub(r"\s+", " ", readme)
    results.check("the README records the shared tracker and the activation validator as untouched",
                  "is **untouched**" in readme_flat and "is **not modified**" in readme_flat)
    results.check("the README records all three game provenance facts separately",
                  all(c in readme for c in (GAME_COMMIT, AUDITED_GAME_COMMIT, CURRENT_GAME_MAIN)))
    results.check("the README records the Capstone firewall",
                  "Capstone firewall" in readme
                  and "asserts nothing about the Capstone" in readme)

    # --- THE SEMANTIC SCAN -----------------------------------------------------
    hits = semantic_hits(soup)
    results.check("no role commits any of the eight guarded collapses", not hits,
                  [f"{r}/{c}: {p[:160]}" for r, c, p in hits][:8])
    results.check("the semantic contract declares all eight concepts with positive markers",
                  {c["id"] for c in registry["semanticInvariants"]["concepts"]}
                  == set(CONCEPTS) | {"optionalEvidenceRequired", "case12AssertsCapstoneLifecycle"}
                  and all(c.get("positiveMarker") for c in registry["semanticInvariants"]["concepts"]))
    results.check("the semantic contract disclaims completeness",
                  "not a claim of semantic completeness"
                  in _prose(registry["semanticInvariants"]["scanScope"]["boundednessDisclaimer"]))
    results.check("every exemption is concept-scoped rather than blanket",
                  all(e.get("allowedConcepts") and e.get("purpose") and e.get("roles")
                      for e in registry["semanticInvariants"]["exemptions"]))
    results.check("no learner role claims a semantic exemption",
                  not soup.select('.page[data-role="student"] [data-semantic-exemption]')
                  and not soup.select('.page[data-role="accessible"] [data-semantic-exemption]'))

    # --- MUTATION CONTROLS -----------------------------------------------------
    # Each protection is asserted to hold on the real package AND to fail on its own
    # deliberate defect. Positive controls are the package itself; negative controls
    # are constructed below.
    def mutate_html(fn):
        return BeautifulSoup(fn(str(soup)), "html.parser")

    def renumber_answer_key():
        """Rebuild the Answer Key with Task 3 renumbered to the non-keyed Task 2."""
        clone = BeautifulSoup(str(soup), "html.parser")
        heading = clone.select_one(
            '.page[data-role="answer"] [data-shell-task-heading="3"]')
        heading["data-shell-task-heading"] = "2"
        return clone

    def shrink_accessible_area():
        """Shrink one Accessible area below its Student counterpart."""
        clone = json.loads(json.dumps(layout))
        target = next(a for a in clone["areas"] if a["persistId"] == "a7-p6")
        target["minPx"] = 16
        return clone

    def shrink_accessible_cell():
        """Drop the locked Accessible Task 6 reason cell below its Student counterpart.

        The shrunken height is derived from the height the sheet actually declares for the
        Student cell, so this control cannot quietly degrade into a no-op if either authored
        value is ever retuned.
        """
        css = (SOURCE / "presentation.css").read_text(encoding="utf-8")
        student, _ = _table_fill_heights(css_rules(css))
        return re.sub(r"(\.accessible \.table-response\.rs-cell \{ min-height: )[\d.]+in",
                      lambda m: f"{m.group(1)}{student['rs-cell'] / 2:.3f}in", css, count=1)

    def misdirect_strand(letter: str, column: int, delta: int):
        """Point one Teacher navigation reference at the wrong page for one learner edition.

        The wrong number is derived from the row the package actually prints, so this control
        cannot quietly degrade into a no-op if the table is ever reworded or repaginated.
        Column 0 is Student, column 1 is Accessible.
        """
        clone = BeautifulSoup(str(soup), "html.parser")
        row = next(r for r in clone.select(f"{DIGEST_TABLE} tbody tr")
                   if STRAND_ROW_LETTER.match(normalise(
                       r.find("th", attrs={"scope": "row"}).get_text(" ", strip=True))
                   ).group(1) == letter)
        cell = row.find_all("td")[-1]
        printed = PRINTED_ON.search(normalise(cell.get_text(" ", strip=True)))
        pages = [int(printed.group(1)), int(printed.group(2))]
        pages[column] += delta
        cell.string = f"Student {pages[0]} \u00b7 Accessible {pages[1]}"
        return clone

    def move_strand_card(source_id: str, role: str):
        """Relocate an authored strand card to another page of the same learner edition.

        This is the real failure the navigation guard exists for: the learner edition
        repaginates and the Teacher table is left pointing at where the strand used to be.
        The destination is DERIVED as the page after the one the strand really sits on, so
        the control cannot decay into a no-op when the edition is repaginated again.
        """
        clone = BeautifulSoup(str(soup), "html.parser")
        card = clone.select_one(f'[data-source-id="{source_id}"]')
        pages = pages_for(clone, role)
        home = next(i for i, page in enumerate(pages)
                    if page.select_one(f'[data-source-id="{source_id}"]'))
        destination = pages[home + 1] if home + 1 < len(pages) else pages[home - 1]
        destination.select_one(".content").append(card.extract())
        return clone

    def duplicate_strand_row(letter: str):
        """Print one strand row twice, the copy last and carrying a wrong reference.

        A duplicated row keeps the printed letter set at exactly A to H, so a parser that
        overwrites a repeated key would read the table as complete and correct.
        """
        clone = BeautifulSoup(str(soup), "html.parser")
        body = clone.select_one(f"{DIGEST_TABLE} tbody")
        row = next(r for r in body.select("tr")
                   if STRAND_ROW_LETTER.match(normalise(
                       r.find("th", attrs={"scope": "row"}).get_text(" ", strip=True))
                   ).group(1) == letter)
        copy_row = BeautifulSoup(str(row), "html.parser").select_one("tr")
        copy_row.find_all("td")[-1].string = "Student 1 \u00b7 Accessible 1"
        body.append(copy_row)
        return clone

    def extra_navigation_row():
        """Add a ninth navigation row for a strand this case does not carry."""
        clone = BeautifulSoup(str(soup), "html.parser")
        body = clone.select_one(f"{DIGEST_TABLE} tbody")
        template = BeautifulSoup(str(body.select_one("tr")), "html.parser").select_one("tr")
        template.find("th", attrs={"scope": "row"}).string = "I \u00b7 Invented strand"
        template.find_all("td")[-1].string = "Student 1 \u00b7 Accessible 1"
        body.append(template)
        return clone

    def mutate_registry(fn):
        clone = json.loads(json.dumps(registry))
        fn(clone)
        return clone

    def mutate_package(fn):
        clone = json.loads(json.dumps(package))
        fn(clone)
        return clone

    def _mutate_note(marker, fn):
        """Return the release record's raw JSON with one migration note rewritten."""
        clone = json.loads(RELEASE_RECORD.read_text(encoding="utf-8"))
        clone["migrationNotes"] = [fn(n) if n.startswith(marker) else n
                                   for n in clone["migrationNotes"]]
        return json.dumps(clone, indent=2)

    def _mutate_validation(key, fn):
        """Return the release record's raw JSON with one acceptedValidation entry rewritten."""
        clone = json.loads(RELEASE_RECORD.read_text(encoding="utf-8"))
        clone["acceptedValidation"][key] = fn(clone["acceptedValidation"][key])
        return json.dumps(clone, indent=2)

    mutations = [
        ("asserting the fictional garden proves a real forest network is detectable",
         p_no_semantic_collapse,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>The First Garden proves that real forests move water through one network.</p>"
             "</section></main>")), registry, package),
        ("asserting symbiosis proves universal sharing is detectable",
         p_no_semantic_collapse,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>Mycorrhizal symbiosis is everywhere, so every plant shares food and warnings "
             "through the network.</p></section></main>")), registry, package),
        ("asserting that debate means transfer never happens is detectable",
         p_no_semantic_collapse,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>The review found the claims insufficiently supported, so nothing is transferred "
             "between plants.</p></section></main>")), registry, package),
        ("asserting the fossil age as the origin is detectable",
         p_no_semantic_collapse,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>Mycorrhizae first evolved 407 million years ago.</p>"
             "</section></main>")), registry, package),
        ("presenting the older inference as direct fossil evidence is detectable",
         p_no_semantic_collapse,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>The earlier origin is preserved in rock and directly observed.</p>"
             "</section></main>")), registry, package),
        ("presenting the fictional repair as an established treatment is detectable",
         p_no_semantic_collapse,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>Cross-zone inoculation is an established way to repair damaged ground.</p>"
             "</section></main>")), registry, package),
        ("printing an unsupported origin date is detectable",
         p_no_origin_date_printed,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>The partnership began 450 million years ago.</p>"
             "</section></main>")), registry, package),
        ("asserting the fossil age as the moment the partnership BEGAN is detectable",
         p_no_semantic_collapse,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>The 407-million-year-old fossil records when mycorrhizas began.</p>"
             "</section></main>")), registry, package),
        ("asserting the fossil age as the moment the partnership FIRST AROSE is detectable",
         p_no_semantic_collapse,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>Fossil evidence at 407 million years is when mycorrhizas first arose.</p>"
             "</section></main>")), registry, package),
        ("asserting the fossil age as the moment the symbiosis STARTED is detectable",
         p_no_semantic_collapse,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>The rock dated to 407 million years is when the symbiosis started.</p>"
             "</section></main>")), registry, package),
        ("a bare unrelated negation no longer suppresses the 407 fossil-context guard",
         p_every_407_is_a_fossil_age,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>The number 407 is not the figure everyone expects here.</p>"
             "</section></main>")), registry, package),
        ("fiction wording in an unrelated sentence no longer validates a universal "
         "whole-slope claim",
         p_whole_slope_network_is_engineered,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>This case was written for a game. The delegates read the soil. "
             "The chemistry map shows islands. Water and nutrients move across the whole "
             "slope through one continuous web.</p></section></main>")), registry, package),
        ("printing grading-policy commentary on a learner page is detectable",
         p_learner_roles_carry_no_grading_commentary,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>This task is not scored.</p></section></main>")), registry, package),
        ("printing assessment-status commentary on the optional card is detectable",
         p_optional_context_stays_optional,
         mutate_html(lambda h: h.replace(
             "This card is optional.</strong> Nothing on these pages depends on it.",
             "This card is optional and is not assessed.</strong> Nothing on these pages "
             "depends on it.")), registry, package),
        ("moving Task 2 after the first real-science source card is detectable",
         p_task_two_precedes_the_real_science_brief,
         mutate_html(lambda h: h.replace(
             '<h2 data-shell-task-heading="2"></h2>', "<h2></h2>", 1)), registry, package),
        ("restoring the retired F2 given name is detectable",
         p_f2_author_attribution_is_verified, soup,
         mutate_registry(lambda r: next(
             x for x in r["realScienceEstate"]["sources"] if x["id"] == "strullu-derrien-2026")
             .__setitem__("citation", "Christine Strullu-Derrien, Raymond Wightman, "
                          "Liam P. McDonnell, Genoveva Evans, Frederic A. Fercoq, Paul Kenrick, "
                          "Andrea C. Ferrari & Sebastian Schornack")), package),
        ("re-certifying the withdrawn older-than-the-oldest-fossil proposition is detectable",
         p_withdrawn_deep_time_claim_is_not_certified, soup,
         mutate_registry(lambda r: r["deepTimeBoundary"]["inferredSide"].__setitem__(
             "printedClaim", "that the partnership is older than the oldest fossil that "
             "preserves it, reconstructed with calibrated phylogenetic trees and genomic "
             "evidence as inference")), package),
        ("printing the withdrawn proposition on a learner page is detectable",
         p_withdrawn_deep_time_claim_is_not_certified,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>The partnership is older than the oldest fossil that preserves it.</p>"
             "</section></main>")), registry, package),
        ("dropping the deep-time reconstruction distinction from a learner edition is detectable",
         p_deep_time_method_distinction_is_taught,
         mutate_html(lambda h: h.replace("only part of the history", "the whole history")),
         registry, package),
        ("printing 407 without its fossil context is detectable",
         p_every_407_is_a_fossil_age,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>The number 407 is the answer to this question.</p>"
             "</section></main>")), registry, package),
        ("dropping the engineered qualifier from a whole-slope claim is detectable",
         p_whole_slope_network_is_engineered,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>Water and nutrients move across the whole slope through one continuous web.</p>"
             "</section></main>")), registry, package),
        ("making the optional Ilreth-Mar context reachable outside its container is detectable",
         p_optional_context_stays_optional,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>Use Ilreth-Mar to support your finding.</p>"
             "</section></main>")), registry, package),
        ("elevating the optional source to required curriculum evidence is detectable",
         p_optional_context_stays_optional, soup,
         mutate_registry(lambda r: r["runtimeDependency"]["optionalRuntimeSourceNotElevated"]
                         .__setitem__("curriculumStatus", "REQUIRED")), package),
        ("asserting a Capstone lifecycle state is detectable",
         p_no_capstone_lifecycle_assertion, soup,
         mutate_registry(lambda r: r.__setitem__(
             "_note", "HHH-C2-CAPSTONE remains DRAFT")), package),
        ("reserving a future displayOrder is detectable",
         p_no_capstone_lifecycle_assertion, soup,
         mutate_registry(lambda r: r.__setitem__(
             "_note", "displayOrder 15 remains a reservation")), package),
        ("teaching reserved Capstone material is detectable",
         p_capstone_material_is_not_taught,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>Identify the saboteur who wrote the overwrite.</p>"
             "</section></main>")), registry, package),
        ("collapsing two of the three game provenance facts is detectable",
         p_provenance_facts_stay_separate, soup,
         mutate_registry(lambda r: r["runtimeDependency"].__setitem__(
             "reviewedRuntimeCommit", CURRENT_GAME_MAIN)), package),
        ("extending the certified source estate silently is detectable",
         p_estate_is_closed_and_certified, soup,
         mutate_registry(lambda r: r["realScienceEstate"]["sources"].append(
             {"id": "uncertified", "doi": "10.0000/none"})), package),
        ("dropping a source's limitation side is detectable",
         p_estate_is_closed_and_certified, soup,
         mutate_registry(lambda r: r["realScienceEstate"]["sources"][0].__setitem__(
             "doesNotSupport", [])), package),
        ("claiming the frozen audit was corrected is detectable",
         p_h18_variance_is_recorded_not_corrected, soup,
         mutate_registry(lambda r: next(
             s for s in r["realScienceEstate"]["sources"] if s["id"] == "merckx-2024")
             ["auditAttributionVariance"].__setitem__(
                 "handling", "The frozen audit was corrected to name Merckx.")), package),
        ("rendering a canonical CER stack is detectable",
         p_cer_is_not_used,
         mutate_html(lambda h: h.replace(
             "</main>", '<div class="canonical-cer" data-cer-contract="student-v1.0"></div></main>')),
         registry, package),
        ("collapsing the six-part finding into five is detectable",
         p_finding_keeps_six_separate_parts,
         mutate_html(lambda h: h.replace('data-finding-part="6"', 'data-finding-part="5"')),
         registry, package),
        ("renumbering the Answer Key around the non-keyed task is detectable",
         p_answer_key_omits_task_two_without_renumbering,
         renumber_answer_key(), registry, package),
        ("giving an Accessible obligation less space than Student is detectable",
         p_accessible_is_never_smaller, soup, registry,
         {**package, "__layout__": shrink_accessible_area()}),
        ("giving a locked Accessible table cell less room than Student is detectable",
         p_accessible_is_never_smaller, soup, registry,
         {**package, "__css__": shrink_accessible_cell()}),
        ("printing a commit SHA on a learner page is detectable",
         p_printable_carries_no_production_metadata,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>Built from d9fc16b.</p></section></main>")), registry, package),
        ("printing a runtime clue tag on a learner page is detectable",
         p_printable_carries_no_production_metadata,
         mutate_html(lambda h: h.replace(
             "</main>",
             '<section class="page" data-role="student" data-page-id="x" aria-label="x">'
             "<p>See network_severed for details.</p></section></main>")), registry, package),
        ("dropping the not-a-refutation rule from a learner edition is detectable",
         p_debated_is_not_a_refutation,
         mutate_html(lambda h: h.replace("does not mean", "shows").replace(
             "not the same as", "the same as").replace("never happens", "always happens")),
         registry, package),
        ("sending a teacher one page short of Source F in the Student edition is detectable",
         p_teacher_strand_navigation_is_accurate,
         misdirect_strand("F", 0, -1), registry, package),
        ("sending a teacher one page short of Source G in the Accessible edition is detectable",
         p_teacher_strand_navigation_is_accurate,
         misdirect_strand("G", 1, -1), registry, package),
        ("moving an authored strand to another learner page without updating the "
         "Teacher digest is detectable",
         p_teacher_strand_navigation_is_accurate,
         move_strand_card("deep-time-record", "student"),
         registry, package),
        ("printing a strand row twice, out of order, with a wrong reference on the copy "
         "is detectable",
         p_teacher_strand_navigation_is_accurate,
         duplicate_strand_row("F"), registry, package),
        ("adding an unrecognised ninth navigation row is detectable",
         p_teacher_strand_navigation_is_accurate,
         extra_navigation_row(), registry, package),
        ("removing the both-overcorrections rule is detectable",
         p_both_overcorrections_are_tested, soup,
         mutate_registry(lambda r: r["networkClaimAudit"].pop("bothOvercorrectionsRule")), package),
        # --- RELEASE-STATE MUTATION COVERAGE ---------------------------------
        ("a release that silently reverts to the candidate lifecycle is detectable",
         p_released_lifecycle, soup, registry,
         mutate_package(lambda p: p.__setitem__("status", "DRAFT"))),
        ("a release whose owner review is not marked passed is detectable",
         p_released_lifecycle, soup,
         mutate_registry(lambda r: r.__setitem__("ownerReviewStatus", "OWNER_REVIEW_NOT_STARTED")),
         package),
        ("a released package whose print gate is not marked passed is detectable",
         p_released_lifecycle, soup, registry,
         mutate_package(lambda p: p["approval"].__setitem__("printStatus", "NOT_RUN"))),
        ("a released package that stops pointing at its release record is detectable",
         p_released_lifecycle, soup, registry,
         mutate_package(lambda p: p.pop("releaseHistory", None))),
        ("an approval date that drifts from the owner's is detectable",
         p_released_lifecycle, soup, registry,
         mutate_package(lambda p: p["approval"].__setitem__("date", "2026-08-25"))),
        ("a missing release record is detectable",
         p_release_record_valid, soup, registry,
         mutate_package(lambda p: p.__setitem__("__releaseRecordText__", None))),
        ("an unresolved placeholder pin surviving into the release record is detectable",
         p_release_record_valid, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             RELEASE_RECORD.read_text(encoding="utf-8").replace(
                 json.loads(RELEASE_RECORD.read_text(encoding="utf-8"))["canonicalSourceApprovalCommit"],
                 "COMMIT_A_PENDING")))),
        ("a release record that stops validating against the shared schema is detectable",
         p_release_record_valid, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             json.dumps({**json.loads(RELEASE_RECORD.read_text(encoding="utf-8")),
                         "undeclaredField": "not in the schema"})))),
        ("a source hash that stops matching the released bytes is detectable",
         p_release_source_hashes_agree, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__sourceHashesOnDisk__",
             {**p["sourceHashes"], "content": "0" * 64}))),
        ("a release record whose hashes disagree with the package is detectable",
         p_release_source_hashes_agree, soup, registry,
         mutate_package(lambda p: p["sourceHashes"].__setitem__("presentation", "1" * 64))),
        ("a printable source moving off the owner-approved baseline is detectable",
         p_printable_baseline_preserved, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__sourceHashesOnDisk__",
             {"content": "2" * 64, "presentation": FROZEN_PRINTABLE_SOURCES["presentation.css"],
              "taskRegistry": p["sourceHashes"]["taskRegistry"],
              "layoutOverrides": FROZEN_PRINTABLE_SOURCES["layout-overrides.json"]}))),
        ("an instructional task-registry leaf moving under cover of release conversion is detectable",
         p_release_conversion_is_lifecycle_only, soup,
         mutate_registry(lambda r: r["roles"].__setitem__("student", 11)), package),
        ("a release conversion that also rewrites a source-status band is detectable",
         p_release_conversion_is_lifecycle_only, soup,
         mutate_registry(lambda r: r["sourceStatusContract"]["bands"][0].__setitem__(
             "label", "SETTLED SCIENCE")), package),
        ("a fabricated per-gate owner quotation is detectable",
         p_owner_statement_not_fabricated, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8")
             + "\n\n> CASE12_OWNER_PRINT_PASS\n"))),
        ("losing the exact owner statement is detectable",
         p_owner_statement_not_fabricated, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8").replace(
                 OWNER_STATEMENT, "All approved.")))),
        ("an invented owner print method is detectable",
         p_no_owner_print_method, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8")
             + "\n\nThe owner printed at 100% on letter paper.\n"))),
        ("re-pinning the runtime/evidence gameCommit to current game main is detectable",
         p_game_provenance_not_conflated, soup,
         mutate_registry(lambda r: r.__setitem__("gameCommit", CURRENT_GAME_MAIN)), package),
        ("advancing the reviewed runtime baseline to current game main is detectable",
         p_game_provenance_not_conflated, soup,
         mutate_registry(lambda r: r["runtimeDependency"].__setitem__(
             "reviewedRuntimeCommit", CURRENT_GAME_MAIN)), package),
        ("erasing the failed original-candidate disposition is detectable",
         p_review_line_recorded_truthfully, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8").replace(
                 INDEPENDENT_DISPOSITION, "CASE12_INDEPENDENT_REVIEW_PASS")))),
        ("rewriting the first remediation as a clean pass is detectable",
         p_review_line_recorded_truthfully, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             re.sub(r"one\s+remaining\s+major\s+defect", "no remaining defect",
                    OWNER_APPROVAL_RECORD.read_text(encoding="utf-8"))))),
        ("dropping a review-line commit from the approval record is detectable",
         p_review_line_recorded_truthfully, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8").replace(
                 PAGE_CHROME_COMMIT, "an earlier chrome correction")))),
        ("erasing a recorded PASS disposition token from the approval record is detectable",
         p_recorded_dispositions_preserved, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8").replace(
                 TEACHER_REFERENCE_DISPOSITION, "no token recorded")))),
        ("erasing a recorded PASS disposition token from the release record is detectable",
         p_recorded_dispositions_preserved, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             RELEASE_RECORD.read_text(encoding="utf-8").replace(
                 RECOMPOSITION_DISPOSITION, "no token recorded")))),
        # --- THE STAGE 4 FAILED DISPOSITION ----------------------------------
        ("deleting the stage-4 FAILED disposition from the approval record is detectable",
         p_recorded_dispositions_preserved, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8").replace(
                 REMEDIATION_FAILED_DISPOSITION, "a failed verification")))),
        ("deleting the stage-4 FAILED disposition from the release record is detectable",
         p_recorded_dispositions_preserved, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             RELEASE_RECORD.read_text(encoding="utf-8").replace(
                 REMEDIATION_FAILED_DISPOSITION, "a failed verification")))),
        ("restating the stage-4 FAILED disposition as a PASS is detectable",
         p_failure_dispositions_stay_failures, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8").replace(
                 REMEDIATION_FAILED_DISPOSITION,
                 "CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_PASS")))),
        ("a pass-shaped variant of the stage-4 disposition appearing anywhere is detectable",
         p_failure_dispositions_stay_failures, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             RELEASE_RECORD.read_text(encoding="utf-8").replace(
                 '"retiredArtifacts": []',
                 '"retiredArtifacts": [], "_x": '
                 '"CASE12_REMEDIATION_INDEPENDENT_VERIFICATION_APPROVED"')))),
        ("replacing the stage-4 token with the tokenless claim is detectable",
         p_recorded_dispositions_preserved, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8").replace(
                 REMEDIATION_FAILED_DISPOSITION,
                 "no exact token in the available record")))),
        ("inventing a sixth independent verification token is detectable",
         p_no_invented_disposition, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             RELEASE_RECORD.read_text(encoding="utf-8").replace(
                 '"retiredArtifacts": []',
                 '"retiredArtifacts": [], "_x": '
                 '"CASE12_CENTRING_INDEPENDENT_VERIFICATION_PASS"')))),
        ("a record regressing to the false no-token-recorded claim is detectable",
         p_recorded_dispositions_preserved, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             _mutate_validation(
                 "dispositionTokens",
                 lambda text: text + " No token phrase is recorded for those three reviews.")))),
        ("dropping the final owner-readiness disposition is detectable",
         p_review_line_recorded_truthfully, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__approvalRecordText__",
             OWNER_APPROVAL_RECORD.read_text(encoding="utf-8").replace(
                 FINAL_READINESS_DISPOSITION, "a PASS")))),
        ("inventing an independent disposition token that never existed is detectable",
         p_no_invented_disposition, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             RELEASE_RECORD.read_text(encoding="utf-8").replace(
                 '"retiredArtifacts": []',
                 '"retiredArtifacts": [], "_note": "CASE12_RECOMPOSITION_INDEPENDENT_REVIEW_PASS"')))),
        ("a migration note claiming this case is unchained is detectable",
         p_chaining_recorded_truthfully, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             _mutate_note(CHAINING_NOTE_MARKER,
                          lambda note: note + " The scoped validator is not chained.")))),
        ("a chaining note that drops the commit that really chained this case is detectable",
         p_chaining_recorded_truthfully, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             _mutate_note(CHAINING_NOTE_MARKER,
                          lambda note: note.replace(ORIGINAL_CANDIDATE_COMMIT,
                                                    "the release-conversion commit", 1))))),
        ("a preservation entry understating the footprint as two paths is detectable",
         p_preservation_footprint_truthful, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             _mutate_validation("preservation",
                                lambda text: "Outside the unit this release touches exactly two "
                                             "paths: shared/implementation/case-registry.v2.json "
                                             "and apps/curriculum-editor/tests/"
                                             + SCOPED_VALIDATOR_NAME + ".")))),
        ("a claim that browser-harness.html is unmodified is detectable",
         p_preservation_footprint_truthful, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             _mutate_validation(
                 "preservation",
                 lambda text: text + " The browser harness browser-harness.html is unmodified.")))),
        ("dropping one real outside-unit path from the footprint is detectable",
         p_preservation_footprint_truthful, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             _mutate_validation("preservation",
                                lambda text: text.replace(
                                    "apps/curriculum-editor/tests/browser-harness.html",
                                    "the browser harness"))))),
        ("padding the footprint with a path this case never touched is detectable",
         p_preservation_footprint_truthful, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             _mutate_validation(
                 "preservation",
                 lambda text: text + " It also changes "
                                     "shared/implementation/case-release-history.schema.v1.json.")))),
        ("coupling this release to the Capstone lifecycle is detectable",
         p_no_future_lifecycle_coupling, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             RELEASE_RECORD.read_text(encoding="utf-8").replace(
                 '"retiredArtifacts": []',
                 '"retiredArtifacts": [], "_note": "HHH-C2-CAPSTONE remains DRAFT"')))),
        ("reserving a future displayOrder in a release record is detectable",
         p_no_future_lifecycle_coupling, soup, registry,
         mutate_package(lambda p: p.__setitem__(
             "__releaseRecordText__",
             RELEASE_RECORD.read_text(encoding="utf-8").replace(
                 '"retiredArtifacts": []',
                 '"retiredArtifacts": [], "_note": "displayOrder 15 is reserved"')))),
    ]
    for name, predicate, mutated_html, mutated_registry, mutated_package in mutations:
        results.check(f"mutation control holds on the real package: {name}",
                      predicate(soup, registry, package), name)
        if mutated_html is soup and mutated_registry is registry and mutated_package is package:
            continue  # positive-control-only entry; its negative case is covered structurally
        results.check(f"mutation control: {name}",
                      not predicate(mutated_html, mutated_registry, mutated_package), name)

    print(json.dumps({
        "validator": "hhh-case12-the-living-record-v1",
        "status": "PASS" if results.passed == len(results.assertions) else "FAIL",
        "passed": results.passed,
        "total": len(results.assertions),
        "assertions": "all passed" if results.passed == len(results.assertions)
        else [a for a in results.assertions if a["status"] == "FAIL"],
    }, indent=2))
    return 0 if results.passed == len(results.assertions) else 1


if __name__ == "__main__":
    sys.exit(main())
