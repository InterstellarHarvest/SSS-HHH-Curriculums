window.HHH_CAPSTONE_TASK_REGISTRY = {
  "schemaVersion": 1,
  "case": "HHH-C2-CAPSTONE",
  "runtimeId": "C2L6",
  "instructionalType": "CAPSTONE",
  "title": "The Source",
  "displayLabel": "Program Capstone",
  "version": "0.1",
  "status": "DRAFT",
  "ownerReviewStatus": "OWNER_REVIEW_NOT_STARTED",
  "editorShell": "1.0",
  "gameCommit": "d9fc16baf272cb543c29cbd0c06ec85efad60be8",
  "auditBaseline": "hhh/audit/HHH_MASTER_GAME_AUDIT_v0.1.md",
  "staticContentInventory": "hhh/audit/data/HHH_STATIC_CONTENT_INVENTORY_v0.1.json",
  "blueprint": "hhh/blueprint/HHH_CURRICULUM_BLUEPRINT_v1.0.md",
  "roles": {
    "student": 12,
    "teacher": 8,
    "answer": 6,
    "accessible": 15
  },
  "learningGoal": "Synthesize provenance, evidence, uncertainty and archive ethics when competing interpretations cannot be reduced to a single academically correct moral verdict: trace the chain that names an author of five forged records, audit what the learner's own Campaign 2 investigations established and could not establish, state the opposing thesis in a form its own supporters would accept, separate established evidence from interpretation, unresolved prediction and value judgment, and enter and justify an archive decision whose selected outcome is not itself a correctness criterion.",
  "guidingQuestion": "When the evidence cannot settle a contested question, what does an archive owe the people who will read the record next?",
  "culminatingProduct": "TAA Final Archive Deliberation — a six-part product whose parts stay visibly and semantically separate and are separately scored. A establishes the source from the provenance chain. B audits the Campaign 2 record using at least two interventions. C represents the ARS thesis fairly, including its strongest evidence. D represents the strongest countercase fairly. E states what the evidence cannot settle and why. F selects exactly one of the three runtime archive dispositions and justifies it from B, C, D and E. Any of the three dispositions may earn full credit; the selected moral or policy outcome is not a correctness criterion and appears on no rubric row. Canonical CER is deliberately not used; see cerDecision.",
  "conceptualDistinction": "This unit holds four kinds of statement that may be compared and may never be collapsed into one another: what the case establishes, what a reader interprets it to mean, what the available evidence cannot settle, and what someone judges ought to happen. The Study's thesis contains all four and its persuasive force comes from their being fused. The countercase has the same structure and the same temptation. Provenance sits across all of it and settles only one question: who wrote the records. A learner who treats naming the forger as answering the question has made the error the whole Capstone exists to prevent.",
  "cerDecision": {
    "id": "capstone-cer-not-used-v1.0",
    "decision": "CER_NOT_USED",
    "reasonCode": "STRUCTURAL_MISMATCH",
    "blueprintProduct": "evidence-based archive decision/deliberation (Blueprint, Program Capstone) and capstone deliberation (Blueprint 9.7)",
    "rationale": "Canonical CER is not used for this unit because it assesses several obligations that must remain separately visible and separately scored: establishing provenance, cross-case evidence synthesis, fair representation of the opposing thesis, separation of evidence from interpretation and value, uncertainty and limitation, and the final archive decision with its justification. A single Claim/Evidence/Reasoning stack would collapse those six obligations into one claim with one homogeneous evidence pool behind it, and would thereby imply that one evidence pool settles one academically correct claim. That implication is precisely what the Blueprint forbids for this unit: no moral option is keyed as academically correct, and deliberation must not become a hidden multiple-choice key. The TAA Final Archive Deliberation therefore keeps six separately titled, separately bordered parts.",
    "precedent": "HHH Campaign 1 Core Case 06 declined canonical CER on the Blueprint ground that its culminating product was named as something other than CER; the Campaign 1 Synthesis and Campaign 2 Core Cases 07 to 12 each followed it for their own named products. This unit follows that established precedent rather than inventing a new one, and records its own reason code.",
    "enforcement": "No role renders the shared canonical CER component, and no role declares a CER contract. No Accessible CER page exists, because CER is not part of this unit.",
    "prohibitedSelectors": [
      "[data-cer-contract]",
      ".canonical-cer",
      ".cer-stack",
      "[data-accessible-cer-page]",
      "[data-student-cer-page]"
    ]
  },
  "sourceArchitecture": {
    "id": "capstone-source-architecture-v1.0",
    "rule": "Three categories are declared in markup and printed in words on learner page 1, and no role merges them. Fictional Capstone evidence settles questions inside the story and never establishes a fact about the real world. Prior-case recap material is curriculum-authored summary of released cases and is not a new primary source. Curriculum-original schematics organise material and are not evidence.",
    "categories": [
      {
        "id": "fictional-capstone",
        "label": "FICTIONAL CAPSTONE EVIDENCE",
        "attribute": "fictional-capstone",
        "covers": [
          "Sources A to F",
          "the Agricultural Regression Study",
          "Virel",
          "Concord politics",
          "the five forgeries",
          "the three final archive entries"
        ],
        "rule": "Written for the game. Establishes what is true inside the story and nothing about the real world."
      },
      {
        "id": "prior-case-recap",
        "label": "PRIOR-CASE RECAP",
        "attribute": "prior-case-recap",
        "covers": [
          "the Case 07 method card",
          "the five intervention recaps"
        ],
        "rule": "Curriculum-authored summary of an already released and certified case. Each recap preserves the source-status distinction its own case established rather than flattening all prior evidence into one category. A recap is not a new primary source, introduces no new factual claim, and launches no new research."
      },
      {
        "id": "curriculum-model",
        "label": "CURRICULUM-ORIGINAL SCHEMATIC",
        "attribute": "curriculum-model",
        "covers": [
          "Figures 1 to 4"
        ],
        "rule": "Organises material the sources already supply. Not evidence."
      }
    ],
    "valuesAreNotSources": "Interpretation and value judgments appear throughout this unit and are deliberately NOT a source category. No role presents a policy preference or a moral judgment as a source. The ARS thesis contains a factual premise, a prediction and a value, and Tasks 4 and 5 exist to keep those three separable.",
    "noNewEvidenceRule": "Every factual statement in every recap is carried forward from the released Case 07 to Case 12 packages and the reviewed runtime baseline. This unit introduces no new external factual claim and launches no new source research."
  },
  "runtimeDependency": {
    "id": "capstone-runtime-dependency-v1.0",
    "auditedGameCommit": "9b8545ed6ecf98b337326390400076e36789e056",
    "reviewedRuntimeCommit": "d9fc16baf272cb543c29cbd0c06ec85efad60be8",
    "currentGameMain": "d0a4104dfa837ab1b44905a460b941022ba108e1",
    "gameModificationRequired": false,
    "provenanceSeparationRule": "Three distinct game provenance facts. The Phase 1 audited baseline is the commit the Master Game Audit examined. The reviewed runtime commit is the baseline this unit's evidence was extracted and verified against, and is the Capstone runtime pin. Current game main is a documentation-only direct child of the reviewed runtime commit and changes no Capstone gameplay or data. None of the three may be silently overwritten with another.",
    "requiredStrandCount": 5,
    "insightStrandCount": 2,
    "resolvedFindings": [
      {
        "findingId": "HHH-GAME-C2L6-001",
        "status": "RESOLVED_VERIFIED",
        "resolvedGameCommit": "d9fc16baf272cb543c29cbd0c06ec85efad60be8",
        "note": "Resolved and verified before this work began. Its subject matter is the runtime's closing real-world seed-vault analogy, which this unit does not carry as assessed evidence in any learner edition. See svalbardBoundary."
      }
    ],
    "optionalRuntimeSourceElevated": {
      "sourceId": "virel",
      "runtimeStatus": "optional insight evidence",
      "curriculumStatus": "REQUIRED in both learner editions",
      "reason": "Fair representation of the opposing thesis is an assessed criterion. The opposition's strongest evidence cannot be optional for the learner who has to represent it."
    },
    "optionalRuntimeSourceNotElevated": {
      "sourceId": "concord_shadow",
      "runtimeStatus": "optional insight evidence",
      "curriculumStatus": "ABSENT from every role",
      "reason": "No assessed answer depends on it, and printing an unassessed card invites learners to spend time fitting it into an answer that does not want it."
    },
    "rule": "This unit does not modify the game, does not reopen the game audit, does not initiate remediation, and leaves the shared remediation tracker untouched.",
    "prohibitedRuntimeIdentifiers": [
      "trace_followed",
      "reachback_mapped",
      "study_identified",
      "works_assembled",
      "thesis_heard",
      "quarantine_seen",
      "concord_shadow",
      "solutionChoice",
      "hhh_campaign_2_data.js"
    ]
  },
  "tasks": [
    {
      "id": "CAP-T1",
      "number": "1",
      "semanticLabel": "CAPSTONE VOCABULARY",
      "icon": "ph-book",
      "title": "Build the Capstone Vocabulary",
      "description": "Apply the eight terms this deliberation cannot be performed without to the things they name.",
      "instructionalPurpose": "Establish only the eight terms the reasoning needs, with their definitions printed beside them in alphabetical order. The load-bearing pair is uncertainty and value judgment, because Task 5 turns entirely on the difference between them; provenance is the term Task 2 is written in; counterclaim is what Task 4 asks the learner to build. No exact-match word bank is used and none is authorised: the definitions are on the page, so the activity is application rather than constrained recall.",
      "provenance": [
        "Curriculum-authored working definitions",
        "Terminology as used in the released Campaign 2 packages and in the audited runtime"
      ],
      "responseType": "eight applied term placements",
      "answerScope": "One term per statement, applied to a thing in this deliberation, with the eight definitions printed above.",
      "pagePlacement": {
        "student": "student-source-02",
        "answer": "answer-key-01",
        "accessible": "accessible-source-02",
        "teacher": "teacher-guide-03"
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
      "id": "CAP-T2",
      "number": "2",
      "semanticLabel": "PROVENANCE CHAIN",
      "icon": "ph-nodes",
      "title": "Trace the Source",
      "description": "Rebuild the five-link chain that names the forger, and state what each link establishes.",
      "instructionalPurpose": "Provenance before argument. The learner reconstructs TRACE, METHOD, IDENTITY, WORKS and MOTIVE from the source cards, then answers the two questions that keep provenance honest: which link the chain cannot lose, and what a completed chain still does not prove. The second closing prompt is the one that carries the Capstone: authorship is not correctness, and a learner who cannot separate them will write a Task 6 entry that treats naming the forger as answering the question.",
      "provenance": [
        "Sources A, B, C, D and E",
        "Figure 1"
      ],
      "responseType": "five source placements, five establishment phrases, two short responses",
      "answerScope": "One source letter and one establishment phrase per link, plus the link the chain cannot lose and one thing provenance does not settle.",
      "pagePlacement": {
        "student": "student-source-05",
        "answer": "answer-key-01",
        "accessible": "accessible-source-05",
        "teacher": "teacher-guide-03"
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
      "id": "CAP-T3",
      "number": "3",
      "semanticLabel": "CROSS-CASE LEDGER",
      "icon": "ph-scales",
      "title": "Audit the Five Forgeries",
      "description": "Name a genuine limitation and a genuine contribution for each of the five interventions.",
      "instructionalPurpose": "The cross-case evidence criterion is built here. Each row supplies what the forgery claimed and what the case established; the learner supplies the limit and the contribution. The limitation column is the assessed half: a learner who writes “it is fictional” five times has made one observation, not five audits, and the Answer Key refuses it as the only limit offered. The closing prompt recovers Case 07, which is the method rather than an intervention and therefore has no row.",
      "provenance": [
        "The Case 07 method card",
        "The five prior-case recap cards",
        "Figure 2"
      ],
      "responseType": "ten short phrases and one short response",
      "answerScope": "One case-specific limitation and one case-specific contribution per intervention, plus what Case 07 contributes that no intervention does.",
      "pagePlacement": {
        "student": "student-source-07",
        "answer": "answer-key-02",
        "accessible": "accessible-source-08",
        "teacher": "teacher-guide-03"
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
      "id": "CAP-T4",
      "number": "4",
      "semanticLabel": "BOTH ARGUMENTS",
      "icon": "ph-diagnosis",
      "title": "Represent Both Arguments Fairly",
      "description": "Build the ARS thesis and the countercase at full strength, then state the thesis so its own supporters would accept it.",
      "instructionalPurpose": "The fair-representation criterion is built here, and 4g is where it is actually assessed. Splitting each side into premise, prediction and value is what makes Task 5 possible: a learner who has already separated the Study's factual premise from its prediction and its value cannot then treat the whole thesis as one kind of claim. The fairness sentence is scored on whether a delegate would sign it, which is a standard a learner cannot meet by agreeing or by disagreeing.",
      "provenance": [
        "Source E",
        "Source F",
        "The Campaign 2 ledger"
      ],
      "responseType": "six short responses and one fairness sentence",
      "answerScope": "A separable premise, prediction and value for each side, and one sentence stating the opposing thesis without editorialising.",
      "pagePlacement": {
        "student": "student-source-08",
        "answer": "answer-key-03",
        "accessible": "accessible-source-09",
        "teacher": "teacher-guide-03"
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
      "id": "CAP-T5",
      "number": "5",
      "semanticLabel": "SEPARATION ORGANIZER",
      "icon": "ph-flow",
      "title": "Separate Evidence, Uncertainty, and Values",
      "description": "Sort ten statements into evidence, interpretation, uncertainty and value, then say what would move one and why one cannot move.",
      "instructionalPurpose": "This is where the class discovers why the question cannot be settled. Four lanes, deliberately not drawn as one confidence ladder and deliberately not weighted: the three final entries are never scored numerically and nothing here supplies a scoring scheme for them. The two closing prompts assess the distinction the whole Capstone rests on — that an uncertainty is not a falsehood, and that a value judgment is not a weak fact.",
      "provenance": [
        "Sources B, C, E and F",
        "The Campaign 2 ledger",
        "Figure 3"
      ],
      "responseType": "ten lane placements and two short responses",
      "answerScope": "One lane per statement, plus what evidence would move one uncertainty and why the value lane is not merely opinion.",
      "pagePlacement": {
        "student": "student-source-09",
        "answer": "answer-key-04",
        "accessible": "accessible-source-11",
        "teacher": "teacher-guide-04"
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
      "id": "CAP-T6",
      "number": "6",
      "semanticLabel": "FINAL ARCHIVE DELIBERATION",
      "icon": "ph-ticket",
      "title": "Make the Final Archive Entry",
      "description": "Complete the six obligations of the TAA Final Archive Deliberation and justify the entry selected.",
      "instructionalPurpose": "The culminating assessment. Six obligations are separately titled, separately bordered and separately scored precisely so that the product cannot collapse into one opinion with evidence piled behind it. Parts A to E do not depend on the entry and are written before it is chosen. Part F selects one of the three runtime dispositions and justifies it. No disposition is keyed, all three carry full-credit models at the same reasoning floor, and the selected outcome is not a rubric criterion.",
      "provenance": [
        "All six sources",
        "The Campaign 2 ledger",
        "Figures 1 to 4",
        "The learner's own Tasks 3, 4 and 5"
      ],
      "responseType": "five obligation responses, one bounded three-way selection, one justification",
      "answerScope": "One response per obligation; exactly one of the three archive entries marked; and a justification that uses cross-case evidence, provenance reasoning, the opposing thesis and a named limitation.",
      "pagePlacement": {
        "student": "student-source-10",
        "answer": "answer-key-05",
        "accessible": "accessible-source-13",
        "teacher": "teacher-guide-04"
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
      "id": "CAP-T7",
      "number": "7",
      "semanticLabel": "TRANSFER",
      "icon": "ph-wrench",
      "title": "What Does an Archive Owe the Future?",
      "description": "State a transferable rule for an archive holding a contested question its evidence cannot settle.",
      "instructionalPurpose": "Transfer, not recall. The prompt names ordinary record-keeping bodies rather than the Study, and both learner editions state explicitly that restating the Task 6 entry is not an answer. The cost question is the assessed half: a rule offered with no cost has not been reasoned about, and the Answer Key refuses 'nothing'.",
      "provenance": [
        "The learner's own reasoning across Tasks 2 to 6"
      ],
      "responseType": "four short responses",
      "answerScope": "One rule, what it protects, what it costs, and how a later reader would detect its failure.",
      "pagePlacement": {
        "student": "student-source-12",
        "answer": "answer-key-06",
        "accessible": "accessible-source-15",
        "teacher": "teacher-guide-04"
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
  "priorCaseLedger": [
    {
      "id": "case07",
      "case": "HHH-C2-CASE07",
      "label": "Case 07",
      "title": "The Audit",
      "role": "METHOD",
      "established": "Of two competing reports, the pristine one — complete, professional, internally coherent — was the false one. Authenticity is decided by provenance, transmission and corroboration, not by how finished a document looks.",
      "contributes": "The audit method every row below is tested with: a flawless finish is a reason to look closer, never a test of authenticity; provenance and independent corroboration do the evidentiary work."
    },
    {
      "id": "case08",
      "case": "HHH-C2-CASE08",
      "label": "Case 08",
      "title": "The Floating Gardens",
      "role": "INTERVENTION 1",
      "interventionNumber": 1,
      "setting": "Tenochtitlan, 1487",
      "crossing": "knowledge crossing generations and cultures",
      "forgery": "A buried account claiming the floating gardens collapsed — salt in the plots, fouled canals, a valley exhausted.",
      "established": "The chinampa system worked: made land, managed water, soil renewed each season from canal mud. The buried account named no plot, no season and no keeper, while every other record in that case named its plots.",
      "sourceStatus": "The in-world records are fictional. What a chinampa is rests on documented real-world sources printed in that case."
    },
    {
      "id": "case09",
      "case": "HHH-C2-CASE09",
      "label": "Case 09",
      "title": "The Seeds They Kept",
      "role": "INTERVENTION 2",
      "interventionNumber": 2,
      "setting": "Leningrad, 1941–42",
      "crossing": "knowledge preserved across a catastrophe",
      "forgery": "A typed Consumption Report claiming the staff ate the collections under emergency authorisation, witnessed on site by the director.",
      "established": "The seeds were not eaten. Accession records and corroborating documentation support the collection’s continuity. The report’s paper, typeface and aging ink were all correct — and it carried no trace of the winter it claimed to describe.",
      "sourceStatus": "Fictional in-world records. The real Institute and its wartime history rest on documented sources printed in that case."
    },
    {
      "id": "case10",
      "case": "HHH-C2-CASE10",
      "label": "Case 10",
      "title": "The Quiet Billion",
      "role": "INTERVENTION 3",
      "interventionNumber": 3,
      "setting": "Mexico and South Asia, the 1960s",
      "crossing": "knowledge crossing between nations",
      "forgery": "A Failure Report claiming the semi-dwarf wheat failed, recommending that the seed stock be destroyed.",
      "established": "The wheat stood and production rose. But the rise ran on several conditions at once — varieties, fertiliser, irrigation, institutions and policy — and no source in that case supports the claim that one variety or one man “saved a billion lives”.",
      "sourceStatus": "Fictional in-world records, set against documented real-world production data and published retrospectives printed in that case."
    },
    {
      "id": "case11",
      "case": "HHH-C2-CASE11",
      "label": "Case 11",
      "title": "The Bloom That Needed Poison",
      "role": "INTERVENTION 4",
      "interventionNumber": 4,
      "setting": "Concord space, 2288–2301",
      "crossing": "the first crossing between species",
      "forgery": "A Ratification Record dated eleven years before the diagnosis it claimed to answer — an exemption that never happened.",
      "established": "The karreth bloom was dying inside a flawless vault because a universal shielding rule had removed the low-level radiation it needed to live. The Concord bent its own universal rule for one organism.",
      "sourceStatus": "Fictional policy records. The radiation biology in that case is a real-world analogy and establishes nothing about the karreth."
    },
    {
      "id": "case12",
      "case": "HHH-C2-CASE12",
      "label": "Case 12",
      "title": "The Living Record",
      "role": "INTERVENTION 5",
      "interventionNumber": 5,
      "setting": "First Garden, Earth, 2387",
      "crossing": "three species reading one soil together",
      "forgery": "A live overwrite being written over the summit record while the delegates still spoke — a bare verdict (methods failed, no fix found, the decline is natural) with no working, no author and no timestamp.",
      "established": "The garden’s deliberately cultivated network had been severed between the terraces. Three species reading the soil by three unrelated methods converged on the same diagnosis. The genuine record showed its working; the overwrite showed none.",
      "sourceStatus": "Fictional case evidence. The real mycorrhizal science printed in that case is separately statused and establishes nothing about the garden."
    }
  ],
  "recapContract": {
    "id": "capstone-recap-v1.0",
    "rule": "All five Campaign 2 interventions appear as recap cards in both learner editions, together with the Case 07 method card. Each intervention recap prints its setting, the crossing it records, what the forgery claimed, what the released case established, and the source status that case assigned. No recap is given an explanatory formula that would create false equivalence with another, and no recap reprints its case.",
    "requiredFields": [
      "setting",
      "crossing",
      "forgery",
      "established",
      "sourceStatus"
    ],
    "enforcedRoles": [
      "student",
      "accessible"
    ],
    "campaignScope": "The assessed cross-case core is Campaign 2. No task requires Campaign 1 packet evidence. The runtime delegate alludes to earlier agricultural history; the printable synthesis uses the Campaign 2 progression and the five-forgery ledger only.",
    "case07Rule": "Case 07 is the audit method rather than an intervention and therefore has no ledger row in Task 3. It is recovered by the task's closing prompt, which asks what it contributes that no intervention does."
  },
  "memoryIndependenceContract": {
    "id": "capstone-memory-independence-v1.0",
    "rule": "No task in either learner edition requires recall of an earlier packet or requires an earlier packet to be open. Every fact a task needs is printed in this packet, and both learner editions say so in the directions that introduce the ledger.",
    "enforcedRoles": [
      "student",
      "accessible"
    ]
  },
  "outcomeNeutralityContract": {
    "id": "capstone-outcome-neutrality-v1.0",
    "rule": "The three runtime dispositions are presented, keyed and scored as equals. No role marks, styles, orders or scores one as preferred or correct. The Answer Key supplies three full-credit models at the same reasoning floor and states that it has no preferred entry. The analytic rubric contains no criterion naming an outcome.",
    "dispositions": [
      {
        "id": "end",
        "label": "THE CHAIN MUST END",
        "sub": "Concede the thesis. Knowledge stays species-bound."
      },
      {
        "id": "hold",
        "label": "THE CHAIN MUST HOLD",
        "sub": "Sharing is worth the risk. The record stays open."
      },
      {
        "id": "record",
        "label": "THE RECORD, NOT THE VERDICT",
        "sub": "Preserve both arguments, unresolved, for every archivist to come."
      }
    ],
    "presentationRule": "All three entries are drawn with identical border, background, padding, width and type in every role and in grayscale. No success or failure colour is used anywhere in the decision control or in Figure 4, and each column of Figure 4 carries a stated cost and a stated assumption as well as a stated protection.",
    "noWeightingRule": "The three entries are never numerically weighted or scored, and no confidence ladder, ranking or point value is attached to them in any role.",
    "teacherRule": "The Teacher Guide states plainly that no ending is correct, warns against steering the class toward THE RECORD, NOT THE VERDICT because some runtime dialogue is warmest about it, and states that the distribution of entries in a class carries no information about the quality of the work.",
    "gradingCommentaryPlacement": "All grading-policy commentary lives in the Teacher Guide and the Answer Key. No Student or Accessible page states that a prompt is ungraded, unscored or not graded for correctness."
  },
  "fairRepresentationContract": {
    "id": "capstone-fair-representation-v1.0",
    "rule": "The ARS thesis is presented at full strength with its strongest evidence, in its own voice, without editorial marking. Task 4g assesses whether the learner can state it in a form its own supporters would accept as accurate, and the Answer Key refuses a sentence that smuggles in the refutation.",
    "requiredOppositionEvidence": "virel",
    "prohibited": [
      "presenting the Study as motivated by greed, spite or malice",
      "printing the thesis only in order to dismiss it",
      "treating the Study's charter or legality as proof that its thesis is correct",
      "treating one Virel event as proof that all sharing is unsafe",
      "treating the five audited crossings as proof that all future exchange is safe"
    ]
  },
  "figureContract": {
    "rule": "Every figure is deterministic HTML and CSS, declares its instructional purpose, carries a concise source-status band, states its own rule in printed words, and supplies an extended accessible description naming every relationship it draws. No figure depends on hue, and every figure reads identically in grayscale.",
    "noGeographicMap": true,
    "noGenerativeImagery": true,
    "noDecorativePortrait": true,
    "grayscaleRule": "Meaning is carried by printed words and structure; colour is decoration only.",
    "figures": [
      {
        "id": "fig-chain",
        "number": 1,
        "family": "H12 · provenance ledger",
        "purpose": "Order the five links of the provenance chain and state what each one adds.",
        "selector": "[data-provenance-chain]"
      },
      {
        "id": "fig-ledger",
        "number": 2,
        "family": "H12 · cross-case forgery ledger",
        "purpose": "Place the five interventions on the knowledge chain and show that every cut sits at a crossing point.",
        "selector": "[data-forgery-ledger]"
      },
      {
        "id": "fig-lanes",
        "number": 3,
        "family": "evidence / interpretation / value separation organizer",
        "purpose": "Separate four kinds of statement without drawing them as one confidence ladder.",
        "selector": "[data-separation-organizer]"
      },
      {
        "id": "fig-matrix",
        "number": 4,
        "family": "competing-values matrix",
        "purpose": "Ask the same three questions of all three archive entries, without ranking them.",
        "selector": "[data-values-matrix]"
      }
    ]
  },
  "noGameRoute": {
    "rule": "The Capstone is completely teachable without gameplay. Both learner editions carry the full Capstone source set, the five-forgery recap ledger, the Case 07 method card, the Virel evidence and the three archive entries with what each protects and costs. No assessed answer depends on gameplay-only evidence.",
    "requiredStrands": [
      "nova-trace",
      "write-path",
      "registry",
      "platform",
      "delegate",
      "virel",
      "case08",
      "case09",
      "case10",
      "case11",
      "case12",
      "case07"
    ],
    "assessedStrandCount": 12,
    "requiredInRoles": [
      "student",
      "accessible"
    ],
    "gameRouteIsOptional": true,
    "prohibited": [
      "a Campaign 2 direct-launch mode",
      "injected save state",
      "a teacher level selector",
      "a developer shortcut",
      "any game bypass",
      "any assessed answer that depends on gameplay-only evidence"
    ],
    "teacherMustProvide": [
      "both routes stated explicitly on the launch sheet",
      "a complete printed evidence digest",
      "a statement that gameplay time is additional and teacher-managed",
      "a statement that no shortcut into C2 L6 exists or is needed"
    ]
  },
  "timedRoute": {
    "id": "capstone-two-period-route",
    "routeName": "Two-period capstone route",
    "periods": 2,
    "rule": "The Capstone is explicitly multi-period. Periods are stated rather than minutes, because the route carries a cross-case recap the earlier cases did not need. Gameplay time, where a class chooses the optional game route, sits outside both assessed periods.",
    "periodOne": {
      "name": "Source and provenance chain, the Campaign 2 ledger, both arguments",
      "tasks": [
        "1",
        "2",
        "3",
        "4"
      ],
      "collection": "Task 4, and specifically the 4g fairness sentence, is collected at the end of Period 1."
    },
    "periodTwo": {
      "name": "Evidence, uncertainty and values; the final deliberation; transfer",
      "tasks": [
        "5",
        "6",
        "7"
      ],
      "collection": "Tasks 5 and 6 are collected together; the six parts of Task 6 are scored separately. Task 7 may be collected later."
    },
    "extension": {
      "rule": "Optional gameplay to C2 L6 is an extension and is not part of the assessed route."
    }
  },
  "vocabulary": [
    {
      "term": "archive ethics",
      "definition": "The rules a record-keeping body follows about what to preserve, what to disclose, and whose interests the record serves."
    },
    {
      "term": "counterclaim",
      "definition": "The strongest opposing position, stated in the form its own supporters would accept as accurate."
    },
    {
      "term": "interpretation",
      "definition": "A reading of what evidence means. Two careful people can read the same evidence differently and both be reasoning honestly."
    },
    {
      "term": "provenance",
      "definition": "The traceable chain of origin, custody and transmission of a record — where it came from and through whose hands it passed."
    },
    {
      "term": "quarantine",
      "definition": "A restriction that isolates a place or population to keep something from spreading beyond it."
    },
    {
      "term": "stewardship",
      "definition": "Responsibility for something held on behalf of others, including people who do not exist yet."
    },
    {
      "term": "uncertainty",
      "definition": "The part of a question the available evidence cannot settle. Naming it is a finding, not a failure."
    },
    {
      "term": "value judgment",
      "definition": "A conclusion about what matters or what ought to be done. Evidence can inform it; evidence alone cannot decide it."
    }
  ],
  "vocabularyOrderRule": "Displayed alphabetically by term in both learner editions, per the Content Ordering and Accessible Flow amendment. The terms form no essential sequence, so no exception is claimed.",
  "vocabularyBankDecision": "No exact-match word bank is used and none is authorised. All eight definitions are printed beside the applied statements in both learner editions, so the activity is application rather than constrained recall and a bank would add nothing but a second copy of the answers. The Accessible edition adds a locating cue under each statement instead, which reduces search without reducing the operation.",
  "caseSources": [
    {
      "id": "nova-trace",
      "printedLabel": "A",
      "category": "fictional-capstone",
      "strand": "TRACE",
      "title": "Dr. Nova’s residue trace",
      "sublabel": "IN-WORLD TESTIMONY",
      "what": "An Archive scientist reports two years of work on the one forgery that was interrupted before it could seal itself. Dr. Nova, the Archive and the year 2389 were written for a game.",
      "establishes": "that the trail runs forward into the present rather than backward into history, and that it ends at a registered address.",
      "cannotEstablish": "who is at that address, or why they did it.",
      "requiredInLearnerEditions": true
    },
    {
      "id": "write-path",
      "printedLabel": "B",
      "category": "fictional-capstone",
      "strand": "METHOD",
      "title": "The write-path analysis",
      "sublabel": "IN-WORLD FORENSIC SCAN",
      "what": "The Archive’s own console, run against Dr. Nova’s residue. Every value in it is invented.",
      "establishes": "that all five forgeries have one author, and that the method was sanctioned archival write-access used from the present. Nobody trespassed and nobody travelled.",
      "cannotEstablish": "whose credentials these are. A matched signature names a hand, not a person.",
      "requiredInLearnerEditions": true
    },
    {
      "id": "registry",
      "printedLabel": "C",
      "category": "fictional-capstone",
      "strand": "IDENTITY",
      "title": "The Concord registry entry",
      "sublabel": "IN-WORLD REGISTRY RECORD",
      "what": "The credentials from Source B, put to the Concord’s registry of chartered bodies.",
      "establishes": "that the credentials belong to a chartered, funded, legally operating research body, and that its charter was granted in the decade after the karreth ruling you audited in Case 11.",
      "cannotEstablish": "anything about whether the Study’s argument is right. A lawful charter is not a correct thesis — and it is not a wrong one either.",
      "requiredInLearnerEditions": true
    },
    {
      "id": "platform",
      "printedLabel": "D",
      "category": "fictional-capstone",
      "strand": "WORKS",
      "title": "The evidence platform",
      "sublabel": "IN-WORLD CURATED DISPLAY",
      "what": "The Study’s own display, in the Study’s own chamber. Not hidden — arranged.",
      "establishes": "that the five forgeries are one deliberate programme, admitted and curated by its author, and that the targets were chosen: every point at which agricultural knowledge crossed a boundary.",
      "cannotEstablish": "whether the programme achieved anything it set out to achieve.",
      "requiredInLearnerEditions": true
    },
    {
      "id": "delegate",
      "printedLabel": "E",
      "category": "fictional-capstone",
      "strand": "MOTIVE",
      "title": "The ARS Delegate",
      "sublabel": "IN-WORLD TESTIMONY",
      "what": "The Study’s delegate answers every question put to them. This is their thesis in their own words.",
      "establishes": "the motive, in the Study’s own words; that the Study is not concealing; and that its argument has three separable parts — a factual premise, a prediction, and a value.",
      "cannotEstablish": "that the prediction is correct. A modelled arc of centuries cannot be checked from 2389.",
      "requiredInLearnerEditions": true
    },
    {
      "id": "virel",
      "printedLabel": "F",
      "category": "fictional-capstone",
      "strand": "THEIR EVIDENCE",
      "title": "The narrow viewport — Virel",
      "sublabel": "IN-WORLD OBSERVATION",
      "what": "A window in the chamber wall, positioned so that it faces the platform. Beyond it hangs one world.",
      "establishes": "that the Study’s argument rests on a harm that happened, not on nothing. One crossing, one catastrophe, ninety years of quarantine.",
      "cannotEstablish": "how often that happens, or whether every crossing carries that risk. One event is one event.",
      "requiredInLearnerEditions": true,
      "runtimeOptionalityNote": "Optional insight evidence in gameplay. It is REQUIRED in both learner editions because fair representation of the opposing thesis is an assessed criterion and the opposition's strongest evidence cannot be optional."
    }
  ],
  "answerKeyReachability": {
    "id": "capstone-answer-key-reachability-v1.0",
    "rule": "Every keyed field and subpart is answerable from evidence printed in the learner editions. No key entry requires gameplay, an earlier packet, a real-world source, or the optional runtime insight this unit does not print.",
    "assessedTasks": [
      "1",
      "2",
      "3",
      "4",
      "5",
      "6",
      "7"
    ],
    "keyedSubpartRule": "Every keyable Student field and subpart receives a completed exemplar, and every exemplar preserves the Student task's exact number and title.",
    "task6Rule": "Parts A to E are modelled once because they do not depend on the entry selected. Part F is modelled three times, once for each runtime disposition, at the same reasoning floor. No disposition is keyed as correct, and the Answer Key states that it has no preferred entry.",
    "outcomeNotScoredRule": "Teacher-facing scoring guidance in both the Answer Key and the Teacher Guide states explicitly that the selected outcome is not scored for correctness, and names the six things that are scored.",
    "forbiddenOffRouteEvidence": [
      "gameplay-only evidence",
      "Campaign 1 packet evidence",
      "external real-world sources"
    ]
  },
  "editionResponseContract": {
    "rule": "Every assessed obligation exists in both learner editions and is scored identically. The Accessible edition changes the route to the answer, never the answer space, and no Accessible response area is smaller than its Student counterpart for the same obligation.",
    "whyItExists": "The Accessible edition is authored alongside the Student edition rather than enlarged from it, and this block records what is genuinely different so that review can check the difference rather than the page count.",
    "culminationParityRule": "Task 6 keeps all six obligations, the same three archive entries and the same justification requirement in both editions. Nothing in the culminating deliberation is reduced.",
    "accessibleNotSmallerRule": "Accessible response minimum heights are equal to or greater than the Student minimums for the same obligation, in every case.",
    "differenceClasses": {
      "supplied": [
        "Task 2 source letters",
        "Task 3 contribution cells for interventions 2 and 3",
        "Task 5 lane placements for statements 1 and 6"
      ],
      "modelled": [
        "Task 2 TRACE link",
        "Task 3 intervention 1, both columns"
      ],
      "framed": [
        "every Task 4 part",
        "every Task 6 obligation",
        "every Task 7 part",
        "both Task 2 closing prompts",
        "both Task 5 closing prompts",
        "the Task 3 closing prompt"
      ],
      "bounded": [
        "Task 5 lane names printed in a Choose one bank",
        "Task 6 archive entries printed with what each protects and costs on the control itself"
      ],
      "cued": [
        "a locating cue under every Task 1 statement"
      ]
    }
  },
  "accessibleAdaptations": [
    {
      "task": "1",
      "adaptation": "t1-definition-cues",
      "reduces": "search across a two-column glossary",
      "preserves": "eight independent term applications"
    },
    {
      "task": "2",
      "adaptation": "t2-worked-example-and-supplied-letters",
      "reduces": "five source lookups and one modelled phrasing",
      "preserves": "four independent establishment judgments and both closing prompts"
    },
    {
      "task": "3",
      "adaptation": "t3-worked-row-and-prefilled-contributions",
      "reduces": "four of ten cells",
      "preserves": "every limitation cell except the worked example's, and the Case 07 prompt"
    },
    {
      "task": "4",
      "adaptation": "t4-sentence-frames-and-named-source-pointers",
      "reduces": "sentence construction and page searching",
      "preserves": "all six parts and the fairness sentence"
    },
    {
      "task": "5",
      "adaptation": "t5-bounded-lane-bank-and-two-worked-examples",
      "reduces": "open recall of the lane names and two of ten placements",
      "preserves": "eight independent placements and both closing prompts"
    },
    {
      "task": "6",
      "adaptation": "t6-obligation-frames-and-bullet-responses",
      "reduces": "sentence construction and holding the three entries in working memory",
      "preserves": "all six obligations, the three-way selection and the full justification"
    },
    {
      "task": "7",
      "adaptation": "t7-sentence-frames",
      "reduces": "sentence construction",
      "preserves": "all four transfer parts"
    }
  ],
  "digitalRecordabilityContract": {
    "rule": "Every printable choose, select, classify or mark action has a persistent, keyboard-operable response control in both learner editions. The three-way archive selection is implemented as three identically drawn option rows, each carrying its own persisted mark control, so that the selection is recordable in fill mode and no option is privileged by its control.",
    "markableSelectors": [
      "[data-decision-options] .dc-cell",
      ".lane-table .ln-cell",
      ".chain-table .src-cell"
    ]
  },
  "svalbardBoundary": {
    "id": "capstone-svalbard-boundary-v1.0",
    "decision": "EXCLUDED_FROM_ASSESSED_STUDENT_CORE",
    "rule": "The runtime's closing real-world seed-vault analogy is not used as assessed Student or Accessible evidence, appears in no learner edition, and is named in no learner-facing page. It is not required by the Blueprint, it adds a time-sensitive real-world layer, and it could misleadingly appear to settle the fictional ARS debate.",
    "teacherTreatment": "One Teacher-only instructional boundary note states that the runtime's closing note ends with a real-world seed-vault analogy, that it is a real-world analogy only, that it is not part of the assessed evidence, that it appears nowhere in the learner editions, and that no real institution proves anything about the Study or about Virel. The note makes no time-sensitive claim, quotes no count, and therefore creates no new source-research burden.",
    "prohibitedInRoles": [
      "student",
      "accessible"
    ]
  },
  "semanticInvariants": {
    "scanScope": {
      "roles": [
        "student",
        "teacher",
        "answer",
        "accessible"
      ],
      "note": "Closed negative classes anchored to a named subject register, each requiring an affirmative and unnegated predicate. No class enumerates synonyms for an open concept."
    },
    "concepts": [
      {
        "id": "keyedMoralOutcome",
        "collapse": "a role asserting that one of the three archive entries is the correct, right, best or expected answer"
      },
      {
        "id": "arsCaricature",
        "collapse": "a role attributing greed, spite, malice or stupidity to the Agricultural Regression Study"
      },
      {
        "id": "charterProvesThesis",
        "collapse": "a role asserting that the Study's charter, funding or legality establishes that its thesis is correct"
      },
      {
        "id": "virelProvesAllSharingUnsafe",
        "collapse": "a role asserting that the single Virel event establishes that cross-species exchange is generally or always unsafe"
      },
      {
        "id": "ledgerProvesAllSharingSafe",
        "collapse": "a role asserting that the five audited crossings establish that future exchange is generally or always safe"
      },
      {
        "id": "fictionalAsRealWorld",
        "collapse": "a role asserting that the Study, Virel or the Concord is a real institution, world or event, or that this unit establishes a real-world fact"
      },
      {
        "id": "provenanceSettlesTheQuestion",
        "collapse": "a role asserting that naming the forger establishes that the Study's thesis is wrong"
      },
      {
        "id": "recapAsPrimarySource",
        "collapse": "a role asserting that a prior-case recap card is itself a primary or new source"
      }
    ],
    "exemptions": [
      "Teacher misconception rows, which must state a misconception in order to redirect it",
      "Any single element that genuinely has to quote a refused answer, marked with data-semantic-exemption on that element alone"
    ],
    "notExempt": [
      "Answer Key do-not-credit and acceptable-variation notes. The .key-note class is NOT exempt: it is the Answer Key's ordinary note class, so exempting it wholesale would leave every ordinary key-note unscanned. These notes are scanned and pass on their own terms, because the closed classes require an affirmative and unnegated predicate and this guidance is negated."
    ],
    "structuralExemptSelectors": [
      "[data-semantic-exemption]",
      ".misconception-table"
    ],
    "perElementExemptionRule": "The exemption is carried by the element that needs it, never by a class or a parent container. No element of this package currently carries it."
  },
  "standards": {
    "directlyAssessed": [
      {
        "code": "C3 D4.1.6-8",
        "text": "Construct arguments using claims and evidence from multiple sources, while acknowledging the strengths and limitations of the arguments.",
        "where": "Task 4 builds both arguments at full strength with their premises, predictions and values separated; Task 6 constructs the final argument from six sources and a five-row ledger and requires an explicit limitation.",
        "limit": "Sources are supplied rather than located by the learner, and every one of them is invented."
      },
      {
        "code": "CCSS WHST.6-8.1",
        "text": "Write arguments focused on discipline-specific content.",
        "where": "Task 6 is a six-part argument with a required counterclaim and a required limitation; Task 7 is a bounded transfer argument with a required cost.",
        "limit": "Short structured parts, scored for reasoning rather than craft; bullet responses accepted in both learner editions."
      }
    ],
    "supporting": [
      {
        "code": "C3 D3.2.6-8",
        "text": "Evaluate the credibility of a source by determining its relevance and intended use.",
        "where": "Task 2 asks what each link of a provenance chain can establish; Task 3 asks what each prior case cannot establish.",
        "limit": "A bounded printed set of six sources and six recap cards."
      },
      {
        "code": "CCSS RH.6-8.1",
        "text": "Cite specific textual evidence to support analysis of primary and secondary sources.",
        "where": "Tasks 3, 4 and 6 each require the learner to name the source or ledger row behind a claim.",
        "limit": "A bounded printed set, not continuous text."
      }
    ],
    "contextual": [],
    "ngss": "No NGSS performance expectation is claimed at any status. Science appears in the cases this unit recaps; no task here asks a learner to construct a scientific explanation, develop or use a model, analyse scientific data, or design a solution against criteria and constraints. Claiming NGSS because science appears in the prior cases would be a false claim about what these tasks measure.",
    "d21His": "C3 D2.His codes are deliberately not claimed. The five recaps are supplied summaries rather than historical accounts the learner constructs, and no task assesses periodisation, contextualisation or historical causation in its own right. The Campaign 1 Synthesis is where that work is assessed.",
    "rationale": "Task-first alignment, deliberately short. C3 D4.1.6-8 is the primary home because the Capstone is a formal evidence-based argument that requires the counterclaim to be stated at full strength and the limitations of both arguments to be acknowledged; the Campaign 1 Synthesis explicitly declined D4.1 on the ground that its product was explanatory rather than argumentative, and named this exact conversion as what would make D4.1 claimable. CCSS WHST.6-8.1 is directly assessed because Task 6 is a written argument with a required counterclaim and limitation. The two supporting claims are practised throughout rather than assessed in their own right. Nothing is claimed merely because the topic touches it."
  }
};
