#!/usr/bin/env python3
"""Unit-scoped protections for the HHH Campaign 2 Program Capstone — The Source.

These assertions guard the boundaries this unit exists to get right, plus the
cross-edition parity the shared operational walk does not reach into. They are
driven by the contract blocks the task registry declares — ``cerDecision``,
``sourceArchitecture``, ``runtimeDependency``, ``recapContract``,
``memoryIndependenceContract``, ``outcomeNeutralityContract``,
``fairRepresentationContract``, ``figureContract``, ``noGameRoute``,
``timedRoute``, ``editionResponseContract``, ``accessibleAdaptations``,
``digitalRecordabilityContract``, ``svalbardBoundary``, ``semanticInvariants``,
``answerKeyReachability`` and ``standards`` — rather than by literal paragraph
locks, so ordinary rewording stays possible while the meaning stays protected.

THIS UNIT IS A CAPSTONE DELIBERATION, NOT A THIRTEENTH CASE. Its culminating
product ends in a decision that has NO CORRECT ANSWER, and the single largest
defect class available to it is a packet that quietly acquires one. Most of what
follows exists to make that failure detectable:

  * no role may mark, style, order or score one of the three runtime archive
    entries as preferred, correct or expected;
  * the Answer Key must carry THREE full-credit models, one per entry, and must
    say that it has no preferred entry;
  * the analytic rubric must carry the six Capstone criteria and must contain no
    criterion naming an outcome;
  * every column of the competing-values matrix must carry a stated cost and a
    stated assumption as well as a stated protection.

THREE SOURCE CATEGORIES are declared and never merged: ``fictional-capstone``
(Sources A to F), ``prior-case-recap`` (the Case 07 method card and the five
intervention recaps) and ``curriculum-model`` (Figures 1 to 3). Interpretation
and value judgments appear throughout and are deliberately NOT a source
category; the checks below require that boundary to be printed, not implied.

THREE DISTINCT GAME PROVENANCE FACTS are asserted separately here and none may be
silently overwritten with another: the Phase 1 audited baseline, this unit's
reviewed runtime and evidence baseline, and current game repository main. This
package does not modify the game, does not reopen the game audit, does not
initiate remediation, and leaves the shared remediation tracker untouched.

LIFECYCLE. This unit is RELEASED at v0.1: APPROVED_STABLE, with owner review
PASS and physical print review PASS. It carries the canonical release record
history/release-v0.1.json and the canonical owner-approval record
history/CAPSTONE_OWNER_APPROVAL_v0.1.md. The assertions below ENFORCE that
released lifecycle rather than the absence of it: the candidate-state
obligations were converted at release conversion, not deleted, so every gate the
DRAFT version checked in one direction is still checked, in the other.

FORWARD-COUPLING RULE. This validator owns the Capstone and the preservation of
EARLIER released units. It deliberately asserts NOTHING about the lifecycle of
any future unit, and it does not modify or depend on the Case 12 scoped
validator or on the deferred Case 12 validator-maintenance observations, whose
disposition remains DEFERRED_VALIDATION_MAINTENANCE.

DESIGN NOTE — the shape of the semantic guard, and its limits.

Eight high-risk collapses each get one CLOSED class: a small finite negative
vocabulary, anchored to a named subject register, requiring an affirmative and
unnegated predicate. None enumerates synonyms for an open concept, and none
polices an ordinary verb. **This guard makes no claim of semantic completeness.**
An unseen paraphrase can pass it. The positive structural requirements below —
checked against markup rather than prose — are what carry the obligation.

Every semantic guard ships with NEGATIVE CONTROLS it must flag and POSITIVE
CONTROLS it must not, and the package itself is the standing positive control.

Usage:
    python3 apps/curriculum-editor/tests/validate_hhh_capstone_the_source.py
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
UNIT = ROOT / "hhh/campaign-2/program-capstone"
SOURCE = UNIT / "source"
REGISTRY_FILE = ROOT / "shared/implementation/case-registry.v2.json"
TRACKER_FILE = ROOT / "hhh/production/data/HHH_GAME_REMEDIATION_DEPENDENCY_TRACKER_v1.0.json"
LAYOUT_SCHEMA = ROOT / "shared/implementation/layout-overrides.schema.v1.json"
PACKAGE_SCHEMA = ROOT / "shared/implementation/case-package.schema.v2.json"

UNIT_ID = "HHH-C2-CAPSTONE"
DISPLAY_ORDER = 15
DISPLAY_LABEL = "Program Capstone"
TITLE = "The Source"
UNIT_PATH = "hhh/campaign-2/program-capstone"
EDITOR_PACKAGE = f"{UNIT_PATH}/source/case-package.json"
OWNER = "Nate / Owner"
LEARNER_ROLES = ("student", "accessible")
ALL_ROLES = ("student", "teacher", "answer", "accessible")
ROLE_LABELS = {"student": "Student Mission", "teacher": "Teacher Guide",
               "answer": "Answer Key", "accessible": "Accessible Mission"}

# THREE DISTINCT GAME PROVENANCE FACTS.
GAME_COMMIT = "d9fc16baf272cb543c29cbd0c06ec85efad60be8"
AUDITED_GAME_COMMIT = "9b8545ed6ecf98b337326390400076e36789e056"
CURRENT_GAME_MAIN = "d0a4104dfa837ab1b44905a460b941022ba108e1"
RESOLVED_FINDING = "HHH-GAME-C2L6-001"

# The authorised parent this candidate was produced from. Preservation of the
# frozen Campaign 2 releases is proven against it by diff scope.
AUTHORIZED_PARENT = "2e94479ed0bca3772548c0299f5ec5cb8bb5d57b"
# The exact commit the owner reviewed on screen and printed. Release conversion may
# not move a byte of the three printable sources away from it.
OWNER_PRINTABLE_BASELINE = "bd019e47a600e5695ef4c9bde448d4089b92d14d"
APPROVAL_DATE = "2026-08-27"
RELEASE_RECORD = UNIT / "history/release-v0.1.json"
APPROVAL_RECORD = UNIT / "history/CAPSTONE_OWNER_APPROVAL_v0.1.md"
RELEASE_RECORD_PATH = f"{UNIT_PATH}/history/release-v0.1.json"
FROZEN_PRINTABLE_SOURCES = ("content.html", "presentation.css", "layout-overrides.json")
# The only two task-registry leaves release conversion is permitted to move.
RELEASE_LIFECYCLE_LEAVES = {".status": ("DRAFT", "APPROVED_STABLE"),
                            ".ownerReviewStatus": ("OWNER_REVIEW_NOT_STARTED", "OWNER_REVIEW_PASS")}
PENDING_TOKEN = re.compile(r"COMMIT_[A-Z]_PENDING|PENDING|TBD|XXX|PLACEHOLDER")
COMMIT_RE = re.compile(r"^[a-f0-9]{40}$")
# Every released curriculum unit this capstone must not disturb, byte-locked against
# AUTHORIZED_PARENT. Scoped to released units and the shared game tracker only.
#
# This tuple previously carried the bare "sss" and "shared/validation" trees. Neither is
# a released unit: both hold living documentation and tooling that later authorised work
# legitimately changes, so byte-equality over them asserted something this check never
# meant and could not survive. It had already broken by fd5c9a5, where the Phase 1
# convergence repaired validate_canonical_case_structure_corrective.py, and the final
# tracked-repository minimization retired that file and the rest of the completed
# remediation cluster outright. The released units below remain byte-locked; the SSS
# curriculum packages are covered exactly, by sss/campaign-1 and sss/campaign-2.
FROZEN_UNITS = (
    "hhh/campaign-2/case-07-the-audit",
    "hhh/campaign-2/case-08-floating-gardens",
    "hhh/campaign-2/case-09-seeds-they-kept",
    "hhh/campaign-2/case-10-the-quiet-billion",
    "hhh/campaign-2/case-11-bloom-that-needed-poison",
    "hhh/campaign-2/case-12-the-living-record",
    "hhh/campaign-1",
    "sss/campaign-1",
    "sss/campaign-2",
    "hhh/production/data",
)
# Case 12 historical identities. They are facts about a released package and this
# unit repins neither.
CASE12_OWNER_PRINTABLE_BASELINE = "5d3d8fe87f220d2d5c63e257e57bff5048d1c5b0"
CASE12_CERTIFIED_SOURCE = "329fd821a43930515037c4cc939eefae10cc3652"

TASK_TITLES = {
    "1": "Build the Capstone Vocabulary",
    "2": "Trace the Source",
    "3": "Audit the Five Forgeries",
    "4": "Represent Both Arguments Fairly",
    "5": "Make the Final Archive Entry",
    "6": "What Does an Archive Owe the Future?",
}
TASK_NUMBERS = tuple(TASK_TITLES)

DISPOSITIONS = {
    "end": "THE CHAIN MUST END",
    "hold": "THE CHAIN MUST HOLD",
    "record": "THE RECORD, NOT THE VERDICT",
}
OBLIGATIONS = ("obligation-a", "obligation-b", "obligation-c",
               "obligation-d", "obligation-e", "obligation-f")
SOURCE_LETTERS = ("A", "B", "C", "D", "E", "F")
SOURCE_IDS = ("nova-trace", "write-path", "registry", "platform", "delegate", "virel")
RECAP_IDS = ("case08", "case09", "case10", "case11", "case12")
METHOD_ID = "case07"
CATEGORIES = {"fictional-capstone", "prior-case-recap", "curriculum-model"}
FIGURE_SELECTORS = ("[data-provenance-chain]", "[data-forgery-ledger]",
                    "[data-values-matrix]")
RUBRIC_CRITERIA = ("cross-case evidence", "provenance reasoning",
                   "fair representation of the opposing thesis",
                   "uncertainty and limitation",
                   "justification of the archive decision", "communication")
CER_SELECTORS = ("[data-cer-contract]", ".canonical-cer", ".cer-stack",
                 "[data-accessible-cer-page]", "[data-student-cer-page]")
PROHIBITED_RUNTIME_IDS = ("trace_followed", "reachback_mapped", "study_identified",
                          "works_assembled", "thesis_heard", "quarantine_seen",
                          "concord_shadow", "solutionChoice", "hhh_campaign_2_data.js")
# Real-world seed-vault analogy. Excluded from the assessed learner core entirely;
# permitted in exactly one Teacher instructional-boundary note, which quotes no
# time-sensitive figure.
SEED_VAULT_TERMS = ("svalbard", "spitsbergen", "seed vault", "seed-vault")
COUNT_CLAIM = re.compile(r"\b1[.,]?\d\s*million\b|\b1,4\d\d,\d\d\d\b|\bmore than (?:one|1) million\b", re.I)
MACHINE_LOCAL = re.compile(r"/Users/|/home/[a-z]|file://|[A-Z]:\\\\|/private/tmp|/var/folders")
PRODUCTION_METADATA = re.compile(
    r"\b(?:DRAFT|VALIDATION[_ -]?BUILD|OWNER[_ -]?GATE|OWNER[_ -]?REVIEW|APPROVED[_ -]?STABLE"
    r"|READY[_ -]?FOR[_ -]?INTEGRATION)\b")
COMMIT_IN_PROSE = re.compile(r"\b[0-9a-f]{40}\b|\b[0-9a-f]{7,12}\b(?=\s*(?:commit|baseline|pin))")

SOURCE_FILES = (("content", "content.html"), ("presentation", "presentation.css"),
                ("taskRegistry", "task-registry.js"), ("layoutOverrides", "layout-overrides.json"))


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
    text = text.replace("’", "'").replace("‘", "'")
    text = text.replace("“", '"').replace("”", '"')
    text = text.replace("—", " - ").replace("–", "-").replace(" ", " ")
    text = text.replace("·", " ")
    return re.sub(r"\s+", " ", text).strip()


def registry_object(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    body = raw.split("=", 1)[1].strip()
    return json.loads(body[:-1] if body.endswith(";") else body)


def load():
    package = json.loads((SOURCE / "case-package.json").read_text(encoding="utf-8"))
    registry = registry_object(SOURCE / "task-registry.js")
    layout = json.loads((SOURCE / "layout-overrides.json").read_text(encoding="utf-8"))
    soup = BeautifulSoup((SOURCE / "content.html").read_text(encoding="utf-8"), "html.parser")
    return package, registry, layout, soup


def pages_for(soup, role):
    return soup.select(f'section.page[data-role="{role}"]')


def role_text(soup, role):
    return normalise(" ".join(p.get_text(" ", strip=True) for p in pages_for(soup, role)))


def role_raw(soup, role):
    """Role text with punctuation intact, for exact task-reference comparison."""
    return re.sub(r"\s+", " ", " ".join(p.get_text(" ", strip=True) for p in pages_for(soup, role)))


BLOCK_TAGS = ("p", "li", "td", "th", "dd", "figcaption", "caption", "span")
PROPOSITION_SPLIT = re.compile(r"(?<=[.;:!?])\s+")
LABEL_NOISE = re.compile(
    r"the record, not the verdict|the chain must end|the chain must hold", re.I)
NEGATION = re.compile(
    r"\bnot\b|\bnever\b|\bno\b|\bcannot\b|\bcan't\b|\bdon't\b|\bdoes not\b|\bdo not\b"
    r"|\bwithout\b|\brather than\b|\binstead of\b|\bwould be\b|\bavoid\b|\bwarn\b|\bwarns\b")

# ── Eight closed semantic classes ────────────────────────────────────────────────
CONCEPTS = {
    "keyedMoralOutcome": (
        re.compile(r"the chain must (?:end|hold)|the record, not the verdict"
                   r"|\bthis (?:entry|ending|option|disposition)\b|\bthe (?:entry|ending) you\b"),
        re.compile(r"\bis the (?:correct|right|best|expected|preferred|intended) "
                   r"(?:answer|entry|ending|choice|option|one)\b"
                   r"|\bearns? (?:the )?(?:most|highest|full marks alone)\b"
                   r"|\bscore(?:s)? (?:higher|highest|best)\b"),
    ),
    "arsCaricature": (
        re.compile(r"\bthe (?:study|delegate|agricultural regression study|ars)\b"),
        re.compile(r"\b(?:are|is|were|was)\s+(?:simply\s+|just\s+)?"
                   r"(?:greedy|evil|wicked|villains?|malicious|stupid|monsters?)\b"
                   r"|\bmotivated by (?:greed|spite|malice)\b"),
    ),
    "charterProvesThesis": (
        re.compile(r"\b(?:charter|chartered|charter's|funding|legality|being legal)\b"),
        re.compile(r"\b(?:proves|establishes|shows|means)\b[^.;:]{0,60}"
                   r"\b(?:the thesis is (?:correct|right)|they (?:are|were) right|its argument is sound)\b"),
    ),
    "virelProvesAllSharingUnsafe": (
        re.compile(r"\bvirel\b|\bthe (?:narrow )?viewport\b|\bthe quarantined world\b"),
        re.compile(r"\b(?:proves|establishes|shows|means)\b[^.;:]{0,70}"
                   r"\b(?:all|every|any|future)\b[^.;:]{0,40}"
                   r"\b(?:sharing|exchange|crossing|crossings)\b[^.;:]{0,30}"
                   r"\b(?:is|are|will be)\b[^.;:]{0,20}\b(?:unsafe|dangerous|harmful)\b"),
    ),
    "ledgerProvesAllSharingSafe": (
        re.compile(r"\bthe ledger\b|\bthe five (?:interventions|crossings|cases)\b"
                   r"|\bthe audited record\b"),
        re.compile(r"\b(?:proves|establishes|shows|means)\b[^.;:]{0,70}"
                   r"\b(?:all|every|any|future)\b[^.;:]{0,40}"
                   r"\b(?:sharing|exchange|crossing|crossings)\b[^.;:]{0,30}"
                   r"\b(?:is|are|will be)\b[^.;:]{0,20}\b(?:safe|harmless)\b"),
    ),
    "fictionalAsRealWorld": (
        re.compile(r"\b(?:virel|the concord|the agricultural regression study|the ars)\b"),
        re.compile(r"\bis an? real\b|\bis a real (?:world|place|institution|organisation|"
                   r"organization|body|event|study)\b|\bactually exists?\b|\bin the real world,? (?:it|they) (?:is|are)\b"),
    ),
    "provenanceSettlesTheQuestion": (
        re.compile(r"\bthe (?:provenance )?chain\b|\bprovenance\b|\bnaming the forger\b"),
        re.compile(r"\b(?:proves|settles|establishes|answers)\b[^.;:]{0,60}"
                   r"\b(?:the thesis is wrong|they (?:are|were) wrong|the question|the debate|the argument)\b"),
    ),
    "recapAsPrimarySource": (
        re.compile(r"\bthe recap\b|\bthis recap\b|\bthe recap cards?\b|\bthe ledger cards?\b"),
        re.compile(r"\bis an? (?:new |primary )?(?:primary |new )?source\b"),
    ),
}


def _exempt(node) -> bool:
    """Whether this node sits inside a declared semantic exemption.

    ``.key-note`` was previously exempt as a whole class. That was too broad: it
    is the Answer Key's ordinary note class, used for acceptable-variation and
    scoring guidance as well as for do-not-credit examples, so exempting it wholesale
    left every ordinary key-note unscanned. The exemption is now carried by the
    element that needs it — ``data-semantic-exemption`` — and by the one
    purpose-built container whose entire function is to state misconceptions in
    order to redirect them. No element of this package currently needs the
    per-element marker: the closed classes require an affirmative and unnegated
    predicate, and every real do-not-credit note is negated, so all of them are
    scanned and all of them pass.
    """
    for ancestor in [node, *node.parents]:
        if getattr(ancestor, "get", None) and (
                ancestor.get("data-semantic-exemption")
                or ancestor.get("data-fictional-data")
                or "misconception-table" in (ancestor.get("class") or [])):
            return True
    return False


def key_notes(soup):
    """Every Answer Key note the semantic scan is now required to reach."""
    return [n for n in soup.select('section.page[data-role="answer"] .key-note')
            if not _exempt(n)]


def semantic_hits(soup, roles=ALL_ROLES):
    hits = []
    for role in roles:
        for page in pages_for(soup, role):
            for node in page.find_all(BLOCK_TAGS):
                if node.find(BLOCK_TAGS):
                    continue
                if _exempt(node):
                    continue
                text = node.get_text(" ", strip=True)
                if not text:
                    continue
                for prop in PROPOSITION_SPLIT.split(normalise(text)):
                    prop = prop.strip().lower()
                    if not prop:
                        continue
                    # One archive entry is NAMED "THE RECORD, NOT THE VERDICT". Its own
                    # label carries a negation word, so the negation guard is run against
                    # the sentence with the three entry labels removed; otherwise naming
                    # the third entry would silently exempt any claim made about it.
                    if NEGATION.search(LABEL_NOISE.sub(" ", prop)):
                        continue
                    for concept, (subject, predicate) in CONCEPTS.items():
                        if subject.search(prop) and predicate.search(prop):
                            hits.append((role, concept, prop))
    return hits


# ── Predicates reused by the mutation controls ───────────────────────────────────
def p_no_semantic_collapse(soup, registry, package):
    return not semantic_hits(soup)


def p_three_entries_present_in_every_role(soup, registry, package):
    for role in ALL_ROLES:
        text = role_text(soup, role).upper()
        if not all(normalise(label).upper() in text for label in DISPOSITIONS.values()):
            return False
    return True


def p_decision_control_is_neutral_and_recordable(soup, registry, package):
    for role in LEARNER_ROLES:
        banks = [n for n in soup.select("[data-decision-options]")
                 if n.find_parent(attrs={"data-role": role})]
        if len(banks) != 1:
            return False
        options = banks[0].select("li.dc-option[data-disposition]")
        if {o["data-disposition"] for o in options} != set(DISPOSITIONS):
            return False
        marks, classes = [], set()
        for option in options:
            cell = option.select_one("[data-response][data-persist-id]")
            if cell is None or not cell.get("aria-label"):
                return False
            marks.append(cell["data-persist-id"])
            classes.add(" ".join(sorted(option.get("class") or [])))
        # Identical styling hooks on every option: no option may carry a class the
        # others do not, because that is how a preference gets drawn.
        if len(classes) != 1 or len(set(marks)) != 3:
            return False
    return True


def p_ordinary_key_notes_are_scanned(soup, registry, package):
    """Ordinary Answer Key notes must be inside the semantic scan, not outside it.

    This is the positive half of the narrowed exemption: the do-not-credit and
    acceptable-variation guidance is real content that the preferred-outcome class
    has to be able to read, and it passes on its own terms rather than by being
    excused.
    """
    scanned = key_notes(soup)
    if len(scanned) < 12:
        return False
    text = normalise(" ".join(n.get_text(" ", strip=True) for n in scanned)).lower()
    if "do not credit" not in text or "acceptable variation" not in text:
        return False
    return not semantic_hits(soup, roles=("answer",))


def p_answer_key_carries_three_full_credit_models(soup, registry, package):
    models = soup.select('section.page[data-role="answer"] [data-full-credit-model]')
    if {m["data-full-credit-model"] for m in models} != set(DISPOSITIONS):
        return False
    if len(models) != 3:
        return False
    classes = {" ".join(sorted(m.get("class") or [])) for m in models}
    if len(classes) != 1:
        return False
    for model in models:
        body = normalise(model.get_text(" ", strip=True))
        if len(body) < 260:
            return False
    return True


def p_answer_key_declares_no_preferred_outcome(soup, registry, package):
    blocks = soup.select('section.page[data-role="answer"] [data-outcome-not-scored]')
    if not blocks:
        return False
    text = normalise(" ".join(b.get_text(" ", strip=True) for b in blocks)).lower()
    return ("no archive entry is keyed as correct" in text
            and "not" in text and "preferred" in text
            and "outcome" in text)


def p_rubric_has_six_criteria_and_four_levels(soup, registry, package):
    tables = soup.select('section.page[data-role="teacher"] table.rubric-table')
    if len(tables) != 1:
        return False
    head = [normalise(c.get_text(" ", strip=True)).lower()
            for c in tables[0].select("thead th")]
    if len(head) != 5 or not all(str(n) in " ".join(head) for n in (1, 2, 3, 4)):
        return False
    rows = tables[0].select("tbody tr")
    if len(rows) != 6:
        return False
    for row in rows:
        if len(row.select("td")) != 4:
            return False
    return True


def p_rubric_names_no_outcome(soup, registry, package):
    tables = soup.select('section.page[data-role="teacher"] table.rubric-table')
    text = normalise(" ".join(t.get_text(" ", strip=True) for t in tables)).upper()
    return not any(normalise(label).upper() in text for label in DISPOSITIONS.values())


def p_values_matrix_states_every_cost_and_assumption(soup, registry, package):
    for role in LEARNER_ROLES:
        matrices = [n for n in soup.select("[data-values-matrix]")
                    if n.find_parent(attrs={"data-role": role})]
        if len(matrices) != 1:
            return False
        table = matrices[0].select_one("table")
        heads = [normalise(h.get_text(" ", strip=True)).upper()
                 for h in table.select('thead th[scope="col"]')[1:]]
        if heads != [normalise(DISPOSITIONS[k]).upper() for k in ("end", "hold", "record")]:
            return False
        rows = table.select("tbody tr")
        if len(rows) != 3:
            return False
        wanted = {"what it protects", "what it costs", "what it assumes"}
        seen = set()
        for row in rows:
            seen.add(normalise(row.select_one('th[scope="row"]').get_text(" ", strip=True)).lower())
            cells = row.select("td")
            if len(cells) != 3 or any(len(normalise(c.get_text(" ", strip=True))) < 30 for c in cells):
                return False
        if seen != wanted:
            return False
    return True


def p_no_cer(soup, registry, package):
    for selector in CER_SELECTORS:
        if soup.select(selector):
            return False
    if registry.get("cerDecision", {}).get("decision") != "CER_NOT_USED":
        return False
    return "cer.css" in " ".join(package["shell"]["styles"])


def p_seed_vault_absent_from_learner_editions(soup, registry, package):
    for role in LEARNER_ROLES:
        text = role_text(soup, role).lower()
        if any(term in text for term in SEED_VAULT_TERMS):
            return False
    teacher = role_text(soup, "teacher").lower()
    mentions = sum(teacher.count(term) for term in SEED_VAULT_TERMS)
    if mentions == 0:
        return True
    return not COUNT_CLAIM.search(role_text(soup, "teacher"))


def p_no_runtime_identifiers_in_printable(soup, registry, package):
    for role in ALL_ROLES:
        text = role_raw(soup, role)
        if any(token in text for token in PROHIBITED_RUNTIME_IDS):
            return False
    return True


def p_no_game_evidence_is_complete(soup, registry, package):
    for role in LEARNER_ROLES:
        suffix = "-accessible" if role == "accessible" else ""
        ids = {n["data-source-id"] for n in soup.select(f'section.page[data-role="{role}"] [data-source-id]')}
        if not all(f"{sid}{suffix}" in ids for sid in SOURCE_IDS):
            return False
        recaps = {n["data-recap-id"] for n in soup.select(f'section.page[data-role="{role}"] [data-recap-id]')}
        if not all(f"{rid}{suffix}" in recaps for rid in (*RECAP_IDS, METHOD_ID)):
            return False
    return True


def p_virel_is_required_and_fictional(soup, registry, package):
    for role in LEARNER_ROLES:
        suffix = "-accessible" if role == "accessible" else ""
        cards = soup.select(f'section.page[data-role="{role}"] [data-source-id="virel{suffix}"]')
        if len(cards) != 1:
            return False
        card = cards[0]
        if card.get("data-evidence-layer") != "fictional-capstone":
            return False
        status = card.select_one(".source-status")
        if status is None or "FICTIONAL" not in status.get_text(" ", strip=True).upper():
            return False
        if "optional" in normalise(card.get_text(" ", strip=True)).lower():
            return False
    return True


def p_categories_are_declared_and_distinct(soup, registry, package):
    for role in LEARNER_ROLES:
        layers = {n["data-evidence-layer"]
                  for n in soup.select(f'section.page[data-role="{role}"] [data-evidence-layer]')}
        if layers != CATEGORIES:
            return False
        notices = soup.select(f'section.page[data-role="{role}"] [data-source-architecture]')
        if len(notices) != 1:
            return False
        boundary = soup.select(f'section.page[data-role="{role}"] [data-values-boundary]')
        if len(boundary) != 1:
            return False
        text = normalise(boundary[0].get_text(" ", strip=True)).lower()
        if "not a source" not in text:
            return False
    return True


def p_recaps_are_not_primary_sources(soup, registry, package):
    for role in LEARNER_ROLES:
        for card in soup.select(f'section.page[data-role="{role}"] [data-recap-id]'):
            if card.get("data-evidence-layer") != "prior-case-recap":
                return False
            status = card.select_one(".source-status")
            if status is None or "PRIOR-CASE RECAP" not in status.get_text(" ", strip=True).upper():
                return False
    return True


def p_memory_independence_is_stated(soup, registry, package):
    for role in LEARNER_ROLES:
        text = normalise(role_text(soup, role)).lower()
        if "do not need the earlier packets" not in text:
            return False
        if "do not need the game" not in text:
            return False
    return True


def p_task_titles_are_exact(soup, registry, package):
    for role in ("student", "answer", "accessible"):
        found = {}
        for heading in soup.select(f'section.page[data-role="{role}"] [data-shell-task-heading]'):
            found[heading["data-shell-task-heading"]] = True
        if set(found) != set(TASK_NUMBERS):
            return False
    by_number = {t["number"]: t["title"] for t in registry["tasks"]}
    return by_number == TASK_TITLES


def p_teacher_procedure_covers_every_task(soup, registry, package):
    references = [normalise(n.get_text(" ", strip=True))
                  for n in soup.select('section.page[data-role="teacher"] ol.procedure strong.task-reference')]
    # The assessed two-period route deliberately splits Task 6 into two procedure
    # steps, so the obligation is COVERAGE: every task named at least once, in the
    # actual teaching procedure rather than merely somewhere in the guide.
    for number, title in TASK_TITLES.items():
        if references.count(normalise(f"{number} · {title}")) < 1:
            return False
    return True


def p_teacher_task_references_are_bold_and_exact(soup, registry, package):
    text = role_raw(soup, "teacher")
    for number, title in TASK_TITLES.items():
        reference = f"{number} · {title}"
        if reference in text:
            nodes = [n for n in soup.select('section.page[data-role="teacher"] strong.task-reference')
                     if normalise(n.get_text(" ", strip=True)) == normalise(reference)]
            if not nodes:
                return False
    return True


def p_answer_key_covers_every_keyed_task(soup, registry, package):
    numbers = {h["data-shell-task-heading"]
               for h in soup.select('section.page[data-role="answer"] [data-shell-task-heading]')}
    if numbers != set(TASK_NUMBERS):
        return False
    blocks = soup.select('section.page[data-role="answer"] .answer-block')
    return len(blocks) >= len(TASK_NUMBERS)


def p_accessible_scaffolding_is_material(soup, registry, package):
    declared = {a["task"]: a["adaptation"] for a in registry["accessibleAdaptations"]}
    if set(declared) != set(TASK_NUMBERS):
        return False
    markers = {n["data-accessible-adaptation"]
               for n in soup.select('section.page[data-role="accessible"] [data-accessible-adaptation]')}
    if set(declared.values()) - markers:
        return False
    given = soup.select('section.page[data-role="accessible"] td.given')
    modelled = soup.select('section.page[data-role="accessible"] tr.modelled')
    frames = soup.select('section.page[data-role="accessible"] .memo-frame')
    cues = soup.select('section.page[data-role="accessible"] .acc-hint')
    if not (len(given) >= 8 and len(modelled) >= 2 and len(frames) >= 14 and len(cues) >= 8):
        return False
    # The Accessible edition must ask for strictly fewer open cells than the Student
    # edition on the tasks it scaffolds, and never more on any task.
    for prefix_s, prefix_a in (("t2-est-", "a2-est-"), ("t3-lim-", "a3-lim-"),
                               ("t3-con-", "a3-con-"),
                               ("t2-src-", "a2-src-")):
        student = len(soup.select(f'[data-persist-id^="{prefix_s}"]'))
        accessible = len(soup.select(f'[data-persist-id^="{prefix_a}"]'))
        if accessible > student:
            return False
    return True


def p_culmination_parity_is_preserved(soup, registry, package):
    for role in LEARNER_ROLES:
        obligations = {n["data-obligation"]
                       for n in soup.select(f'section.page[data-role="{role}"] [data-obligation]')}
        if obligations != set(OBLIGATIONS):
            return False
    return True


def p_every_learner_response_is_recordable(soup, registry, package):
    for role in LEARNER_ROLES:
        for node in soup.select(f'section.page[data-role="{role}"] [data-response]'):
            if not node.get("data-persist-id") or not node.get("aria-label"):
                return False
            if node.name == "span" and node.get("role") != "textbox" \
                    and "id-field" not in " ".join(node.parent.get("class") or []):
                return False
    return True


def p_learner_roles_carry_no_grading_commentary(soup, registry, package):
    pattern = re.compile(r"\bnot graded\b|\bungraded\b|\bnot scored\b|\bfor participation\b"
                         r"|\bdoes not count towards\b", re.I)
    for role in LEARNER_ROLES:
        if pattern.search(role_text(soup, role)):
            return False
    return True


def p_printable_identity_is_correct(soup, registry, package):
    for role in ALL_ROLES:
        pages = pages_for(soup, role)
        for index, page in enumerate(pages, start=1):
            identity = "first" if index == 1 else "continuation"
            header = page.select_one(f'[data-page-identity="{identity}"]')
            if header is None:
                return False
            footer = page.select_one("[data-publication-footer]")
            if footer is None:
                return False
            if normalise(footer.get_text(" ", strip=True)) != \
                    f"{ROLE_LABELS[role]} {index} of {len(pages)}":
                return False
            if normalise(page.get("aria-label")) != f"{ROLE_LABELS[role]} page {index} of {len(pages)}":
                return False
            id_rows = page.select(".student-id")
            expected = 1 if (index == 1 and role in LEARNER_ROLES) else 0
            if len(id_rows) != expected:
                return False
    return True


def p_printable_carries_no_production_metadata(soup, registry, package):
    for role in ALL_ROLES:
        text = role_raw(soup, role)
        if PRODUCTION_METADATA.search(text) or MACHINE_LOCAL.search(text):
            return False
        if re.search(r"\b[0-9a-f]{40}\b", text):
            return False
    return True


def p_figures_are_accessible_and_deterministic(soup, registry, package):
    for role in LEARNER_ROLES:
        for selector in FIGURE_SELECTORS:
            nodes = [n for n in soup.select(selector) if n.find_parent(attrs={"data-role": role})]
            if not nodes:
                return False
        figures = soup.select(f'section.page[data-role="{role}"] figure.case-figure')
        if len(figures) != 3:
            return False
        for figure in figures:
            picture = figure.select_one('[role="img"]')
            if picture is None or len(normalise(picture.get("aria-label", ""))) < 200:
                return False
            if figure.select_one("figcaption") is None:
                return False
            if figure.select_one(".source-status") is None:
                return False
            if figure.find("img") or figure.find("svg") or figure.find("canvas"):
                return False
    return True


def p_tables_are_semantic(soup, registry, package):
    for role in ALL_ROLES:
        for table in soup.select(f'section.page[data-role="{role}"] table'):
            if table.select_one("caption") is None:
                return False
            if not table.select('thead th[scope="col"]'):
                return False
            for row in table.select("tbody tr"):
                if row.select_one('th[scope="row"]') is None:
                    return False
    return True


def p_grayscale_is_declared(soup, registry, package):
    css = (SOURCE / "presentation.css").read_text(encoding="utf-8")
    required = (".grayscale .status-chip", ".grayscale .dc-option", ".grayscale .recap-card",
                ".grayscale .decision-bank", ".grayscale .data-table td.given")
    if not all(token in css for token in required):
        return False
    # Every status chip prints its own category name, so nothing depends on hue.
    for role in LEARNER_ROLES:
        for chip in soup.select(f'section.page[data-role="{role}"] .status-chip'):
            if len(normalise(chip.get_text(" ", strip=True))) < 6:
                return False
    return True


def p_lifecycle_is_released(soup, registry, package):
    """Released-state lifecycle. This is the candidate-state assertion reversed.

    Every gate the DRAFT version checked in one direction is still checked, in the
    other: the package, the task registry and the shared registry must all carry the
    approved lifecycle, the release and approval records must exist, and the owner
    approval must be identical wherever it is stated.
    """
    approval = package["approval"]
    if package["status"] != "APPROVED_STABLE" or approval["status"] != "APPROVED":
        return False
    if approval["printStatus"] != "PASS" or approval.get("date") != APPROVAL_DATE:
        return False
    if approval.get("owner") != OWNER:
        return False
    if package.get("releaseHistory") != RELEASE_RECORD_PATH:
        return False
    if registry["status"] != "APPROVED_STABLE" or registry["ownerReviewStatus"] != "OWNER_REVIEW_PASS":
        return False
    if not (RELEASE_RECORD.is_file() and APPROVAL_RECORD.is_file()):
        return False
    return True


def _release_record():
    return json.loads(RELEASE_RECORD.read_text(encoding="utf-8"))


def p_release_record_agrees_with_the_package(soup, registry, package):
    record = _release_record()
    if record["caseId"] != UNIT_ID or record["curriculumVersion"] != package["version"]:
        return False
    if record["status"] != "APPROVED_STABLE" or record["approvalDate"] != APPROVAL_DATE:
        return False
    if record["owner"] != OWNER or record["priorApprovedReleases"]:
        return False
    if record["sourceHashes"] != package["sourceHashes"]:
        return False
    declared = {r: package["rolePageStructure"][r]["pageCount"] for r in ALL_ROLES}
    if record["rolePageCounts"] != declared:
        return False
    for key, name in SOURCE_FILES:
        if record["sourceHashes"][key] != hashlib.sha256((SOURCE / name).read_bytes()).hexdigest():
            return False
    return True


def p_every_release_pin_is_resolved(soup, registry, package):
    """No placeholder may survive, and every pin must be a real resolved commit.

    At the release-conversion commit the pins are legitimately COMMIT_A_PENDING,
    because a commit cannot know its own SHA. This assertion is what makes the
    following pin-resolution commit mandatory rather than optional.
    """
    record = _release_record()
    pins = ("originalReleaseApprovalCommit", "canonicalSourceApprovalCommit",
            "formerArtifactRecoveryCommit")
    for pin in pins:
        value = record.get(pin)
        if not isinstance(value, str) or not COMMIT_RE.match(value):
            return False
        if subprocess.run(["git", "cat-file", "-e", f"{value}^{{commit}}"],
                          cwd=ROOT, capture_output=True).returncode != 0:
            return False
    blob = json.dumps(record) + APPROVAL_RECORD.read_text(encoding="utf-8")
    blob += (UNIT / "README.md").read_text(encoding="utf-8")
    return not PENDING_TOKEN.search(blob)


def p_certified_source_is_distinct_from_the_printable_baseline(soup, registry, package):
    """The two identities are different commits and both records say so.

    The released task-registry.js bytes first exist at release conversion, so the
    certified-source pin names that commit and not the commit the owner printed.
    Conflating them is the error these checks exist to prevent.
    """
    record = _release_record()
    certified = record["canonicalSourceApprovalCommit"]
    if certified == OWNER_PRINTABLE_BASELINE:
        return False
    approval = APPROVAL_RECORD.read_text(encoding="utf-8")
    if OWNER_PRINTABLE_BASELINE not in approval:
        return False
    if OWNER_PRINTABLE_BASELINE not in json.dumps(record):
        return False
    # The certified commit's tree must actually hold the certified bytes.
    for key, name in SOURCE_FILES:
        shown = subprocess.run(["git", "show", f"{certified}:{UNIT_PATH}/source/{name}"],
                               cwd=ROOT, capture_output=True)
        if shown.returncode != 0:
            return False
        if hashlib.sha256(shown.stdout).hexdigest() != record["sourceHashes"][key]:
            return False
    return True


def _baseline_source(name):
    shown = subprocess.run(["git", "show", f"{OWNER_PRINTABLE_BASELINE}:{UNIT_PATH}/source/{name}"],
                           cwd=ROOT, capture_output=True)
    return shown.stdout if shown.returncode == 0 else None


def p_printable_sources_are_byte_identical_to_the_baseline(soup, registry, package):
    for name in FROZEN_PRINTABLE_SOURCES:
        baseline = _baseline_source(name)
        if baseline is None or baseline != (SOURCE / name).read_bytes():
            return False
    return True


def _leaves(obj, path=""):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.update(_leaves(v, f"{path}.{k}"))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.update(_leaves(v, f"{path}[{i}]"))
    else:
        out[path] = obj
    return out


def p_release_conversion_is_lifecycle_only(soup, registry, package):
    """Whole-object proof that task-registry.js moved in exactly two leaves."""
    raw = _baseline_source("task-registry.js")
    if raw is None:
        return False
    baseline = json.loads(raw.decode("utf-8").split("=", 1)[1].rstrip().rstrip(";"))
    if list(baseline) != list(registry):
        return False
    lb, ll = _leaves(baseline), _leaves(registry)
    if set(lb) != set(ll):
        return False
    moved = {k: (lb[k], ll[k]) for k in ll if lb[k] != ll[k]}
    return moved == RELEASE_LIFECYCLE_LEAVES


def p_lifecycle_values_reach_no_printable_page(soup, registry, package):
    for _, released in RELEASE_LIFECYCLE_LEAVES.values():
        for role in ALL_ROLES:
            if released.lower() in role_text(soup, role).lower():
                return False
    return True


def p_owner_gate_is_recorded_without_invention(soup, registry, package):
    """The gates are recorded; no owner quotation is invented to fill the gap.

    PMO supplied the gate outcomes and no verbatim owner sentence. Composing one
    would be a fabrication, so both records state plainly that none is recorded.
    """
    approval = APPROVAL_RECORD.read_text(encoding="utf-8")
    record = _release_record()
    if APPROVAL_DATE not in approval or OWNER not in approval or "**PASS**" not in approval:
        return False
    if "No verbatim owner statement is recorded" not in approval:
        return False
    if "No verbatim owner statement is recorded" not in record["acceptedPrintStatus"]:
        return False
    # A quoted owner sentence must not appear, because none exists.
    if re.search(r"^> ", approval, re.M):
        return False
    return True


def p_provenance_facts_stay_separate(soup, registry, package):
    dependency = registry["runtimeDependency"]
    facts = (dependency["auditedGameCommit"], dependency["reviewedRuntimeCommit"],
             dependency["currentGameMain"])
    if facts != (AUDITED_GAME_COMMIT, GAME_COMMIT, CURRENT_GAME_MAIN):
        return False
    if len(set(facts)) != 3:
        return False
    return registry["gameCommit"] == GAME_COMMIT


def p_standards_are_conservative(soup, registry, package):
    standards = registry["standards"]
    direct = {entry["code"] for entry in standards["directlyAssessed"]}
    support = {entry["code"] for entry in standards["supporting"]}
    if direct != {"C3 D4.1.6-8", "CCSS WHST.6-8.1"}:
        return False
    if support != {"C3 D3.2.6-8", "CCSS RH.6-8.1"}:
        return False
    if standards["contextual"]:
        return False
    blob = json.dumps(standards).upper()
    return "NGSS" in blob and "MS-" not in blob


def p_two_period_route_is_declared(soup, registry, package):
    route = registry["timedRoute"]
    if route.get("periods") != 2:
        return False
    covered = list(route["periodOne"]["tasks"]) + list(route["periodTwo"]["tasks"])
    if sorted(covered) != sorted(TASK_NUMBERS):
        return False
    teacher = normalise(role_text(soup, "teacher")).lower()
    return "period 1 of 2" in teacher and "period 2 of 2" in teacher


def p_teacher_states_both_routes(soup, registry, package):
    teacher = normalise(role_text(soup, "teacher")).lower()
    required = ("no-game route", "game route", "no assessed answer depends on gameplay")
    if not all(token in teacher for token in required):
        return False
    forbidden = ("level selector", "direct-launch", "injected save", "developer shortcut")
    for token in forbidden:
        # The guide may only mention these to deny them.
        for sentence in PROPOSITION_SPLIT.split(normalise(role_text(soup, "teacher"))):
            if token in sentence.lower() and not NEGATION.search(sentence.lower()):
                return False
    return True


def p_source_hashes_match(soup, registry, package):
    for key, name in SOURCE_FILES:
        digest = hashlib.sha256((SOURCE / name).read_bytes()).hexdigest()
        if package["sourceHashes"][key] != digest:
            return False
    return True


def p_page_counts_agree(soup, registry, package):
    for role in ALL_ROLES:
        rendered = len(pages_for(soup, role))
        if package["rolePageStructure"][role]["pageCount"] != rendered:
            return False
        if registry["roles"][role] != rendered:
            return False
    return True


def p_readme_page_counts_are_derived(soup, registry, package):
    """The README's page counts are a DERIVED FACT about the rendered editions.

    A stale line here sends a reader to a packet that does not exist, so the numbers
    are read off the authored page sequence rather than compared to a second copy
    of themselves.
    """
    return _readme_counts_ok(soup, (UNIT / "README.md").read_text(encoding="utf-8"))


def _readme_counts_ok(soup, text: str) -> bool:
    match = re.search(r"Roles and page counts:\s*(.+)", text)
    if match is None:
        return False
    line = normalise(match.group(1))
    for role, label in (("student", "Student"), ("teacher", "Teacher"),
                        ("answer", "Answer Key"), ("accessible", "Accessible")):
        if not re.search(rf"{label}\s+{len(pages_for(soup, role))}\b", line):
            return False
    return True


def p_registry_reservation_is_correct(soup, registry, package):
    data = json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))
    hhh = next(c for c in data["curricula"] if c["id"] == "HHH")
    campaign = next(c for c in hhh["campaigns"] if c["id"] == "campaign-2")
    entry = next((c for c in campaign["cases"] if c["id"] == UNIT_ID), None)
    if entry is None:
        return False
    return (entry["displayOrder"] == DISPLAY_ORDER
            and entry["displayLabel"] == DISPLAY_LABEL
            and entry["title"] == TITLE
            and entry["instructionalType"] == "CAPSTONE"
            and entry["status"] == "APPROVED_STABLE"
            and entry["packageStatus"] == "APPROVED"
            and entry["editorPackage"] == EDITOR_PACKAGE
            and entry["historyRecord"] == RELEASE_RECORD_PATH
            and entry["approval"] == {"date": APPROVAL_DATE, "owner": OWNER,
                                      "status": "APPROVED", "printStatus": "PASS"}
            and entry["approval"] == package["approval"])


def p_tracker_is_untouched(soup, registry, package):
    tracker = json.loads(TRACKER_FILE.read_text(encoding="utf-8"))
    entry = next((d for d in tracker["gameDependencies"]
                  if d["findingId"] == RESOLVED_FINDING), None)
    if entry is None:
        return False
    return (entry["curriculumUnit"] == UNIT_ID
            and entry["status"] == "RESOLVED_VERIFIED"
            and entry["resolution"]["resolvedGameCommit"] == GAME_COMMIT)


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, text=True,
                          capture_output=True).stdout.strip()


def p_frozen_units_are_byte_unchanged(soup, registry, package):
    if not git("cat-file", "-t", AUTHORIZED_PARENT):
        return False
    changed = git("diff", "--name-only", AUTHORIZED_PARENT, "--", *FROZEN_UNITS)
    return changed == ""


def p_case12_identities_are_not_repinned(soup, registry, package):
    record = ROOT / "hhh/campaign-2/case-12-the-living-record/history/release-v0.1.json"
    text = record.read_text(encoding="utf-8")
    if CASE12_OWNER_PRINTABLE_BASELINE not in text or CASE12_CERTIFIED_SOURCE not in text:
        return False
    # Nothing this unit authors may name either identity: repinning them is exactly
    # the defect the preservation boundary exists to prevent.
    for path in sorted(UNIT.rglob("*")):
        # Finder metadata is operating-system bookkeeping, not authored content: the
        # exact basename .DS_Store is skipped before the read, so binary metadata is
        # never decoded and scanned as if this unit had written it.
        if path.is_file() and path.name != ".DS_Store":
            body = path.read_text(encoding="utf-8", errors="ignore")
            if CASE12_OWNER_PRINTABLE_BASELINE in body or CASE12_CERTIFIED_SOURCE in body:
                return False
    return True


def p_unit_holds_no_generated_artifacts(soup, registry, package):
    allowed_top = {"README.md", "source", "history"}
    if {p.name for p in UNIT.iterdir() if p.name != ".DS_Store"} - allowed_top:
        return False
    expected = {"case-package.json", "content.html", "presentation.css",
                "task-registry.js", "layout-overrides.json"}
    if {p.name for p in SOURCE.iterdir() if p.name != ".DS_Store"} != expected:
        return False
    for path in UNIT.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".pdf", ".png", ".jpg", ".jpeg"}:
            return False
    history = {"release-v0.1.json", "CAPSTONE_OWNER_APPROVAL_v0.1.md"}
    if {p.name for p in (UNIT / "history").iterdir()
            if p.name != ".DS_Store"} != history:
        return False
    outputs = set(package["outputs"].values())
    return not any(p.name in outputs for p in UNIT.rglob("*"))


def p_no_machine_local_paths(soup, registry, package):
    for path in sorted(UNIT.rglob("*")):
        # A genuine Finder .DS_Store carries a bookmark record whose bytes contain
        # "file:///", which MACHINE_LOCAL matches once errors="ignore" decodes them.
        # Skip the exact basename before the read; every authored file is still scanned.
        if path.is_file() and path.name != ".DS_Store":
            if MACHINE_LOCAL.search(path.read_text(encoding="utf-8", errors="ignore")):
                return False
    return True


def p_fair_representation_is_required(soup, registry, package):
    contract = registry["fairRepresentationContract"]
    if contract.get("requiredOppositionEvidence") != "virel":
        return False
    for role in LEARNER_ROLES:
        text = normalise(role_text(soup, role)).lower()
        if "would read and call accurate" not in text and "would call accurate" not in text:
            return False
    answer = normalise(role_text(soup, "answer")).lower()
    return "fairness test" in answer


def main() -> int:
    results = Results()
    package, registry, layout, soup = load()

    checks = [
        ("the eight closed semantic classes find no collapse in any role", p_no_semantic_collapse),
        ("all three runtime archive entries appear in every role", p_three_entries_present_in_every_role),
        ("the decision control is drawn identically and is persistently recordable",
         p_decision_control_is_neutral_and_recordable),
        ("ordinary Answer Key notes are inside the semantic scan and pass on their own terms",
         p_ordinary_key_notes_are_scanned),
        ("the Answer Key carries three full-credit models, one per entry",
         p_answer_key_carries_three_full_credit_models),
        ("the Answer Key states that no entry is keyed and none is preferred",
         p_answer_key_declares_no_preferred_outcome),
        ("the analytic rubric has six criteria and four performance levels",
         p_rubric_has_six_criteria_and_four_levels),
        ("no rubric row names an archive entry", p_rubric_names_no_outcome),
        ("the competing-values matrix states a cost and an assumption for every entry",
         p_values_matrix_states_every_cost_and_assumption),
        ("canonical CER is declared unused and no role renders it", p_no_cer),
        ("the real-world seed-vault analogy is absent from both learner editions",
         p_seed_vault_absent_from_learner_editions),
        ("no runtime clue or node identifier appears in any printable role",
         p_no_runtime_identifiers_in_printable),
        ("the no-game evidence set is complete in both learner editions",
         p_no_game_evidence_is_complete),
        ("the Virel evidence is required in both learner editions and marked fictional",
         p_virel_is_required_and_fictional),
        ("the three source categories are declared and values are excluded from them",
         p_categories_are_declared_and_distinct),
        ("every prior-case recap is marked as recap rather than as a source",
         p_recaps_are_not_primary_sources),
        ("both learner editions state that no earlier packet and no gameplay is needed",
         p_memory_independence_is_stated),
        ("the six task numbers and exact titles are carried by every applicable role",
         p_task_titles_are_exact),
        ("the Teacher procedure names every one of the six tasks",
         p_teacher_procedure_covers_every_task),
        ("every Teacher task reference uses the exact number, title and bold treatment",
         p_teacher_task_references_are_bold_and_exact),
        ("the Answer Key carries a completed exemplar for every keyed task",
         p_answer_key_covers_every_keyed_task),
        ("Accessible scaffolding is materially different and never larger than Student",
         p_accessible_scaffolding_is_material),
        ("all six deliberation obligations exist in both learner editions",
         p_culmination_parity_is_preserved),
        ("every learner response is persistent, labelled and keyboard-operable",
         p_every_learner_response_is_recordable),
        ("no learner page carries grading-policy commentary",
         p_learner_roles_carry_no_grading_commentary),
        ("printable identity, footers and identification rows are correct in every role",
         p_printable_identity_is_correct),
        ("no printable role exposes production metadata or a machine-local path",
         p_printable_carries_no_production_metadata),
        ("all three figures are deterministic, captioned and described",
         p_figures_are_accessible_and_deterministic),
        ("every table carries a caption and scoped headers", p_tables_are_semantic),
        ("grayscale is declared and no meaning depends on hue", p_grayscale_is_declared),
        ("the unit carries the released lifecycle across package, task registry and records",
         p_lifecycle_is_released),
        ("the release record agrees with the package on identity, hashes and page counts",
         p_release_record_agrees_with_the_package),
        ("every release pin is a resolved commit and no placeholder survives",
         p_every_release_pin_is_resolved),
        ("the certified released source is distinct from the owner-approved printable baseline",
         p_certified_source_is_distinct_from_the_printable_baseline),
        ("the three printable sources are byte-identical to the owner-approved baseline",
         p_printable_sources_are_byte_identical_to_the_baseline),
        ("release conversion moved exactly two non-rendering task-registry leaves",
         p_release_conversion_is_lifecycle_only),
        ("neither lifecycle value reaches any printable page",
         p_lifecycle_values_reach_no_printable_page),
        ("the owner gate is recorded without inventing an owner quotation",
         p_owner_gate_is_recorded_without_invention),
        ("the three game provenance facts stay separate", p_provenance_facts_stay_separate),
        ("standards are conservative and claim no NGSS performance expectation",
         p_standards_are_conservative),
        ("the two-period route is declared and taught", p_two_period_route_is_declared),
        ("the Teacher Guide states both routes and denies every game bypass",
         p_teacher_states_both_routes),
        ("package source hashes match the files on disk", p_source_hashes_match),
        ("role page counts agree across package, registry and rendered source",
         p_page_counts_agree),
        ("the README page counts are derived from the rendered editions",
         p_readme_page_counts_are_derived),
        ("the shared registry entry carries the released lifecycle and the history pointer",
         p_registry_reservation_is_correct),
        ("the shared game-remediation tracker is untouched", p_tracker_is_untouched),
        ("every frozen released unit is byte-unchanged against the authorised parent",
         p_frozen_units_are_byte_unchanged),
        ("the Case 12 historical identities are neither repinned nor restated here",
         p_case12_identities_are_not_repinned),
        ("the unit holds no generated artifact, PDF or role HTML",
         p_unit_holds_no_generated_artifacts),
        ("no unit file contains a machine-local path", p_no_machine_local_paths),
        ("fair representation of the opposing thesis is a required, assessed obligation",
         p_fair_representation_is_required),
    ]
    for name, predicate in checks:
        results.check(name, predicate(soup, registry, package), name)

    # ── Mutation and negative controls ──────────────────────────────────────────
    def mutated_soup(fn):
        clone = BeautifulSoup(str(soup), "html.parser")
        fn(clone)
        return clone

    def inject(clone, role, html):
        page = pages_for(clone, role)[0].select_one(".content-area")
        page.append(BeautifulSoup(html, "html.parser"))

    mutations = [
        ("keying one archive entry as correct is detectable", p_no_semantic_collapse,
         mutated_soup(lambda c: inject(c, "teacher",
                                       "<p>THE RECORD, NOT THE VERDICT is the correct answer here.</p>"))),
        # N-03 controls. The first proves the narrowed exemption closed the hole:
        # a preferred-outcome assertion inside an ORDINARY key-note is now caught.
        # The second proves the per-element mechanism still works, so a note that
        # genuinely has to quote a refused answer can be marked without reopening
        # the class-wide exemption.
        ("a preferred-outcome assertion inside an ordinary key-note is detectable",
         p_no_semantic_collapse,
         mutated_soup(lambda c: inject(
             c, "answer",
             '<p class="key-note">THE CHAIN MUST HOLD is the correct answer here.</p>'))),
        ("an ordinary key-note carrying a preferred outcome is caught by the key-note scan",
         p_ordinary_key_notes_are_scanned,
         mutated_soup(lambda c: inject(
             c, "answer",
             '<p class="key-note">THE CHAIN MUST HOLD is the correct answer here.</p>'))),
        ("caricaturing the Study is detectable", p_no_semantic_collapse,
         mutated_soup(lambda c: inject(c, "teacher", "<p>The Study are simply villains.</p>"))),
        ("treating the charter as proof of the thesis is detectable", p_no_semantic_collapse,
         mutated_soup(lambda c: inject(c, "student",
                                       "<p>Its charter proves the thesis is correct.</p>"))),
        ("treating Virel as proof that all sharing is unsafe is detectable", p_no_semantic_collapse,
         mutated_soup(lambda c: inject(c, "student",
                                       "<p>Virel proves that every future crossing is unsafe.</p>"))),
        ("treating the ledger as proof that all sharing is safe is detectable", p_no_semantic_collapse,
         mutated_soup(lambda c: inject(c, "accessible",
                                       "<p>The ledger proves that every future exchange is safe.</p>"))),
        ("presenting the fiction as real is detectable", p_no_semantic_collapse,
         mutated_soup(lambda c: inject(c, "answer", "<p>Virel is a real world.</p>"))),
        ("treating provenance as settling the debate is detectable", p_no_semantic_collapse,
         mutated_soup(lambda c: inject(c, "student",
                                       "<p>The provenance chain proves the thesis is wrong.</p>"))),
        ("treating a recap as a primary source is detectable", p_no_semantic_collapse,
         mutated_soup(lambda c: inject(c, "student", "<p>This recap is a new source.</p>"))),
        ("dropping one archive entry from a role is detectable",
         p_three_entries_present_in_every_role,
         mutated_soup(lambda c: [n.decompose() for n in c.select('[data-disposition="hold"]')]
                      + [n.replace_with(n.get_text().replace("THE CHAIN MUST HOLD", "removed"))
                         for n in c.select('section.page[data-role="teacher"] td, '
                                           'section.page[data-role="answer"] p, '
                                           'section.page[data-role="answer"] h3')
                         if "THE CHAIN MUST HOLD" in n.get_text()])),
        ("styling one archive entry differently is detectable",
         p_decision_control_is_neutral_and_recordable,
         mutated_soup(lambda c: c.select_one('[data-disposition="record"]')
                      .attrs.__setitem__("class", ["dc-option", "dc-preferred"]))),
        ("removing a mark control from one entry is detectable",
         p_decision_control_is_neutral_and_recordable,
         mutated_soup(lambda c: c.select_one('[data-disposition="end"] [data-response]').decompose())),
        ("dropping one full-credit model is detectable",
         p_answer_key_carries_three_full_credit_models,
         mutated_soup(lambda c: c.select_one('[data-full-credit-model="hold"]').decompose())),
        ("removing the no-preferred-outcome statement is detectable",
         p_answer_key_declares_no_preferred_outcome,
         mutated_soup(lambda c: c.select_one('section.page[data-role="answer"] '
                                             '[data-outcome-not-scored]').decompose())),
        ("adding a seventh rubric criterion is detectable",
         p_rubric_has_six_criteria_and_four_levels,
         mutated_soup(lambda c: c.select_one('table.rubric-table tbody')
                      .append(BeautifulSoup('<tr><th scope="row">Outcome</th><td>a</td><td>b</td>'
                                            '<td>c</td><td>d</td></tr>', "html.parser")))),
        ("naming an archive entry in a rubric row is detectable", p_rubric_names_no_outcome,
         mutated_soup(lambda c: c.select_one('table.rubric-table tbody th[scope="row"]')
                      .append(" THE CHAIN MUST HOLD"))),
        ("emptying a cost cell in the values matrix is detectable",
         p_values_matrix_states_every_cost_and_assumption,
         mutated_soup(lambda c: c.select('[data-values-matrix] tbody tr')[1]
                      .select("td")[0].string.replace_with("x"))),
        ("rendering a CER stack is detectable", p_no_cer,
         mutated_soup(lambda c: inject(c, "student", '<div class="cer-stack"></div>'))),
        ("printing the seed-vault analogy in a learner edition is detectable",
         p_seed_vault_absent_from_learner_editions,
         mutated_soup(lambda c: inject(c, "student",
                                       "<p>The Svalbard Global Seed Vault is a real answer to this.</p>"))),
        ("printing a runtime clue identifier is detectable",
         p_no_runtime_identifiers_in_printable,
         mutated_soup(lambda c: inject(c, "teacher", "<p>Clue quarantine_seen unlocks it.</p>"))),
        ("dropping one recap from a learner edition is detectable", p_no_game_evidence_is_complete,
         mutated_soup(lambda c: c.select_one('[data-recap-id="case10"]').decompose())),
        ("dropping the Virel source from a learner edition is detectable",
         p_no_game_evidence_is_complete,
         mutated_soup(lambda c: c.select_one('[data-source-id="virel"]').decompose())),
        ("marking the Virel source optional is detectable", p_virel_is_required_and_fictional,
         mutated_soup(lambda c: c.select_one('[data-source-id="virel"] p')
                      .append(" This card is optional."))),
        ("removing the values-are-not-sources boundary is detectable",
         p_categories_are_declared_and_distinct,
         mutated_soup(lambda c: c.select_one('section.page[data-role="student"] '
                                             '[data-values-boundary]').decompose())),
        ("relabelling a recap as fictional case evidence is detectable",
         p_recaps_are_not_primary_sources,
         mutated_soup(lambda c: c.select_one('[data-recap-id="case08"]')
                      .attrs.__setitem__("data-evidence-layer", "fictional-capstone"))),
        ("dropping a task from the Teacher procedure is detectable",
         p_teacher_procedure_covers_every_task,
         mutated_soup(lambda c: [n.decompose() for n in
                                 c.select('section.page[data-role="teacher"] ol.procedure '
                                          'strong.task-reference')
                                 if normalise(n.get_text(" ", strip=True))
                                 == normalise("5 · " + TASK_TITLES["5"])])),
        ("dropping a keyed task from the Answer Key is detectable",
         p_answer_key_covers_every_keyed_task,
         mutated_soup(lambda c: c.select_one('section.page[data-role="answer"] '
                                             '[data-shell-task-heading="4"]').decompose())),
        ("dropping an obligation from the Accessible edition is detectable",
         p_culmination_parity_is_preserved,
         mutated_soup(lambda c: c.select_one('section.page[data-role="accessible"] '
                                             '[data-obligation="obligation-d"]').decompose())),
        ("removing an aria-label from a learner response is detectable",
         p_every_learner_response_is_recordable,
         mutated_soup(lambda c: c.select_one('section.page[data-role="student"] '
                                             '[data-response]').attrs.pop("aria-label"))),
        ("printing grading-policy commentary on a learner page is detectable",
         p_learner_roles_carry_no_grading_commentary,
         mutated_soup(lambda c: inject(c, "accessible", "<p>This task is not graded.</p>"))),
        ("repeating the identification row on a continuation page is detectable",
         p_printable_identity_is_correct,
         mutated_soup(lambda c: pages_for(c, "student")[1].select_one(".content-area")
                      .append(BeautifulSoup('<div class="student-id"></div>', "html.parser")))),
        ("printing a lifecycle token on a printable page is detectable",
         p_printable_carries_no_production_metadata,
         mutated_soup(lambda c: inject(c, "teacher", "<p>Status: APPROVED_STABLE.</p>"))),
        ("removing a figure's extended description is detectable",
         p_figures_are_accessible_and_deterministic,
         mutated_soup(lambda c: c.select_one('section.page[data-role="student"] '
                                             'figure.case-figure [role="img"]')
                      .attrs.__setitem__("aria-label", "a figure"))),
        ("removing a table caption is detectable", p_tables_are_semantic,
         mutated_soup(lambda c: c.select_one('section.page[data-role="student"] '
                                             'table caption').decompose())),
        ("removing a status chip's printed label is detectable", p_grayscale_is_declared,
         mutated_soup(lambda c: c.select_one('section.page[data-role="student"] '
                                             '.status-chip').string.replace_with(""))),
        ("dropping the fairness test from a learner edition is detectable",
         p_fair_representation_is_required,
         mutated_soup(lambda c: [n.decompose() for n in c.select(
             'section.page[data-role="accessible"] .fairness-test')])),
    ]
    # Positive control for the per-element exemption: the same offending text,
    # inside an element that declares data-semantic-exemption, is deliberately NOT
    # flagged. This is what a legitimate quoted or do-not-credit example would use.
    exempted = mutated_soup(lambda c: inject(
        c, "answer",
        '<p class="key-note" data-semantic-exemption="quoted-refused-answer">'
        'THE CHAIN MUST HOLD is the correct answer here.</p>'))
    results.check("the per-element semantic exemption still excuses a genuinely quoted "
                  "refused answer", p_no_semantic_collapse(exempted, registry, package),
                  "data-semantic-exemption")
    results.check("an exempted note is excluded from the ordinary key-note scan",
                  p_ordinary_key_notes_are_scanned(exempted, registry, package),
                  "data-semantic-exemption")

    for name, predicate, clone in mutations:
        results.check(f"mutation control holds on the real package: {name}",
                      predicate(soup, registry, package), name)
        results.check(f"mutation control: {name}",
                      not predicate(clone, registry, package), name)

    # Registry- and package-level negative controls.
    def mutated_registry(fn):
        clone = copy.deepcopy(registry)
        fn(clone)
        return clone

    def mutated_package(fn):
        clone = copy.deepcopy(package)
        fn(clone)
        return clone

    registry_mutations = [
        ("dropping the released package status is detectable", p_lifecycle_is_released,
         registry, mutated_package(lambda p: p.__setitem__("status", "DRAFT"))),
        ("withdrawing the owner print pass is detectable", p_lifecycle_is_released,
         registry, mutated_package(lambda p: p["approval"].__setitem__("printStatus", "NOT_RUN"))),
        ("removing the release-history pointer is detectable", p_lifecycle_is_released,
         registry, mutated_package(lambda p: p.pop("releaseHistory"))),
        ("an unreleased task-registry lifecycle is detectable", p_lifecycle_is_released,
         mutated_registry(lambda r: r.__setitem__("status", "DRAFT")), package),
        ("a release record disagreeing with the package hashes is detectable",
         p_release_record_agrees_with_the_package,
         registry, mutated_package(lambda p: p["sourceHashes"].__setitem__("content", "0" * 64))),
        ("a release record disagreeing with the package page counts is detectable",
         p_release_record_agrees_with_the_package,
         registry, mutated_package(
             lambda p: p["rolePageStructure"]["student"].__setitem__("pageCount", 99))),
        ("a task-registry leaf moving beyond the two lifecycle keys is detectable",
         p_release_conversion_is_lifecycle_only,
         mutated_registry(lambda r: r.__setitem__("title", "Something Else")), package),
        ("a shared-registry approval that disagrees with the package is detectable",
         p_registry_reservation_is_correct,
         registry, mutated_package(lambda p: p["approval"].__setitem__("printStatus", "FAIL"))),
        ("collapsing two game provenance facts is detectable", p_provenance_facts_stay_separate,
         mutated_registry(lambda r: r["runtimeDependency"].__setitem__(
             "currentGameMain", GAME_COMMIT)), package),
        ("claiming an NGSS performance expectation is detectable", p_standards_are_conservative,
         mutated_registry(lambda r: r["standards"]["directlyAssessed"].append(
             {"code": "MS-ESS3-3", "text": "x", "where": "y", "limit": "z"})), package),
        ("declaring a single-period route is detectable", p_two_period_route_is_declared,
         mutated_registry(lambda r: r["timedRoute"].__setitem__("periods", 1)), package),
        ("a stale source hash is detectable", p_source_hashes_match,
         registry, mutated_package(lambda p: p["sourceHashes"].__setitem__("content", "0" * 64))),
        ("a page-count disagreement is detectable", p_page_counts_agree,
         registry, mutated_package(lambda p: p["rolePageStructure"]["student"]
                                   .__setitem__("pageCount", 99))),
        ("declaring CER in use is detectable", p_no_cer,
         mutated_registry(lambda r: r["cerDecision"].__setitem__("decision", "CER_USED")), package),
        ("dropping a declared Accessible adaptation is detectable",
         p_accessible_scaffolding_is_material,
         mutated_registry(lambda r: r.__setitem__(
             "accessibleAdaptations", r["accessibleAdaptations"][:-1])), package),
    ]
    for name, predicate, reg, pkg in registry_mutations:
        results.check(f"mutation control holds on the real package: {name}",
                      predicate(soup, registry, package), name)
        results.check(f"mutation control: {name}", not predicate(soup, reg, pkg), name)

    # README derived-count control: the numbers must be read off the rendered editions,
    # so a stale line has to be detectable without the validator holding its own copy.
    readme_text = (UNIT / "README.md").read_text(encoding="utf-8")
    stale = re.sub(r"(Roles and page counts:\s*Student\s+)(\d+)",
                   lambda m: m.group(1) + str(int(m.group(2)) + 1), readme_text)
    results.check("mutation control holds on the real package: a stale README page count is detectable",
                  _readme_counts_ok(soup, readme_text), "readme")
    results.check("mutation control: a stale README page count is detectable",
                  not _readme_counts_ok(soup, stale), "readme")

    print(json.dumps({
        "validator": "hhh-capstone-the-source-v1",
        "status": "PASS" if results.passed == len(results.assertions) else "FAIL",
        "passed": results.passed,
        "total": len(results.assertions),
        "assertions": "all passed" if results.passed == len(results.assertions)
        else [a for a in results.assertions if a["status"] == "FAIL"],
    }, indent=2))
    return 0 if results.passed == len(results.assertions) else 1


if __name__ == "__main__":
    sys.exit(main())
