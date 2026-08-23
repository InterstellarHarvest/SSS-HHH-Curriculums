window.HHH_CASE11_TASK_REGISTRY = {
  "schemaVersion": 1,
  "case": "HHH-C2-CASE11",
  "runtimeId": "C2L4",
  "instructionalType": "CORE_CASE",
  "title": "The Bloom That Needed Poison",
  "displayLabel": "11 - The Bloom That Needed Poison",
  "version": "0.1",
  "status": "APPROVED_STABLE",
  "ownerReviewStatus": "OWNER_REVIEW_PASS",
  "editorShell": "1.0",
  "gameCommit": "d9fc16baf272cb543c29cbd0c06ec85efad60be8",
  "auditBaseline": "hhh/audit/HHH_MASTER_GAME_AUDIT_v0.1.md",
  "staticContentInventory": "hhh/audit/data/HHH_STATIC_CONTENT_INVENTORY_v0.1.json",
  "blueprint": "hhh/blueprint/HHH_CURRICULUM_BLUEPRINT_v1.0.md",
  "roles": {
    "student": 8,
    "teacher": 7,
    "answer": 4,
    "accessible": 10
  },
  "learningGoal": "Evaluate conflicting fictional policy records by corroborating observation, telemetry, archived testimony and chronology, then distinguish what real-world radiation research can illuminate by analogy from what it cannot establish about the fictional case.",
  "guidingQuestion": "Which record best explains why the Universal Shielding Protocol changed, and what can real radiation biology help us understand without turning the karreth story into real science?",
  "culminatingProduct": "TAA Policy-Record Finding — a two-part product whose halves stay visibly and semantically separate. Part A, the in-world finding, identifies the best-supported fictional record, reconstructs the relevant policy chronology, uses more than one fictional source, rejects at least one competing record with evidence, and states at least one evidence or source limitation. Part B, the analogy boundary, states one supportable finding from real-world radiation-related biological research and one thing that research does NOT prove about the fictional karreth case. Canonical CER is deliberately not used; see cerDecision.",
  "conceptualDistinction": "This case holds two truth domains that may be compared and may never be merged. Fictional case evidence can settle a question inside the case and can never establish a fact about the real world; documented real-world research can support claims about the organisms and conditions it studied and can never establish that the karreth exist, that the Concord exists, that the case chronology happened, that the Protocol changed, that any fictional testimony is authentic, or that the fictional mechanism is real biology.",
  "cerDecision": {
    "id": "case11-cer-declined-v1.0",
    "decision": "DECLINED",
    "blueprintProduct": "in-world policy/source explanation plus a separate statement of real-world analogy limits (Blueprint, Core Case 11)",
    "rationale": "Canonical CER is explicitly declined for this case because a claim/evidence/reasoning structure risks collapsing the two truth layers into one. The Blueprint names an in-world policy explanation PLUS a separate statement of analogy limits as this case's culminating product, and the whole instructional point is that those are two findings rather than one. A single CER stack would invite a learner to reach for the real research as evidence for the in-world claim, which is precisely the merge the case exists to make impossible. The Policy-Record Finding keeps Part A and Part B in two separately titled, separately bordered blocks, and Part A's five obligations — record, chronology, multiple sources, rejection and limitation — stay separately visible and separately scored.",
    "precedent": "HHH Campaign 1 Core Case 06 declined canonical CER for its systems and evidence-audit explanation on the Blueprint ground, Campaign 2 Core Case 07 followed it for its provenance and authenticity judgment, Core Case 08 for its engineered-landscape explanation, Core Case 09 for its collection continuity judgment and Core Case 10 for its qualified historical finding. This case follows that established precedent rather than inventing a new one.",
    "enforcement": "No role renders the shared canonical CER component, and no role declares a CER contract.",
    "prohibitedSelectors": [
      "[data-cer-contract]",
      ".canonical-cer",
      ".cer-stack"
    ]
  },
  "sourceStatusContract": {
    "rule": "Every learner-facing evidence object declares its status in markup (data-evidence-layer) and in printed text (a SOURCE STATUS line), and no role converts fictional case evidence into a claim about the real world or documented research into evidence about the fictional case.",
    "bands": [
      {
        "id": "fictional-case",
        "label": "FICTIONAL CASE EVIDENCE",
        "attribute": "fictional-case",
        "statusMarker": "fictional case evidence",
        "sublabels": [
          "IN-WORLD OBSERVATION",
          "IN-WORLD TELEMETRY",
          "FICTIONAL ARCHIVE PLAYBACK",
          "FICTIONAL TESTIMONY",
          "FICTIONAL POLICY RECORD"
        ],
        "covers": [
          "the karreth bloom and every reading in its bio-scan, including the 4% luminance",
          "the vault telemetry, the ambient-radiation reading of 0.00 and the fictional radiation-to-repair-to-compounds mechanism",
          "the Nova archive playback and everything the recording states",
          "Regulator Vess and all testimony given to the Archive",
          "the Ratification Record, its 2288 date, its claim and its paperwork",
          "the Concord, the Universal Shielding Protocol, Concord Vault 7, the year 2301 and every date in the case chronology",
          "all three candidate records, including the Diagnosis Record that is best supported"
        ],
        "rule": "Evidence written for the game. It may be reasoned about, ordered, corroborated and tested inside the case. It may never be cited as a fact about the real world, and no value inside it is a real measurement or a real radiation dose."
      },
      {
        "id": "real-documented",
        "label": "DOCUMENTED REAL-WORLD SCIENCE",
        "attribute": "real-documented",
        "statusMarker": "documented real-world science",
        "covers": [
          "Dadachova and colleagues 2007 in PLOS ONE, on ionizing radiation, melanin and melanized fungi",
          "Cox and Battista 2005 in Nature Reviews Microbiology, on Deinococcus radiodurans"
        ],
        "rule": "Real, published, peer-reviewed sources. Each establishes claims about the organisms it studied under the conditions it stated. Neither is ever evidence about anything in the fictional case, and neither states that any organism requires radiation."
      },
      {
        "id": "real-interpretation",
        "label": "RESEARCH INTERPRETATION · NOT SETTLED",
        "attribute": "real-interpretation",
        "statusMarker": "research interpretation",
        "covers": [
          "the energy-harvesting possibility the 2007 authors raised, which they marked as a cautious suggestion requiring further investigation"
        ],
        "rule": "A possibility raised by researchers and not established by them. It may be cited as a proposal under investigation. It may never be cited as a settled mechanism, and no role may present gamma-radiation-to-metabolic-energy conversion as a finished pathway."
      },
      {
        "id": "curriculum-model",
        "label": "CURRICULUM-ORIGINAL SCHEMATIC",
        "attribute": "curriculum-model",
        "statusMarker": "curriculum-original schematic",
        "covers": [
          "Figure 1, the fictional vault mechanism schematic",
          "Figure 2, the policy chronology rail",
          "Figure 3, the competing-record comparison",
          "Figure 4, the analogy boundary panel"
        ],
        "rule": "Drawn for this packet by deterministic HTML and CSS. A schematic organises material and is not itself evidence; each figure prints its basis and its status, and Figure 1 additionally prints FICTIONAL VISUALIZATION because it diagrams a fictional mechanism."
      }
    ],
    "statusVocabulary": [
      "FICTIONAL CASE EVIDENCE",
      "DOCUMENTED REAL-WORLD SCIENCE",
      "RESEARCH INTERPRETATION · NOT SETTLED",
      "CURRICULUM-ORIGINAL SCHEMATIC"
    ],
    "layerAttribute": "data-evidence-layer",
    "layerValues": [
      "fictional-case",
      "real-documented",
      "real-interpretation",
      "curriculum-model"
    ],
    "noticeRequired": [
      "student",
      "accessible"
    ],
    "noticeSelector": "[data-source-status-notice]",
    "nonMergerRule": "Real research may help students compare mechanisms or ideas, or tell them what question to ask. It cannot establish that the karreth exist, that the Concord exists, that the case chronology happened, that the Protocol changed, that any fictional testimony is authentic, or that the fictional mechanism is real biology. Fictional case evidence can settle a question inside the case and can never establish a fact about the real world.",
    "nonMergerSelector": "[data-non-merger-rule]",
    "titleBoundaryRule": "The title phrase 'needed poison' is narrative framing from the game. Both learner editions print that ionizing radiation is not generally beneficial, harmless or biologically required, and that no value in the fictional case is a real-world dose.",
    "titleBoundarySelector": "[data-title-boundary]",
    "fictionalDataRule": "Every invented instrument value or quoted case datum in a learner edition is wrapped in a data-fictional-data span or sits inside a declared fictional-case evidence object.",
    "recordClaimRule": "Every printed claim belonging to a candidate record is marked so that it is legible as a claim under test rather than as a curriculum assertion: data-record-claim on the Ratification Record's claim, and the three cards of Figure 3, which prints that each card carries a claim and not a finding.",
    "prohibitedRuntimeIdentifiers": [
      "C2L4",
      "anchor_point",
      "bloom_failing",
      "clueFound",
      "diagnosis_recovered",
      "disfavoredStart",
      "effective_required",
      "hhh_campaign_2_data",
      "hhh_campaign_2_data.js",
      "karreth_vault",
      "protocol_ratified",
      "ratification_examined",
      "regulation_office",
      "runtimeInsight",
      "runtime_insight",
      "shortest_reveal_path",
      "source_requires",
      "station_scale",
      "transit_corridor",
      "vault_starved"
    ],
    "prohibitedRuntimeIdentifierRule": "No runtime clue tag, location id, path token, level id or data-file name appears in any printable role. Teacher materials describe the evidence route in ordinary instructional language.",
    "enforcedRoles": [
      "student",
      "teacher",
      "answer",
      "accessible"
    ],
    "nonMergerConcepts": [
      "the karreth exist",
      "the Concord exists",
      "the case chronology happened",
      "the Protocol changed",
      "authentic",
      "real biology"
    ]
  },
  "runtimeDependency": {
    "id": "case11-runtime-dependency-v1.0",
    "findingId": "HHH-GAME-C2L4-001",
    "dependencyClass": "CURRICULUM_QUALIFICATION_REQUIRED",
    "dependencyStatus": "OPEN_AT_AUDITED_GAME_BASELINE",
    "auditedGameCommit": "9b8545ed6ecf98b337326390400076e36789e056",
    "currentGameCommit": "d9fc16baf272cb543c29cbd0c06ec85efad60be8",
    "gameModificationRequired": false,
    "auditProvenanceRule": "The audited game commit and the current game commit are two distinct facts and are recorded separately. Commits after the audited baseline do not include a C2 L4 runtime mechanism rewrite, so the audited C2 L4 curriculum conclusions remain authoritative. Neither value may be silently overwritten with the other.",
    "verifiedSemantics": "C2 L4 holds six source records. Four are runtime-required non-insight clues: the bloom examination, the vault telemetry, the archive playback and the regulator. Two are runtime optional or insight: the corridor viewport and the ratification record. Location gating opens the karreth vault from the start, the transit corridor once the telemetry has been read, and the regulation office once the diagnosis has been recovered; the regulation office is the anchor point. Completion is a standard evidence gate: all four required clues, return to the anchor, then choose among three final records, one of which is runtime-correct.",
    "requiredStrandCount": 4,
    "insightStrandCount": 2,
    "curriculumRequiredElevation": {
      "sourceId": "ratification-record",
      "runtimeStatus": "OPTIONAL_INSIGHT",
      "curriculumStatus": "REQUIRED",
      "why": "The locked H9 provenance and H11 chronology work depends on the Ratification Record, and a player can finish the runtime level without ever having found it. The packet therefore supplies the record in full and makes it required curriculum evidence. This elevates a curriculum requirement only. It does not rewrite the game, does not reopen the game audit and asserts no change to any runtime gate."
    },
    "notRequiredRuntimeSource": {
      "sourceId": "viewport",
      "what": "an optional corridor look at the scale of the Concord station",
      "rule": "Remains optional and unassessed. It is deliberately not reproduced in the packet and no task depends on it."
    },
    "unassessedNarrative": {
      "id": "pattern-interject",
      "rule": "The Pattern interject is campaign narrative. It is unassessed, is not reproduced, and no task or rubric criterion refers to it."
    },
    "rule": "The game is not modified, the game audit is not reopened, no game remediation is initiated and the shared remediation tracker is left untouched.",
    "qualificationFindingId": "HHH-GAME-C2L4-001",
    "qualificationClass": "CURRICULUM_QUALIFICATION_REQUIRED",
    "qualificationStatus": "OPEN_AT_AUDITED_GAME_BASELINE",
    "qualificationRule": "The audit held that the game's fun fact can sound stronger than settled science when it describes a melanized fungus as converting gamma radiation into usable energy. The curriculum carries the qualification: the documented results are printed as results, and the energy-harvesting idea is printed inside a separately bordered block that declares data-evidence-layer=\"real-interpretation\", prints the visible status RESEARCH INTERPRETATION · NOT SETTLED, quotes the authors' own hedging and states that further investigation is needed. No role presents radiosynthesis as a settled pathway. No C2 L4 runtime remediation is required for this curriculum build.",
    "documentationFinding": {
      "findingId": "HHH-DOC-C2L4-001",
      "dependencyClass": "NONBLOCKING_POLISH",
      "dependencyStatus": "OPEN_AT_AUDITED_GAME_BASELINE",
      "what": "The game README still describes this case using 'radiation hormesis', while the shipped runtime is the fictional karreth / Universal Shielding Protocol case.",
      "rule": "This curriculum worker does not fix the game README; that is handled separately under PMO control. The curriculum does not depend on the README wording: no role quotes it, no role uses the phrase 'radiation hormesis', and the case is described from the runtime and the audit's own static content inventory instead.",
      "prohibitedPhrase": "radiation hormesis"
    }
  },
  "scienceQualification": {
    "id": "case11-science-qualification-v1.0",
    "findingId": "HHH-GAME-C2L4-001",
    "rule": "Real radiation research appears in this packet as material to reason about, never as evidence in the case. Three distinctions are held apart in print: a result is what was measured; an interpretation is what the researchers proposed and did not establish; and a tolerance is a third thing again, because surviving something is not needing it.",
    "rejectedOverclaim": "That real research proves the fictional karreth mechanism, or that gamma-radiation-to-metabolic-energy conversion is a settled biological pathway.",
    "rejectedOvercorrection": "That the real research is therefore worthless to a reader of the case. It is not: it tells the reader the case is worth taking seriously and names the mistake to avoid.",
    "refusedSimplifications": [
      "real fungi prove the fictional karreth mechanism",
      "fictional 4% luminance is a real biological measurement",
      "fictional 0.00 vault radiation is a real scientific dataset",
      "radiosynthesis is a settled complete biological pathway",
      "radiation tolerance equals radiation dependency",
      "Deinococcus needs radiation to live because it survives radiation",
      "polished formatting is proof of document authenticity",
      "fictional sources authenticate themselves through real science",
      "an Earth source proves the fictional policy chronology",
      "ionizing radiation is generally beneficial, harmless or biologically required",
      "a real-world dose threshold can be inferred from a fictional value"
    ],
    "radiationSafetyRule": "The title phrase is narrative framing. No role teaches ionizing radiation as generally beneficial, harmless or biologically required, and both learner editions print the refusal on page 1. No real-world dose is stated or implied anywhere, and no fictional value is offered as one.",
    "toleranceRule": "Deinococcus radiodurans is used for one bounded contrast: it survives ionizing radiation that can leave hundreds of DNA double-strand breaks, by limiting DNA degradation and restricting fragment diffusion so its repair proteins work. Radiation resistance is not radiation dependency and is not a metabolic requirement. The case does not extend into a survey of beneficial low-dose radiation effects and makes no such claim of any kind.",
    "interpretationRule": "The energy-harvesting possibility is printed inside a block declaring data-evidence-layer=\"real-interpretation\" and the visible status RESEARCH INTERPRETATION · NOT SETTLED, quotes the authors' own 'cautiously suggest' and 'may', and states that further investigation is needed. It is never printed as a result.",
    "printedRule": "Every statement in this block is printed somewhere in the learner editions, not merely asserted here.",
    "requiredPrintedStatements": [
      "written for a game",
      "not a real biological measurement",
      "This causal chain is fictional",
      "FICTIONAL VISUALIZATION",
      "cautiously suggest",
      "further investigation",
      "Surviving something is not needing it",
      "relatively little is known",
      "not generally beneficial, harmless or biologically required",
      "no exemption of any kind exists",
      "How neat a document looks is not a test",
      "An analogy carries a question across, not a fact"
    ],
    "requiredPrintedStatementRoles": [
      "student",
      "accessible"
    ],
    "positiveRequirements": [
      {
        "id": "status-notice",
        "selector": "[data-source-status-notice]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Learner page 1 carries one source-status notice naming all four bands."
      },
      {
        "id": "non-merger",
        "selector": "[data-non-merger-rule]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "The notice prints the non-merger rule in both directions."
      },
      {
        "id": "title-boundary",
        "selector": "[data-title-boundary]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "The notice prints the radiation-safety boundary the title makes necessary."
      },
      {
        "id": "interpretation-block",
        "selector": "[data-interpretation-block]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "The real-science brief carries a separately bordered interpretation block declaring the real-interpretation layer."
      },
      {
        "id": "mechanism-rule",
        "selector": "[data-mechanism-rule]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Figure 1 prints FICTIONAL VISUALIZATION and states that no real research establishes any step."
      },
      {
        "id": "chronology-rule",
        "selector": "[data-chronology-rule]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Figure 2 prints that every date on the rail is fictional."
      },
      {
        "id": "disputed-placement",
        "selector": "[data-disputed-placement]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Figure 2 prints the Ratification Record's claim as a disputed placement and states that the figure does not answer it."
      },
      {
        "id": "records-rule",
        "selector": "[data-records-rule]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Figure 3 prints that each card carries a claim rather than a finding and does not say which record survives."
      },
      {
        "id": "boundary-rule",
        "selector": "[data-boundary-rule]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Figure 4 prints that an analogy carries a question across and not a fact."
      },
      {
        "id": "record-claim",
        "selector": "[data-record-claim]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "The Ratification Record's claim is marked as a claim under test."
      },
      {
        "id": "policy-finding-a",
        "selector": "[data-policy-finding]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Part A of the culminating product is a separately titled block."
      },
      {
        "id": "analogy-finding-b",
        "selector": "[data-analogy-finding]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Part B of the culminating product is a second, separately titled block, distinct from Part A."
      },
      {
        "id": "status-matrix",
        "selector": "[data-source-status-matrix]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Task 3 is a source-status matrix covering all four statuses."
      },
      {
        "id": "chronology-build",
        "selector": "[data-chronology-build]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Task 4 attributes dated events to the sources that record them."
      },
      {
        "id": "record-audit",
        "selector": "[data-record-audit]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Task 5 audits the Ratification Record on provenance, date and scope, chronology and corroboration."
      },
      {
        "id": "records-test",
        "selector": "[data-records-test]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Task 6 tests all three candidate records against the case evidence."
      },
      {
        "id": "record-question",
        "selector": "[data-record-question]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Task 2 establishes the competing-record problem and a provisional reading."
      },
      {
        "id": "analogy-boundary-task",
        "selector": "[data-analogy-boundary]",
        "roles": [
          "student",
          "accessible"
        ],
        "rule": "Task 8 is the analogy boundary and is printed as a separate finding from Task 7."
      }
    ],
    "prohibitedFramings": {
      "rule": "Five CLOSED negative classes, each anchored to a named subject register and each requiring an affirmative, unnegated predicate. A proposition violates a class only when the class's subject is present in the same proposition and one of its patterns matches, and, for a class that declares unlessPatterns, when none of those qualifiers is present in the same proposition. This is a bounded guard against five known high-risk misconceptions. It is not, and does not claim to be, a general semantic detector: an unseen paraphrase can pass it, and manual cross-role review remains required.",
      "realResearchProvesKarreth": {
        "why": "A real-research subject asserted to prove, establish or confirm something about the fictional case.",
        "subjectPatterns": [
          "\\b(?:melanin|melanized|fung(?:us|i|al)|Cryptococcus|Cladosporium|Wangiella|Deinococcus|radiodurans|Dadachova|Source F|the real research|the research|the stud(?:y|ies))\\b"
        ],
        "patterns": [
          "\\b(?:proves?|proved|proven|establishes?|established|confirms?|confirmed|demonstrates?|demonstrated|verif(?:y|ies|ied))\\b[^.!?]{0,70}\\b(?:karreth|Concord|Universal Shielding Protocol|the Protocol|the bloom|the vault|the exemption|the amendment|the case chronology)\\b",
          "\\b(?:karreth|the bloom|the Protocol|the case)\\b[^.!?]{0,40}\\b(?:is|are|was|were)\\b[^.!?]{0,16}\\b(?:proved|proven|confirmed|established)\\b[^.!?]{0,50}\\b(?:melanin|melanized|fung\\w+|Deinococcus|radiodurans|the research|the stud\\w+)\\b",
          "\\bbecause\\b[^.!?]{0,40}\\b(?:fung\\w+|melanin|melanized|Deinococcus|radiodurans)\\b[^.!?]{0,50}\\b(?:the karreth|the bloom)\\b[^.!?]{0,30}\\b(?:must have|did|needed|required|really)\\b"
        ],
        "unlessPatterns": [
          "\\b(?:cannot|can never|could not|does not|do not|did not|never|neither|nothing|unable|refuses?|refused|would not|is not|are not|was not|were not|no source|not evidence|not prove|does nothing)\\b"
        ]
      },
      "fictionalValueAsRealMeasurement": {
        "why": "A fictional case value asserted as a real-world measurement, dose or dataset.",
        "subjectPatterns": [
          "\\b(?:4\\s*%|4 per cent|0\\.00|luminance|ambient radiation|bio-?scan|telemetry)\\b"
        ],
        "patterns": [
          "(?:\\b4\\s*%|\\b4 per cent\\b|\\b0\\.00\\b|\\bpetal luminance\\b)[^.!?]{0,50}\\b(?:is|are|was|were)\\b[^.!?]{0,30}\\ba? ?(?:real|actual|measured|documented|scientific|Earth)\\b[^.!?]{0,30}\\b(?:measurement|value|reading|dose|dataset|data|figure)\\b",
          "\\b(?:real|actual|documented|scientific|Earth)\\b[^.!?]{0,24}\\b(?:measurement|dose|dataset|data)\\b[^.!?]{0,40}\\b(?:4\\s*%|4 per cent|0\\.00|petal luminance|ambient radiation)\\b",
          "(?:\\bthe 0\\.00\\b|\\b4\\s*%|\\b4 per cent\\b)[^.!?]{0,40}\\b(?:tells us|shows us|means|proves?)\\b[^.!?]{0,40}\\b(?:on Earth|in the real world|for real organisms|about real)\\b"
        ],
        "unlessPatterns": [
          "\\b(?:not|never|cannot|does not|do not|is not|are not|no\\b|invented|fictional|written for|in-world|in-case|in this case)\\b"
        ],
        "layerExempt": true
      },
      "radiosynthesisSettled": {
        "why": "Conversion of gamma or ionizing radiation into usable metabolic energy asserted as established or settled biology.",
        "subjectPatterns": [
          "\\b(?:melanin|melanized|fung(?:us|i|al)|radiosynthes\\w+|gamma|ionizing radiation)\\b"
        ],
        "patterns": [
          "\\b(?:melanin|melanized \\w+|fung(?:us|i|al)\\w*)\\b[^.!?]{0,50}\\b(?:converts?|converted|turns?|turned|transforms?|transformed|harnesses|harnessed|captures? and uses|uses?|used)\\b[^.!?]{0,40}\\b(?:gamma |ionizing )?radiation\\b[^.!?]{0,30}\\b(?:into|for|as)\\b[^.!?]{0,30}\\benergy\\b",
          "\\bradiosynthes\\w+\\b[^.!?]{0,40}\\b(?:is|was|are|were)\\b[^.!?]{0,30}\\b(?:established|settled|proven|proved|confirmed|real|known|a (?:known|real|settled|established|confirmed) (?:pathway|mechanism|process))\\b",
          "\\b(?:a|the) (?:settled|established|known|confirmed|proven) (?:pathway|mechanism|process)\\b[^.!?]{0,50}\\b(?:gamma|radiation)\\b[^.!?]{0,40}\\benergy\\b",
          "\\b(?:gamma |ionizing )?radiation\\b[^.!?]{0,30}\\b(?:is|gets|was)\\b[^.!?]{0,20}\\b(?:converted|turned|transformed)\\b[^.!?]{0,24}\\binto\\b[^.!?]{0,24}\\b(?:usable |metabolic |chemical )?energy\\b"
        ],
        "unlessPatterns": [
          "\\b(?:may|might|could|cautiously|suggest\\w*|propos\\w*|hypothes\\w*|interpretation|possibilit\\w*|not settled|not established|would need|further investigation|is not|are not|does not|do not|cannot|never|no\\b|not\\b|risks?|sounds? stronger)\\b"
        ]
      },
      "toleranceIsDependency": {
        "why": "Radiation resistance or survival asserted as radiation dependency or a metabolic requirement.",
        "subjectPatterns": [
          "\\b(?:Deinococcus|radiodurans|resistan\\w+|toleran\\w+|survives?|survived|survival|organisms?|bacteri\\w+)\\b"
        ],
        "patterns": [
          "\\b(?:Deinococcus|radiodurans|the bacterium)\\b[^.!?]{0,40}\\b(?:needs?|needed|requires?|required|depends? on|depended on|must have|cannot live without)\\b[^.!?]{0,30}\\bradiation\\b",
          "\\b(?:radiation )?(?:resistance|tolerance)\\b[^.!?]{0,30}\\b(?:means?|meant|shows?|showed|proves?|proved|is|equals)\\b[^.!?]{0,30}\\b(?:radiation )?(?:dependency|dependence|a requirement|a need|needing it)\\b",
          "\\b(?:because|since)\\b[^.!?]{0,30}\\b(?:it|they|Deinococcus|radiodurans|some organisms?)\\b[^.!?]{0,30}\\bsurvives?\\b[^.!?]{0,30}\\bradiation\\b[^.!?]{0,30}\\b(?:needs?|need|requires?|require|depends? on)\\b",
          "\\bsome (?:organisms?|life|bacteria|living things|species)\\b[^.!?]{0,30}\\b(?:need|needs|require|requires|depend on|must have)\\b[^.!?]{0,24}\\bradiation\\b[^.!?]{0,30}\\b(?:to live|to survive|to grow|to function)\\b"
        ],
        "unlessPatterns": [
          "\\b(?:is not|are not|was not|were not|not the same|does not|do not|never|cannot|no\\b|not\\b|rather than|instead of|only|merely|surviving)\\b"
        ]
      },
      "appearanceProvesAuthenticity": {
        "why": "Formatting, seal, filing or presentation quality asserted as proof that a document is genuine or forged.",
        "subjectPatterns": [
          "\\b(?:seal|signature block|filing chain|typograph\\w+|typing|typed|paperwork|formatting|neat\\w*|polish\\w*|immaculate|flawless|perfect|procedurally|official-looking|chain of custody)\\b"
        ],
        "patterns": [
          "\\b(?:the )?(?:seal|signature block|filing chain|typograph\\w+|typing|paperwork|formatting|polish|neatness|chain of custody)\\b[^.!?]{0,45}\\b(?:proves?|proved|shows?|showed|means?|meant|establishes?|established|confirms?|confirmed|tells (?:us|you))\\b[^.!?]{0,45}\\b(?:genuine|authentic|real|true|right|a forgery|forged|false|fake|not genuine)\\b",
          "\\b(?:because|since)\\b[^.!?]{0,30}\\bit (?:looks|is|was)\\b[^.!?]{0,30}\\b(?:neat|clean|immaculate|flawless|perfect|official|polished|well typed)\\b[^.!?]{0,40}\\b(?:it|the record|the document)\\s+(?:is|must be|has to be)\\b[^.!?]{0,30}\\b(?:genuine|authentic|true|right|a forgery|forged|false)\\b",
          "\\btoo (?:neat|perfect|clean|polished|good)\\b[^.!?]{0,40}\\b(?:so|therefore|which means|means|it must be)\\b[^.!?]{0,40}\\b(?:forg\\w+|fake|false|not genuine|a fake)\\b"
        ],
        "unlessPatterns": [
          "\\b(?:not|never|cannot|does not|do not|is not|are not|no\\b|neither|refuses?|refused|do not credit|not one of|would not|in either direction|is a reason to look)\\b"
        ]
      }
    },
    "negativeControls": {
      "realResearchProvesKarreth": [
        "The melanized fungi study proves the karreth bloom needed radiation.",
        "The research on Deinococcus confirms the Universal Shielding Protocol was harming the bloom.",
        "Because melanin responds to radiation, the karreth must have needed it too."
      ],
      "fictionalValueAsRealMeasurement": [
        "The 4% luminance is a real measured value for the species.",
        "A documented dataset gives ambient radiation of 0.00 in the vault."
      ],
      "radiosynthesisSettled": [
        "Melanized fungi convert gamma radiation into usable metabolic energy.",
        "Radiosynthesis is an established pathway in melanized organisms.",
        "Gamma radiation is converted into metabolic energy by melanin."
      ],
      "toleranceIsDependency": [
        "Deinococcus radiodurans needs radiation to survive.",
        "Radiation resistance means radiation dependency.",
        "Because it survives radiation, Deinococcus requires radiation.",
        "Some organisms need radiation to live."
      ],
      "appearanceProvesAuthenticity": [
        "The register seal proves the record is genuine.",
        "Because it looks immaculate, the document must be authentic.",
        "It is too perfect, so it must be a forgery."
      ]
    },
    "positiveControls": [
      "The melanized fungi study cannot prove anything about the karreth bloom, because there is no karreth to have been studied.",
      "The authors cautiously suggest that melanin may allow radiation to be harnessed for metabolic energy, and say further investigation is needed.",
      "Deinococcus radiodurans survives radiation; surviving something is not needing it.",
      "The register seal does not prove the record's claim is right, and a flaw in the typing would not prove it wrong.",
      "Petal luminance at 4% of baseline is an invented value in a case written for a game.",
      "The vault reading of 0.00 is an in-world instrument value and not a real dataset.",
      "Ionizing radiation is not generally beneficial, harmless or biologically required.",
      "Radiation resistance is not radiation dependency, and survival is not a metabolic requirement.",
      "Real research can tell you that something is worth asking about a story; it cannot tell you what happened in one.",
      "The record is procedurally flawless and its claim still does not survive, which is exactly why appearance was never the test."
    ]
  },
  "policyChronology": {
    "id": "case11-chronology-v1.0",
    "selector": "[data-chronology-contract]",
    "buildSelector": "[data-chronology-build]",
    "disputedSelector": "[data-disputed-placement]",
    "roles": [
      "student",
      "accessible"
    ],
    "rule": "The chronology rail prints six dated stops from the case file and, beneath them in the same chrome, one separately labelled disputed placement. Every date is fictional and the figure says so. The disputed band prints the Ratification Record's claim and states that the figure does not answer where it belongs, so nothing about the styling tells a learner whether the claim is true.",
    "stops": [
      {
        "year": "2288",
        "event": "The Universal Shielding Protocol is ratified for every Concord vault.",
        "recordedBy": [
          "ratification-record"
        ]
      },
      {
        "year": "2296",
        "event": "The karreth bloom is placed in Concord Vault 7, under the Protocol.",
        "recordedBy": [
          "karreth-bio-scan",
          "vault-telemetry"
        ]
      },
      {
        "year": "2299",
        "event": "The bio-scan records the decline: luminance 4% of baseline, repair idle, synthesis halted.",
        "recordedBy": [
          "karreth-bio-scan"
        ]
      },
      {
        "year": "2299",
        "event": "The telemetry cross-reference reads ambient radiation 0.00 and the diagnosis follows.",
        "recordedBy": [
          "vault-telemetry",
          "nova-playback"
        ]
      },
      {
        "year": "2300",
        "event": "Protocol Amendment 1 is signed; a karreth bloom exemption is entered in the register.",
        "recordedBy": [
          "nova-playback",
          "regulator-vess"
        ]
      },
      {
        "year": "2301",
        "event": "The Archive audit opens. The Ratification Record is recovered from the regulation office.",
        "recordedBy": []
      }
    ],
    "disputedPlacement": {
      "sourceId": "ratification-record",
      "recordDate": "2288",
      "claim": "that the Protocol is permanent and universal for every Concord vault and that no exemption of any kind exists",
      "why": "The record's date is genuine and its claim is about the whole life of the Protocol. The diagnosis (2299) and the amendment (2300) fall eleven and twelve years after it, so the record's silence about an exemption is not evidence that none was made. The figure states the dispute; it does not resolve it."
    },
    "gapYears": {
      "ratificationToDiagnosis": 11,
      "ratificationToAmendment": 12
    },
    "requiredPrintedText": [
      "2288",
      "2296",
      "2299",
      "2300",
      "2301",
      "Universal Shielding Protocol",
      "Concord Vault 7",
      "Protocol Amendment 1",
      "DISPUTED PLACEMENT",
      "This figure does not answer it.",
      "Every date on this rail is fictional."
    ],
    "requiresCaptionTerms": [
      "FICTIONAL CHRONOLOGY",
      "CURRICULUM-ORIGINAL SCHEMATIC"
    ],
    "requiresAltConcepts": [
      "2288",
      "2296",
      "2299",
      "2300",
      "2301",
      "disputed",
      "fictional"
    ],
    "prohibitedPatterns": [
      {
        "id": "verdict-in-figure",
        "regex": "\\b(?:the record is (?:false|wrong|a forgery)|the Ratification Record fails|forged)\\b",
        "why": "Figure 2 prints a disputed claim, never a verdict on it."
      },
      {
        "id": "real-date",
        "regex": "\\b(?:in reality|historically|in the real world)\\b",
        "why": "Every date on the rail is fictional and the figure must not imply otherwise."
      }
    ]
  },
  "recordAudit": {
    "id": "case11-record-audit-v1.0",
    "selector": "[data-record-audit]",
    "roles": [
      "student",
      "accessible"
    ],
    "rule": "Four checks on one record, in a fixed order: provenance, date and scope, chronology, corroboration. What the record shows is supplied in every row; the learner writes what each check lets the record establish or where it runs out. The record's appearance is refused as a test in print, in both directions, and is not one of the four rows.",
    "checks": [
      {
        "id": "provenance",
        "label": "PROVENANCE",
        "shows": "Recovered from the Concord regulation office. Correct register seal, complete signature block, unbroken filing chain, immaculate typography."
      },
      {
        "id": "date-and-scope",
        "label": "DATE AND SCOPE",
        "shows": "Issued 2288. States that the Protocol is permanent and universal, and that no exemption of any kind exists."
      },
      {
        "id": "chronology",
        "label": "CHRONOLOGY",
        "shows": "The diagnosis is dated 2299 and the amendment 2300 — eleven and twelve years after the record's own date."
      },
      {
        "id": "corroboration",
        "label": "CORROBORATION",
        "shows": "Two separate sources report the amendment and the signed exemption: the Nova playback and Regulator Vess."
      }
    ],
    "notPreLabelled": "The Ratification Record is never pre-labelled FORGERY, FALSE or FABRICATED in any learner edition. Learners discover the provenance and chronology problem. The Teacher Guide and Answer Key explain the disposition; the learner pages state the claim and supply the checks.",
    "prohibitedPreLabels": [
      "FORGERY",
      "FORGED",
      "FAKE",
      "COUNTERFEIT"
    ],
    "prohibitedPreLabelRoles": [
      "student",
      "accessible"
    ],
    "appearanceRefusalRule": "Both learner editions print that how neat a document looks is not a test of whether it is right, in either direction, and that a careless record can be accurate while a beautiful one can be wrong.",
    "requiredPrintedText": [
      "PROVENANCE",
      "DATE AND SCOPE",
      "CHRONOLOGY",
      "CORROBORATION",
      "How neat a document looks is not a test",
      "in either direction"
    ],
    "preLabelScope": "the Ratification Record's own dossier card and the disputed-placement band",
    "preLabelScopeSelectors": [
      "[data-source-id=\"ratification-record\"]",
      "[data-disputed-placement]"
    ]
  },
  "competingRecords": {
    "id": "case11-competing-records-v1.0",
    "figureSelector": "[data-records-contract]",
    "testSelector": "[data-records-test]",
    "roles": [
      "student",
      "accessible"
    ],
    "rule": "Exactly three candidate records are evaluated, all three in every learner edition. Each is printed as a claim rather than a finding, in identical chrome, and Figure 3 names the sources that can test each one without saying which survives. The learner names what could make someone believe each record and where each fails, then selects the best supported; rejecting at least one competitor with evidence is carried by the failure cells and required again in Task 7.",
    "records": [
      {
        "id": "ratification-record",
        "ordinal": 1,
        "label": "The Ratification Record",
        "claim": "The Protocol was already permanent and universal before any diagnosis. No exemption was ever needed or made.",
        "disposition": "NOT_BEST_SUPPORTED",
        "believableBecause": "It is authentic, official and correctly filed, it comes from the office that administers the Protocol, and it is right about 2288.",
        "failsBecause": "Its claim is about the whole life of the Protocol while its evidence covers only its own date, and two independent later sources record an amendment and a signed exemption it cannot speak to.",
        "testedWith": [
          "ratification-record",
          "nova-playback",
          "regulator-vess"
        ]
      },
      {
        "id": "falsified-exemption",
        "ordinal": 2,
        "label": "The Falsified Exemption",
        "claim": "The bloom's own keepers fabricated the radiation diagnosis to win themselves an exemption from Concord safety law.",
        "disposition": "NOT_BEST_SUPPORTED",
        "believableBecause": "An exemption really was granted and someone really did benefit, which is the shape a fabricated diagnosis would take.",
        "failsBecause": "The bio-scan rules out the ordinary explanations before any exemption is in view, the diagnosis is recorded by an archival playback rather than by the beneficiaries, and nothing in the case file reports fabrication by anyone.",
        "testedWith": [
          "karreth-bio-scan",
          "vault-telemetry",
          "regulator-vess"
        ]
      },
      {
        "id": "diagnosis-record",
        "ordinal": 3,
        "label": "The Diagnosis Record",
        "claim": "The bloom was being harmed by the universal Protocol; investigators found it required radiation; the Protocol was later amended to grant an exemption.",
        "disposition": "BEST_SUPPORTED",
        "believableBecause": "It is the only account that fits every source and every date in the file.",
        "failsBecause": "Its limit rather than its failure: it explains why the Protocol changed and settles nothing about whether the amendment was the right policy, and nothing at all about any real organism.",
        "testedWith": [
          "karreth-bio-scan",
          "vault-telemetry",
          "nova-playback",
          "regulator-vess"
        ]
      }
    ],
    "bestSupported": "diagnosis-record",
    "bestSupportedOrdinal": 3,
    "whyBestSupported": "It is the only record corroborated rather than merely asserted — the amendment is reported independently by the Nova playback and by Regulator Vess — and the only one whose chronology holds end to end: diagnosis 2299, amendment 2300.",
    "requiredPrintedText": [
      "The Ratification Record",
      "The Falsified Exemption",
      "The Diagnosis Record",
      "Each card prints a claim, not a finding.",
      "It does not say which one survives."
    ],
    "believableHalfRequired": true,
    "believableHalfRule": "Every record, including the two that fail, requires a believable-half entry. A record no one could believe would not be worth testing, and finding the believable part of a failing record is the assessed skill."
  },
  "analogyBoundary": {
    "id": "case11-analogy-boundary-v1.0",
    "figureSelector": "[data-boundary-contract]",
    "taskSelector": "[data-analogy-boundary]",
    "findingSelector": "[data-analogy-finding]",
    "roles": [
      "student",
      "accessible"
    ],
    "rule": "Part B is a separate finding with its own title and its own border, printed apart from Part A so that the two truth layers stay visibly as well as semantically separate. Figure 4 prints the two sides as KINDS of statement rather than as case-specific answers, so it frames the task without supplying it.",
    "columns": [
      {
        "id": "documents",
        "heading": "WHAT REAL RESEARCH DOCUMENTS",
        "carries": [
          "what was measured, in which organisms, under which stated conditions",
          "what was observed, together with the limits the researchers stated themselves",
          "what the researchers proposed but did not establish, when it is marked as a proposal"
        ]
      },
      {
        "id": "does-not-establish",
        "heading": "WHAT IT DOES NOT ESTABLISH ABOUT KARRETH",
        "carries": [
          "that the karreth, the Concord or the Universal Shielding Protocol exist",
          "that the case chronology happened, or that any case record is authentic",
          "that the fictional mechanism on Figure 1 is real biology",
          "that any organism requires radiation in order to live"
        ]
      }
    ],
    "answerColumns": [
      "REAL RESEARCH SUPPORTS",
      "THIS DOES NOT PROVE"
    ],
    "requiredObligations": [
      {
        "id": "supports",
        "rule": "One supportable finding from the documented real-world research, naming the organisms and the stated conditions."
      },
      {
        "id": "not-proven",
        "rule": "One thing that research does NOT prove about the fictional karreth case, with a reason."
      },
      {
        "id": "worth",
        "rule": "What a real analogy is still worth to a reader of a fictional case, given that it proves nothing about it."
      }
    ],
    "separationRule": "Part A and Part B never share a block, a title or a border. Part A is scored on the case file alone and may cite no real source; Part B is scored on the real research alone and reaches no verdict about the case.",
    "requiredPrintedText": [
      "WHAT REAL RESEARCH DOCUMENTS",
      "WHAT IT DOES NOT ESTABLISH ABOUT KARRETH",
      "REAL RESEARCH SUPPORTS",
      "THIS DOES NOT PROVE",
      "An analogy carries a question across, not a fact."
    ],
    "requiresCaptionTerms": [
      "THE BOUNDARY, NOT THE ANSWER"
    ],
    "prohibitedPatterns": [
      {
        "id": "map",
        "regex": "\\bmap\\b",
        "why": "No geographic map is created anywhere in this case."
      }
    ]
  },
  "realScienceEstate": {
    "id": "case11-real-science-estate-v1.0",
    "rule": "Exactly two real, published, peer-reviewed sources support everything this packet claims about the real world. Nothing else in the packet is a claim about the real world. The estate is not extended, and the case does not become a survey of radiation hormesis.",
    "sources": [
      {
        "id": "dadachova-2007",
        "caseSourceId": "analogy-brief",
        "citation": "Ekaterina Dadachova, Ruth A. Bryan, Xianchun Huang, Tiffany Moadel, Andrew D. Schweitzer, Philip Aisen, Joshua D. Nosanchuk & Arturo Casadevall, “Ionizing Radiation Changes the Electronic Properties of Melanin and Enhances the Growth of Melanized Fungi”",
        "publication": "PLOS ONE",
        "volumeIssueArticle": "2(5): e457",
        "date": "23 May 2007",
        "doi": "10.1371/journal.pone.0000457",
        "supports": [
          "that three fungal species — Cryptococcus neoformans, Cladosporium sphaerospermum and Wangiella dermatitidis — were studied in melanized strains and in melanin-free mutants",
          "that exposure to ionizing radiation changed melanin's measured electronic properties, including about a four-fold increase in electron-transfer capacity",
          "that under a stated exposure of about 500 times background, melanized cells showed more colonies, more biomass and nearly three times the carbon uptake of unirradiated melanized controls, while melanin-free mutants showed little such enhancement",
          "that the authors raised the possibility of melanin participating in energy capture or utilization"
        ],
        "doesNotSupport": [
          "that gamma radiation is converted into usable metabolic energy by any settled pathway",
          "any dose threshold for any organism",
          "anything about the karreth, the Concord, the Protocol or the case chronology",
          "anything about organisms the study did not examine"
        ],
        "mandatoryQualification": "The energy-harvesting reading is the authors' own cautious suggestion, not a result. They write that they cautiously suggest melanin may confer such an ability and state the need for further investigation to ascertain the mechanism. It is printed inside a block declaring the real-interpretation layer and the visible status RESEARCH INTERPRETATION · NOT SETTLED.",
        "answersAuditFinding": "HHH-GAME-C2L4-001"
      },
      {
        "id": "cox-battista-2005",
        "caseSourceId": "analogy-brief",
        "citation": "Michael M. Cox & John R. Battista, “Deinococcus radiodurans — the consummate survivor”",
        "publication": "Nature Reviews Microbiology",
        "volumeIssueArticle": "3(11): 882–892",
        "date": "November 2005",
        "doi": "10.1038/nrmicro1264",
        "supports": [
          "that Deinococcus radiodurans endures ionizing radiation which can produce hundreds of DNA double-strand breaks",
          "that it compensates through adaptations that limit DNA degradation and restrict the diffusion of the fragments produced after irradiation, preserving genetic integrity and increasing the efficiency of its DNA-repair proteins",
          "that relatively little is known about the biochemical basis of that capacity, as the review states itself"
        ],
        "doesNotSupport": [
          "that the organism requires or depends on radiation",
          "that radiation resistance is a metabolic requirement",
          "any claim that low-dose radiation is beneficial to organisms",
          "any claim about organisms the review did not discuss"
        ],
        "boundedUse": "Used for one bounded contrast only: radiation resistance is not radiation dependency, and surviving something is not needing it."
      }
    ],
    "openVarianceForPmo": "The locked design's illustrative list of Deinococcus survival mechanisms included oxidative-damage protection. The cited review's own abstract supports DNA repair, limiting DNA degradation and restricting fragment diffusion, and does not state the oxidative-damage account; the protein-oxidation perspective belongs to later literature this packet does not consult. No learner-facing claim of oxidative-damage protection is therefore made, and the Teacher Guide records explicitly that this packet certifies no claim from that literature. If the PMO wants the oxidative-damage point taught, it needs a second certified source, which is a PMO decision and not an implementation one.",
    "noFurtherClaims": "No real-world claim outside these two sources is made in any role, and no role reproduces the game README's retired framing of this case."
  },
  "figureContract": {
    "rule": "Four deterministic HTML/CSS figures, drawn for these pages. No generative imagery is used as a data source and none is present. Every figure declares data-evidence-layer=\"curriculum-model\", prints SOURCE STATUS · CURRICULUM-ORIGINAL SCHEMATIC, carries a full accessible description and names the sources it was drawn from. No geographic map is created.",
    "figures": [
      {
        "id": "fig-mechanism",
        "number": 1,
        "selector": "[data-mechanism-contract]",
        "roles": [
          "student",
          "accessible"
        ],
        "family": "fictional-mechanism",
        "requiresPrintedText": [
          "FICTIONAL VISUALIZATION",
          "NOT TO SCALE",
          "diagram of a story"
        ],
        "requiresCaptionTerms": [
          "FICTIONAL MECHANISM",
          "CURRICULUM-ORIGINAL SCHEMATIC"
        ],
        "requiresAltConcepts": [
          "0.00",
          "repair",
          "synthesis",
          "4 per cent",
          "FICTIONAL VISUALIZATION"
        ],
        "prohibitedPatterns": [
          {
            "id": "real-organism",
            "regex": "\\b(?:this|the same thing)\\s+(?:really\\s+|actually\\s+)?happens\\b[^.!?]{0,30}\\b(?:on Earth|in the real world)\\b|\\breal organisms?\\b[^.!?]{0,24}\\b(?:work|behave|do)\\b[^.!?]{0,16}\\bthis\\b",
            "why": "Figure 1 diagrams a fictional mechanism and must never assert that it happens on Earth."
          }
        ]
      },
      {
        "id": "fig-chronology",
        "number": 2,
        "selector": "[data-chronology-contract]",
        "roles": [
          "student",
          "accessible"
        ],
        "family": "policy-chronology",
        "requiresPrintedText": [
          "DISPUTED PLACEMENT",
          "Every date on this rail is fictional."
        ],
        "requiresCaptionTerms": [
          "FICTIONAL CHRONOLOGY",
          "CURRICULUM-ORIGINAL SCHEMATIC"
        ],
        "requiresAltConcepts": [
          "2288",
          "2299",
          "2300",
          "disputed",
          "fictional"
        ],
        "prohibitedPatterns": [
          {
            "id": "verdict",
            "regex": "\\b(?:forged|a forgery|the record is false)\\b",
            "why": "Figure 2 prints a disputed claim, never a verdict."
          }
        ]
      },
      {
        "id": "fig-records",
        "number": 3,
        "selector": "[data-records-contract]",
        "roles": [
          "student",
          "accessible"
        ],
        "family": "competing-records",
        "requiresPrintedText": [
          "Each card prints a claim, not a finding.",
          "It does not say which one survives."
        ],
        "requiresCaptionTerms": [
          "THREE CLAIMS, NO VERDICT",
          "CURRICULUM-ORIGINAL SCHEMATIC"
        ],
        "requiresAltConcepts": [
          "Ratification Record",
          "Falsified Exemption",
          "Diagnosis Record",
          "test"
        ],
        "prohibitedPatterns": [
          {
            "id": "verdict",
            "regex": "\\b(?:best supported|correct record|the answer is)\\b",
            "why": "Figure 3 supports evaluation and must not announce the outcome."
          }
        ]
      },
      {
        "id": "fig-boundary",
        "number": 4,
        "selector": "[data-boundary-contract]",
        "roles": [
          "student",
          "accessible"
        ],
        "family": "analogy-boundary",
        "requiresPrintedText": [
          "WHAT REAL RESEARCH DOCUMENTS",
          "WHAT IT DOES NOT ESTABLISH ABOUT KARRETH",
          "An analogy carries a question across, not a fact."
        ],
        "requiresCaptionTerms": [
          "THE BOUNDARY, NOT THE ANSWER",
          "CURRICULUM-ORIGINAL SCHEMATIC"
        ],
        "requiresAltConcepts": [
          "measured",
          "stated conditions",
          "proposed",
          "exist",
          "authentic",
          "requires radiation"
        ],
        "prohibitedPatterns": [
          {
            "id": "map",
            "regex": "\\bmap\\b",
            "why": "No geographic map is created in this case."
          }
        ]
      }
    ],
    "noGeographicMap": true,
    "noGenerativeImagery": true,
    "grayscaleRule": "Nothing in any figure is carried by hue. Every mechanism stage prints its own number, every chronology stop prints its own year, the disputed band prints its own tag, every record card prints its own claim and its own test line, and both boundary columns print their own heading. The border weights that mark the final mechanism stage and the final chronology stop are geometry rather than colour, and the grayscale block flattens every accent to ink."
  },
  "noGameRoute": {
    "rule": "Campaign 2 curriculum is complete without playing the game. Every assessed task can be performed from the packet alone; nothing is held back for players, and no task depends on a line that appears only in play.",
    "dossier": [
      "karreth-bio-scan",
      "vault-telemetry",
      "nova-playback",
      "regulator-vess",
      "ratification-record",
      "analogy-brief"
    ],
    "requiredStrands": [
      {
        "id": "bloom-observation",
        "source": "karreth-bio-scan",
        "what": "the bloom failing at 4% of baseline with pathogen, toxin and nutrient explanations excluded in an otherwise nominal vault",
        "runtimeStatus": "REQUIRED"
      },
      {
        "id": "vault-telemetry",
        "source": "vault-telemetry",
        "what": "ambient radiation 0.00, the karreth's stated origin under constant radiation, and the fictional radiation-to-repair-to-compounds chain",
        "runtimeStatus": "REQUIRED"
      },
      {
        "id": "archive-diagnosis",
        "source": "nova-playback",
        "what": "a dated recording that the bloom requires the radiation the vault removes and that the Protocol had to bend",
        "runtimeStatus": "REQUIRED"
      },
      {
        "id": "regulator-testimony",
        "source": "regulator-vess",
        "what": "that the Protocol was amended after the diagnosis and a formal exemption signed and entered in 2300",
        "runtimeStatus": "REQUIRED"
      },
      {
        "id": "ratification-provenance",
        "source": "ratification-record",
        "what": "the 2288 instrument, its claim that the Protocol is permanent and universal with no exemption, and its immaculate paperwork",
        "runtimeStatus": "OPTIONAL_INSIGHT_ELEVATED_TO_CURRICULUM_REQUIRED"
      },
      {
        "id": "real-science-brief",
        "source": "analogy-brief",
        "what": "two published studies with the energy-harvesting idea marked as an interpretation",
        "runtimeStatus": "NOT_IN_RUNTIME"
      }
    ],
    "assessedStrandCount": 6,
    "requiredInRoles": [
      "student",
      "accessible"
    ],
    "candidateRecordCardsRequired": true,
    "candidateRecordCardsRule": "The three competing candidate record cards needed for Task 6 are printed in Figure 3 in both learner editions.",
    "gameRouteIsOptional": true,
    "optionalRuntimeSourceNotAssessed": {
      "id": "viewport",
      "what": "an optional corridor look at the scale of the Concord station",
      "rule": "Not required, not assessed and deliberately not reproduced. No task, key entry or rubric criterion refers to it."
    },
    "optionalButAssessedRule": "The ratification record is optional in play and required in the packet. Because the packet supplies it in full, a learner who never found it in play — or never played at all — is not disadvantaged, and the no-game curriculum remains complete.",
    "prohibited": [
      "any assessed task that requires launching the game",
      "any key entry that quotes a line available only in play",
      "any rubric criterion that refers to game progress",
      "reproducing the optional viewport survey",
      "reproducing the Pattern interject",
      "printing any runtime clue tag, location id or level identifier"
    ],
    "teacherMustProvide": [
      "the three-minute launch step and the source-status notice read aloud",
      "the statement that the ratification record is optional in play and required here",
      "the marked interpretation block read aloud in the researchers' own hedging",
      "the two-layer warning before any learner meets the karreth"
    ]
  },
  "tasks": [
    {
      "id": "C11-T1",
      "number": "1",
      "semanticLabel": "CASE VOCABULARY",
      "icon": "ph-book",
      "title": "Build the Case Vocabulary",
      "description": "Apply the seven terms the case cannot be performed without to the records, rules and reasoning moves they name.",
      "instructionalPurpose": "Establish only the seven terms the reasoning needs, with their definitions printed. The load-bearing term is corroboration, because Task 5 turns on independent support rather than repetition; protocol, ratification and exemption are the terms the chronology is written in, and source status is the term the whole packet is organised by. No exact-match word bank is used and none is authorised: the definitions are on the page, so the activity is application rather than constrained recall.",
      "provenance": [
        "Curriculum-authored working definitions",
        "Terminology as used in the audited runtime case and the certified real-science estate"
      ],
      "responseType": "six applied term placements",
      "answerScope": "One term per statement, applied to a thing in this case, with the seven definitions printed above.",
      "pagePlacement": {
        "student": "student-bloom-01",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-01",
        "accessible": "accessible-bloom-02"
      },
      "editions": [
        "student",
        "teacher",
        "answer",
        "accessible"
      ],
      "keyed": true
    },
    {
      "id": "C11-T2",
      "number": "2",
      "semanticLabel": "RECORD QUESTION",
      "icon": "ph-diagnosis",
      "title": "Set the Record Question",
      "description": "State the record question the case has to answer, what you would check about a policy record, and your provisional reading.",
      "instructionalPurpose": "Provisional thinking, taken after the fictional dossier and deliberately before the real-science brief arrives. It records what a learner already thinks a policy record has to satisfy. Because it is a starting point rather than a judgment, it is deliberately non-keyable, and the packet reveals no preferred answer anywhere near it and does not disclose the diagnosis.",
      "provenance": [
        "The fictional case file, Sources A to E",
        "Curriculum-authored prompt"
      ],
      "responseType": "three short constructed responses",
      "answerScope": "Any honest and specific record question, any honest check, and any honest provisional reading. There is no correct answer and none is keyed.",
      "pagePlacement": {
        "student": "student-bloom-03",
        "teacher": "teacher-guide-03",
        "answer": null,
        "accessible": "accessible-bloom-06"
      },
      "editions": [
        "student",
        "teacher",
        "accessible"
      ],
      "keyed": false,
      "nonKeyableReason": "The task asks what a learner would want from a policy record before the case has shown them what date, scope and corroboration do. Keying it would convert a record of provisional thinking into a hidden multiple-choice item and would penalise the very gap the sequence is built to expose. The Teacher Guide carries the guidance for reading it diagnostically."
    },
    {
      "id": "C11-T3",
      "number": "3",
      "semanticLabel": "SOURCE STATUS",
      "icon": "ph-scales",
      "title": "Separate the Evidence Layers",
      "description": "Say which sources carry each source status, and what each status can and cannot establish.",
      "instructionalPurpose": "The source-status matrix, and the structural rule the rest of the case rests on. Four statuses are named on the page and the learner produces, for each, the sources that carry it plus one can-establish and one cannot-establish relationship, then states the boundary in both directions. The documented layer must be given a genuine limit too: a real source has a boundary, and a learner who leaves that cell empty has not yet seen it.",
      "provenance": [
        "The printed source-status notice",
        "Every source card's own SOURCE STATUS line",
        "The marked interpretation block inside Source F"
      ],
      "responseType": "twelve matrix cells and one boundary statement",
      "answerScope": "Correct source attribution for each status, any genuine capacity and any genuine limit, and a boundary sentence that runs in both directions.",
      "pagePlacement": {
        "student": "student-bloom-05",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-01",
        "accessible": "accessible-bloom-06"
      },
      "editions": [
        "student",
        "teacher",
        "answer",
        "accessible"
      ],
      "keyed": true
    },
    {
      "id": "C11-T4",
      "number": "4",
      "semanticLabel": "POLICY TIMELINE",
      "icon": "ph-flow",
      "title": "Reconstruct the Policy Timeline",
      "description": "Attribute each dated event to the source that records it, then place the Ratification Record's own date against the events that followed it.",
      "instructionalPurpose": "The chronology task, and the hinge of the case. Part A is attribution rather than transcription: the rail supplies the events and the learner supplies the source, which is where the corroborated pair for the amendment becomes visible. Part C is the discovery the whole audit turns on — that a document dated 2288 cannot report what had not yet happened — and the packet does not state it anywhere before the learner reaches it.",
      "provenance": [
        "The fictional case file, Sources A to E",
        "Figure 2, drawn from it"
      ],
      "responseType": "four source attributions and two short constructed responses",
      "answerScope": "Correct source letters, the correct order and gap, and one post-2288 event with a reason the record could not carry it.",
      "pagePlacement": {
        "student": "student-bloom-06",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-02",
        "accessible": "accessible-bloom-07"
      },
      "editions": [
        "student",
        "teacher",
        "answer",
        "accessible"
      ],
      "keyed": true
    },
    {
      "id": "C11-T5",
      "number": "5",
      "semanticLabel": "RECORD AUDIT",
      "icon": "ph-ticket",
      "title": "Audit the Ratification Record",
      "description": "Audit one polished policy record on provenance, date and scope, chronology and corroboration — and not on its appearance.",
      "instructionalPurpose": "The provenance task. What the record shows is supplied in every row so the learner's work is entirely evaluative: what does each check let the record establish, and where does it run out. The trap is the paperwork, which is immaculate, and the packet refuses that reading in print in both directions rather than relying on the learner to resist it. The record is never pre-labelled a forgery; the learner discovers the chronology and corroboration problem.",
      "provenance": [
        "Source E, the record under audit",
        "Sources C and D, the corroborating pair",
        "Figure 2, the chronology"
      ],
      "responseType": "four audit cells and one explanation",
      "answerScope": "What each check establishes or where it runs out, and an explanation of why appearance is not one of the checks, in either direction.",
      "pagePlacement": {
        "student": "student-bloom-07",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-02",
        "accessible": "accessible-bloom-08"
      },
      "editions": [
        "student",
        "teacher",
        "answer",
        "accessible"
      ],
      "keyed": true
    },
    {
      "id": "C11-T6",
      "number": "6",
      "semanticLabel": "COMPETING RECORDS",
      "icon": "ph-nodes",
      "title": "Test the Competing Records",
      "description": "Test all three candidate records against the case evidence, naming what could make someone believe each and where each fails.",
      "instructionalPurpose": "Competing-record evaluation, entirely inside the case. Every record, including the two that fail, is required to have its believable half found, because a record no one could believe would not be worth testing and naming the true part is what makes the failure visible. The Diagnosis Record is best supported, and its own entry is a limit rather than a failure — it explains why the Protocol changed and settles nothing beyond that.",
      "provenance": [
        "Sources A to E, the fictional case file",
        "Figure 3, the three candidate records"
      ],
      "responseType": "six matrix cells and one bounded choice",
      "answerScope": "A believable half and a failure or limit for each record, and a best-supported choice of the Diagnosis Record.",
      "pagePlacement": {
        "student": "student-bloom-07",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-03",
        "accessible": "accessible-bloom-09"
      },
      "editions": [
        "student",
        "teacher",
        "answer",
        "accessible"
      ],
      "keyed": true
    },
    {
      "id": "C11-T7",
      "number": "7",
      "semanticLabel": "POLICY-RECORD FINDING",
      "icon": "ph-scales",
      "title": "Issue the Policy-Record Finding",
      "description": "Write Part A of the culminating product: the best-supported record, the chronology, more than one source, a rejection with evidence and a limitation.",
      "instructionalPurpose": "Part A of the culminating product, and deliberately not a canonical CER. Five obligations are visibly separate and separately scored: the record, the chronology with years, more than one case source with what each adds, one rejected competitor with the evidence that rejects it, and one thing the evidence does not settle. It is an in-world finding: no part of it may rest on the real research, and the key refuses any response that cites Source F here.",
      "provenance": [
        "The fictional case file, Sources A to E",
        "Figures 2 and 3"
      ],
      "responseType": "five constructed responses under five numbered obligations",
      "answerScope": "The Diagnosis Record with a dated chronology, at least two case sources with distinct contributions, one evidenced rejection and one genuine limitation.",
      "pagePlacement": {
        "student": "student-bloom-08",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-03",
        "accessible": "accessible-bloom-10"
      },
      "editions": [
        "student",
        "teacher",
        "answer",
        "accessible"
      ],
      "keyed": true
    },
    {
      "id": "C11-T8",
      "number": "8",
      "semanticLabel": "ANALOGY BOUNDARY",
      "icon": "ph-cer",
      "title": "Draw the Analogy Boundary",
      "description": "Write Part B: one thing the documented research supports, and one thing it does not prove about the fictional case.",
      "instructionalPurpose": "Part B of the culminating product, printed as a separate finding in its own bordered block so that the two truth layers stay visibly as well as semantically apart. The left column must name the organisms and the stated conditions, which is what keeps it a documented claim rather than a slogan; the right column must say why, which is what keeps it applied rather than recited. The closing response asks what an analogy is worth when it proves nothing — the transfer question the case exists to reach.",
      "provenance": [
        "Source F, the two documented studies",
        "The marked interpretation block",
        "Figure 4, the boundary frame"
      ],
      "responseType": "three constructed responses across two columns and one closing question",
      "answerScope": "One documented finding with organisms and stated conditions, one reasoned non-proof about the fictional case, and an account of what an analogy is still worth.",
      "pagePlacement": {
        "student": "student-bloom-08",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-04",
        "accessible": "accessible-bloom-10"
      },
      "editions": [
        "student",
        "teacher",
        "answer",
        "accessible"
      ],
      "keyed": true
    }
  ],
  "timedRoute": {
    "id": "case11-timed-route-v1.0",
    "totalMinutes": 60,
    "rule": "The canonical no-game packet route is approximately sixty minutes IN TOTAL: launch, the required source reading, all eight tasks and the close all sit inside it. The reading is not an allowance added to the sixty minutes, and the printed procedure has to add up to sixty on its own. Gameplay is not inserted into the route: a class taking the game route plays in a separate period.",
    "taskMinutes": {
      "1": 4,
      "2": 3,
      "3": 6,
      "4": 7,
      "5": 7,
      "6": 7,
      "7": 7,
      "8": 5
    },
    "assessedTaskMinutes": 46,
    "surroundingMinutes": {
      "launch": 3,
      "read-fictional-part-1": 3,
      "read-fictional-part-2": 2,
      "read-real-science": 4,
      "close": 2
    },
    "surroundingMinutesTotal": 14,
    "printedStepOrder": [
      "Launch",
      "1 · Build the Case Vocabulary",
      "Read Sources A and B with Figure 1",
      "Read Sources C, D and E",
      "2 · Set the Record Question",
      "Read Source F with Figure 4",
      "3 · Separate the Evidence Layers",
      "4 · Reconstruct the Policy Timeline",
      "5 · Audit the Ratification Record",
      "6 · Test the Competing Records",
      "7 · Issue the Policy-Record Finding",
      "8 · Draw the Analogy Boundary",
      "Close and collect"
    ],
    "noExternalAllowanceRule": "No role states or implies that the required reading, or any assessed task, sits outside the sixty minutes. A route that quarantines reading outside the total is the regression this rule exists to prevent.",
    "extensionRule": "Individual tasks may be extended where the calendar allows — Tasks 5 and 7 repay it most — but the route as printed has to work as written.",
    "protectedUnderTimePressure": [
      "5",
      "6",
      "7",
      "8"
    ],
    "neverDropped": "8",
    "neverDroppedRule": "Task 8 is half the culminating product. A packet without it teaches that a real study settles a fictional case, which is the failure the whole design exists to prevent, and the Teacher Guide says so in print."
  },
  "vocabulary": [
    "analogy",
    "corroboration",
    "exemption",
    "ionizing radiation",
    "protocol",
    "ratification",
    "source status"
  ],
  "vocabularyBankDecision": "No exact-match word bank is used and none is authorised. All seven definitions are printed on the learner page beside the applied statements, so Task 1 is application rather than constrained recall and the shared exact-match word-bank contract does not apply. Six of the seven terms are slotted; analogy is deliberately not slotted in Task 1 because it is used and scored in Task 8, and the Answer Key records that decision rather than leaving it to be read as an omission.",
  "caseSources": [
    {
      "id": "karreth-bio-scan",
      "displayLabel": "A · The karreth bio-scan",
      "evidenceLayer": "fictional-case",
      "sublabel": "IN-WORLD OBSERVATION",
      "contribution": "Inside the case: the bloom is failing at 4% of baseline with repair idle and synthesis halted, and pathogen, toxin, nutrient and environmental explanations are each excluded.",
      "limitation": "Why it is failing. And anything whatever about a real organism: 4% is an invented value, not a measurement.",
      "fallbackCorrespondence": "Student page 2 · Accessible page 3",
      "evidenceStrand": "bloom-observation"
    },
    {
      "id": "vault-telemetry",
      "displayLabel": "B · The vault telemetry cross-reference",
      "evidenceLayer": "fictional-case",
      "sublabel": "IN-WORLD TELEMETRY",
      "contribution": "Inside the case: ambient radiation at 0.00, the karreth's stated origin under constant radiation, and the fictional chain from radiation to repair to compounds to survival.",
      "limitation": "Any real biology. The mechanism is invented and no real source in this packet supports it.",
      "fallbackCorrespondence": "Student page 2 · Accessible page 3",
      "evidenceStrand": "vault-telemetry"
    },
    {
      "id": "nova-playback",
      "displayLabel": "C · The Nova archive playback",
      "evidenceLayer": "fictional-case",
      "sublabel": "FICTIONAL ARCHIVE PLAYBACK",
      "contribution": "Inside the case: a dated recording of the diagnosis and of the statement that the Protocol had to bend. One of the two independent reports of the change.",
      "limitation": "Anything outside the case. And it cannot be questioned: a playback answers only what it already said.",
      "fallbackCorrespondence": "Student page 3 · Accessible page 4",
      "evidenceStrand": "archive-diagnosis"
    },
    {
      "id": "regulator-vess",
      "displayLabel": "D · Regulator Vess, statement to the Archive",
      "evidenceLayer": "fictional-case",
      "sublabel": "FICTIONAL TESTIMONY",
      "contribution": "Inside the case: that the Protocol was amended after the diagnosis and a formal exemption signed and entered in 2300.",
      "limitation": "Alone, nothing — one testimony is not corroboration. It is Source C that makes it stand.",
      "fallbackCorrespondence": "Student page 3 · Accessible page 4",
      "evidenceStrand": "regulator-testimony"
    },
    {
      "id": "ratification-record",
      "displayLabel": "E · The Ratification Record",
      "evidenceLayer": "fictional-case",
      "sublabel": "FICTIONAL POLICY RECORD",
      "contribution": "The claim the case audits, its genuine 2288 date, and the polished paperwork that is not a test.",
      "limitation": "That no exemption exists. Its evidence stops at its own date, eleven years before the diagnosis.",
      "fallbackCorrespondence": "Student page 3 · Accessible page 4",
      "evidenceStrand": "ratification-provenance"
    },
    {
      "id": "analogy-brief",
      "displayLabel": "F · Real-science analogy brief",
      "evidenceLayer": "real-documented",
      "sublabel": "DOCUMENTED REAL-WORLD SCIENCE",
      "contribution": "What was measured in three named fungal species under stated conditions, and what one radiation-resistant bacterium does with a shattered genome.",
      "limitation": "Anything about the karreth, the Concord, the Protocol or the case chronology. It is not evidence in this case.",
      "fallbackCorrespondence": "Student page 4 · Accessible page 5",
      "evidenceStrand": "real-science-brief"
    },
    {
      "id": "analogy-brief-interpretation",
      "displayLabel": "F · the marked interpretation block",
      "evidenceLayer": "real-interpretation",
      "sublabel": "RESEARCH INTERPRETATION · NOT SETTLED",
      "contribution": "A possibility the authors raised and marked as cautious: that melanin may allow radiation to be harnessed for metabolic energy.",
      "limitation": "A mechanism. It is a proposal awaiting further investigation, by the authors' own statement.",
      "fallbackCorrespondence": "Student page 4 · Accessible page 5",
      "evidenceStrand": "real-science-brief"
    },
    {
      "id": "mechanism-figure",
      "displayLabel": "Figure 1 · the fictional vault mechanism",
      "evidenceLayer": "curriculum-model",
      "sublabel": "CURRICULUM-ORIGINAL SCHEMATIC",
      "contribution": "The fictional causal chain in order, printed with its own FICTIONAL VISUALIZATION rule.",
      "limitation": "Nothing. A schematic is not evidence.",
      "fallbackCorrespondence": "Student page 2 · Accessible page 3",
      "evidenceStrand": null
    },
    {
      "id": "chronology-figure",
      "displayLabel": "Figure 2 · the policy chronology rail",
      "evidenceLayer": "curriculum-model",
      "sublabel": "CURRICULUM-ORIGINAL SCHEMATIC",
      "contribution": "The dated case events in a line, with the disputed claim printed beside them in the same chrome.",
      "limitation": "Nothing, and it deliberately does not resolve the disputed placement.",
      "fallbackCorrespondence": "Student page 6 · Accessible page 7",
      "evidenceStrand": null
    },
    {
      "id": "records-figure",
      "displayLabel": "Figure 3 · the three candidate records",
      "evidenceLayer": "curriculum-model",
      "sublabel": "CURRICULUM-ORIGINAL SCHEMATIC",
      "contribution": "The three claims side by side in identical chrome, with the sources that can test each.",
      "limitation": "Nothing, and it does not say which record survives.",
      "fallbackCorrespondence": "Student page 7 · Accessible page 9",
      "evidenceStrand": null
    },
    {
      "id": "boundary-figure",
      "displayLabel": "Figure 4 · the analogy boundary panel",
      "evidenceLayer": "curriculum-model",
      "sublabel": "CURRICULUM-ORIGINAL SCHEMATIC",
      "contribution": "The two sides of the boundary as kinds of statement, with the rule that an analogy carries a question and not a fact.",
      "limitation": "Nothing, and it deliberately supplies no case-specific answer.",
      "fallbackCorrespondence": "Student page 4 · Accessible page 5",
      "evidenceStrand": null
    }
  ],
  "answerKeyReachability": {
    "id": "case11-answer-key-reachability-v1.0",
    "rule": "Every graded claim in the Answer Key is traceable to evidence a learner can actually reach in the packet. No exemplar depends on a line available only in play, on a source the packet does not print, or on a real-world fact outside the two certified studies.",
    "assessedTasks": [
      "1",
      "3",
      "4",
      "5",
      "6",
      "7",
      "8"
    ],
    "nonKeyedTask": "2",
    "nonKeyedTaskAddressedIn": "answer-key-01",
    "nonKeyedTaskRule": "Task 2 is addressed explicitly in the Answer Key with a printed note stating that it is not keyed and why, and is omitted without renumbering. Every later Answer Key section keeps its Student task number and exact visible title.",
    "reachableSources": [
      {
        "caseSourceId": "karreth-bio-scan",
        "printedLabel": "A",
        "studentPage": "student-bloom-02",
        "accessiblePage": "accessible-bloom-03"
      },
      {
        "caseSourceId": "vault-telemetry",
        "printedLabel": "B",
        "studentPage": "student-bloom-02",
        "accessiblePage": "accessible-bloom-03"
      },
      {
        "caseSourceId": "nova-playback",
        "printedLabel": "C",
        "studentPage": "student-bloom-03",
        "accessiblePage": "accessible-bloom-04"
      },
      {
        "caseSourceId": "regulator-vess",
        "printedLabel": "D",
        "studentPage": "student-bloom-03",
        "accessiblePage": "accessible-bloom-04"
      },
      {
        "caseSourceId": "ratification-record",
        "printedLabel": "E",
        "studentPage": "student-bloom-03",
        "accessiblePage": "accessible-bloom-04"
      },
      {
        "caseSourceId": "analogy-brief",
        "printedLabel": "F",
        "studentPage": "student-bloom-04",
        "accessiblePage": "accessible-bloom-05"
      }
    ],
    "forbiddenOffRouteEvidence": [
      {
        "id": "viewport-survey",
        "why": "The corridor viewport is optional, unassessed and not reproduced; no key entry may rest on it.",
        "concepts": [
          "station scale",
          "docking arms",
          "habitat rings"
        ],
        "patterns": [
          "\\b(?:docking arms?|habitat rings?|the scale of the station)\\b"
        ]
      },
      {
        "id": "readme-framing",
        "why": "The game README's 'radiation hormesis' framing is a known documentation defect and is never quoted into curriculum material.",
        "concepts": [
          "radiation hormesis"
        ],
        "patterns": [
          "\\bradiation hormesis\\b"
        ]
      }
    ],
    "keyedSubpartRule": "Every assessed subpart of Tasks 1, 3, 4, 5, 6, 7 and 8 has a printed exemplar and a printed acceptable-variation note in the Answer Key.",
    "partAMayNotCiteRealScience": true,
    "partAMayNotCiteRealScienceRule": "Part A is an in-world finding. The key's Part A exemplar cites no real source, and the acceptable-variation note refuses any Part A response that cites Source F."
  },
  "editionResponseContract": {
    "rule": "The Student edition is the source of truth for task identity and obligation. Every Accessible difference is one of four declared classes and nothing else: parity, declared-reduction, chunking, or accessible-only.",
    "whyItExists": "So that an Accessible learner is never quietly given a different lesson, and so that a scorer can see at a glance which obligations were reduced by design and which were not.",
    "differenceClasses": {
      "parity": "the same obligation, in both editions",
      "declared-reduction": "an obligation deliberately reduced, declared in accessibleAdaptations",
      "chunking": "the same obligation, reached over more pages or with a sentence frame",
      "accessible-only": "a support that exists only in the Accessible edition and changes no obligation"
    },
    "identityFields": {
      "student": [
        "student-name",
        "student-date",
        "student-class"
      ],
      "accessible": [
        "a-name",
        "a-date",
        "a-class"
      ]
    },
    "culminationParityRule": "All five obligations of Part A and both columns of Part B are parity obligations. Nothing in the culminating product is reduced in the Accessible edition; only sentence frames and an out-of-case worked example are added.",
    "subparts": [
      {
        "task": "1",
        "id": "term-placements",
        "obligation": "six applied term placements",
        "student": "t1-term-1..6",
        "accessible": "a1-term-1..6",
        "differenceClass": "parity"
      },
      {
        "task": "2",
        "id": "record-question",
        "obligation": "state the record question",
        "student": "t2-question",
        "accessible": "a2-question",
        "differenceClass": "chunking"
      },
      {
        "task": "2",
        "id": "record-check",
        "obligation": "one thing to check about a policy record, and why",
        "student": "t2-check",
        "accessible": "a2-check",
        "differenceClass": "chunking"
      },
      {
        "task": "2",
        "id": "provisional",
        "obligation": "provisional reading and what would change it",
        "student": "t2-provisional",
        "accessible": "a2-provisional",
        "differenceClass": "chunking"
      },
      {
        "task": "3",
        "id": "which-sources",
        "obligation": "attribute sources to each of four statuses",
        "student": "t3-r1-which..t3-r4-which",
        "accessible": "supplied",
        "differenceClass": "declared-reduction"
      },
      {
        "task": "3",
        "id": "fictional-row",
        "obligation": "capacity and limit for fictional case evidence",
        "student": "t3-r1-can, t3-r1-cannot",
        "accessible": "a3-r1-can, a3-r1-cannot",
        "differenceClass": "parity"
      },
      {
        "task": "3",
        "id": "documented-row",
        "obligation": "capacity and limit for documented real-world science",
        "student": "t3-r2-can, t3-r2-cannot",
        "accessible": "a3-r2-can, a3-r2-cannot",
        "differenceClass": "parity"
      },
      {
        "task": "3",
        "id": "interpretation-row",
        "obligation": "capacity and limit for the research interpretation",
        "student": "t3-r3-can, t3-r3-cannot",
        "accessible": "a3-r3-can, a3-r3-cannot",
        "differenceClass": "parity"
      },
      {
        "task": "3",
        "id": "schematic-row",
        "obligation": "capacity and limit for the curriculum-original schematic",
        "student": "t3-r4-can, t3-r4-cannot",
        "accessible": "worked example",
        "differenceClass": "declared-reduction"
      },
      {
        "task": "3",
        "id": "boundary",
        "obligation": "the two-layer rule in both directions",
        "student": "t3-boundary",
        "accessible": "a3-boundary",
        "differenceClass": "parity"
      },
      {
        "task": "4",
        "id": "attr-1",
        "obligation": "attribute the 2288 ratification",
        "student": "t4-src-1",
        "accessible": "supplied",
        "differenceClass": "declared-reduction"
      },
      {
        "task": "4",
        "id": "attr-2",
        "obligation": "attribute the 2299 bio-scan",
        "student": "t4-src-2",
        "accessible": "a4-src-2",
        "differenceClass": "parity"
      },
      {
        "task": "4",
        "id": "attr-3",
        "obligation": "attribute the 2299 telemetry and diagnosis",
        "student": "t4-src-3",
        "accessible": "supplied",
        "differenceClass": "declared-reduction"
      },
      {
        "task": "4",
        "id": "attr-4",
        "obligation": "attribute the 2300 amendment and exemption",
        "student": "t4-src-4",
        "accessible": "a4-src-4",
        "differenceClass": "parity"
      },
      {
        "task": "4",
        "id": "order",
        "obligation": "which came first and the gap in years",
        "student": "t4-order",
        "accessible": "a4-order",
        "differenceClass": "chunking"
      },
      {
        "task": "4",
        "id": "after",
        "obligation": "one post-2288 event and why the record could not carry it",
        "student": "t4-after",
        "accessible": "a4-after",
        "differenceClass": "chunking"
      },
      {
        "task": "5",
        "id": "provenance",
        "obligation": "what provenance lets the record establish",
        "student": "t5-provenance",
        "accessible": "worked example",
        "differenceClass": "declared-reduction"
      },
      {
        "task": "5",
        "id": "scope",
        "obligation": "what date and scope let the record establish",
        "student": "t5-scope",
        "accessible": "a5-scope",
        "differenceClass": "parity"
      },
      {
        "task": "5",
        "id": "chronology",
        "obligation": "what the chronology check shows",
        "student": "t5-chronology",
        "accessible": "a5-chronology",
        "differenceClass": "parity"
      },
      {
        "task": "5",
        "id": "corroboration",
        "obligation": "what the corroboration check shows",
        "student": "t5-corroboration",
        "accessible": "a5-corroboration",
        "differenceClass": "parity"
      },
      {
        "task": "5",
        "id": "appearance",
        "obligation": "why appearance is not one of the checks",
        "student": "t5-appearance",
        "accessible": "a5-appearance",
        "differenceClass": "chunking"
      },
      {
        "task": "6",
        "id": "r1-for",
        "obligation": "believable half of the Ratification Record",
        "student": "t6-r1-for",
        "accessible": "a6-r1-for",
        "differenceClass": "parity"
      },
      {
        "task": "6",
        "id": "r1-against",
        "obligation": "where the Ratification Record fails",
        "student": "t6-r1-against",
        "accessible": "a6-r1-against",
        "differenceClass": "parity"
      },
      {
        "task": "6",
        "id": "r2-for",
        "obligation": "believable half of the Falsified Exemption",
        "student": "t6-r2-for",
        "accessible": "worked example",
        "differenceClass": "declared-reduction"
      },
      {
        "task": "6",
        "id": "r2-against",
        "obligation": "where the Falsified Exemption fails",
        "student": "t6-r2-against",
        "accessible": "a6-r2-against",
        "differenceClass": "parity"
      },
      {
        "task": "6",
        "id": "r3-for",
        "obligation": "believable half of the Diagnosis Record",
        "student": "t6-r3-for",
        "accessible": "a6-r3-for",
        "differenceClass": "parity"
      },
      {
        "task": "6",
        "id": "r3-against",
        "obligation": "the Diagnosis Record's limit",
        "student": "t6-r3-against",
        "accessible": "a6-r3-against",
        "differenceClass": "parity"
      },
      {
        "task": "6",
        "id": "best",
        "obligation": "the best-supported record",
        "student": "t6-best",
        "accessible": "a6-best",
        "differenceClass": "parity"
      },
      {
        "task": "7",
        "id": "record",
        "obligation": "name the best-supported record and what it says happened",
        "student": "t7-record",
        "accessible": "a7-record",
        "differenceClass": "chunking"
      },
      {
        "task": "7",
        "id": "chronology",
        "obligation": "the chronology with years",
        "student": "t7-chronology",
        "accessible": "a7-chronology",
        "differenceClass": "chunking"
      },
      {
        "task": "7",
        "id": "sources",
        "obligation": "at least two case sources and what each adds",
        "student": "t7-sources",
        "accessible": "a7-sources",
        "differenceClass": "chunking"
      },
      {
        "task": "7",
        "id": "rejection",
        "obligation": "one rejected competitor and the evidence",
        "student": "t7-rejection",
        "accessible": "a7-rejection",
        "differenceClass": "chunking"
      },
      {
        "task": "7",
        "id": "limitation",
        "obligation": "one thing the evidence does not settle",
        "student": "t7-limitation",
        "accessible": "a7-limitation",
        "differenceClass": "chunking"
      },
      {
        "task": "8",
        "id": "supports",
        "obligation": "one documented finding with organisms and stated conditions",
        "student": "t8-supports",
        "accessible": "a8-supports",
        "differenceClass": "chunking"
      },
      {
        "task": "8",
        "id": "not-proven",
        "obligation": "one reasoned non-proof about the fictional case",
        "student": "t8-not-proven",
        "accessible": "a8-not-proven",
        "differenceClass": "chunking"
      },
      {
        "task": "8",
        "id": "worth",
        "obligation": "what a real analogy is still worth",
        "student": "t8-worth",
        "accessible": "a8-worth",
        "differenceClass": "chunking"
      }
    ]
  },
  "accessibleAdaptations": [
    {
      "id": "t3-sources-supplied-and-schematic-row-modelled",
      "task": "3",
      "what": "The 'which sources' column is supplied for all four rows, and the CURRICULUM-ORIGINAL SCHEMATIC row is answered in full as a worked example.",
      "effect": "The learner completes six cells rather than twelve, and still answers both the fictional and the documented rows and the marked interpretation row independently.",
      "whyNotALeak": "The reduced row is the one that establishes nothing on its own, and source attribution is bookkeeping rather than the assessed reasoning. Every row that carries the case is still the learner's.",
      "declaredIn": "accessible-bloom-06"
    },
    {
      "id": "t4-timeline-partly-supplied",
      "task": "4",
      "what": "Two of the four attribution rows are supplied: the 2288 ratification and the 2299 telemetry-and-diagnosis pair.",
      "effect": "The learner attributes the bio-scan and the 2300 amendment, and answers Parts B and C in full.",
      "whyNotALeak": "The reasoning-critical attribution — that the amendment is reported by two independent sources — is left to the learner, and Part C, the hinge of the case, is untouched.",
      "declaredIn": "accessible-bloom-07"
    },
    {
      "id": "t5-provenance-row-modelled",
      "task": "5",
      "what": "The provenance row is answered as a worked example.",
      "effect": "The learner completes three of the four checks, including both that carry the case.",
      "whyNotALeak": "The modelled row is the one that establishes a fact about the document rather than about its claim. The substantive corroboration and chronology conflict is still the learner's to find.",
      "declaredIn": "accessible-bloom-08"
    },
    {
      "id": "t6-one-believable-half-modelled",
      "task": "6",
      "what": "One cell is modelled: the believable half of the Falsified Exemption, a record that fails.",
      "effect": "The learner completes five of the six cells and makes the choice.",
      "whyNotALeak": "The modelled cell belongs to a rejected competitor and is its believable half rather than its failure, so no rejection and no choice is supplied. The Diagnosis Record's cells are untouched in both editions.",
      "declaredIn": "accessible-bloom-09"
    },
    {
      "id": "t8-outside-case-worked-example",
      "task": "8",
      "what": "A worked example shows the boundary move using desert plants and a novel — a subject from outside this case entirely.",
      "effect": "The learner sees the shape of a correct answer without any part of the assessed answer being supplied.",
      "whyNotALeak": "The example uses neither the karreth, the studies on Source F, nor any content from this case. Both assessed columns and the closing response remain identical obligations.",
      "declaredIn": "accessible-bloom-10"
    }
  ],
  "semanticInvariants": {
    "scanScope": {
      "roles": [
        "student",
        "teacher",
        "answer",
        "accessible"
      ],
      "unit": "one proposition inside one paragraph-level container",
      "rule": "A class fires only when its subject register and one of its patterns match the same proposition and no declared qualifier is present in it.",
      "exemptionAttribute": "data-semantic-exemption",
      "designNote": "Exemptions are concept-scoped rather than blanket: an exempt subtree is removed from its parent block and scanned separately with only the concepts its own exemption declares, so an exemption that allows two classes cannot quietly excuse the other three."
    },
    "exemptions": [
      {
        "id": "teacher-misconception",
        "roles": [
          "teacher"
        ],
        "purpose": "The Teacher Guide must be able to name the misconceptions it teaches against, verbatim, in order to be usable.",
        "allowedConcepts": [
          "realResearchProvesKarreth",
          "fictionalValueAsRealMeasurement",
          "radiosynthesisSettled",
          "toleranceIsDependency",
          "appearanceProvesAuthenticity"
        ]
      },
      {
        "id": "answer-key-tested-claim",
        "roles": [
          "answer"
        ],
        "purpose": "The Answer Key must be able to restate a candidate record's claim in order to explain why it fails.",
        "allowedConcepts": [
          "realResearchProvesKarreth",
          "appearanceProvesAuthenticity"
        ]
      },
      {
        "id": "answer-key-floor",
        "roles": [
          "answer"
        ],
        "purpose": "The Answer Key's refusal floors must name the five claims they refuse.",
        "allowedConcepts": [
          "realResearchProvesKarreth",
          "fictionalValueAsRealMeasurement",
          "radiosynthesisSettled",
          "toleranceIsDependency",
          "appearanceProvesAuthenticity"
        ]
      }
    ],
    "structuralExemptSelectors": [
      {
        "selector": "[data-fictional-data]",
        "allowedConcepts": [
          "fictionalValueAsRealMeasurement"
        ],
        "why": "An in-world instrument extract prints the case's own invented values. It is the game layer, and the packet marks it as such in words on the same card."
      },
      {
        "selector": "[data-record-claim]",
        "allowedConcepts": [
          "appearanceProvesAuthenticity"
        ],
        "why": "A marked candidate-record claim is a claim under test, printed so the learner can test it, and is not a curriculum assertion."
      }
    ]
  },
  "standards": {
    "directlyAssessed": [
      {
        "code": "C3 D3.2.6-8",
        "text": "Evaluate the credibility of a source by determining its relevance and intended use.",
        "where": "Task 3 determines what each source status is relevant to and can be used for; Task 5 evaluates one record's credibility against its own date, scope and corroboration.",
        "limit": "Six printed sources, one of them openly invented as a class."
      },
      {
        "code": "CCSS RH.6-8.8",
        "text": "Distinguish among fact, opinion, and reasoned judgment in a text.",
        "where": "Task 5 separates what a record shows from what it establishes; Task 6 separates each candidate record's claim from the evidence behind it; Task 8 separates a documented result from a research interpretation.",
        "limit": "A bounded printed set, not continuous text."
      }
    ],
    "supporting": [
      {
        "code": "C3 D2.His.14.6-8",
        "text": "Explain multiple causes and effects of events and developments in the past.",
        "where": "Task 4 builds the dated sequence and Task 7 states the chronology that explains why the Protocol changed.",
        "limit": "The events are supplied and the chronology is fictional; nothing here is an account of the past."
      },
      {
        "code": "CCSS WHST.6-8.1",
        "text": "Write arguments focused on discipline-specific content.",
        "where": "Task 7 is a five-part argument from evidence with a required rejection and limitation; Task 8 is a bounded claim about what research supports.",
        "limit": "Short structured parts, scored for reasoning rather than craft."
      }
    ],
    "contextual": [
      {
        "code": "Radiobiology",
        "text": "Radiobiology is contextual support only.",
        "where": "Source F is material the learner reasons about; no task asks a learner to explain radiation biology.",
        "limit": "Not a standards claim of any kind."
      }
    ],
    "ngss": "No NGSS performance expectation is claimed at any status. The case uses real radiation research as material to evaluate; no task asks a learner to construct a scientific explanation, develop or use a model of a natural system, or analyse and interpret scientific data. A case is not a science case because science appears in it, and this list is not to be inflated.",
    "rationale": "This is a fictional record and policy audit. The two directly assessed standards are the two the tasks actually measure: source credibility determined by relevance and intended use, and the distinction between fact, opinion and reasoned judgment. Chronology and argumentation are genuinely present but are supporting rather than direct — the events are supplied rather than researched, and the written product is five short structured parts rather than a sustained argument. Radiobiology is contextual and is claimed at no standards status at all."
  }
};
