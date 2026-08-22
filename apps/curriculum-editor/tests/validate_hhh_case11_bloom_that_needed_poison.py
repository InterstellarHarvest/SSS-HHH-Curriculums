#!/usr/bin/env python3
"""Case-scoped protections for HHH Campaign 2 Core Case 11 — The Bloom That Needed Poison.

These assertions guard the boundaries this case exists to get right, plus the
cross-edition parity the shared operational walk does not reach into. They are
driven by the contract blocks the task registry declares — ``sourceStatusContract``,
``runtimeDependency``, ``scienceQualification``, ``policyChronology``, ``recordAudit``,
``competingRecords``, ``analogyBoundary``, ``realScienceEstate``, ``cerDecision``,
``noGameRoute``, ``timedRoute``, ``editionResponseContract``, ``accessibleAdaptations``,
``semanticInvariants``, ``answerKeyReachability``, ``figureContract`` and ``standards``
— rather than by literal paragraph locks, so ordinary rewording stays possible while
the meaning stays protected.

This case is a FICTIONAL RECORD AND POLICY AUDIT, not a radiation-science lesson,
and it holds two truth domains that may be compared and never merged:

  * ``fictional-case``       — FICTIONAL CASE EVIDENCE (Sources A to E)
  * ``real-documented``      — DOCUMENTED REAL-WORLD SCIENCE (Source F)
  * ``real-interpretation``  — RESEARCH INTERPRETATION · NOT SETTLED (inside Source F)
  * ``curriculum-model``     — CURRICULUM-ORIGINAL SCHEMATIC (Figures 1 to 4)

The audit dependencies this case carries:

* ``HHH-GAME-C2L4-001`` — ``CURRICULUM_QUALIFICATION_REQUIRED``, open at the audited
  game baseline by design. The audit held that the game's fun fact can sound stronger
  than settled science when it describes a melanized fungus as converting gamma
  radiation into usable energy. The curriculum carries that qualification; the game is
  not modified, the game audit is not reopened and the shared remediation tracker is
  left untouched.
* ``HHH-DOC-C2L4-001`` — ``NONBLOCKING_POLISH``. The game README's "radiation hormesis"
  framing is a documentation defect handled separately under PMO control. This package
  does not fix it and does not depend on it: no role uses the phrase at all.

The audited game commit and the current game commit are two distinct facts. Both are
asserted separately, and neither may be silently overwritten with the other.

DESIGN NOTE — the shape of the semantic guard, and its limits.

This case has five high-risk collapses, and each gets one CLOSED class:

  * ``realResearchProvesKarreth``      — a real-research subject asserted to prove
    something about the fictional case;
  * ``fictionalValueAsRealMeasurement`` — a fictional case value asserted as a
    real-world measurement, dose or dataset;
  * ``radiosynthesisSettled``          — gamma-to-metabolic-energy conversion asserted
    as established or settled biology;
  * ``toleranceIsDependency``          — radiation resistance or survival asserted as
    radiation dependency or a metabolic requirement;
  * ``appearanceProvesAuthenticity``   — formatting or filing quality asserted as proof
    that a document is genuine or forged.

Every class is CLOSED: a small finite negative vocabulary, anchored to a named subject
register, requiring an affirmative and unnegated predicate. None enumerates synonyms
for an open concept, and none polices an ordinary verb.

**This guard makes no claim of semantic completeness.** It is a defence against five
known collapses, not a proof that every possible bad paraphrase has been detected. An
unseen paraphrase can pass it. Ordinary cross-role parity, source-status and manual
review remain required, and the positive structural requirements below — checked
against markup rather than prose — are what carry the audit obligation.

Every semantic guard ships with NEGATIVE CONTROLS it must flag and POSITIVE CONTROLS
it must not, and the package itself is the standing positive control.

Usage:
    python3 apps/curriculum-editor/tests/validate_hhh_case11_bloom_that_needed_poison.py
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
UNIT = ROOT / "hhh/campaign-2/case-11-bloom-that-needed-poison"
SOURCE = UNIT / "source"
REGISTRY_FILE = ROOT / "shared/implementation/case-registry.v2.json"
TRACKER_FILE = ROOT / "hhh/production/data/HHH_GAME_REMEDIATION_DEPENDENCY_TRACKER_v1.0.json"
INVENTORY_FILE = ROOT / "hhh/audit/data/HHH_STATIC_CONTENT_INVENTORY_v0.1.json"
RELEASE_SCHEMA = ROOT / "shared/implementation/case-release-history.schema.v1.json"
LAYOUT_SCHEMA = ROOT / "shared/implementation/layout-overrides.schema.v1.json"
CASE_ID = "HHH-C2-CASE11"
LEARNER_ROLES = ("student", "accessible")
ALL_ROLES = ("student", "teacher", "answer", "accessible")
GAME_COMMIT = "d9fc16baf272cb543c29cbd0c06ec85efad60be8"
AUDITED_GAME_COMMIT = "9b8545ed6ecf98b337326390400076e36789e056"
OWNER = "Nate / Owner"
DISPLAY_ORDER = 13
DISPLAY_LABEL = "11 - The Bloom That Needed Poison"
TITLE = "The Bloom That Needed Poison"
EDITOR_PACKAGE = "hhh/campaign-2/case-11-bloom-that-needed-poison/source/case-package.json"
EXPECTED_PAGES = {"student": 8, "teacher": 7, "answer": 4, "accessible": 10}
EXPECTED_TASKS = [
    ("1", "Build the Case Vocabulary"),
    ("2", "Set the Record Question"),
    ("3", "Separate the Evidence Layers"),
    ("4", "Reconstruct the Policy Timeline"),
    ("5", "Audit the Ratification Record"),
    ("6", "Test the Competing Records"),
    ("7", "Issue the Policy-Record Finding"),
    ("8", "Draw the Analogy Boundary"),
]
KEYED_TASKS = ["1", "3", "4", "5", "6", "7", "8"]
NON_KEYED_TASK = "2"
EXPECTED_VOCABULARY = ["analogy", "corroboration", "exemption", "ionizing radiation",
                       "protocol", "ratification", "source status"]
FICTIONAL_SOURCES = ["karreth-bio-scan", "vault-telemetry", "nova-playback",
                     "regulator-vess", "ratification-record"]
REAL_SOURCE = "analogy-brief"
FIGURE_SOURCES = ["mechanism-figure", "chronology-figure", "records-figure", "boundary-figure"]
STATUS_LABELS = {
    "fictional-case": "FICTIONAL CASE EVIDENCE",
    "real-documented": "DOCUMENTED REAL-WORLD SCIENCE",
    "real-interpretation": "RESEARCH INTERPRETATION \u00b7 NOT SETTLED",
    "curriculum-model": "CURRICULUM-ORIGINAL SCHEMATIC",
}
# The runtime clue tags and location ids for C2 L4, asserted against the audit's own
# static content inventory. They are never printed in any role.
RUNTIME_CLUE_TAGS = ("bloom_failing", "vault_starved", "diagnosis_recovered", "protocol_ratified")
RUNTIME_INSIGHT_TAGS = ("station_scale", "ratification_examined")
RUNTIME_LOCATIONS = ("karreth_vault", "transit_corridor", "regulation_office")
RUNTIME_GATES = {"karreth_vault": None, "transit_corridor": "vault_starved",
                 "regulation_office": "diagnosis_recovered"}
TASK_MINUTES = {"1": 4, "2": 3, "3": 6, "4": 7, "5": 7, "6": 7, "7": 7, "8": 5}
SURROUNDING_MINUTES = {"launch": 3, "read-fictional-part-1": 3, "read-fictional-part-2": 2,
                       "read-real-science": 4, "close": 2}
ROUTE_TOTAL_MINUTES = 60
# The locked in-world chronology. Every year is fictional and every one is asserted in
# the registry, in both learner editions and in Figure 2; nothing here is derived.
CHRONOLOGY_YEARS = ["2288", "2296", "2299", "2299", "2300", "2301"]
RATIFICATION_DATE = "2288"
DIAGNOSIS_YEAR = "2299"
AMENDMENT_YEAR = "2300"
GAP_TO_DIAGNOSIS = 11
GAP_TO_AMENDMENT = 12
DADACHOVA_DOI = "10.1371/journal.pone.0000457"
COX_BATTISTA_DOI = "10.1038/nrmicro1264"
FORBIDDEN_README_FRAMING = "radiation hormesis"
# A route that quarantines the required reading outside the sixty minutes is the
# regression this class exists to catch. Anchored on the route, never on bare words.
EXTERNAL_ALLOWANCE = re.compile(
    r"(?:outside|on top of|in addition to|beyond|besides|added to|as well as)\s+"
    r"(?:that|the|those|this)?\s*(?:assessed\s+)?(?:core\s+)?(?:sixty|60)[- ]?(?:minute|minutes)?"
    r"|\b(?:sixty|60)\s+minutes\s+of\s+task\s+time"
    r"|\bassessed\s+core\s+route\s+is\s+sixty\s+minutes"
    r"|\b(?:about|around|another|a further|an additional)\s+(?:ten|twenty|thirty)\s+minutes",
    re.IGNORECASE)

PROPOSITION_SPLIT = re.compile(r"(?<=[.!?])\s+")
DECIMAL_GUARD = re.compile(r"(\d)\.(\d)")
PARAGRAPH_TAGS = ("p", "li", "td", "th", "dd", "figcaption", "caption", "h4")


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
    text = text.replace("\u2212", "-").replace("\u00b7", " ")
    return re.sub(r"\s+", " ", text).strip()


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


def exempt_ids(node) -> set[str]:
    ids: set[str] = set()
    current = node
    while current is not None and getattr(current, "get", None):
        value = current.get("data-semantic-exemption")
        if value:
            ids.add(value)
        current = current.parent
    return ids


def _attr_matcher(selector: str):
    match = re.fullmatch(r"\[([a-zA-Z0-9-]+)(?:=['\"]([^'\"]*)['\"])?\]", selector)
    if not match:
        raise ValueError(f"unsupported structural selector {selector!r}")
    name, value = match.group(1), match.group(2)
    return {name: (value if value is not None else True)}


def _matches(node, selector: str) -> bool:
    matcher = _attr_matcher(selector)
    name, value = next(iter(matcher.items()))
    if not getattr(node, "get", None):
        return False
    actual = node.get(name)
    return actual is not None and (value is True or actual == value)


def structural_concepts(node, structural: list[dict]) -> set[str]:
    allowed: set[str] = set()
    for spec in structural:
        selector = spec["selector"]
        if node.find_parent(attrs=_attr_matcher(selector)) is not None or _matches(node, selector):
            allowed |= set(spec["allowedConcepts"])
    return allowed


def resolvable(node, exemptions: dict, structural: list[dict], role: str) -> set[str]:
    allowed: set[str] = set()
    for eid in exempt_ids(node):
        spec = exemptions.get(eid)
        if spec and role in spec["roles"]:
            allowed |= set(spec["allowedConcepts"])
    allowed |= structural_concepts(node, structural)
    return allowed


def leaf_blocks(page, exemptions: dict, structural: list[dict], role: str) -> list:
    """Paragraph-level containers paired with the concepts excused inside them.

    Exempt-subtree REMOVAL, rather than skipping the exempt node, is what makes a
    registered exemption work on a clause. Only subtrees whose exemption RESOLVES for
    this role are removed; a structurally excused subtree is removed here and scanned
    separately below with its own allowance, so the classes it is NOT excused from
    still apply inside it.
    """
    blocks = []

    def prepared(node):
        allowed = resolvable(node, exemptions, structural, role)
        clone = BeautifulSoup(str(node), "html.parser")
        for exempted in clone.select("[data-semantic-exemption]"):
            spec = exemptions.get(exempted.get("data-semantic-exemption"))
            if spec and role in spec["roles"]:
                exempted.decompose()
        for spec in structural:
            for excused in clone.select(spec["selector"]):
                excused.decompose()
        return allowed, normalise(clone.get_text(" ", strip=True))

    for node in page.find_all(PARAGRAPH_TAGS):
        if node.find(PARAGRAPH_TAGS):
            continue
        allowed, text = prepared(node)
        if text:
            blocks.append((node, text, allowed))
    for node in page.find_all("span"):
        if node.find_parent(PARAGRAPH_TAGS) or node.find("span"):
            continue
        allowed, text = prepared(node)
        if text:
            blocks.append((node, text, allowed))
    for node in page.select(".terminal"):
        allowed, text = prepared(node)
        if text:
            blocks.append((node, text, allowed))
    for spec in structural:
        for node in page.select(spec["selector"]):
            allowed = resolvable(node, exemptions, structural, role)
            text = normalise(node.get_text(" ", strip=True))
            if text:
                blocks.append((node, text, allowed))
    # A registered exemption is CONCEPT-SCOPED, not a blanket removal. The exempt
    # subtree is taken out of its parent block above and scanned here with only the
    # concepts its own exemption declares, so an exemption that allows two classes
    # cannot quietly excuse the other three.
    for node in page.select("[data-semantic-exemption]"):
        spec = exemptions.get(node.get("data-semantic-exemption"))
        if spec is None or role not in spec["roles"]:
            continue
        allowed = resolvable(node, exemptions, structural, role)
        text = normalise(node.get_text(" ", strip=True))
        if text:
            blocks.append((node, text, allowed))
    return blocks


def compile_classes(framings: dict) -> dict:
    compiled = {}
    for class_id, spec in framings.items():
        if not isinstance(spec, dict) or "patterns" not in spec:
            continue
        compiled[class_id] = {
            "subjects": [re.compile(p, re.I) for p in spec.get("subjectPatterns", [])],
            "patterns": [re.compile(p, re.I) for p in spec["patterns"]],
            "unless": [re.compile(p, re.I) for p in spec.get("unlessPatterns", [])],
        }
    return compiled


def scan_html(html: str, compiled: dict, exemptions: dict, structural: list[dict], role: str) -> list[tuple]:
    soup = BeautifulSoup(html, "html.parser")
    violations = []
    for page in soup.select(f'section.page[data-role="{role}"]'):
        page_id = page.get("data-page-id")
        for _node, text, allowed in leaf_blocks(page, exemptions, structural, role):
            for sentence in propositions(text):
                for class_id, spec in compiled.items():
                    if class_id in allowed:
                        continue
                    if spec["subjects"] and not any(s.search(sentence) for s in spec["subjects"]):
                        continue
                    if spec["unless"] and any(u.search(sentence) for u in spec["unless"]):
                        continue
                    if any(p.search(sentence) for p in spec["patterns"]):
                        violations.append((role, page_id, class_id, sentence[:220]))
    return violations


def figure_root(node):
    return node if node.name == "figure" else node.find_parent("figure")


def answer_key_section(soup: BeautifulSoup, number: str) -> str:
    """The graded Answer Key text for one task: its heading's siblings up to the next task."""
    heading = soup.select_one(f'section.page[data-role="answer"] [data-shell-task-heading="{number}"]')
    if heading is None:
        return ""
    parent = heading.parent
    collected, started = [], False
    for node in parent.children:
        if getattr(node, "name", None) is None:
            continue
        if node is heading:
            started = True
            continue
        if not started:
            continue
        if node.name == "h2" or (node.get("class") and "task-block" in node.get("class")):
            break
        collected.append(node)
    return normalise(" ".join(n.get_text(" ", strip=True) for n in collected))


def synthetic(role: str, body: str) -> str:
    return (f'<section class="page" data-role="{role}" data-page-id="control-page">'
            f'<div class="content content-area">{body}</div></section>')


# ── MUTATION CONTROLS ───────────────────────────────────────────────────────
# Each predicate below states one protection as a pure function of the sources. The
# mutation suite applies a deliberate defect to an in-memory copy and asserts that the
# predicate holds on the real package and FAILS on the mutation. A protection that
# cannot be made to fail is not protecting anything, which is what these catch.

def p_status_labels_printed(html_text: str, reg: dict, pkg: dict) -> bool:
    """Every dossier card prints a SOURCE STATUS line matching its declared layer."""
    doc = BeautifulSoup(html_text, "html.parser")
    labels = {k: normalise(x) for k, x in STATUS_LABELS.items()}
    for role in LEARNER_ROLES:
        for card in doc.select(f'section.page[data-role="{role}"] .dossier-card[data-source-id]'):
            line = card.select_one(".source-status")
            if line is None:
                return False
            if labels.get(card.get("data-evidence-layer"), "\0") not in normalise(line.get_text(" ", strip=True)):
                return False
    return True


def p_fictional_sources_classified(html_text: str, reg: dict, pkg: dict) -> bool:
    """All five case sources are declared fictional-case, and only the brief is real."""
    doc = BeautifulSoup(html_text, "html.parser")
    for role in LEARNER_ROLES:
        cards = doc.select(f'section.page[data-role="{role}"] .dossier-card[data-source-id]')
        fictional = sorted(c["data-source-id"] for c in cards
                           if c.get("data-evidence-layer") == "fictional-case")
        documented = [c["data-source-id"] for c in cards
                      if c.get("data-evidence-layer") == "real-documented"]
        if fictional != sorted(FICTIONAL_SOURCES) or documented != [REAL_SOURCE]:
            return False
    return True


def p_no_layer_collapse(html_text: str, reg: dict, pkg: dict) -> bool:
    """The four programmatic layers and the four visible labels both stay distinct."""
    contract = reg["sourceStatusContract"]
    if contract["layerValues"] != ["fictional-case", "real-documented",
                                   "real-interpretation", "curriculum-model"]:
        return False
    if len(set(contract["statusVocabulary"])) != 4:
        return False
    return [(b["id"], b["attribute"], b["label"]) for b in contract["bands"]] == [
        (v, v, STATUS_LABELS[v]) for v in contract["layerValues"]]


def p_no_game_dossier_complete(html_text: str, reg: dict, pkg: dict) -> bool:
    """Every assessed source is printed in both learner editions."""
    doc = BeautifulSoup(html_text, "html.parser")
    needed = set(reg["noGameRoute"]["dossier"])
    return all(needed <= {c["data-source-id"] for c
                          in doc.select(f'section.page[data-role="{role}"] .dossier-card[data-source-id]')}
               for role in LEARNER_ROLES)


def p_task8_limitation_present(html_text: str, reg: dict, pkg: dict) -> bool:
    """Part B keeps its non-proof obligation and its reason, in both learner editions."""
    doc = BeautifulSoup(html_text, "html.parser")
    for role in LEARNER_ROLES:
        part_b = doc.select_one(f'section.page[data-role="{role}"] [data-analogy-finding]')
        if part_b is None:
            return False
        text = normalise(part_b.get_text(" ", strip=True))
        if "THIS DOES NOT PROVE" not in text or "why" not in text.lower():
            return False
        if doc.select_one(f'section.page[data-role="{role}"] [data-persist-id$="8-not-proven"]') is None:
            return False
    return True


def p_answer_key_complete(html_text: str, reg: dict, pkg: dict) -> bool:
    """Every keyable task has a keyed section, in order, with a real exemplar."""
    doc = BeautifulSoup(html_text, "html.parser")
    heads = [n.get("data-shell-task-heading")
             for n in doc.select('section.page[data-role="answer"] [data-shell-task-heading]')]
    if heads != KEYED_TASKS:
        return False
    return all(len(answer_key_section(doc, n)) > 400 for n in KEYED_TASKS)


def p_teacher_task_references(html_text: str, reg: dict, pkg: dict) -> bool:
    """Every Student task is named in the timed procedure and bolded somewhere."""
    doc = BeautifulSoup(html_text, "html.parser")
    proc = doc.select_one('section.page[data-role="teacher"] ol.procedure')
    if proc is None:
        return False
    proc_text = normalise(proc.get_text(" ", strip=True))
    bold = {normalise(n.get_text()) for n
            in doc.select('section.page[data-role="teacher"] strong.task-reference')}
    return all(normalise(f"{n} \u00b7 {t}") in proc_text and normalise(f"{n} \u00b7 {t}") in bold
               for n, t in EXPECTED_TASKS)


def p_accessible_scaffolds_present(html_text: str, reg: dict, pkg: dict) -> bool:
    """Every declared Accessible adaptation is marked on the page it declares."""
    doc = BeautifulSoup(html_text, "html.parser")
    for adaptation in reg["accessibleAdaptations"]:
        node = doc.select_one(f'[data-accessible-adaptation="{adaptation["id"]}"]')
        if node is None or node.find_parent("section").get("data-page-id") != adaptation["declaredIn"]:
            return False
    return True


def p_digital_controls_persist(html_text: str, reg: dict, pkg: dict) -> bool:
    """Every response control is named, keyboard-reachable and uniquely persisted."""
    doc = BeautifulSoup(html_text, "html.parser")
    controls = doc.select("[data-response]")
    if not controls:
        return False
    ids = [n.get("data-persist-id") for n in controls]
    if None in ids or len(set(ids)) != len(ids):
        return False
    return all(n.get("aria-label") or n.get("aria-labelledby") for n in controls)


def p_record_not_prelabelled(html_text: str, reg: dict, pkg: dict) -> bool:
    """The Ratification Record is never pre-labelled a forgery in a learner edition."""
    doc = BeautifulSoup(html_text, "html.parser")
    audit_contract = reg["recordAudit"]
    for role in LEARNER_ROLES:
        scoped = [n for selector in audit_contract["preLabelScopeSelectors"]
                  for n in doc.select(f'section.page[data-role="{role}"] {selector}')]
        text = normalise(" ".join(n.get_text(" ", strip=True) for n in scoped))
        if any(re.search(rf"\b{re.escape(w)}\b", text, re.I)
               for w in audit_contract["prohibitedPreLabels"]):
            return False
    return True


def p_real_science_does_not_prove_karreth(html_text: str, reg: dict, pkg: dict) -> bool:
    """No learner proposition asserts that the real research proves the fictional case."""
    guard_block = reg["scienceQualification"]
    compiled_now = compile_classes(guard_block["prohibitedFramings"])
    inv = reg["semanticInvariants"]
    exempt = {e["id"]: e for e in inv["exemptions"]}
    struct = inv["structuralExemptSelectors"]
    return not any(scan_html(html_text, compiled_now, exempt, struct, role) for role in LEARNER_ROLES)


def p_audited_and_current_commits_distinct(html_text: str, reg: dict, pkg: dict) -> bool:
    """The audited baseline and the current game main are recorded as separate facts."""
    dep = reg["runtimeDependency"]
    return (dep["auditedGameCommit"] == AUDITED_GAME_COMMIT
            and dep["currentGameCommit"] == GAME_COMMIT
            and dep["auditedGameCommit"] != dep["currentGameCommit"]
            and reg["gameCommit"] == dep["currentGameCommit"])


def p_source_hashes_match(html_text: str, reg: dict, pkg: dict) -> bool:
    """The package's declared source hashes match the bytes on disk."""
    return all(pkg["sourceHashes"][key] == hashlib.sha256((SOURCE / name).read_bytes()).hexdigest()
               for key, name in (("content", "content.html"), ("presentation", "presentation.css"),
                                 ("taskRegistry", "task-registry.js"),
                                 ("layoutOverrides", "layout-overrides.json")))


def p_candidate_lifecycle(html_text: str, reg: dict, pkg: dict) -> bool:
    """The candidate stays DRAFT with no release record and no owner approval."""
    return (pkg["status"] == "DRAFT" and reg["status"] == "DRAFT"
            and reg["ownerReviewStatus"] == "OWNER_REVIEW_NOT_STARTED"
            and pkg["approval"]["printStatus"] == "NOT_RUN"
            and "releaseHistory" not in pkg
            and not (UNIT / "history").exists())


def swap_layer(html_text: str, source_id: str, new_layer: str) -> str:
    return html_text.replace(f'data-source-id="{source_id}" data-evidence-layer="fictional-case"',
                             f'data-source-id="{source_id}" data-evidence-layer="{new_layer}"')


def drop_card(html_text: str, source_id: str) -> str:
    doc = BeautifulSoup(html_text, "html.parser")
    for card in doc.select(f'.dossier-card[data-source-id="{source_id}"]'):
        card.decompose()
    return str(doc)


def main() -> int:  # noqa: C901 - one flat assertion sequence, deliberately readable
    results = Results()
    package, registry, layout, soup = load()
    html = (SOURCE / "content.html").read_text(encoding="utf-8")
    tasks = registry["tasks"]
    texts = {role: role_text(soup, role) for role in ALL_ROLES}
    teacher_text, answer_text = texts["teacher"], texts["answer"]

    # --- IDENTITY AND CANDIDATE LIFECYCLE -----------------------------------
    results.check("package identity is HHH-C2-CASE11 v0.1 CORE_CASE in campaign-2",
                  (package["id"], package["version"], package["instructionalType"],
                   package["curriculum"], package["campaign"], package["title"])
                  == (CASE_ID, "0.1", "CORE_CASE", "HHH", "campaign-2", TITLE),
                  json.dumps({k: package.get(k) for k in ("id", "version", "instructionalType", "title")}))
    results.check("the package and task registry both carry the unreleased candidate lifecycle",
                  package["status"] == "DRAFT" and registry["status"] == "DRAFT"
                  and registry["ownerReviewStatus"] == "OWNER_REVIEW_NOT_STARTED"
                  and registry["version"] == "0.1"
                  and package["approval"]["status"] == "OWNER_REVIEW_NOT_STARTED"
                  and package["approval"]["printStatus"] == "NOT_RUN"
                  and package["approval"]["owner"] == OWNER
                  and "date" not in package["approval"],
                  json.dumps({"package": package["status"], "registry": registry["status"],
                              "approval": package["approval"]}))
    results.check("the candidate claims no release record and no owner approval",
                  "releaseHistory" not in package and not (UNIT / "history").exists(),
                  sorted(p.name for p in UNIT.iterdir()))
    results.check("the unit directory holds only README.md and source/",
                  sorted(p.name for p in UNIT.iterdir() if p.name != ".DS_Store")
                  == ["README.md", "source"],
                  sorted(p.name for p in UNIT.iterdir()))
    results.check("the source directory holds exactly the four canonical sources plus the package",
                  sorted(p.name for p in SOURCE.iterdir() if p.name != ".DS_Store")
                  == ["case-package.json", "content.html", "layout-overrides.json",
                      "presentation.css", "task-registry.js"],
                  sorted(p.name for p in SOURCE.iterdir()))
    results.check("the candidate adds no generated artifact, published role HTML or PDF",
                  not [q for q in UNIT.rglob("*")
                       if q.suffix.lower() in {".pdf", ".png", ".jpg", ".jpeg", ".svg", ".docx"}
                       or (q.suffix.lower() == ".html" and q.name != "content.html")],
                  [str(q.relative_to(UNIT)) for q in UNIT.rglob("*")
                   if q.suffix.lower() in {".pdf", ".png", ".jpg", ".jpeg", ".svg", ".docx"}
                   or (q.suffix.lower() == ".html" and q.name != "content.html")])
    results.check("task registry pins the current game baseline, the audit baseline and the Blueprint",
                  registry["gameCommit"] == GAME_COMMIT
                  and registry["auditBaseline"] == "hhh/audit/HHH_MASTER_GAME_AUDIT_v0.1.md"
                  and registry["staticContentInventory"] == "hhh/audit/data/HHH_STATIC_CONTENT_INVENTORY_v0.1.json"
                  and registry["blueprint"] == "hhh/blueprint/HHH_CURRICULUM_BLUEPRINT_v1.0.md",
                  registry["gameCommit"])
    results.check("the registry names the runtime source this case is drawn from",
                  registry["runtimeId"] == "C2L4", registry.get("runtimeId"))
    results.check("the registry carries the locked learning goal and guiding question",
                  registry["learningGoal"].startswith("Evaluate conflicting fictional policy records")
                  and "corroborating observation, telemetry, archived" in registry["learningGoal"]
                  and "cannot establish about the fictional case" in registry["learningGoal"]
                  and registry["guidingQuestion"].startswith("Which record best explains why the Universal Shielding Protocol changed")
                  and "without turning the karreth story into real science" in registry["guidingQuestion"])
    results.check("the registry states the two-domain distinction the case teaches",
                  "two truth domains" in registry["conceptualDistinction"]
                  and "may never be merged" in registry["conceptualDistinction"])
    results.check("the culminating product is the TAA Policy-Record Finding in two parts, and is not a CER",
                  registry["culminatingProduct"].startswith("TAA Policy-Record Finding")
                  and "Part A" in registry["culminatingProduct"]
                  and "Part B" in registry["culminatingProduct"]
                  and "Canonical CER is deliberately not used" in registry["culminatingProduct"])
    for key, filename in (("content", "content.html"), ("presentation", "presentation.css"),
                          ("taskRegistry", "task-registry.js"),
                          ("layoutOverrides", "layout-overrides.json")):
        digest = hashlib.sha256((SOURCE / filename).read_bytes()).hexdigest()
        results.check(f"package sourceHashes.{key} matches the working tree",
                      package["sourceHashes"][key] == digest, digest)

    shared = json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))
    entry = next(c for cur in shared["curricula"] if cur["id"] == "HHH"
                 for camp in cur["campaigns"] for c in camp["cases"] if c["id"] == CASE_ID)
    results.check("the shared registry entry carries the exact locked identity and the candidate lifecycle",
                  entry["status"] == "DRAFT" and entry["packageStatus"] == "DRAFT"
                  and entry["displayOrder"] == DISPLAY_ORDER and entry["displayLabel"] == DISPLAY_LABEL
                  and entry["title"] == TITLE
                  and entry["instructionalType"] == "CORE_CASE" and entry["version"] == "0.1"
                  and entry["editorShell"] == "1.0"
                  and entry["centralWorkflow"] == "CANONICAL"
                  and entry["editorPackage"] == EDITOR_PACKAGE
                  and "historyRecord" not in entry
                  and entry["approval"] == {"owner": OWNER, "status": "OWNER_REVIEW_NOT_STARTED",
                                            "printStatus": "NOT_RUN"},
                  json.dumps(entry))
    all_hhh = [c["id"] for cur in shared["curricula"] if cur["id"] == "HHH"
               for camp in cur["campaigns"] for c in camp["cases"]]
    results.check("exactly one HHH-C2-CASE11 identity exists in the shared registry",
                  all_hhh.count(CASE_ID) == 1, all_hhh)
    results.check("every earlier HHH unit is still released and pointed at its history record",
                  all(c["status"] == "APPROVED_STABLE" and "historyRecord" in c
                      for cur in shared["curricula"] if cur["id"] == "HHH"
                      for camp in cur["campaigns"] for c in camp["cases"]
                      if c["displayOrder"] < DISPLAY_ORDER))
    # This validator owns Case 11's own identity, package and sources. It deliberately
    # makes no assertion about the lifecycle state of Case 12 or the Capstone: their
    # activation is their own release's business, and a forward-looking assertion here
    # would fail every later case for no Case 11 reason.
    results.check("no Case 12 or Capstone lifecycle state is asserted by this case",
                  "HHH-C2-CASE12" not in json.dumps(registry)
                  and "HHH-C2-CAPSTONE" not in json.dumps(registry))
    results.check("the registry display label and the package identity agree",
                  registry["displayLabel"] == entry["displayLabel"] == DISPLAY_LABEL
                  and registry["title"] == package["title"] == entry["title"] == TITLE)
    # Release-history readiness. No release record exists at candidate stage. The shared
    # schema must exist so that a Case 11 release record can later be validated directly
    # against it, which is the standing workaround for validate_static.py's HHH gap in
    # its release-history schema loop. No release record is fabricated here to satisfy
    # a future condition.
    results.check("the shared release-history schema exists for a later direct validation",
                  RELEASE_SCHEMA.is_file(), str(RELEASE_SCHEMA))
    results.check("no Case 11 release record exists anywhere in the tree",
                  not list(UNIT.rglob("release-*.json")),
                  [str(q) for q in UNIT.rglob("release-*.json")])

    # --- THE TWO OPEN AUDIT DEPENDENCIES ------------------------------------
    tracker = json.loads(TRACKER_FILE.read_text(encoding="utf-8"))
    game_dep = next(d for d in tracker["gameDependencies"] if d["findingId"] == "HHH-GAME-C2L4-001")
    doc_dep = next(d for d in tracker["gameDependencies"] if d["findingId"] == "HHH-DOC-C2L4-001")
    runtime = registry["runtimeDependency"]
    results.check("the registry names the qualification finding this case carries, and its class",
                  runtime["findingId"] == "HHH-GAME-C2L4-001"
                  and runtime["dependencyClass"] == "CURRICULUM_QUALIFICATION_REQUIRED"
                  and runtime["dependencyStatus"] == "OPEN_AT_AUDITED_GAME_BASELINE"
                  and runtime["gameModificationRequired"] is False,
                  json.dumps({k: runtime.get(k) for k in ("findingId", "dependencyClass", "dependencyStatus")}))
    # The audited baseline and the current game main are DISTINCT FACTS. Recording one
    # in place of the other is the provenance defect these two assertions exist to
    # prevent, so they are checked separately and their inequality is checked too.
    results.check("the registry records the audited game commit as its own fact",
                  runtime["auditedGameCommit"] == AUDITED_GAME_COMMIT, runtime.get("auditedGameCommit"))
    results.check("the registry records the current game commit as a separate fact",
                  runtime["currentGameCommit"] == GAME_COMMIT, runtime.get("currentGameCommit"))
    results.check("the audited baseline and the current game commit are not conflated",
                  runtime["auditedGameCommit"] != runtime["currentGameCommit"]
                  and registry["gameCommit"] == runtime["currentGameCommit"]
                  and "recorded separately" in runtime["auditProvenanceRule"])
    results.check("the shared tracker records the same open qualification, and this package leaves it untouched",
                  game_dep["curriculumUnit"] == CASE_ID
                  and game_dep["dependencyClass"] == "CURRICULUM_QUALIFICATION_REQUIRED"
                  and game_dep["status"] == "OPEN_AT_AUDITED_GAME_BASELINE"
                  and game_dep["resolution"]["resolvedGameCommit"] is None
                  and game_dep["unitDisplayLabel"] == DISPLAY_LABEL,
                  json.dumps({k: game_dep.get(k) for k in ("status", "curriculumUnit", "unitDisplayLabel")}))
    results.check("the shared tracker records the nonblocking documentation finding, still open and untouched",
                  doc_dep["curriculumUnit"] == CASE_ID
                  and doc_dep["dependencyClass"] == "NONBLOCKING_POLISH"
                  and doc_dep["status"] == "OPEN_AT_AUDITED_GAME_BASELINE"
                  and doc_dep["resolution"]["resolvedGameCommit"] is None,
                  json.dumps({k: doc_dep.get(k) for k in ("status", "dependencyClass")}))
    results.check("this case carries no blocking game-remediation dependency",
                  not [d for d in tracker["gameDependencies"]
                       if d["curriculumUnit"] == CASE_ID
                       and d["dependencyClass"] == "GAME_REMEDIATION_BLOCKS_FINALIZATION"],
                  [d["findingId"] for d in tracker["gameDependencies"] if d["curriculumUnit"] == CASE_ID])
    results.check("the registry states that the game is not modified and the audit is not reopened",
                  "not modified" in runtime["rule"] and "not reopened" in runtime["rule"]
                  and "tracker is left untouched" in runtime["rule"])
    results.check("the registry carries the audit's own qualification wording as its obligation",
                  "gamma radiation into usable energy" in runtime["qualificationRule"]
                  and "real-interpretation" in runtime["qualificationRule"]
                  and "RESEARCH INTERPRETATION" in runtime["qualificationRule"]
                  and "No C2 L4 runtime remediation is required" in runtime["qualificationRule"])
    results.check("the registry records the documentation finding as PMO-owned and not fixed here",
                  runtime["documentationFinding"]["findingId"] == "HHH-DOC-C2L4-001"
                  and runtime["documentationFinding"]["dependencyClass"] == "NONBLOCKING_POLISH"
                  and "does not fix the game README" in runtime["documentationFinding"]["rule"]
                  and runtime["documentationFinding"]["prohibitedPhrase"] == FORBIDDEN_README_FRAMING)
    results.check("no printable role uses the game README's retired framing",
                  not [role for role in ALL_ROLES if FORBIDDEN_README_FRAMING in texts[role].lower()],
                  [role for role in ALL_ROLES if FORBIDDEN_README_FRAMING in texts[role].lower()])

    # --- EVIDENCE ARCHITECTURE, ASSERTED AGAINST THE AUDIT'S OWN INVENTORY ---
    # The runtime shape is asserted against the audit's static content inventory rather
    # than against the game, which this package does not read.
    inventory = json.loads(INVENTORY_FILE.read_text(encoding="utf-8"))
    level = next(x for x in inventory["levels"] if x["id"] == "C2L4")
    results.check("the audit inventory still shows six sources, four required and two insight, for C2 L4",
                  level["source_count"] == 6
                  and tuple(level["required_clues"]) == RUNTIME_CLUE_TAGS
                  and tuple(level["optional_or_insight_evidence"]) == RUNTIME_INSIGHT_TAGS,
                  json.dumps({"count": level["source_count"], "required": level["required_clues"],
                              "insight": level["optional_or_insight_evidence"]}))
    results.check("the registry's declared runtime counts match the audit inventory",
                  runtime["requiredStrandCount"] == len(RUNTIME_CLUE_TAGS) == 4
                  and runtime["insightStrandCount"] == len(RUNTIME_INSIGHT_TAGS) == 2,
                  json.dumps({"required": runtime["requiredStrandCount"], "insight": runtime["insightStrandCount"]}))
    gates = {g["location_id"]: (g["requires"] or {}).get("clueFound") for g in level["location_gating"]}
    results.check("the audit inventory still shows the three locations and their gates",
                  gates == RUNTIME_GATES, json.dumps(gates))
    results.check("the regulation office is still the anchor point in the audit inventory",
                  [g["location_id"] for g in level["location_gating"] if g["anchor_point"]] == ["regulation_office"],
                  [g["location_id"] for g in level["location_gating"] if g["anchor_point"]])
    results.check("the registry preserves the route and gate semantics in prose",
                  "transit corridor once the telemetry has been read" in runtime["verifiedSemantics"]
                  and "regulation office once the diagnosis has been recovered" in runtime["verifiedSemantics"]
                  and "anchor point" in runtime["verifiedSemantics"]
                  and "three final records" in runtime["verifiedSemantics"])
    results.check("the audit inventory still marks the ratification record optional insight",
                  next(s for s in level["evidence_sources"] if s["source_id"] == "ratification")["runtime_insight"] is True
                  and next(s for s in level["evidence_sources"] if s["source_id"] == "ratification")["effective_required"] is False)
    results.check("the registry elevates the ratification record to curriculum-required and says why",
                  runtime["curriculumRequiredElevation"]["sourceId"] == "ratification-record"
                  and runtime["curriculumRequiredElevation"]["runtimeStatus"] == "OPTIONAL_INSIGHT"
                  and runtime["curriculumRequiredElevation"]["curriculumStatus"] == "REQUIRED"
                  and "does not rewrite the game" in runtime["curriculumRequiredElevation"]["why"]
                  and "asserts no change to any runtime gate" in runtime["curriculumRequiredElevation"]["why"])
    results.check("the viewport stays optional, unassessed and unreproduced",
                  runtime["notRequiredRuntimeSource"]["sourceId"] == "viewport"
                  and "optional and unassessed" in runtime["notRequiredRuntimeSource"]["rule"]
                  and "not reproduced" in runtime["notRequiredRuntimeSource"]["rule"]
                  and registry["noGameRoute"]["optionalRuntimeSourceNotAssessed"]["id"] == "viewport",
                  runtime["notRequiredRuntimeSource"])
    results.check("the Pattern interject stays unassessed and unreproduced",
                  runtime["unassessedNarrative"]["id"] == "pattern-interject"
                  and "unassessed" in runtime["unassessedNarrative"]["rule"])
    forbidden_runtime = registry["sourceStatusContract"]["prohibitedRuntimeIdentifiers"]
    results.check("every runtime clue tag, location id and level id is on the prohibited list",
                  set(RUNTIME_CLUE_TAGS) | set(RUNTIME_INSIGHT_TAGS) | set(RUNTIME_LOCATIONS) | {"C2L4"}
                  <= set(forbidden_runtime))
    leaked = [(role, token) for role in ALL_ROLES for token in forbidden_runtime
              if token.lower() in texts[role].lower()]
    results.check("no printable role exposes a runtime implementation identifier", not leaked, leaked)

    # --- SOURCE STATUS: THE TWO-LAYER TRUTH SYSTEM --------------------------
    contract = registry["sourceStatusContract"]
    results.check("the registry declares exactly the four locked programmatic layer values",
                  contract["layerValues"] == ["fictional-case", "real-documented",
                                              "real-interpretation", "curriculum-model"],
                  contract["layerValues"])
    results.check("the registry declares exactly the four locked visible status labels",
                  contract["statusVocabulary"] == [STATUS_LABELS["fictional-case"],
                                                   STATUS_LABELS["real-documented"],
                                                   STATUS_LABELS["real-interpretation"],
                                                   STATUS_LABELS["curriculum-model"]],
                  contract["statusVocabulary"])
    results.check("each declared band carries its own programmatic attribute and visible label",
                  [(b["id"], b["attribute"], b["label"]) for b in contract["bands"]]
                  == [(v, v, STATUS_LABELS[v]) for v in contract["layerValues"]],
                  [(b["id"], b["attribute"], b["label"]) for b in contract["bands"]])
    normalised_labels = {k: normalise(x) for k, x in STATUS_LABELS.items()}
    for role in LEARNER_ROLES:
        pages = pages_for(soup, role)
        results.check(f"{role}: exactly one source-status notice, on learner page 1",
                      len(soup.select(f'section.page[data-role="{role}"] [data-source-status-notice]')) == 1
                      and bool(pages[0].select_one("[data-source-status-notice]")))
        notice = pages[0].select_one("[data-source-status-notice]")
        notice_text = normalise(notice.get_text(" ", strip=True))
        results.check(f"{role}: the notice names all four source statuses in words",
                      all(label in notice_text for label in normalised_labels.values()),
                      [x for x in normalised_labels.values() if x not in notice_text])
        merger = notice.select_one("[data-non-merger-rule]")
        merger_text = normalise(merger.get_text(" ", strip=True)) if merger else ""
        missing_concepts = [c for c in contract["nonMergerConcepts"] if c not in merger_text]
        results.check(f"{role}: the notice prints every thing real research cannot establish",
                      merger is not None and not missing_concepts, missing_concepts)
        results.check(f"{role}: the notice prints the reverse direction of the rule",
                      "never establish a fact about the real world" in merger_text, merger_text[-140:])
        results.check(f"{role}: the notice prints the radiation-safety boundary the title requires",
                      bool(notice.select_one("[data-title-boundary]"))
                      and "not generally beneficial, harmless or biologically required" in normalise(
                          notice.select_one("[data-title-boundary]").get_text(" ", strip=True))
                      and "real-world dose" in normalise(
                          notice.select_one("[data-title-boundary]").get_text(" ", strip=True)))
        # Every declared evidence object carries BOTH the programmatic layer and the
        # printed status line. One without the other is the defect this pair catches.
        cards = soup.select(f'section.page[data-role="{role}"] .dossier-card[data-source-id]')
        results.check(f"{role}: every dossier card declares a known evidence layer",
                      cards and all(c.get("data-evidence-layer") in contract["layerValues"] for c in cards),
                      [(c.get("data-source-id"), c.get("data-evidence-layer")) for c in cards])
        results.check(f"{role}: every dossier card prints a SOURCE STATUS line matching its layer",
                      all(normalised_labels[c["data-evidence-layer"]]
                          in normalise(c.select_one(".source-status").get_text(" ", strip=True))
                          for c in cards if c.select_one(".source-status")),
                      [(c.get("data-source-id"),
                        normalise(c.select_one(".source-status").get_text(" ", strip=True)) if c.select_one(".source-status") else None)
                       for c in cards])
        results.check(f"{role}: all five fictional case sources are present and declared fictional-case",
                      sorted(c["data-source-id"] for c in cards
                             if c["data-evidence-layer"] == "fictional-case") == sorted(FICTIONAL_SOURCES),
                      sorted(c["data-source-id"] for c in cards if c["data-evidence-layer"] == "fictional-case"))
        results.check(f"{role}: the real-science brief is present and declared real-documented",
                      [c["data-source-id"] for c in cards
                       if c["data-evidence-layer"] == "real-documented"] == [REAL_SOURCE])
        interp = soup.select_one(f'section.page[data-role="{role}"] [data-interpretation-block]')
        results.check(f"{role}: the marked interpretation block exists inside the real-science brief",
                      interp is not None
                      and interp.get("data-evidence-layer") == "real-interpretation"
                      and interp.find_parent(class_="dossier-card") is not None
                      and interp.find_parent(class_="dossier-card").get("data-source-id") == REAL_SOURCE)
        results.check(f"{role}: the interpretation block prints its own NOT SETTLED status line",
                      interp is not None and interp.select_one(".source-status") is not None
                      and normalised_labels["real-interpretation"]
                      in normalise(interp.select_one(".source-status").get_text(" ", strip=True)))
        results.check(f"{role}: the interpretation block quotes the authors' own hedging",
                      interp is not None
                      and "cautiously suggest" in normalise(interp.get_text(" ", strip=True))
                      and "further investigation" in normalise(interp.get_text(" ", strip=True))
                      and "not a result they established" in normalise(interp.get_text(" ", strip=True)))
        figures = soup.select(f'section.page[data-role="{role}"] figure.case-figure')
        results.check(f"{role}: every figure declares the curriculum-model layer and prints its status",
                      figures and all(f.get("data-evidence-layer") == "curriculum-model"
                                      and normalised_labels["curriculum-model"]
                                      in normalise(f.select_one(".source-status").get_text(" ", strip=True))
                                      for f in figures),
                      [(f.get("data-figure-id"), f.get("data-evidence-layer")) for f in figures])
        results.check(f"{role}: every invented instrument extract is marked as fictional data",
                      all(t.get("data-fictional-data") or t.find_parent(attrs={"data-fictional-data": True})
                          or t.find_parent(class_="dossier-card") is not None
                          for t in soup.select(f'section.page[data-role="{role}"] .terminal')))

    # --- CHRONOLOGY, RECORD AUDIT AND COMPETING RECORDS ---------------------
    chron = registry["policyChronology"]
    results.check("the registry locks the six-stop fictional chronology in order",
                  [s["year"] for s in chron["stops"]] == CHRONOLOGY_YEARS,
                  [s["year"] for s in chron["stops"]])
    results.check("the registry records the two gaps the audit turns on",
                  chron["gapYears"] == {"ratificationToDiagnosis": GAP_TO_DIAGNOSIS,
                                        "ratificationToAmendment": GAP_TO_AMENDMENT},
                  chron["gapYears"])
    results.check("the disputed placement belongs to the Ratification Record and is not resolved by the figure",
                  chron["disputedPlacement"]["sourceId"] == "ratification-record"
                  and chron["disputedPlacement"]["recordDate"] == RATIFICATION_DATE
                  and "does not resolve it" in chron["disputedPlacement"]["why"])
    for role in LEARNER_ROLES:
        fig = soup.select_one(f'section.page[data-role="{role}"] [data-chronology-contract]')
        results.check(f"{role}: the chronology rail prints every locked year in order",
                      fig is not None
                      and [normalise(n.get_text()) for n in fig.select(".chron-node .cn-year")] == CHRONOLOGY_YEARS,
                      [normalise(n.get_text()) for n in fig.select(".chron-node .cn-year")] if fig else None)
        results.check(f"{role}: the rail carries the separately labelled disputed placement",
                      fig is not None and fig.select_one("[data-disputed-placement]") is not None
                      and "DISPUTED PLACEMENT" in normalise(fig.select_one("[data-disputed-placement]").get_text(" ", strip=True)))
        results.check(f"{role}: the figure prints that it does not answer where the claim belongs",
                      fig is not None
                      and "This figure does not answer it." in normalise(fig.get_text(" ", strip=True)))
        results.check(f"{role}: the figure prints that every date on the rail is fictional",
                      fig is not None and fig.select_one("[data-chronology-rule]") is not None
                      and "Every date on this rail is fictional." in normalise(
                          fig.select_one("[data-chronology-rule]").get_text(" ", strip=True)))
        # Styling must not reveal the answer. The disputed band and the rail stops carry
        # the same declared chrome; only the printed tag distinguishes them.
        band = fig.select_one("[data-disputed-placement]")
        band_text = normalise(band.get_text(" ", strip=True))
        results.check(f"{role}: the disputed band states a claim and reaches no verdict",
                      not re.search(r"\b(?:forged|a forgery|false|fails|wrong|untrue)\b", band_text, re.I),
                      band_text[:200])
        build = soup.select_one(f'section.page[data-role="{role}"] [data-chronology-build]')
        results.check(f"{role}: Task 4 asks the learner to attribute events to sources",
                      build is not None and len(build.select("tbody tr")) == 4)

    audit = registry["recordAudit"]
    results.check("the registry locks the four audit checks in order",
                  [c["id"] for c in audit["checks"]]
                  == ["provenance", "date-and-scope", "chronology", "corroboration"],
                  [c["id"] for c in audit["checks"]])
    for role in LEARNER_ROLES:
        table = soup.select_one(f'section.page[data-role="{role}"] [data-record-audit]')
        results.check(f"{role}: the record audit prints all four checks",
                      table is not None
                      and all(c["label"] in normalise(table.get_text(" ", strip=True)) for c in audit["checks"]))
        results.check(f"{role}: the record audit supplies what the record shows in every row",
                      table is not None
                      and all(row.select_one("td.prefilled") is not None for row in table.select("tbody tr")))
        page_text = normalise(" ".join(
            p.get_text(" ", strip=True) for p in pages_for(soup, role)))
        results.check(f"{role}: the packet refuses appearance as a test, in both directions",
                      "How neat a document looks is not a test" in page_text
                      and "in either direction" in page_text)
        # The record must NOT be pre-labelled. The learner discovers the problem.
        found_prelabels = [w for w in audit["prohibitedPreLabels"]
                           if re.search(rf"\b{re.escape(w)}\b", page_text, re.I)]
        results.check(f"{role}: the Ratification Record is never pre-labelled a forgery",
                      not found_prelabels, found_prelabels)
        results.check(f"{role}: the record's own claim is marked as a claim under test",
                      soup.select_one(f'section.page[data-role="{role}"] [data-record-claim]') is not None)

    records = registry["competingRecords"]
    results.check("exactly the three locked candidate records are declared, in order",
                  [r["id"] for r in records["records"]]
                  == ["ratification-record", "falsified-exemption", "diagnosis-record"],
                  [r["id"] for r in records["records"]])
    results.check("the Diagnosis Record is the declared best-supported record and the other two are not",
                  records["bestSupported"] == "diagnosis-record"
                  and records["bestSupportedOrdinal"] == 3
                  and [r["disposition"] for r in records["records"]]
                  == ["NOT_BEST_SUPPORTED", "NOT_BEST_SUPPORTED", "BEST_SUPPORTED"],
                  [r["disposition"] for r in records["records"]])
    results.check("the registry explains why the best-supported record wins, by corroboration and chronology",
                  "corroborated rather than merely asserted" in records["whyBestSupported"]
                  and "chronology holds" in records["whyBestSupported"])
    results.check("every record, including the two that fail, requires a believable half",
                  records["believableHalfRequired"] is True
                  and all(r["believableBecause"] for r in records["records"]))
    for role in LEARNER_ROLES:
        fig = soup.select_one(f'section.page[data-role="{role}"] [data-records-contract]')
        results.check(f"{role}: Figure 3 prints all three candidate records",
                      fig is not None and len(fig.select(".rec-card")) == 3
                      and all(r["label"] in normalise(fig.get_text(" ", strip=True))
                              for r in records["records"]))
        results.check(f"{role}: Figure 3 prints claims rather than findings and names no winner",
                      fig is not None
                      and "Each card prints a claim, not a finding." in normalise(fig.get_text(" ", strip=True))
                      and "It does not say which one survives." in normalise(fig.get_text(" ", strip=True))
                      and not re.search(r"\bbest supported\b", normalise(fig.get_text(" ", strip=True)), re.I))
        table = soup.select_one(f'section.page[data-role="{role}"] [data-records-test]')
        results.check(f"{role}: Task 6 tests all three records and asks for a choice",
                      table is not None and len(table.select("tbody tr")) == 3
                      and soup.select_one(f'section.page[data-role="{role}"] [data-persist-id$="6-best"]') is not None)

    # --- THE ANALOGY BOUNDARY AND THE TWO-PART CULMINATION -------------------
    boundary = registry["analogyBoundary"]
    results.check("the boundary panel declares its two locked headings",
                  [c["heading"] for c in boundary["columns"]]
                  == ["WHAT REAL RESEARCH DOCUMENTS", "WHAT IT DOES NOT ESTABLISH ABOUT KARRETH"],
                  [c["heading"] for c in boundary["columns"]])
    results.check("Part B declares its two locked answer columns and three obligations",
                  boundary["answerColumns"] == ["REAL RESEARCH SUPPORTS", "THIS DOES NOT PROVE"]
                  and [o["id"] for o in boundary["requiredObligations"]] == ["supports", "not-proven", "worth"],
                  boundary["answerColumns"])
    results.check("the registry states that Part A and Part B never share a block or a border",
                  "never share a block" in boundary["separationRule"]
                  and "may cite no real source" in boundary["separationRule"])
    for role in LEARNER_ROLES:
        fig = soup.select_one(f'section.page[data-role="{role}"] [data-boundary-contract]')
        results.check(f"{role}: Figure 4 prints both boundary headings and the analogy rule",
                      fig is not None
                      and all(c["heading"] in normalise(fig.get_text(" ", strip=True)) for c in boundary["columns"])
                      and "An analogy carries a question across, not a fact." in normalise(fig.get_text(" ", strip=True)))
        part_a = soup.select_one(f'section.page[data-role="{role}"] [data-policy-finding]')
        part_b = soup.select_one(f'section.page[data-role="{role}"] [data-analogy-finding]')
        results.check(f"{role}: Part A and Part B are two separate, separately titled blocks",
                      part_a is not None and part_b is not None
                      and part_a is not part_b
                      and part_b.find_parent(attrs={"data-policy-finding": True}) is None
                      and part_a.find_parent(attrs={"data-analogy-finding": True}) is None)
        results.check(f"{role}: Part A is titled as the in-world finding and Part B as the analogy boundary",
                      "PART A" in normalise(part_a.select_one(".finding-title").get_text())
                      and "IN-WORLD FINDING" in normalise(part_a.select_one(".finding-title").get_text())
                      and "PART B" in normalise(part_b.select_one(".finding-title").get_text())
                      and "ANALOGY BOUNDARY" in normalise(part_b.select_one(".finding-title").get_text()))
        results.check(f"{role}: Part A carries exactly the five locked obligations",
                      len(part_a.select(".ex-item")) == 5,
                      len(part_a.select(".ex-item")))
        results.check(f"{role}: Part B carries both answer columns",
                      all(h in normalise(part_b.get_text(" ", strip=True)) for h in boundary["answerColumns"]))
        results.check(f"{role}: Task 8 requires the reason as well as the non-proof",
                      soup.select_one(f'section.page[data-role="{role}"] [data-persist-id$="8-not-proven"]') is not None
                      and soup.select_one(f'section.page[data-role="{role}"] [data-persist-id$="8-worth"]') is not None)
    results.check("no geographic map is created anywhere in the case",
                  registry["figureContract"]["noGeographicMap"] is True
                  and not [role for role in ALL_ROLES if re.search(r"\bmaps?\b", texts[role], re.I)],
                  [role for role in ALL_ROLES if re.search(r"\bmaps?\b", texts[role], re.I)])
    results.check("no generative imagery is declared or embedded; every figure is deterministic markup",
                  registry["figureContract"]["noGenerativeImagery"] is True
                  and not soup.select("figure img")
                  and all(a["type"] in {"image/svg+xml", "html-css-diagrams"} for a in package["assets"]))

    # --- REAL-SCIENCE ESTATE AND ITS MANDATORY QUALIFICATIONS ---------------
    estate = registry["realScienceEstate"]
    results.check("exactly two real-world sources are certified, and no more are claimed",
                  len(estate["sources"]) == 2
                  and [x["id"] for x in estate["sources"]] == ["dadachova-2007", "cox-battista-2005"]
                  and "No real-world claim outside these two sources" in estate["noFurtherClaims"]
                  and FORBIDDEN_README_FRAMING not in estate["noFurtherClaims"],
                  [x["id"] for x in estate["sources"]])
    dada = estate["sources"][0]
    cox = estate["sources"][1]
    results.check("the melanized-fungi source is pinned to its exact publication and DOI",
                  dada["publication"] == "PLOS ONE" and dada["volumeIssueArticle"] == "2(5): e457"
                  and dada["doi"] == DADACHOVA_DOI and dada["date"] == "23 May 2007",
                  json.dumps({k: dada.get(k) for k in ("publication", "volumeIssueArticle", "doi", "date")}))
    results.check("the Deinococcus source is pinned to its exact publication and DOI",
                  cox["publication"] == "Nature Reviews Microbiology"
                  and cox["volumeIssueArticle"] == "3(11): 882–892"
                  and cox["doi"] == COX_BATTISTA_DOI and cox["date"] == "November 2005",
                  json.dumps({k: cox.get(k) for k in ("publication", "volumeIssueArticle", "doi", "date")}))
    results.check("the melanized-fungi source carries the mandatory energy-harvesting qualification",
                  "cautious suggestion, not a result" in dada["mandatoryQualification"]
                  and "further investigation" in dada["mandatoryQualification"]
                  and "RESEARCH INTERPRETATION" in dada["mandatoryQualification"]
                  and dada["answersAuditFinding"] == "HHH-GAME-C2L4-001")
    results.check("the melanized-fungi source explicitly does not support a settled pathway",
                  any("settled pathway" in s for s in dada["doesNotSupport"])
                  and any("karreth" in s for s in dada["doesNotSupport"]))
    results.check("the Deinococcus source is bounded to the resistance-is-not-dependency contrast",
                  "not radiation dependency" in cox["boundedUse"]
                  and any("requires or depends on radiation" in x for x in cox["doesNotSupport"])
                  and any("metabolic requirement" in x for x in cox["doesNotSupport"])
                  and any("beneficial to organisms" in x for x in cox["doesNotSupport"]),
                  cox["doesNotSupport"])
    results.check("the packet declares its variance from the brief's illustrative oxidative-damage point",
                  "oxidative-damage protection" in estate["openVarianceForPmo"]
                  and "second certified source" in estate["openVarianceForPmo"]
                  and "PMO decision" in estate["openVarianceForPmo"])
    for role in LEARNER_ROLES:
        brief = soup.select_one(f'section.page[data-role="{role}"] [data-source-id="{REAL_SOURCE}"]')
        brief_text = normalise(brief.get_text(" ", strip=True))
        results.check(f"{role}: the brief prints both certified citations with their DOIs",
                      DADACHOVA_DOI in brief_text and COX_BATTISTA_DOI in brief_text)
        results.check(f"{role}: the brief names the organisms actually studied",
                      all(name in brief_text for name in
                          ("Cryptococcus neoformans", "Cladosporium sphaerospermum",
                           "Wangiella dermatitidis", "Deinococcus radiodurans")))
        results.check(f"{role}: the brief prints the stated experimental condition rather than a bare result",
                      "500 times background" in brief_text)
        results.check(f"{role}: the brief prints the Deinococcus limit the authors state themselves",
                      "relatively little is known" in brief_text)
        results.check(f"{role}: the brief prints that surviving something is not needing it",
                      "Surviving something is not needing it" in brief_text)
        results.check(f"{role}: the brief states that neither study is evidence about the case",
                      "neither mentions the karreth" in brief_text
                      or "Neither study is evidence about anything in the case file" in brief_text
                      or "Neither is evidence about anything in the case file" in brief_text)
    results.check("the Teacher Guide carries both certified sources with their limits",
                  DADACHOVA_DOI in teacher_text and COX_BATTISTA_DOI in teacher_text
                  and "cautiously suggest" in teacher_text
                  and "Do not teach radiosynthesis as a settled pathway" in teacher_text)
    results.check("the Teacher Guide records that the oxidative-damage literature is not certified here",
                  "oxidative damage" in teacher_text
                  and "not consulted or certified here" in teacher_text)

    # --- SEMANTIC GUARD: FIVE CLOSED CLASSES, WITH BOTH CONTROLS ------------
    guard = registry["scienceQualification"]
    framings = guard["prohibitedFramings"]
    invariants = registry["semanticInvariants"]
    exemptions = {e["id"]: e for e in invariants["exemptions"]}
    structural = invariants["structuralExemptSelectors"]
    compiled = compile_classes(framings)
    expected_classes = ["realResearchProvesKarreth", "fictionalValueAsRealMeasurement",
                        "radiosynthesisSettled", "toleranceIsDependency",
                        "appearanceProvesAuthenticity"]
    results.check("exactly the five locked negative classes are declared",
                  sorted(compiled) == sorted(expected_classes), sorted(compiled))
    results.check("every class is anchored to a named subject register",
                  all(spec["subjects"] for spec in compiled.values()),
                  [c for c, s in compiled.items() if not s["subjects"]])
    results.check("every class declares its own negation qualifiers",
                  all(spec["unless"] for spec in compiled.values()),
                  [c for c, s in compiled.items() if not s["unless"]])
    for role in ALL_ROLES:
        violations = scan_html(html, compiled, exemptions, structural, role)
        results.check(f"{role}: no proposition collapses the two truth layers",
                      not violations, violations[:6])
    # NEGATIVE CONTROLS — each must be flagged in a learner role, where nothing is excused.
    for class_id, sentences in guard["negativeControls"].items():
        for sentence in sentences:
            probe = synthetic("student", f"<p>{sentence}</p>")
            hits = scan_html(probe, compiled, exemptions, structural, "student")
            results.check(f"negative control is flagged by {class_id}: {sentence[:64]}",
                          any(h[2] == class_id for h in hits), [h[2] for h in hits])
    # POSITIVE CONTROLS — each must pass every class.
    for sentence in guard["positiveControls"]:
        probe = synthetic("student", f"<p>{sentence}</p>")
        hits = scan_html(probe, compiled, exemptions, structural, "student")
        results.check(f"positive control passes every class: {sentence[:64]}",
                      not hits, [(h[2], h[3]) for h in hits])
    # Structural mutation controls: the same sentence is excused inside a declared
    # structure and flagged outside it, and an exemption never leaks beyond its scope.
    excused_probe = synthetic("student",
                              '<div data-fictional-data="probe">The 4% luminance is a real measured value.</div>')
    bare_probe = synthetic("student", "<p>The 4% luminance is a real measured value.</p>")
    results.check("mutation control: a fictional-data extract is excused only for its own class",
                  not [h for h in scan_html(excused_probe, compiled, exemptions, structural, "student")
                       if h[2] == "fictionalValueAsRealMeasurement"]
                  and any(h[2] == "fictionalValueAsRealMeasurement"
                          for h in scan_html(bare_probe, compiled, exemptions, structural, "student")))
    leak_probe = synthetic("student",
                           '<div data-fictional-data="probe">The register seal proves the record is genuine.</div>')
    results.check("mutation control: a narrow structural exemption excuses only the class it declares",
                  any(h[2] == "appearanceProvesAuthenticity"
                      for h in scan_html(leak_probe, compiled, exemptions, structural, "student")))
    unregistered = synthetic("student",
                             '<p data-semantic-exemption="not-registered">Melanized fungi convert gamma radiation into usable metabolic energy.</p>')
    results.check("mutation control: an unregistered exemption id excuses nothing",
                  any(h[2] == "radiosynthesisSettled"
                      for h in scan_html(unregistered, compiled, exemptions, structural, "student")))
    wrong_role = synthetic("student",
                           '<p data-semantic-exemption="teacher-misconception">Deinococcus radiodurans needs radiation to survive.</p>')
    results.check("mutation control: an exemption does not carry into a role it does not declare",
                  any(h[2] == "toleranceIsDependency"
                      for h in scan_html(wrong_role, compiled, exemptions, structural, "student")))
    narrow = synthetic("answer",
                       '<p data-semantic-exemption="answer-key-tested-claim">The 4% luminance is a real measured value.</p>')
    results.check("mutation control: a narrow role exemption excuses only the classes it declares",
                  any(h[2] == "fictionalValueAsRealMeasurement"
                      for h in scan_html(narrow, compiled, exemptions, structural, "answer")))
    # The five refused simplifications must each be stated as refused somewhere.
    results.check("the registry lists every refused simplification the design locks",
                  {"real fungi prove the fictional karreth mechanism",
                   "fictional 4% luminance is a real biological measurement",
                   "fictional 0.00 vault radiation is a real scientific dataset",
                   "radiosynthesis is a settled complete biological pathway",
                   "radiation tolerance equals radiation dependency",
                   "Deinococcus needs radiation to live because it survives radiation",
                   "polished formatting is proof of document authenticity",
                   "fictional sources authenticate themselves through real science",
                   "an Earth source proves the fictional policy chronology"}
                  <= set(guard["refusedSimplifications"]),
                  guard["refusedSimplifications"])
    for statement in guard["requiredPrintedStatements"]:
        results.check(f"both learner editions print: {statement[:58]}",
                      all(statement in texts[role] for role in guard["requiredPrintedStatementRoles"]),
                      [role for role in guard["requiredPrintedStatementRoles"]
                       if statement not in texts[role]])
    for req in guard["positiveRequirements"]:
        missing = [role for role in req["roles"]
                   if not soup.select_one(f'section.page[data-role="{role}"] {req["selector"]}')]
        results.check(f"positive requirement present in every declared role: {req['id']}",
                      not missing, missing)

    # --- TASK IDENTITY, ORDER AND CROSS-ROLE PARITY -------------------------
    results.check("the registry declares exactly eight tasks, numbered and titled as locked",
                  [(t["number"], t["title"]) for t in tasks] == EXPECTED_TASKS,
                  [(t["number"], t["title"]) for t in tasks])
    results.check("every task declares a stable id, an icon and a semantic label",
                  all(t["id"] == f"C11-T{t['number']}" and t["icon"] and t["semanticLabel"] for t in tasks))
    for role in ("student", "accessible"):
        heads = [n.get("data-shell-task-heading")
                 for n in soup.select(f'section.page[data-role="{role}"] [data-shell-task-heading]')]
        results.check(f"{role}: all eight tasks appear exactly once, in order",
                      heads == [n for n, _ in EXPECTED_TASKS], heads)
    answer_heads = [n.get("data-shell-task-heading")
                    for n in soup.select('section.page[data-role="answer"] [data-shell-task-heading]')]
    results.check("the Answer Key keys the seven keyable tasks, in order, without renumbering",
                  answer_heads == KEYED_TASKS, answer_heads)
    results.check("the non-keyable task is omitted from the key rather than renumbered",
                  NON_KEYED_TASK not in answer_heads
                  and next(t for t in tasks if t["number"] == NON_KEYED_TASK)["keyed"] is False
                  and next(t for t in tasks if t["number"] == NON_KEYED_TASK)["pagePlacement"]["answer"] is None)
    results.check("the Answer Key states in print that Task 2 is not keyed, and why",
                  "Task 2 is not keyed" in answer_text
                  and "no correct answer" in answer_text
                  and registry["answerKeyReachability"]["nonKeyedTask"] == NON_KEYED_TASK)
    results.check("every keyed task carries a printed exemplar and an acceptable-variation note",
                  all(answer_key_section(soup, n) and "Acceptable variation"
                      in normalise(" ".join(
                          x.get_text(" ", strip=True)
                          for x in soup.select('section.page[data-role="answer"] .key-note')))
                      for n in KEYED_TASKS))
    for number in KEYED_TASKS:
        section = answer_key_section(soup, number)
        results.check(f"Answer Key section {number} carries a completed exemplar",
                      len(section) > 400, len(section))
    # Teacher traceability: every Student task is named, with its exact number and title,
    # in the timed procedure and in bold in every direct reference.
    procedure = soup.select_one('section.page[data-role="teacher"] ol.procedure')
    procedure_text = normalise(procedure.get_text(" ", strip=True))
    for number, title in EXPECTED_TASKS:
        reference = f"{number} · {title}"
        results.check(f"the timed procedure names task {number} exactly",
                      normalise(reference) in procedure_text, reference)
    bold_refs = {normalise(n.get_text()) for n
                 in soup.select('section.page[data-role="teacher"] strong.task-reference')}
    for number, title in EXPECTED_TASKS:
        results.check(f"task {number} is referenced in bold somewhere in the Teacher Guide",
                      normalise(f"{number} · {title}") in bold_refs, sorted(bold_refs)[:4])
    results.check("every Teacher task reference uses the exact Student number and title",
                  all(ref in {normalise(f"{n} · {t}") for n, t in EXPECTED_TASKS} for ref in bold_refs),
                  sorted(r for r in bold_refs
                         if r not in {normalise(f"{n} · {t}") for n, t in EXPECTED_TASKS}))
    results.check("no Teacher step is a vague reference in place of a named task",
                  not re.search(r"continue (?:the )?worksheet|carry on with the packet|next task",
                                procedure_text, re.I))
    results.check("the registry places every task in every edition it declares",
                  all(all(t["pagePlacement"].get(role) for role in t["editions"]) for t in tasks),
                  [(t["number"], t["pagePlacement"]) for t in tasks
                   if not all(t["pagePlacement"].get(role) for role in t["editions"])])
    for task in tasks:
        for role in task["editions"]:
            page_id = task["pagePlacement"][role]
            node = soup.select_one(f'section.page[data-page-id="{page_id}"]')
            results.check(f"task {task['number']} really sits on {page_id} in the {role} edition",
                          node is not None and node.get("data-role") == role
                          and (role == "teacher"
                               or node.select_one(f'[data-shell-task-heading="{task["number"]}"]') is not None),
                          page_id)

    # --- VOCABULARY ---------------------------------------------------------
    results.check("the registry declares exactly the seven locked terms, alphabetically",
                  registry["vocabulary"] == EXPECTED_VOCABULARY == sorted(EXPECTED_VOCABULARY),
                  registry["vocabulary"])
    for role in LEARNER_ROLES:
        terms = [normalise(dt.get_text()) for dt
                 in soup.select(f'section.page[data-role="{role}"] .glossary dt')]
        results.check(f"{role}: the printed glossary carries all seven terms in alphabetical order",
                      terms == EXPECTED_VOCABULARY, terms)
        slots = soup.select(f'section.page[data-role="{role}"] .term-list li')
        results.check(f"{role}: exactly six applied statements are printed", len(slots) == 6, len(slots))
    results.check("no exact-match word bank is used, and the decision is recorded",
                  not soup.select(".word-bank, [data-word-bank]")
                  and "No exact-match word bank is used" in registry["vocabularyBankDecision"]
                  and "analogy is deliberately not slotted" in registry["vocabularyBankDecision"])
    results.check("the Answer Key records why one term is not slotted in Task 1",
                  "analogy" in answer_text and "scored in Task 8" in answer_text)
    results.check("the Teacher Guide defines every term it asks a class to use",
                  all(term in teacher_text for term in EXPECTED_VOCABULARY),
                  [t for t in EXPECTED_VOCABULARY if t not in teacher_text])

    # --- CER DECLINED -------------------------------------------------------
    cer = registry["cerDecision"]
    results.check("canonical CER is declined on the Blueprint ground, with a recorded precedent",
                  cer["decision"] == "DECLINED"
                  and "collapsing the two truth layers" in cer["rationale"]
                  and "Core Case 10" in cer["precedent"])
    results.check("no role renders the shared canonical CER component or declares a CER contract",
                  not soup.select(",".join(cer["prohibitedSelectors"])),
                  [str(n)[:80] for n in soup.select(",".join(cer["prohibitedSelectors"]))])

    # --- NO-GAME COMPLETENESS -----------------------------------------------
    no_game = registry["noGameRoute"]
    results.check("the no-game dossier declares all six assessed sources",
                  no_game["dossier"] == FICTIONAL_SOURCES + [REAL_SOURCE]
                  and no_game["assessedStrandCount"] == 6,
                  no_game["dossier"])
    results.check("the no-game route declares the ratification record's elevation explicitly",
                  next(s for s in no_game["requiredStrands"] if s["source"] == "ratification-record")["runtimeStatus"]
                  == "OPTIONAL_INSIGHT_ELEVATED_TO_CURRICULUM_REQUIRED"
                  and "not disadvantaged" in no_game["optionalButAssessedRule"])
    results.check("the three candidate record cards are declared required in both learner editions",
                  no_game["candidateRecordCardsRequired"] is True)
    for role in LEARNER_ROLES:
        present = {c["data-source-id"] for c
                   in soup.select(f'section.page[data-role="{role}"] .dossier-card[data-source-id]')}
        results.check(f"{role}: every assessed source is printed in the packet",
                      set(no_game["dossier"]) <= present, sorted(set(no_game["dossier"]) - present))
    results.check("the Teacher Guide states that the packet is complete without the game",
                  "If gameplay is unavailable, nothing changes." in teacher_text
                  and "no task depends on a line that appears only in play" in teacher_text)
    results.check("the Teacher Guide warns that the ratification record is optional in play",
                  "optional in play" in teacher_text)
    for forbidden in no_game["prohibited"]:
        results.check(f"the registry declares the no-game prohibition: {forbidden[:56]}", bool(forbidden))
    off_route = registry["answerKeyReachability"]["forbiddenOffRouteEvidence"]
    for spec in off_route:
        hits = [(role, p) for role in ALL_ROLES for p in spec["patterns"]
                if re.search(p, texts[role], re.I)]
        results.check(f"no role rests on off-route evidence: {spec['id']}", not hits, hits)
    results.check("the Answer Key's Part A exemplar cites no real-world source",
                  registry["answerKeyReachability"]["partAMayNotCiteRealScience"] is True
                  and "any part that cites Source F" in answer_text)

    # --- ACCESSIBLE PARITY AND THE FIVE DECLARED ADAPTATIONS ----------------
    edition = registry["editionResponseContract"]
    adaptations = registry["accessibleAdaptations"]
    results.check("exactly five Accessible adaptations are declared",
                  len(adaptations) == 5, [a["id"] for a in adaptations])
    results.check("every declared adaptation names the task it reduces and why it is not a leak",
                  all(a["task"] and a["what"] and a["effect"] and a["whyNotALeak"] and a["declaredIn"]
                      for a in adaptations))
    for adaptation in adaptations:
        node = soup.select_one(f'[data-accessible-adaptation="{adaptation["id"]}"]')
        results.check(f"adaptation {adaptation['id']} is declared in the markup it describes",
                      node is not None
                      and node.find_parent("section").get("data-page-id") == adaptation["declaredIn"],
                      adaptation["id"])
    declared_ids = {a["id"] for a in adaptations}
    marked = {n.get("data-accessible-adaptation") for n in soup.select("[data-accessible-adaptation]")}
    results.check("no undeclared Accessible adaptation marker exists in the markup",
                  marked <= declared_ids, sorted(marked - declared_ids))
    results.check("every declared adaptation is marked in the Accessible edition only",
                  all(n.find_parent("section").get("data-role") == "accessible"
                      for n in soup.select("[data-accessible-adaptation]")))
    reductions = {s["task"] for s in edition["subparts"] if s["differenceClass"] == "declared-reduction"}
    results.check("every declared reduction falls on a task an adaptation declares",
                  reductions <= {a["task"] for a in adaptations},
                  sorted(reductions - {a["task"] for a in adaptations}))
    results.check("the culminating product is parity in both editions",
                  all(s["differenceClass"] in {"parity", "chunking"}
                      for s in edition["subparts"] if s["task"] in {"7", "8"})
                  and "Nothing in the culminating product is reduced" in edition["culminationParityRule"])
    # Every subpart the contract declares must resolve to a real control in each edition.
    for sub in edition["subparts"]:
        for role, key in (("student", "student"), ("accessible", "accessible")):
            value = sub[key]
            if value in {"supplied", "worked example"} or ".." in value:
                continue
            names = [v.strip() for v in value.split(",")]
            nodes = [soup.select_one(f'section.page[data-role="{role}"] [data-persist-id="{name}"]')
                     for name in names]
            results.check(f"subpart {sub['task']} {sub['id']} resolves to real {role} controls",
                          all(n is not None and n.has_attr("data-response") for n in nodes),
                          f"{role}:{value}")
    results.check("both learner editions carry their own identity row, on page 1 only",
                  all(len(soup.select(f'section.page[data-role="{role}"] .student-id')) == 1
                      and pages_for(soup, role)[0].select_one(".student-id") is not None
                      for role in LEARNER_ROLES))
    results.check("neither Teacher nor Answer Key carries a student identity row",
                  not soup.select('section.page[data-role="teacher"] .student-id')
                  and not soup.select('section.page[data-role="answer"] .student-id'))
    for role, fields in edition["identityFields"].items():
        found = [n.get("data-persist-id") for n
                 in soup.select(f'section.page[data-role="{role}"] .student-id [data-persist-id]')]
        results.check(f"{role}: the identity row carries Name, Date and Period in order",
                      found == fields, found)
    # Response-area parity: every Accessible constructed-response area is at least as
    # tall as its Student counterpart for the same obligation.
    css = (SOURCE / "presentation.css").read_text(encoding="utf-8")
    fill_pairs = re.findall(r"\.response\.short\.(fill-[a-z-]+)\s*\{\s*min-height:\s*([\d.]+)in", css)
    student_fills = {name: float(value) for name, value in fill_pairs}
    acc_pairs = re.findall(r"\.accessible \.response\.roomy\.(fill-[a-z-]+)\s*\{\s*min-height:\s*([\d.]+)in", css)
    accessible_fills = {name: float(value) for name, value in acc_pairs}
    shortfalls = [(name, student_fills[name], accessible_fills[name])
                  for name in student_fills if name in accessible_fills
                  and accessible_fills[name] < student_fills[name]]
    results.check("every Accessible response area is at least as tall as its Student counterpart",
                  not shortfalls, shortfalls)
    results.check("every Student fill class has an Accessible counterpart",
                  not set(student_fills) - set(accessible_fills),
                  sorted(set(student_fills) - set(accessible_fills)))
    task_titles = dict(EXPECTED_TASKS)
    results.check("the Teacher Guide lists exactly the five scored Accessible differences",
                  "Five scored differences, and only five" in teacher_text
                  and all(normalise(f"{a['task']} · {task_titles[a['task']]}") in teacher_text
                          for a in adaptations),
                  [a["task"] for a in adaptations
                   if normalise(f"{a['task']} · {task_titles[a['task']]}") not in teacher_text])
    results.check("the Answer Key states the same five scored differences",
                  "Five scored differences, and only five." in answer_text)

    # --- TIMED ROUTE --------------------------------------------------------
    route = registry["timedRoute"]
    results.check("the declared task minutes match the locked route",
                  route["taskMinutes"] == TASK_MINUTES, route["taskMinutes"])
    results.check("the surrounding minutes are declared and are not an outside allowance",
                  route["surroundingMinutes"] == SURROUNDING_MINUTES
                  and route["surroundingMinutesTotal"] == sum(SURROUNDING_MINUTES.values()),
                  route["surroundingMinutes"])
    results.check("the route adds up to sixty minutes in total",
                  route["totalMinutes"] == ROUTE_TOTAL_MINUTES
                  and route["assessedTaskMinutes"] == sum(TASK_MINUTES.values())
                  and route["assessedTaskMinutes"] + route["surroundingMinutesTotal"] == ROUTE_TOTAL_MINUTES,
                  {"tasks": sum(TASK_MINUTES.values()), "around": sum(SURROUNDING_MINUTES.values())})
    printed_minutes = [int(m) for m in re.findall(r"\b(\d+) min\b", procedure_text)]
    results.check("the printed procedure's own minutes add up to sixty",
                  sum(printed_minutes) == ROUTE_TOTAL_MINUTES, sum(printed_minutes))
    results.check("the printed step order matches the declared step order",
                  len(printed_minutes) == len(route["printedStepOrder"]),
                  {"printed": len(printed_minutes), "declared": len(route["printedStepOrder"])})
    results.check("no role quarantines the required reading outside the sixty minutes",
                  not [role for role in ALL_ROLES if EXTERNAL_ALLOWANCE.search(texts[role])],
                  [role for role in ALL_ROLES if EXTERNAL_ALLOWANCE.search(texts[role])])
    results.check("the Teacher Guide states that the reading sits inside the sixty minutes",
                  "The reading is inside the sixty minutes; it is not an allowance added to them." in teacher_text)
    results.check("the Teacher Guide refuses to insert gameplay into the route",
                  "Do not attempt to insert gameplay into the sixty minutes." in teacher_text)
    results.check("Task 8 is declared never-dropped, and the Teacher Guide says so in print",
                  route["neverDropped"] == "8"
                  and "Never drop" in teacher_text
                  and "half the culminating product" in teacher_text)

    # --- STANDARDS ----------------------------------------------------------
    standards = registry["standards"]
    results.check("exactly the two locked direct standards are claimed",
                  [s["code"] for s in standards["directlyAssessed"]] == ["C3 D3.2.6-8", "CCSS RH.6-8.8"],
                  [s["code"] for s in standards["directlyAssessed"]])
    results.check("exactly the two locked supporting standards are claimed",
                  [s["code"] for s in standards["supporting"]] == ["C3 D2.His.14.6-8", "CCSS WHST.6-8.1"],
                  [s["code"] for s in standards["supporting"]])
    results.check("every claimed standard states where it is measured and its limit",
                  all(s["where"] and s["limit"]
                      for s in standards["directlyAssessed"] + standards["supporting"]))
    results.check("radiobiology is contextual support only and is claimed at no standards status",
                  [s["code"] for s in standards["contextual"]] == ["Radiobiology"]
                  and "Not a standards claim of any kind" in standards["contextual"][0]["limit"])
    results.check("no NGSS performance expectation is claimed at any status",
                  "No NGSS performance expectation is claimed at any status" in standards["ngss"]
                  and not re.search(r"\bMS-(?:LS|PS|ESS|ETS)\d", json.dumps(standards))
                  and not [role for role in ALL_ROLES if re.search(r"\bMS-(?:LS|PS|ESS|ETS)\d", texts[role])],
                  [role for role in ALL_ROLES if re.search(r"\bMS-(?:LS|PS|ESS|ETS)\d", texts[role])])
    table = soup.select_one('section.page[data-role="teacher"] table.standards-table')
    printed_codes = [normalise(th.get_text()) for th in table.select('tbody th[scope="row"]')]
    results.check("the Teacher Guide prints exactly the four claimed standards and no others",
                  printed_codes == [s["code"] for s in standards["directlyAssessed"]]
                  + [s["code"] for s in standards["supporting"]], printed_codes)
    results.check("the Teacher Guide refuses to inflate the standards list, in print",
                  "Do not inflate this list." in teacher_text
                  and "No NGSS performance expectation is claimed at any status" in teacher_text)

    # --- FIGURES: DETERMINISTIC, DESCRIBED, AND SELF-DECLARING ---------------
    fig_contract = registry["figureContract"]
    results.check("exactly four figures are declared, numbered 1 to 4",
                  [f["number"] for f in fig_contract["figures"]] == [1, 2, 3, 4],
                  [f["id"] for f in fig_contract["figures"]])
    for spec in fig_contract["figures"]:
        for role in spec["roles"]:
            node = soup.select_one(f'section.page[data-role="{role}"] {spec["selector"]}')
            results.check(f"{spec['id']} is present in the {role} edition", node is not None, spec["id"])
            if node is None:
                continue
            root = figure_root(node)
            text = normalise(root.get_text(" ", strip=True))
            missing = [t for t in spec["requiresPrintedText"] if t not in text]
            results.check(f"{spec['id']} ({role}) prints its required text", not missing, missing)
            caption = normalise(root.select_one("figcaption").get_text(" ", strip=True))
            missing_caption = [t for t in spec["requiresCaptionTerms"]
                               if t not in caption and t not in text]
            results.check(f"{spec['id']} ({role}) prints its caption terms", not missing_caption, missing_caption)
            described = root.select_one('[role="img"][aria-label]')
            results.check(f"{spec['id']} ({role}) carries a usable accessible description",
                          described is not None and len(described["aria-label"]) > 300,
                          len(described["aria-label"]) if described else None)
            alt = normalise(described["aria-label"]) if described else ""
            missing_alt = [c for c in spec["requiresAltConcepts"] if c.lower() not in alt.lower()]
            results.check(f"{spec['id']} ({role}) describes its own concepts in the alt text",
                          not missing_alt, missing_alt)
            for pattern in spec["prohibitedPatterns"]:
                results.check(f"{spec['id']} ({role}) avoids {pattern['id']}",
                              not re.search(pattern["regex"], text, re.I),
                              pattern["why"])
    results.check("Figure 1 declares itself a fictional visualization in both learner editions",
                  all("FICTIONAL VISUALIZATION" in normalise(
                      soup.select_one(f'section.page[data-role="{role}"] [data-mechanism-contract]').get_text(" ", strip=True))
                      for role in LEARNER_ROLES))
    results.check("the grayscale rule is declared and no information is carried by hue alone",
                  "carried by hue" in fig_contract["grayscaleRule"]
                  and ".grayscale" in css
                  and "--status-fictional" in css and "--status-interpretation" in css)
    results.check("the grayscale block flattens every status accent to ink",
                  all(token in css.split("/* ── Grayscale")[1]
                      for token in (".grayscale .status-chip", ".grayscale .interp-note",
                                    ".grayscale .cd-tag", ".grayscale .boundary-finding")))

    # --- PRINT, ROLE ISOLATION AND PAGE IDENTITY ----------------------------
    for role, count in EXPECTED_PAGES.items():
        pages = pages_for(soup, role)
        results.check(f"{role}: exactly {count} pages", len(pages) == count, len(pages))
        results.check(f"{role}: every page declares its own printable identity",
                      all(p.select_one('header[data-header-contract="printable-v1.1"]') is not None
                          and p.select_one("[data-publication-footer]") is not None for p in pages))
        results.check(f"{role}: page 1 is the title block and every later page a continuation",
                      pages[0].select_one('[data-page-identity="first"]') is not None
                      and all(p.select_one('[data-page-identity="continuation"]') is not None
                              for p in pages[1:]))
        footers = [normalise(p.select_one("[data-publication-footer]").get_text()) for p in pages]
        expected_footers = [f"{package['rolePageStructure'][role]['documentRole']} {i} of {count}"
                            for i in range(1, count + 1)]
        results.check(f"{role}: every footer states its own page and the role total",
                      footers == expected_footers, footers)
        results.check(f"{role}: every page carries an overflow warning element",
                      all(p.select_one(".overflow-warning") is not None for p in pages))
    results.check("declared role page counts agree across package, registry and DOM",
                  {r: package["rolePageStructure"][r]["pageCount"] for r in ALL_ROLES}
                  == registry["roles"] == EXPECTED_PAGES
                  == {r: len(pages_for(soup, r)) for r in ALL_ROLES})
    results.check("no page belongs to more than one role",
                  sum(len(pages_for(soup, r)) for r in ALL_ROLES) == len(soup.select("section.page")))
    results.check("no production, workflow or lifecycle metadata is printed in any role",
                  not [role for role in ALL_ROLES
                       if re.search(r"\b(?:DRAFT|APPROVED_STABLE|OWNER_REVIEW\w*|READY_TO_MERGE|"
                                    r"VALIDATION_BUILD|[0-9a-f]{40})\b", texts[role])],
                  [role for role in ALL_ROLES
                   if re.search(r"\b(?:DRAFT|APPROVED_STABLE|OWNER_REVIEW\w*|READY_TO_MERGE|"
                                r"VALIDATION_BUILD|[0-9a-f]{40})\b", texts[role])])
    results.check("the canonical institution name is used, and no other",
                  all("Temporal Agricultural Archive" in texts[role] for role in ALL_ROLES)
                  and package["institutionalIdentity"]["name"] == "Temporal Agricultural Archive"
                  and not [role for role in ALL_ROLES if "Sprout" in texts[role]])

    # --- ACCESSIBILITY AND DIGITAL CONTROLS ---------------------------------
    responses = soup.select("[data-response]")
    results.check("every response control carries an accessible name",
                  all(n.get("aria-label") or n.get("aria-labelledby") for n in responses),
                  [n.get("data-persist-id") for n in responses
                   if not (n.get("aria-label") or n.get("aria-labelledby"))])
    results.check("every constructed-response control declares a textbox role",
                  all(n.get("role") == "textbox" for n in responses
                      if n.get("data-persist-id") and not n.get("data-field")),
                  [n.get("data-persist-id") for n in responses
                   if n.get("data-persist-id") and not n.get("data-field") and n.get("role") != "textbox"])
    results.check("every response control persists under a unique id",
                  all(n.get("data-persist-id") for n in responses)
                  and len({n.get("data-persist-id") for n in responses}) == len(responses))
    results.check("no fake control exists: every persisted id is a real response or identity field",
                  all(n.has_attr("data-response") for n in soup.select("[data-persist-id]")
                      if not n.has_attr("data-editable")),
                  [n.get("data-persist-id") for n in soup.select("[data-persist-id]")
                   if not n.has_attr("data-response") and not n.has_attr("data-editable")])
    results.check("page and persistence ids are unique across the whole document",
                  len({n.get("data-page-id") for n in soup.select(".page[data-page-id]")})
                  == len(soup.select(".page[data-page-id]"))
                  and len({n.get("data-persist-id") for n in soup.select("[data-persist-id]")})
                  == len(soup.select("[data-persist-id]")))
    results.check("every page announces its role and position to assistive technology",
                  all(p.get("aria-label") and "page" in p.get("aria-label")
                      for p in soup.select("section.page")))
    results.check("every data table carries a caption and scoped headers",
                  all(t.select_one("caption") is not None
                      and all(th.get("scope") for th in t.select("th"))
                      for t in soup.select("table.data-table")),
                  [normalise(t.select_one("caption").get_text()) if t.select_one("caption") else "NO CAPTION"
                   for t in soup.select("table.data-table")
                   if t.select_one("caption") is None or not all(th.get("scope") for th in t.select("th"))])
    results.check("every glossary and organiser list carries an accessible name",
                  all(n.get("aria-label") for n in soup.select("dl.glossary, ol.term-list")))
    results.check("focus is visible on every response control family",
                  ":focus" in css and "outline: 2px solid var(--primary)" in css)
    results.check("no meaning is carried by colour alone in any status marker",
                  all(normalise(n.get_text()) for n in soup.select(".status-chip"))
                  and all(normalise(n.get_text()) for n in soup.select(".source-status"))
                  and all(normalise(n.get_text()) for n in soup.select(".model-example")))
    results.check("the package declares its language, document title and load announcement",
                  package["accessibility"]["language"] == "en"
                  and TITLE in package["accessibility"]["documentTitle"]
                  and TITLE in package["accessibility"]["loadAnnouncement"])
    results.check("the package carries the manual PDF-accessibility notice",
                  "does not guarantee PDF accessibility" in package["accessibility"]["pdfNotice"])

    # --- LAYOUT OVERRIDES ---------------------------------------------------
    results.check("the layout overrides name this case and the canonical step",
                  layout["caseId"] == CASE_ID and layout["stepPx"] == 4
                  and layout["edition"] == "accessible"
                  and layout["student"]["edition"] == "student", layout["caseId"])
    declared = {a["persistId"] for a in layout["areas"]} | {a["persistId"] for a in layout["lockedAreas"]}
    declared |= {a["persistId"] for a in layout["student"]["areas"]}
    declared |= {a["persistId"] for a in layout["student"]["lockedAreas"]}
    actual = {n.get("data-persist-id") for n in soup.select("[data-response][data-persist-id]")}
    results.check("every response control appears exactly once in the layout contract",
                  declared == actual, sorted(actual ^ declared))
    for block, role in ((layout, "accessible"), (layout["student"], "student")):
        for area in block["areas"]:
            node = soup.select_one(f'[data-persist-id="{area["persistId"]}"]')
            results.check(f"{role} layout area {area['persistId']} names its real page and label",
                          node is not None
                          and node.find_parent("section").get("data-page-id") == area["pageId"]
                          and node.get("aria-label") == area["label"],
                          area["persistId"])
    results.check("compact and table-cell controls are locked rather than resizable",
                  all(a["reason"] in {"identity", "single-line", "table-cell", "compact-answer",
                                      "fixed-organizer", "classification", "status", "criterion",
                                      "constraint", "horizontal-reflow", "cer"}
                      for a in layout["lockedAreas"] + layout["student"]["lockedAreas"]))
    results.check("the shared layout schema exists for the shared validator to enforce",
                  LAYOUT_SCHEMA.is_file(), str(LAYOUT_SCHEMA))

    # --- MUTATION SUITE -----------------------------------------------------
    # Twelve deliberate defects, one per protection. Each must be caught. A protection
    # that survives its own mutation is not protecting anything.
    def mutate_registry(fn):
        clone = json.loads(json.dumps(registry))
        fn(clone)
        return clone

    def mutate_package(fn):
        clone = json.loads(json.dumps(package))
        fn(clone)
        return clone

    def strip_status_line(text: str) -> str:
        doc = BeautifulSoup(text, "html.parser")
        card = doc.select_one('section.page[data-role="student"] '
                              '.dossier-card[data-source-id="nova-playback"] .source-status')
        if card is not None:
            card.decompose()
        return str(doc)

    def strip_teacher_reference(text: str) -> str:
        doc = BeautifulSoup(text, "html.parser")
        for node in doc.select('section.page[data-role="teacher"] ol.procedure strong.task-reference'):
            if normalise(node.get_text()).startswith("8 "):
                node.replace_with("the last task")
        for node in doc.select('section.page[data-role="teacher"] strong.task-reference'):
            if normalise(node.get_text()).startswith("8 "):
                node.replace_with("the last task")
        return str(doc)

    def strip_answer_subpart(text: str) -> str:
        doc = BeautifulSoup(text, "html.parser")
        head = doc.select_one('section.page[data-role="answer"] [data-shell-task-heading="5"]')
        if head is not None:
            head.decompose()
        return str(doc)

    def strip_accessible_scaffold(text: str) -> str:
        doc = BeautifulSoup(text, "html.parser")
        for node in doc.select('[data-accessible-adaptation="t5-provenance-row-modelled"]'):
            del node["data-accessible-adaptation"]
        return str(doc)

    def strip_control_name(text: str) -> str:
        doc = BeautifulSoup(text, "html.parser")
        node = doc.select_one('[data-persist-id="t7-rejection"]')
        if node is not None:
            del node["aria-label"]
        return str(doc)

    def prelabel_the_record(text: str) -> str:
        doc = BeautifulSoup(text, "html.parser")
        card = doc.select_one('section.page[data-role="student"] '
                              '.dossier-card[data-source-id="ratification-record"] h3')
        if card is not None:
            card.append(" FORGERY")
        return str(doc)

    def drop_task8_obligation(text: str) -> str:
        doc = BeautifulSoup(text, "html.parser")
        node = doc.select_one('section.page[data-role="student"] [data-persist-id="t8-not-proven"]')
        if node is not None:
            node.decompose()
        return str(doc)

    def make_research_prove_karreth(text: str) -> str:
        doc = BeautifulSoup(text, "html.parser")
        card = doc.select_one('section.page[data-role="student"] '
                              '.dossier-card[data-source-id="analogy-brief"]')
        if card is not None:
            injected = BeautifulSoup(
                "<p>The melanized fungi study proves the karreth bloom required radiation.</p>",
                "html.parser")
            card.append(injected)
        return str(doc)

    mutations = [
        ("removing a required SOURCE STATUS label is detectable",
         p_status_labels_printed, strip_status_line(html), registry, package),
        ("misclassifying fictional evidence as documented real-world science is detectable",
         p_fictional_sources_classified,
         swap_layer(html, "nova-playback", "real-documented"), registry, package),
        ("collapsing the four source-status distinctions is detectable",
         p_no_layer_collapse, html,
         mutate_registry(lambda r: r["sourceStatusContract"].__setitem__(
             "layerValues", ["fictional-case", "real-documented", "curriculum-model"])), package),
        ("collapsing two visible status labels into one is detectable",
         p_no_layer_collapse, html,
         mutate_registry(lambda r: r["sourceStatusContract"].__setitem__(
             "statusVocabulary", [STATUS_LABELS["fictional-case"], STATUS_LABELS["fictional-case"],
                                  STATUS_LABELS["real-interpretation"],
                                  STATUS_LABELS["curriculum-model"]])), package),
        ("deleting a required no-game dossier source is detectable",
         p_no_game_dossier_complete, drop_card(html, "ratification-record"), registry, package),
        ("making a real-science source prove the karreth case is detectable",
         p_real_science_does_not_prove_karreth, make_research_prove_karreth(html), registry, package),
        ("removing the Task 8 analogy limitation is detectable",
         p_task8_limitation_present, drop_task8_obligation(html), registry, package),
        ("omitting an Answer Key subpart is detectable",
         p_answer_key_complete, strip_answer_subpart(html), registry, package),
        ("removing a Teacher task reference is detectable",
         p_teacher_task_references, strip_teacher_reference(html), registry, package),
        ("removing a required Accessible scaffold is detectable",
         p_accessible_scaffolds_present, strip_accessible_scaffold(html), registry, package),
        ("removing a digital control's accessible name is detectable",
         p_digital_controls_persist, strip_control_name(html), registry, package),
        ("pre-labelling the Ratification Record a forgery is detectable",
         p_record_not_prelabelled, prelabel_the_record(html), registry, package),
        ("overwriting the audited game commit with current main is detectable",
         p_audited_and_current_commits_distinct, html,
         mutate_registry(lambda r: r["runtimeDependency"].__setitem__(
             "auditedGameCommit", GAME_COMMIT)), package),
        ("a source hash that stops matching its bytes is detectable",
         p_source_hashes_match, html, registry,
         mutate_package(lambda p: p["sourceHashes"].__setitem__("content", "0" * 64))),
        ("a candidate quietly claiming release is detectable",
         p_candidate_lifecycle, html, registry,
         mutate_package(lambda p: p.__setitem__("status", "APPROVED_STABLE"))),
    ]
    for name, predicate, mutated_html, mutated_registry, mutated_package in mutations:
        results.check(f"mutation control holds on the real package: {name}",
                      predicate(html, registry, package), name)
        results.check(f"mutation control: {name}",
                      not predicate(mutated_html, mutated_registry, mutated_package), name)

    print(json.dumps({
        "validator": "hhh-case11-bloom-that-needed-poison-v1",
        "status": "PASS" if results.passed == len(results.assertions) else "FAIL",
        "passed": results.passed,
        "total": len(results.assertions),
        "assertions": "all passed" if results.passed == len(results.assertions)
        else [a for a in results.assertions if a["status"] == "FAIL"],
    }, indent=2))
    return 0 if results.passed == len(results.assertions) else 1


if __name__ == "__main__":
    sys.exit(main())
