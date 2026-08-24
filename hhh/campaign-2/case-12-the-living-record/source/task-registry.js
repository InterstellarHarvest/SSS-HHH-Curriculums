window.HHH_CASE12_TASK_REGISTRY = {
  "schemaVersion": 1,
  "case": "HHH-C2-CASE12",
  "runtimeId": "C2L5",
  "instructionalType": "CORE_CASE",
  "title": "The Living Record",
  "displayLabel": "12 - The Living Record",
  "version": "0.1",
  "status": "APPROVED_STABLE",
  "ownerReviewStatus": "OWNER_REVIEW_PASS",
  "editorShell": "1.0",
  "gameCommit": "d9fc16baf272cb543c29cbd0c06ec85efad60be8",
  "auditBaseline": "hhh/audit/HHH_MASTER_GAME_AUDIT_v0.1.md",
  "staticContentInventory": "hhh/audit/data/HHH_STATIC_CONTENT_INVENTORY_v0.1.json",
  "blueprint": "hhh/blueprint/HHH_CURRICULUM_BLUEPRINT_v1.0.md",
  "roles": {
    "student": 12,
    "teacher": 7,
    "answer": 5,
    "accessible": 12
  },
  "learningGoal": "Evaluate a biological claim by separating what science has documented, what direct fossil evidence shows, what is inferred rather than observed, what is supported only in particular biological systems, what remains debated because the generalization is not established, and what belongs only to the fictional First Garden.",
  "guidingQuestion": "How should a careful record distinguish what science directly shows, what evidence supports only in some systems, what scientists still debate, what is inferred, and what belongs only to the First Garden?",
  "culminatingProduct": "TAA Qualified Evidence-Status Finding — a six-part product whose parts stay visibly and semantically separate and are separately scored. Part 1 states one established, documented real-world claim. Part 2 states what the direct fossil evidence shows and dates it. Part 3 states one claim supported in particular biological systems and names the system. Part 4 states one claim that remains debated because the generalization is not established, and says what would be needed to establish it. Part 5 states one finding that belongs only to the fictional First Garden. Part 6 is the final qualified synthesis, which must hold the five statuses apart rather than average them into a single confidence. Canonical CER is deliberately not used; see cerDecision.",
  "conceptualDistinction": "This case holds six kinds of claim that may be compared and may never be collapsed into one another. Five of them are real-world evidence statuses that differ in what they can establish; the sixth is a different truth domain altogether. Fictional case evidence can settle a question inside the First Garden and can never establish a fact about the real world. Direct fossil evidence dates what was preserved and cannot date what was not. Inference reaches earlier than the fossils and is not an observation. A result supported in particular systems supports those systems and does not license a general rule. A debated generalization is neither established nor refuted, and saying it is unproven is not the same as saying the underlying process never happens.",
  "cerDecision": {
    "id": "case12-cer-not-used-v1.0",
    "decision": "CER_NOT_USED",
    "reasonCode": "STRUCTURAL_MISMATCH",
    "blueprintProduct": "qualified claim distinguishing established, supported-in-some-systems, debated/generalized, and fictional claims (Blueprint, Core Case 12)",
    "rationale": "Canonical CER is not used for this case because the case has no single homogeneous evidence pool supporting a single homogeneous claim. A Claim/Evidence/Reasoning stack asks a learner to gather evidence behind one claim; the reasoning this case assesses is the preservation of distinct evidence and status categories that must not be pooled. Filling one Evidence box with a fossil, a dispute, a system-specific result and a fictional scan is precisely the collapse the case exists to prevent. The Qualified Evidence-Status Finding therefore keeps six separately titled, separately bordered parts, each scored on its own status, with the final synthesis scored on whether it holds the statuses apart.",
    "precedent": "HHH Campaign 1 Core Case 06 declined canonical CER on the Blueprint ground that its culminating product was named as something other than CER, and Campaign 2 Core Cases 07, 08, 09, 10 and 11 each followed it for their own named products. This case follows that established precedent rather than inventing a new one, and records its own reason code.",
    "enforcement": "No role renders the shared canonical CER component, and no role declares a CER contract.",
    "prohibitedSelectors": [
      "[data-cer-contract]",
      ".canonical-cer",
      ".cer-stack",
      "[data-accessible-cer-page]",
      "[data-student-cer-page]"
    ]
  },
  "sourceStatusContract": {
    "id": "case12-source-status-v1.0",
    "rule": "Every learner-facing evidence object declares its status in markup (data-evidence-layer) and in printed text (a SOURCE STATUS line). Seven bands are distinguished. No role converts fictional case evidence into a claim about the real world, presents inference as direct observation, presents a result supported in particular systems as a general rule, or presents a debated generalization as established.",
    "notALadderRule": "The seven bands are not seven rungs of one confidence ladder and no role may draw or describe them as one. FICTIONAL CASE EVIDENCE is a truth-domain classification, not a low-confidence scientific measurement: it is not weak evidence about the real world, it is not evidence about the real world at all. DOCUMENTED REAL-WORLD SCIENCE and DIRECT FOSSIL EVIDENCE overlap conceptually — a fossil result is documented science — and the case keeps them separately visible wherever deep time is taught, because the fossil/inference distinction is the thing being learned.",
    "bands": [
      {
        "id": "real-documented",
        "label": "DOCUMENTED REAL-WORLD SCIENCE",
        "attribute": "real-documented",
        "statusMarker": "documented real-world science",
        "covers": [
          "that mycorrhizal associations between fungi and plants occur in about 85 per cent of living plant species",
          "that a common mycorrhizal network is formed when mycorrhizal fungal hyphae connect the roots of multiple plants of the same or different species below ground"
        ],
        "rule": "Published, peer-reviewed findings reported as findings. Each supports what its own source reports, within the conditions that source states."
      },
      {
        "id": "real-fossil",
        "label": "DIRECT FOSSIL EVIDENCE",
        "attribute": "real-fossil",
        "statusMarker": "direct fossil evidence",
        "covers": [
          "the arbuscular mycorrhiza preserved in the 407-million-year-old Windyfield Chert",
          "the arbuscules, vesicles, spores and intercellular hyphae observed inside Aglaophyton majus",
          "the radiometric age of the Windyfield Chert, 407.1 plus or minus 2.2 million years"
        ],
        "rule": "Structures preserved in rock and examined directly. Direct fossil evidence dates what was preserved. It does not date the origin of the partnership, and the absence of older fossils is not evidence that the partnership is no older."
      },
      {
        "id": "real-inferred",
        "label": "INFERRED",
        "attribute": "real-inferred",
        "statusMarker": "inferred",
        "covers": [
          "how deep-time inference is constructed when the fossil record is sparse: fossil evidence combined with calibrated phylogenetic trees and genomic evidence",
          "the earlier history reconstructed from that combination rather than read from a preserved specimen"
        ],
        "rule": "A conclusion reached from other evidence rather than observed directly. It is a real scientific conclusion and it is not a direct observation. No role may print an inferred date as though a fossil had been found at that date."
      },
      {
        "id": "real-some-systems",
        "label": "SUPPORTED IN SOME SYSTEMS",
        "attribute": "real-some-systems",
        "statusMarker": "supported in some systems",
        "covers": [
          "that mycoheterotrophic plants, which cannot make their own food, obtain carbon through common mycorrhizal networks",
          "that net carbon transfer among diverse plants through shared mycorrhizal fungi occurs in the systems mycoheterotrophy documents"
        ],
        "rule": "A result established in particular biological systems, named. It supports those systems. It does not license a general rule about all plants, and it is not the same claim as the broad forest-wide generalization Source G finds unsupported."
      },
      {
        "id": "real-debated",
        "label": "DEBATED / GENERALIZATION NOT ESTABLISHED",
        "attribute": "real-debated",
        "statusMarker": "debated",
        "covers": [
          "that common mycorrhizal networks are widespread in forests",
          "that resources transferred through common mycorrhizal networks increase seedling performance",
          "that mature trees preferentially send resources and defence signals to their offspring through common mycorrhizal networks"
        ],
        "rule": "A claim the cited review finds insufficiently supported or without peer-reviewed published evidence. Debated means the generalization is not established. It does not mean the underlying process never occurs, and no role may print it as a refutation."
      },
      {
        "id": "fictional-case",
        "label": "FICTIONAL CASE EVIDENCE",
        "attribute": "fictional-case",
        "statusMarker": "fictional case evidence",
        "sublabels": [
          "IN-WORLD TESTIMONY",
          "IN-WORLD INSTRUMENT SCAN",
          "IN-WORLD CHEMICAL SURVEY",
          "IN-WORLD RECORD UNDER OVERWRITE",
          "OPTIONAL CONTEXT - NOT REQUIRED"
        ],
        "covers": [
          "the First Garden, its terraces, its restoration and its deliberately cultivated continuous network",
          "Dr. Nova, Delegate Kess, Delegate Vorn-Shael, Delegate Ilreth-Mar and everything they say",
          "the soil-network scan and every value in it",
          "the chemistry survey, its circular zones four to six metres across and its trace levels",
          "the live summit record, the overwrite being written over it, and the year 2387",
          "the severing of the garden network and the proposed cross-zone inoculation that repairs it"
        ],
        "rule": "Evidence written for the game. It may be reasoned about, corroborated and tested inside the case. It may never be cited as a fact about the real world, no value inside it is a real measurement, and the fictional repair is not a real-world treatment result."
      },
      {
        "id": "curriculum-model",
        "label": "CURRICULUM-ORIGINAL SCHEMATIC",
        "attribute": "curriculum-model",
        "statusMarker": "curriculum-original schematic",
        "covers": [
          "Figures 1 to 4, drawn for these pages"
        ],
        "rule": "A schematic organises material that is already in the sources. It is not itself evidence and establishes nothing that its sources do not."
      }
    ]
  },
  "runtimeDependency": {
    "id": "case12-runtime-dependency-v1.0",
    "auditedGameCommit": "9b8545ed6ecf98b337326390400076e36789e056",
    "reviewedRuntimeCommit": "d9fc16baf272cb543c29cbd0c06ec85efad60be8",
    "currentGameMain": "d0a4104dfa837ab1b44905a460b941022ba108e1",
    "gameModificationRequired": false,
    "provenanceSeparationRule": "The Phase 1 audited game baseline, this case's reviewed runtime and evidence baseline, and current game repository main are three distinct provenance facts and are recorded separately. None may be silently overwritten with another. The audited baseline 9b8545e is the commit the Phase 1 audit examined. The reviewed runtime baseline d9fc16b is the commit at which both C2 L5 findings were resolved and verified and is the commit this curriculum is authored against. Current game main d0a4104 is a documentation-only successor to d9fc16b.",
    "runtimeParityVerification": "Independently verified for this build: the complete tree difference between d9fc16b and d0a4104 is README.md alone, and hhh_campaign_2_data.js is byte-identical at both commits (blob b0fd06db6121ab1c3d5cc08b53306d882ec94723). The C2 L5 runtime and evidence this case is authored against is therefore unchanged at current game main.",
    "verifiedSemantics": "C2 L5 holds six source records across three locations. Five are runtime-required non-insight clues: the garden condition from Dr. Nova, the soil-network scan, Delegate Kess's reading, Delegate Vorn-Shael's chemistry, and the live summit record. One is an insight source: Delegate Ilreth-Mar. Location gating opens the terraced garden from the start, the failing soil zone once the garden condition is known, and the summit pavilion once the severed network is found; the pavilion is the anchor point. Completion is a standard evidence gate: all five required clues, return to the anchor, then choose among three candidate records, one of which is runtime-correct.",
    "requiredStrandCount": 5,
    "insightStrandCount": 1,
    "optionalRuntimeSourceNotElevated": {
      "sourceId": "ilreth-testimony",
      "runtimeStatus": "OPTIONAL_INSIGHT",
      "curriculumStatus": "OPTIONAL_UNASSESSED",
      "rule": "Delegate Ilreth-Mar is an insight source in the runtime and is deliberately NOT elevated to required curriculum evidence. It is retained in both learner editions as clearly marked optional context under the printed label OPTIONAL CONTEXT - NOT REQUIRED, inside a [data-optional-context] container. The formal assessment status is recorded here, in the Teacher Edition and in this registry; the learner editions carry the instructional fact that the card is optional and that nothing on those pages depends on it, and carry no grading-policy commentary. No task obligation, no Answer Key exemplar, no acceptable-variation note and no rubric criterion depends on it, and no keyed response can be reached only through it. A learner who ignores it entirely can complete every scored obligation."
    },
    "unassessedNarrative": {
      "id": "pattern-interject",
      "rule": "The live-urgency interject and the companion comms relays are campaign narrative. They are unassessed, are not reproduced, and no task or rubric criterion refers to them. The identity of whoever is composing the overwrite is Capstone material and is neither taught nor assessed."
    },
    "resolvedFindings": [
      {
        "findingId": "HHH-GAME-C2L5-001",
        "dependencyClass": "GAME_REMEDIATION_BLOCKS_FINALIZATION",
        "trackerStatus": "RESOLVED_VERIFIED",
        "resolvedGameCommit": "d9fc16baf272cb543c29cbd0c06ec85efad60be8",
        "auditFinding": "Required evidence and explanation asserted that one mycorrhizal web carries water, nutrients and chemical signals among plants across the whole slope, and dialogue generalized this to every healthy garden.",
        "curriculumPreservation": "The curriculum preserves the correction and does not recreate the overstatement. The whole-slope network is printed throughout as a deliberately cultivated, engineered property of the fictional First Garden restoration; the packet states that wild systems vary; and broad plant-to-plant transfer and signalling is carried in the DEBATED / GENERALIZATION NOT ESTABLISHED band with its own certified source. No role prints the retired generalization in any form."
      },
      {
        "findingId": "HHH-GAME-C2L5-002",
        "dependencyClass": "GAME_REMEDIATION_BLOCKS_FINALIZATION",
        "trackerStatus": "RESOLVED_VERIFIED",
        "resolvedGameCommit": "d9fc16baf272cb543c29cbd0c06ec85efad60be8",
        "auditFinding": "The fun fact framed a 450-million-year-old plant-fungus partnership as if directly fossil-documented, when fine-detail arbuscular-mycorrhizal fossil evidence is about 407 Ma and older origins are inference.",
        "curriculumPreservation": "The curriculum preserves the correction and makes it the spine of Task 3. Direct fossil evidence at about 407 Ma carries the DIRECT FOSSIL EVIDENCE band with its own certified source; the reconstructed earlier history carries the INFERRED band with its own certified source; Figure 1 draws them in visibly different treatments; and no role prints an exact origin date for mycorrhizal symbiosis."
      }
    ],
    "rule": "The game is not modified, the game audit is not reopened, no game remediation is initiated and the shared remediation tracker is left untouched. Both C2 L5 dependencies were already RESOLVED_VERIFIED at the authorized parent; this case records that resolution and preserves it.",
    "prohibitedRuntimeIdentifiers": [
      "clue tags",
      "node ids",
      "location ids",
      "dialogue routes",
      "level identifiers",
      "source-code paths"
    ]
  },
  "realScienceEstate": {
    "id": "case12-real-science-estate-v1.0",
    "rule": "Exactly four real, published, peer-reviewed sources support everything this packet claims about the real world. Nothing else in the packet is a claim about the real world. Every real-world claim printed in any role, including the Teacher Edition, traces to one of these four. The estate is not extended for appearance and the case does not become a survey of mycorrhizal ecology.",
    "estateClosureRule": "No real-world claim outside these four sources is made in any role. Where the locked design required a claim these four do not support, the claim was narrowed or removed rather than filled from general knowledge.",
    "sources": [
      {
        "id": "karst-2023",
        "caseSourceId": "network-dispute",
        "printedLabel": "G",
        "band": "real-debated",
        "citation": "Justine Karst, Melanie D. Jones & Jason D. Hoeksema, “Positive citation bias and overinterpreted results lead to misinformation on common mycorrhizal networks in forests”",
        "publication": "Nature Ecology & Evolution",
        "volumeIssuePages": "7(4): 501–511",
        "date": "13 February 2023",
        "doi": "10.1038/s41559-023-01986-1",
        "verificationRoute": "Crossref work record for DOI 10.1038/s41559-023-01986-1 and the Europe PMC core record; author list, journal, volume, issue, pages and year independently confirmed against the frozen audit's attribution, which is correct for this source.",
        "auditAttributionStatus": "AUDIT_ATTRIBUTION_CONFIRMED_CORRECT",
        "supports": [
          "the definition that a common mycorrhizal network is formed when mycorrhizal fungal hyphae connect the roots of multiple plants of the same or different species below ground",
          "that the claim that common mycorrhizal networks are widespread in forests is insufficiently supported, because results from field studies vary too widely, have alternative explanations, or are too limited to support generalizations",
          "that the claim that resources are transferred through common mycorrhizal networks to increase seedling performance is insufficiently supported, for the same three reasons",
          "that the claim that mature trees preferentially send resources and defence signals to offspring through common mycorrhizal networks has no peer-reviewed, published evidence",
          "that unsupported claims in the citing literature have doubled in the past twenty-five years, and that a bias towards citing positive effects may obscure understanding",
          "that the authors conclude knowledge on common mycorrhizal networks is presently too sparse and unsettled to inform forest management"
        ],
        "doesNotSupport": [
          "that resource transfer through common mycorrhizal networks never occurs",
          "that mycorrhizal symbiosis itself is disputed",
          "any claim about the First Garden, the Concord, the summit or anything in the fictional case",
          "any claim about systems the review did not evaluate"
        ],
        "mandatoryQualification": "This source establishes that three named generalizations are not established. It does not establish their negation. Every role that cites it prints that distinction, and the Answer Key refuses a response that reads it as a refutation.",
        "answersAuditFinding": "HHH-GAME-C2L5-001"
      },
      {
        "id": "merckx-2024",
        "caseSourceId": "network-counterperspective",
        "printedLabel": "H",
        "band": "real-some-systems",
        "citation": "Vincent S. F. T. Merckx, Sofia I. F. Gomes, Deyi Wang, Cas Verbeek, Hans Jacquemyn, Franziska E. Zahn, Gerhard Gebauer & Martin I. Bidartondo, “Mycoheterotrophy in the wood-wide web”",
        "publication": "Nature Plants",
        "volumeIssuePages": "10(5): 710–718",
        "date": "19 April 2024",
        "doi": "10.1038/s41477-024-01677-0",
        "verificationRoute": "Crossref work record for DOI 10.1038/s41477-024-01677-0 and the Europe PMC core record; the complete eight-author list, journal, volume, issue, pages and year were read directly from those records.",
        "auditAttributionStatus": "AUDIT_ATTRIBUTION_VARIANCE_RECORDED",
        "auditAttributionVariance": {
          "auditBibliographyEntry": "H18",
          "auditAttribution": "Selosse et al.",
          "verifiedAttribution": "Merckx, Gomes, Wang, Verbeek, Jacquemyn, Zahn, Gebauer & Bidartondo",
          "finding": "The frozen Phase 1 audit bibliography attributes this article to Selosse et al. The verified publication metadata attributes it to Merckx and seven co-authors; M.-A. Selosse is not among them. The DOI, title, journal and year in the frozen audit are correct; only the author attribution differs.",
          "handling": "The curriculum prints the verified publication metadata. The frozen Phase 1 audit is NOT edited, and nothing in this package claims or implies that the audit was corrected. The discrepancy is recorded here and in the package README as a provenance fact about this case's own source certification.",
          "activationImpact": "NOT_A_BLOCKER",
          "activationImpactReason": "The article the audit intended is unambiguously identified by its DOI and title, and that article supports the instructional use the audit assigned to it. The variance is a bibliographic attribution defect in a frozen document, not a defect in the evidence."
        },
        "supports": [
          "that popular claims about the widespread nature of common mycorrhizal networks in forests and their role in transferring resources and information between plants have been found by several recent reviews to lack evidence",
          "that mycoheterotrophic plants associated with ectomycorrhizal or arbuscular mycorrhizal fungi require resource transfer through common mycorrhizal networks",
          "that mycoheterotrophic plants are therefore natural evidence for the occurrence and function of these networks",
          "that the wide evolutionary and geographic distribution of mycoheterotrophs indicates common mycorrhizal networks are prevalent, particularly in forests, and result in net carbon transfer among diverse plants through shared mycorrhizal fungi",
          "that the authors propose a continuum of carbon-transfer options within common mycorrhizal networks"
        ],
        "doesNotSupport": [
          "that every plant in a forest shares water, nutrients and warning signals through one universal network",
          "that mature trees preferentially send resources or defence signals to their offspring",
          "any claim about the First Garden or anything in the fictional case",
          "that the generalizations Source G evaluated are established"
        ],
        "mandatoryQualification": "This source is printed as the counter-perspective the case requires so that a learner does not overcorrect from a disputed generalization to the false conclusion that common mycorrhizal networks do nothing. It supports transfer in the particular systems mycoheterotrophy documents. It is not a rebuttal of Source G's three specific verdicts, and no role prints it as one.",
        "answersAuditFinding": "HHH-GAME-C2L5-001"
      },
      {
        "id": "strullu-derrien-2026",
        "caseSourceId": "deep-time-record",
        "printedLabel": "F2",
        "band": "real-fossil",
        "citation": "Christine Strullu-Derrien, Raymond Wightman, Liam P. McDonnell, Gareth Evans, Frédéric A. Fercoq, Paul Kenrick, Andrea C. Ferrari & Sebastian Schornack, “An arbuscular mycorrhiza from the 407-million-year-old Windyfield Chert identified through advanced fluorescence and Raman imaging”",
        "publication": "New Phytologist",
        "volumeIssuePages": "249(1): 448–459",
        "date": "January 2026 (published online 12 November 2025)",
        "doi": "10.1111/nph.70655",
        "verificationRoute": "PubMed record 41222019 and the open-access full text at PMC12676081 (CC BY); title, complete author list, journal, volume, issue, pages, print and electronic dates and DOI read directly from those records, and the abstract and body read for the claims certified below.",
        "auditAttributionStatus": "AUDIT_ATTRIBUTION_CONFIRMED_CORRECT",
        "supports": [
          "that mycorrhizas occur in about 85 per cent of living plant species",
          "that the geological record of these associations remains sparse and fossil evidence from early terrestrial environments is rare",
          "that a fungus, Rugososporomyces lavoisierae, was found inside the fossil plant Aglaophyton majus in the Windyfield Chert at Rhynie, Scotland",
          "that the fossil preserves intercellular hyphae, a zone in which arbuscules develop within cells, vesicles and spores",
          "that arbuscules are the hallmark of arbuscular mycorrhiza and the fungus shows features resembling extant Glomeromycotina arbuscular mycorrhizal fungi",
          "that the Windyfield Chert is Lower Devonian, radiometrically dated to 407.1 plus or minus 2.2 million years",
          "that this is the first record of mycorrhizas from the Windyfield Chert",
          "that the identification used confocal laser scanning microscopy, fluorescence lifetime imaging and Raman spectroscopy"
        ],
        "doesNotSupport": [
          "that mycorrhizal symbiosis originated at 407 million years ago",
          "that no older mycorrhizal association existed",
          "any date for the origin of the partnership",
          "any claim about the First Garden or anything in the fictional case"
        ],
        "mandatoryQualification": "This source dates a preserved specimen. It does not date an origin. Every role that cites the 407-million-year figure prints it as the age of the fossil-bearing chert and of the association preserved in it, never as the date mycorrhizae first evolved.",
        "answersAuditFinding": "HHH-GAME-C2L5-002"
      },
      {
        "id": "strullu-derrien-2018",
        "caseSourceId": "deep-time-record",
        "printedLabel": "F3",
        "band": "real-inferred",
        "citation": "Christine Strullu-Derrien, Marc-André Selosse, Paul Kenrick & Francis M. Martin, “The origin and evolution of mycorrhizal symbioses: from palaeomycology to phylogenomics”",
        "publication": "New Phytologist",
        "volumeIssuePages": "220(4): 1012–1030",
        "date": "2018",
        "doi": "10.1111/nph.15076",
        "verificationRoute": "Europe PMC core record for DOI 10.1111/nph.15076 (PMID 29573278); title, author list, journal, volume, issue, pages and year read directly from that record, together with the published summary and section list.",
        "auditAttributionStatus": "NOT_IN_FROZEN_AUDIT_BIBLIOGRAPHY",
        "additionToEstate": {
          "necessity": "GENUINELY_NECESSARY",
          "why": "The locked design requires the curriculum to teach that deep-time reconstruction is inference rather than direct fossil evidence, and to keep that inference visibly separate from the 407 Ma fossil. The three locked core sources do not support the inference side of that distinction: H17 and H18 address common mycorrhizal networks and not deep-time chronology, and H19 establishes the fossil and states that the geological record is sparse but does not itself set out the phylogenetic basis of the earlier chronology. Without a fourth certified source the packet would have to either drop the inference half of Task 3, which the locked design forbids, or assert it from general knowledge, which the brief forbids. This review is the minimal addition that closes the gap: it is by the same lead author as the certified fossil source, it is a peer-reviewed review in the same journal, and it carries a dedicated section on the limits of palaeontological versus genetic approaches.",
          "scopeLimit": "This source is used for exactly one instructional purpose: HOW DEEP-TIME INFERENCE IS CONSTRUCTED WHEN THE FOSSIL RECORD IS SPARSE. It certifies that the geological record of mycorrhizal associations is sparse, that a chronology cannot be read from one specimen alone, that researchers combine palaeontological evidence with calibrated phylogenetic trees and phylogenomic or genomic evidence, and that the resulting reconstruction is inference rather than direct observation. It is NOT used to print or certify the proposition that the partnership is older than the oldest fossil that preserves it. No other claim in the packet rests on it, and it does not extend the case into a survey of mycorrhizal evolution.",
          "frozenAuditRule": "Adding this source to Case 12's certified estate does not amend the frozen Phase 1 audit bibliography and nothing in this package claims that it does. The audit's H17, H18 and H19 remain exactly as recorded."
        },
        "supports": [
          "that the occurrence of mycorrhizas is well established in about 85 per cent of living plants while the geological record of these associations is sparse",
          "that fossils preserved under exceptional conditions provide only glimpses of the evolutionary history of mycorrhizas",
          "that the fossil record establishes a chronology of when key fungal associations evolved together with calibrated phylogenetic trees",
          "that phylogenomic and genomic studies extend understanding of how symbiotic traits evolved beyond what fossils alone can show",
          "that palaeontological and genetic approaches have different limits, which the review treats as its own subject"
        ],
        "doesNotSupport": [
          "any exact date for the first mycorrhiza",
          "that the partnership is older than the oldest fossil that preserves it, which this packet neither prints nor certifies",
          "that a reconstructed earlier history has been directly observed",
          "any claim about common mycorrhizal network transfer between plants",
          "any claim about the First Garden or anything in the fictional case"
        ],
        "mandatoryQualification": "This source certifies HOW deep-time history is reconstructed when the fossil record is sparse, and that the reconstruction is inference rather than observation. It is not used to certify a comparative age proposition, it does not supply a number the packet may print as a date, no role prints an exact origin date for mycorrhizal symbiosis, and the Answer Key refuses one.",
        "answersAuditFinding": "HHH-GAME-C2L5-002"
      }
    ],
    "declaredVarianceFromDesignBrief": [
      {
        "id": "h18-attribution",
        "what": "The locked brief and the frozen audit name H18 as Selosse et al.; the verified metadata names Merckx et al.",
        "handling": "The brief itself directed independent verification and explicit recording of the discrepancy. That is what was done. See sources[merckx-2024].auditAttributionVariance."
      },
      {
        "id": "fourth-source-added",
        "what": "The brief locked a three-source minimum core estate and permitted an authoritative addition only where genuinely necessary and documented.",
        "handling": "One source was added, Strullu-Derrien et al. 2018, for the inference half of the locked fossil/inference distinction. Its necessity, scope limit and non-amendment of the frozen audit are recorded in sources[strullu-derrien-2018].additionToEstate."
      },
      {
        "id": "no-exact-origin-date",
        "what": "The runtime funFact says 'likely more than 450 million years ago, a date scientists infer rather than observe'.",
        "handling": "The packet certifies that an earlier, inferred chronology exists and how it is reached, and deliberately prints no numeric inferred origin date in any role, because no source in the certified estate supports a specific figure. Figure 1 draws the inferred interval as deliberately open-ended and says so."
      }
    ]
  },
  "deepTimeBoundary": {
    "id": "case12-deep-time-boundary-v1.0",
    "selector": "[data-deep-time-boundary]",
    "roles": [
      "student",
      "teacher",
      "answer",
      "accessible"
    ],
    "answersAuditFinding": "HHH-GAME-C2L5-002",
    "rule": "Direct fossil evidence and deep-time reconstruction are two different things and are kept visibly and instructionally separate everywhere deep time appears. The fossil is dated; the reconstruction is inferred, and no comparative age proposition is printed or certified.",
    "directSide": {
      "statusBand": "real-fossil",
      "certifiedBy": "strullu-derrien-2026",
      "printedAge": "about 407 million years",
      "printedPreciseAge": "407.1 plus or minus 2.2 million years",
      "whatItShows": "an arbuscular mycorrhiza preserved inside Aglaophyton majus in the Windyfield Chert, with arbuscules, vesicles, spores and intercellular hyphae visible",
      "whatItCannotShow": "when the partnership began"
    },
    "inferredSide": {
      "statusBand": "real-inferred",
      "certifiedBy": "strullu-derrien-2018",
      "printedClaim": "that the fossil record gives only part of the history, that a chronology cannot be read from one specimen alone, and that researchers reconstruct the earlier history by combining fossil evidence with calibrated phylogenetic trees and genomic evidence - a reconstruction that is inference rather than direct observation",
      "withdrawnClaim": "that the partnership is older than the oldest fossil that preserves it - withdrawn as a printed or certified proposition, because the certified estate supports the METHOD of deep-time reconstruction rather than that comparative age statement",
      "howItIsReached": "calibrated phylogenetic trees and genomic evidence, in a geological record the review itself calls sparse",
      "prohibitedNumber": true,
      "prohibitedNumberRule": "No role prints a numeric date for the reconstructed earlier history, because no source in the certified estate supports a specific figure. Figure 1 draws the inferred interval open-ended and prints that it is deliberately undated."
    },
    "requiredPrintedDistinctions": [
      "that 407 million years is the age of the fossil and of the association preserved in it, not the date mycorrhizae first evolved",
      "that the earlier history is reconstructed rather than observed, and that the reconstruction is inference",
      "that no exact first-mycorrhiza date is known, and none is printed here"
    ],
    "prohibitedCollapses": [
      "presenting about 407 million years ago as the origin of mycorrhizal symbiosis",
      "presenting the reconstructed earlier history as direct fossil evidence",
      "printing or certifying the proposition that the partnership is older than the oldest fossil that preserves it",
      "printing any specific numeric date for the reconstructed earlier history",
      "treating the absence of older fossils as evidence that no older association existed"
    ]
  },
  "networkClaimAudit": {
    "id": "case12-network-claim-audit-v1.0",
    "selector": "[data-network-claim-audit]",
    "roles": [
      "student",
      "teacher",
      "answer",
      "accessible"
    ],
    "answersAuditFinding": "HHH-GAME-C2L5-001",
    "rule": "The established root-and-fungus partnership and the stronger plant-to-plant network claim are two different claims with two different evidence statuses, and the packet never lets one stand in for the other. Between them sit two further statuses that must not merge: results supported in particular systems, and generalizations that are not established.",
    "establishedClaim": {
      "statusBand": "real-documented",
      "certifiedBy": [
        "strullu-derrien-2026",
        "strullu-derrien-2018",
        "karst-2023"
      ],
      "text": "Mycorrhizal associations between fungi and plant roots occur in about 85 per cent of living plant species, and a common mycorrhizal network is formed when mycorrhizal fungal hyphae connect the roots of multiple plants below ground."
    },
    "testedClaims": [
      {
        "id": "claim-widespread",
        "text": "Common mycorrhizal networks are widespread in forests.",
        "statusBand": "real-debated",
        "certifiedBy": "karst-2023",
        "verdict": "insufficiently supported — field study results vary too widely, have alternative explanations, or are too limited to support generalizations",
        "notARefutation": true
      },
      {
        "id": "claim-seedling",
        "text": "Resources transferred through common mycorrhizal networks increase seedling performance.",
        "statusBand": "real-debated",
        "certifiedBy": "karst-2023",
        "verdict": "insufficiently supported, for the same three reasons",
        "notARefutation": true
      },
      {
        "id": "claim-kin",
        "text": "Mature trees preferentially send resources and defence signals to their offspring through common mycorrhizal networks.",
        "statusBand": "real-debated",
        "certifiedBy": "karst-2023",
        "verdict": "no peer-reviewed, published evidence",
        "notARefutation": true
      },
      {
        "id": "claim-mycoheterotroph",
        "text": "Plants that cannot make their own food obtain carbon through common mycorrhizal networks, and net carbon transfer among diverse plants occurs through shared mycorrhizal fungi.",
        "statusBand": "real-some-systems",
        "certifiedBy": "merckx-2024",
        "verdict": "supported in the particular systems mycoheterotrophy documents",
        "notARefutation": false
      },
      {
        "id": "claim-first-garden",
        "text": "One continuous web carries water, nutrients and warning across the whole slope of the First Garden, and cross-zone inoculation from mature ground repairs it.",
        "statusBand": "fictional-case",
        "certifiedBy": null,
        "verdict": "fictional — true inside the case, and not a claim about the real world at all",
        "notARefutation": false
      }
    ],
    "bothOvercorrectionsRule": "The case is built to catch two opposite errors and treats them as equally wrong. Overgeneralizing is asserting that every plant shares water, nutrients and signals through one universal network. Overcorrecting is asserting that because the generalizations are disputed, transfer through common mycorrhizal networks never happens. Task 6 requires a learner to reject both, and the Answer Key refuses a response that commits either.",
    "prohibitedCollapses": [
      "asserting that mycorrhizal symbiosis existing proves that all plants broadly exchange water, nutrients or signals through common mycorrhizal networks",
      "asserting that scientific dispute about the generalizations means transfer never occurs",
      "presenting the debated generalizations as established",
      "presenting the mycoheterotrophy result as establishing the debated generalizations"
    ]
  },
  "firstGardenBoundary": {
    "id": "case12-first-garden-boundary-v1.0",
    "selector": "[data-first-garden-boundary]",
    "roles": [
      "student",
      "teacher",
      "answer",
      "accessible"
    ],
    "rule": "The First Garden network is an engineered artifact of a fictional restoration. Its behaviour is a fact about the case and about nothing else. The in-world correct finding and the real-world instructional boundary are printed as two separate statements everywhere both appear.",
    "inWorldCorrectFinding": "The deliberately engineered First Garden network was severed between the terraces; cross-zone inoculation from mature ground restores it; three species read the garden together and reached that finding, and the live record was being overwritten with a bare verdict of failure.",
    "realWorldBoundary": "That fictional finding demonstrates nothing about wild ecosystems. It does not show that a universal network exists in real forests, and the fictional cross-zone inoculation is not an established real-world ecosystem intervention or result.",
    "engineeredNotWildRule": "Every role prints the whole-slope continuity of the garden network as cultivated and built, never as what soil ordinarily does. The packet states that wild systems vary.",
    "prohibitedCollapses": [
      "asserting that the fictional engineered network proves a general natural network exists",
      "asserting that the fictional cross-zone inoculation is a proven real-world treatment",
      "printing any fictional value as a real measurement",
      "citing any fictional source in support of a real-world claim"
    ]
  },
  "figureContract": {
    "rule": "Four deterministic HTML and CSS figures, drawn for these pages. No generative imagery is used as a source for any scientific or data relationship and none is present. Every figure declares data-evidence-layer=\"curriculum-model\", prints SOURCE STATUS · CURRICULUM-ORIGINAL SCHEMATIC, carries a full accessible description, names the sources it was drawn from, works in grayscale, uses direct labels rather than colour alone, and contains no production metadata. No geographic map is created.",
    "noGeographicMap": true,
    "noGenerativeImagery": true,
    "grayscaleRule": "Every status distinction is carried by a printed word and a line treatment, never by hue alone.",
    "figures": [
      {
        "id": "fig-deep-time",
        "number": 1,
        "selector": "[data-deep-time-contract]",
        "roles": [
          "student",
          "accessible"
        ],
        "title": "Direct evidence and inference through deep time",
        "drawnFrom": [
          "strullu-derrien-2026",
          "strullu-derrien-2018"
        ],
        "shows": "an open-ended inferred earlier interval, then the dated direct fossil evidence at about 407 million years, then living associations in about 85 per cent of plant species today",
        "treatmentRule": "The inferred band is drawn with a dashed open edge and is labelled INFERRED · NO DATE ESTABLISHED. The direct fossil band is drawn solid and closed and carries its radiometric age. The difference in treatment is stated in words inside the figure, so the distinction survives grayscale and does not depend on seeing the line style.",
        "prohibited": [
          "any invented exact first-mycorrhiza date",
          "a continuous arrow implying the inferred origin is measured"
        ]
      },
      {
        "id": "fig-two-claims",
        "number": 2,
        "selector": "[data-two-claims-contract]",
        "roles": [
          "student",
          "accessible"
        ],
        "title": "The established partnership and the stronger network claim",
        "drawnFrom": [
          "strullu-derrien-2026",
          "karst-2023",
          "merckx-2024"
        ],
        "shows": "one panel for the established root-and-fungus partnership and a separately bordered panel for the stronger plant-to-plant transfer claim, with the two intermediate statuses named inside the second panel",
        "treatmentRule": "The two panels are separated by a printed divider carrying the words THESE ARE TWO DIFFERENT CLAIMS. The established panel prints its status as documented. The stronger panel prints both of its statuses, supported in some systems and debated, side by side and does not merge them.",
        "prohibited": [
          "drawing one panel as a stronger version of the other",
          "any visual that implies the second panel follows from the first"
        ]
      },
      {
        "id": "fig-status-convergence",
        "number": 3,
        "selector": "[data-status-convergence-contract]",
        "roles": [
          "student",
          "accessible"
        ],
        "title": "Where each claim lands",
        "drawnFrom": [
          "karst-2023",
          "merckx-2024",
          "strullu-derrien-2026",
          "strullu-derrien-2018",
          "the fictional case file"
        ],
        "shows": "claims entering from one side and landing in six distinct status fields, with the fictional field held in a separate lane",
        "treatmentRule": "The six fields are laid out as a fan of distinct destinations, never as a ranked ladder or a single graded axis. The fictional field sits in its own lane behind a printed divider reading A DIFFERENT KIND OF CLAIM, not at the bottom of a confidence order. The figure prints the rule that these are different kinds of claim rather than six rungs of one ladder.",
        "prohibited": [
          "a vertical ranking",
          "a confidence percentage",
          "an arrow implying progression from fictional to documented"
        ],
        "isCentralH10Figure": true
      },
      {
        "id": "fig-first-garden",
        "number": 4,
        "selector": "[data-first-garden-contract]",
        "roles": [
          "student",
          "accessible"
        ],
        "title": "The First Garden network, before and after the severing",
        "drawnFrom": [
          "the fictional case file"
        ],
        "shows": "the engineered continuous garden network across the terraces, then the same slope with the connection severed and each terrace left an island",
        "treatmentRule": "The figure is labelled FICTIONAL VISUALIZATION in its status line and repeats the boundary in a printed rule inside the frame. It is drawn as an engineered schematic of a built system, and the word cultivated appears in the figure so that no reader can take it for a diagram of ordinary soil.",
        "prohibited": [
          "presenting it as a diagram of any real ecosystem",
          "omitting the fictional label",
          "drawing it to any implied scale"
        ]
      }
    ]
  },
  "noGameRoute": {
    "rule": "Campaign 2 curriculum is complete without playing the game. Every assessed task can be performed from the packet alone; nothing is held back for players, and no task depends on a line that appears only in play.",
    "dossier": [
      "garden-condition",
      "soil-network-scan",
      "kess-reading",
      "chemistry-survey",
      "live-record",
      "deep-time-record",
      "network-dispute",
      "network-counterperspective"
    ],
    "requiredStrands": [
      {
        "id": "garden-condition",
        "source": "garden-condition",
        "what": "terraces failing in patches under identical seed, water and care, with no cause a human gardener can find, and three delegates invited to read the soil",
        "runtimeStatus": "REQUIRED"
      },
      {
        "id": "soil-network-scan",
        "source": "soil-network-scan",
        "what": "the cultivated First Garden network found severed clean at the terrace boundary, with disease, drought and toxicity excluded",
        "runtimeStatus": "REQUIRED"
      },
      {
        "id": "kess-reading",
        "source": "kess-reading",
        "what": "the network named as mycorrhizae, the garden's continuity identified as deliberately woven, the in-world statement that wild sharing varies and is argued over, and cross-zone inoculation proposed as the repair",
        "runtimeStatus": "REQUIRED"
      },
      {
        "id": "chemistry-survey",
        "source": "chemistry-survey",
        "what": "nutrients and signalling compounds present but confined to discrete circular zones, with sources and sinks present and the conduits between them missing",
        "runtimeStatus": "REQUIRED"
      },
      {
        "id": "live-record",
        "source": "live-record",
        "what": "the genuine reasoning being overwritten in real time by a bare verdict of failure carrying no working, no author and no timestamp",
        "runtimeStatus": "REQUIRED"
      },
      {
        "id": "deep-time-record",
        "source": "deep-time-record",
        "what": "the documented occurrence of mycorrhizas, the dated direct fossil evidence and the separately marked inferred reconstruction of earlier history",
        "runtimeStatus": "NOT_IN_RUNTIME"
      },
      {
        "id": "network-dispute",
        "source": "network-dispute",
        "what": "three named generalizations and the published verdict on each",
        "runtimeStatus": "NOT_IN_RUNTIME"
      },
      {
        "id": "network-counterperspective",
        "source": "network-counterperspective",
        "what": "the mycoheterotrophy evidence that transfer occurs in particular systems",
        "runtimeStatus": "NOT_IN_RUNTIME"
      }
    ],
    "assessedStrandCount": 8,
    "requiredInRoles": [
      "student",
      "accessible"
    ],
    "optionalRuntimeSourceRetainedUnassessed": {
      "id": "ilreth-testimony",
      "what": "Delegate Ilreth-Mar, the reform sceptic whose own observation turned them",
      "rule": "Retained in both learner editions as clearly marked optional context under the printed label OPTIONAL CONTEXT - NOT REQUIRED, with the formal not-assessed status held in the Teacher Edition and in this registry rather than printed to learners. It is not a required curriculum strand, no task obligation depends on it, and no Answer Key exemplar, acceptable-variation note or rubric criterion refers to it. It is present because a hostile witness is worth meeting, not because the reasoning needs it."
    },
    "gameRouteIsOptional": true,
    "prohibited": [
      "any assessed task that requires launching the game",
      "any key entry that quotes a line available only in play",
      "any rubric criterion that refers to game progress",
      "printing any runtime clue tag, node id, location id, dialogue route or level identifier",
      "reproducing the live-urgency interject or the companion comms relays",
      "making the optional Ilreth-Mar context necessary for any scored answer"
    ],
    "teacherMustProvide": [
      "the launch step and the source-status notice read aloud before any learner meets the First Garden",
      "the statement that the Ilreth-Mar card is optional and is not assessed, which the Teacher Edition carries and the learner editions do not",
      "the two separate statements of the in-world finding and the real-world boundary",
      "the reminder that debated does not mean refuted, given before Task 6"
    ]
  },
  "tasks": [
    {
      "id": "C12-T1",
      "number": "1",
      "semanticLabel": "CASE VOCABULARY",
      "icon": "ph-book",
      "title": "Build the Case Vocabulary",
      "description": "Apply the seven terms this case cannot be performed without to the things they name.",
      "instructionalPurpose": "Establish only the seven terms the reasoning needs, with their definitions printed beside them. The load-bearing pair is inference and fossil evidence, because Task 3 turns entirely on the difference between them; mycorrhiza, hyphae and arbuscular mycorrhiza are the terms the fossil and the scan are written in; common mycorrhizal network is the term the whole dispute is about. No exact-match word bank is used and none is authorised: the definitions are on the page, so the activity is application rather than constrained recall.",
      "provenance": [
        "Curriculum-authored working definitions",
        "Terminology as used in the certified real-science estate and in the audited runtime case"
      ],
      "responseType": "six applied term placements",
      "answerScope": "One term per statement, applied to a thing in this case, with the seven definitions printed above.",
      "pagePlacement": {
        "student": "student-record-02",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-01",
        "accessible": "accessible-record-02"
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
      "id": "C12-T2",
      "number": "2",
      "semanticLabel": "CLAIM QUESTION",
      "icon": "ph-diagnosis",
      "title": "Set the Claim Question",
      "description": "State what a strong claim about a plant network would have to show, what you would check, and your provisional reading.",
      "instructionalPurpose": "Provisional thinking, taken after the fictional dossier and deliberately before the real-science brief arrives. It records what a learner already believes a network claim would have to satisfy, before the packet has shown them what documented, supported-in-some-systems, debated, inferred and fossil each mean. Because it is a starting point rather than a judgment, it is deliberately non-keyable, and the packet reveals no preferred answer anywhere near it.",
      "provenance": [
        "The fictional case file, Sources A to E",
        "Curriculum-authored prompt"
      ],
      "responseType": "three short constructed responses",
      "answerScope": "Any honest and specific requirement, any honest check, and any honest provisional reading. There is no correct answer and none is keyed.",
      "pagePlacement": {
        "student": "student-record-04",
        "teacher": "teacher-guide-03",
        "answer": null,
        "accessible": "accessible-record-04"
      },
      "editions": [
        "student",
        "teacher",
        "accessible"
      ],
      "keyed": false,
      "nonKeyableReason": "The task asks what a learner would demand of a network claim before the case has taught them the difference between a documented finding, a result supported in particular systems, an unestablished generalization, an inference and a fossil. Keying it would convert a record of provisional thinking into a hidden multiple-choice item and would penalise the very gap the sequence is built to expose. The Teacher Guide carries the guidance for reading it diagnostically, including the two most common provisional readings and what each predicts."
    },
    {
      "id": "C12-T3",
      "number": "3",
      "semanticLabel": "FOSSIL AND INFERENCE",
      "icon": "ph-flow",
      "title": "Separate Fossil Evidence from Inference",
      "description": "Sort the deep-time statements into what a fossil directly shows and what is inferred, then say why the difference matters.",
      "instructionalPurpose": "The chronology task, and the first of the two corrections this case exists to preserve. Students are given the statements and the dates rather than reconstructing a chronology, so the work is the classification and not the arithmetic. The discovery the task turns on is that the 407-million-year figure dates a preserved specimen and not an origin, and that the packet prints no origin date at all because none is established.",
      "provenance": [
        "Source F, the deep-time record, blocks F2 and F3",
        "Figure 1, drawn from it"
      ],
      "responseType": "six statement classifications and two short constructed responses",
      "answerScope": "Correct direct-evidence and inference classifications, a correct account of what the 407-million-year figure dates, and a reason the two cannot be merged.",
      "pagePlacement": {
        "student": "student-record-07",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-01",
        "accessible": "accessible-record-07"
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
      "id": "C12-T4",
      "number": "4",
      "semanticLabel": "SOURCE MEASURE",
      "icon": "ph-scales",
      "title": "Measure What Each Source Can Establish",
      "description": "For each source, name in a short phrase what it contributes and what it cannot establish.",
      "instructionalPurpose": "The H4 contribution-and-limitation family, deliberately compact. Eight sources are listed with their status already printed, and the learner supplies one brief contribution phrase and one brief limitation phrase for each. It is not a paragraph matrix: the reasoning being assessed is whether a learner can name a real limit for a source they accept, including for the documented and fossil sources, which is where learners most often leave the cell empty.",
      "provenance": [
        "Every source card's own SOURCE STATUS line",
        "The printed source-status notice"
      ],
      "responseType": "sixteen short phrase cells",
      "answerScope": "One genuine contribution and one genuine limitation per source, specific rather than generic. 'Facts' and 'not everything' are not answers.",
      "pagePlacement": {
        "student": "student-record-08",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-02",
        "accessible": "accessible-record-08"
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
      "id": "C12-T5",
      "number": "5",
      "semanticLabel": "STATUS CONVERGENCE",
      "icon": "ph-nodes",
      "title": "Build the Evidence-Status Convergence",
      "description": "Place each claim in the status field it belongs to, and say what makes the fictional field different in kind.",
      "instructionalPurpose": "The central H10 figure and the structural spine of the case. Ten claims are printed and the learner assigns each to one of the six status fields. The closing question is the one that prevents the whole exercise from collapsing into a confidence ranking: the learner must say why the fictional field is not simply the weakest field but a different kind of claim altogether.",
      "provenance": [
        "All eight source cards",
        "Figure 3, the convergence figure"
      ],
      "responseType": "ten claim placements and one short constructed response",
      "answerScope": "Correct status field for each claim, and a closing statement that identifies the fictional field as a different truth domain rather than a lower confidence level.",
      "pagePlacement": {
        "student": "student-record-09",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-03",
        "accessible": "accessible-record-09"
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
      "id": "C12-T6",
      "number": "6",
      "semanticLabel": "CLAIM TEST",
      "icon": "ph-ticket",
      "title": "Test the Strong Network Claims",
      "description": "Judge four overstrong formulations against the real sources, and reject the opposite overcorrection too.",
      "instructionalPurpose": "Where the two opposite errors are caught in the same task. Two of the printed formulations overgeneralize and one overcorrects to the claim that transfer never occurs; the fourth is the fictional finding stated as though it were a real-world result. A learner who rejects only the overgeneralizations has done half the work, and the closing part makes that visible by requiring a corrected version of the overcorrection as well.",
      "provenance": [
        "Source G, the generalization under dispute",
        "Source H, the counter-perspective",
        "Source B and Source C, the fictional scan and reading",
        "Figure 2"
      ],
      "responseType": "four verdicts with reasons and one corrected restatement",
      "answerScope": "A correct verdict and a source-grounded reason for each formulation, and a restatement that neither overgeneralizes nor denies that transfer occurs in any system.",
      "pagePlacement": {
        "student": "student-record-10",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-03",
        "accessible": "accessible-record-10"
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
      "id": "C12-T7",
      "number": "7",
      "semanticLabel": "QUALIFIED FINDING",
      "icon": "ph-cer",
      "title": "Issue the Qualified Evidence-Status Finding",
      "description": "Write the six-part finding, keeping every status separate, and close with a synthesis that holds them apart.",
      "instructionalPurpose": "The culminating assessment. Five parts each require one claim at one named status, and the sixth requires a synthesis that does not average them. The parts are separately titled, separately bordered and separately scored precisely so that the product cannot become a single claim with a pooled pile of evidence behind it. Part 5 may cite only fictional sources and Parts 1 to 4 may cite only real ones; the Answer Key refuses a crossing in either direction.",
      "provenance": [
        "All eight source cards",
        "Figures 1, 2, 3 and 4",
        "The learner's own Task 5 placements"
      ],
      "responseType": "five status statements with sources and one synthesis",
      "answerScope": "One correct claim per status band with a source named for each, and a synthesis that keeps the five statuses distinct and states what would change each one.",
      "pagePlacement": {
        "student": "student-record-11",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-04",
        "accessible": "accessible-record-11"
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
      "id": "C12-T8",
      "number": "8",
      "semanticLabel": "TRANSFER",
      "icon": "ph-wrench",
      "title": "Transfer the Source-Status Rule",
      "description": "Apply the status reasoning to a new bounded claim, and state what evidence would be needed to strengthen it.",
      "instructionalPurpose": "The exit task, on a claim from outside this case so that the rule and not the content is what transfers. The learner assigns a status, justifies it, and then names the specific evidence that would move it — which is the operational test of whether they have understood that a status is a statement about evidence rather than a verdict on a topic.",
      "provenance": [
        "Curriculum-authored transfer claim",
        "The status definitions in the printed notice"
      ],
      "responseType": "one status assignment and two short constructed responses",
      "answerScope": "A defensible status with a reason drawn from the definition, and specific evidence that would change it. Naming a status without saying what evidence it rests on does not satisfy the task.",
      "pagePlacement": {
        "student": "student-record-12",
        "teacher": "teacher-guide-03",
        "answer": "answer-key-05",
        "accessible": "accessible-record-12"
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
    "id": "case12-timed-route-v1.0",
    "totalMinutes": 60,
    "routeName": "the assessed sixty-minute route",
    "rule": "This is the route the Teacher procedure assesses. Any shortened route is a modified assessment route and must state what is no longer assessed.",
    "steps": [
      {
        "minutes": 4,
        "what": "Launch and the source-status notice read aloud, including the two-layer rule",
        "tasks": []
      },
      {
        "minutes": 6,
        "what": "Task 1, with the definitions on the page",
        "tasks": [
          "1"
        ]
      },
      {
        "minutes": 8,
        "what": "Read the fictional case file, Sources A to E, and Figure 4",
        "tasks": []
      },
      {
        "minutes": 4,
        "what": "Task 2, collected but not scored",
        "tasks": [
          "2"
        ]
      },
      {
        "minutes": 8,
        "what": "Read the real-science brief, Sources F, G and H, with Figures 1 and 2",
        "tasks": []
      },
      {
        "minutes": 7,
        "what": "Task 3, the fossil and inference split",
        "tasks": [
          "3"
        ]
      },
      {
        "minutes": 6,
        "what": "Task 4, contribution and limitation",
        "tasks": [
          "4"
        ]
      },
      {
        "minutes": 7,
        "what": "Task 5, the convergence",
        "tasks": [
          "5"
        ]
      },
      {
        "minutes": 5,
        "what": "Task 6, both overcorrections",
        "tasks": [
          "6"
        ]
      },
      {
        "minutes": 5,
        "what": "Task 7, the qualified finding, begun in class and completed",
        "tasks": [
          "7"
        ]
      }
    ],
    "extension": {
      "what": "Task 8 and the optional Ilreth-Mar context card",
      "rule": "The extension does not raise the base requirement. Task 8 is keyed and is assessed whenever it is assigned; the Ilreth-Mar card is never assessed."
    }
  },
  "vocabulary": [
    {
      "term": "arbuscular mycorrhiza",
      "definition": "A mycorrhiza in which fungal branches called arbuscules form inside root cells. Arbuscules are the hallmark of this kind of partnership."
    },
    {
      "term": "common mycorrhizal network",
      "definition": "What is formed when mycorrhizal fungal hyphae connect the roots of two or more plants, of the same or of different species, below ground."
    },
    {
      "term": "fossil evidence",
      "definition": "Evidence preserved in rock that can be examined directly, rather than worked out from other information."
    },
    {
      "term": "hyphae",
      "definition": "The fine threads that a fungus is built from."
    },
    {
      "term": "inference",
      "definition": "A conclusion reached from other evidence rather than observed directly. An inference can be a strong scientific conclusion and still not be an observation."
    },
    {
      "term": "mycorrhiza",
      "definition": "The partnership between a fungus and a plant root. Mycorrhizas occur in about 85 per cent of living plant species."
    },
    {
      "term": "symbiosis",
      "definition": "A close, long-lasting association between two different kinds of living thing."
    }
  ],
  "vocabularyOrderRule": "The seven terms are printed in alphabetical order by displayed term in both learner editions, as the content-ordering amendment requires. The applied statements are deliberately not in the same order as the definitions.",
  "vocabularyBankDecision": "No exact-match word bank is used and none is authorised. All seven definitions are printed on the learner page beside the applied statements, so Task 1 is application rather than constrained recall and the shared exact-match word-bank contract does not apply. Six of the seven terms are slotted; symbiosis is deliberately not slotted in Task 1 because it is the term Figure 2 and Part 1 of the culminating finding are organised by, and it is applied and scored there. The Answer Key records that decision rather than leaving it to be read as an omission.",
  "caseSources": [
    {
      "id": "garden-condition",
      "printedLabel": "A",
      "band": "fictional-case",
      "sublabel": "IN-WORLD TESTIMONY",
      "title": "The garden report",
      "what": "Dr. Nova's account of a restored hillside garden whose terraces fail in patches under identical seed stock, water and forty years of identical care, with every cause a human gardener knows already excluded, and three Concord delegates invited to read the soil with senses she does not have.",
      "establishes": "that there is a local phenomenon to explain and that the ordinary explanations are already off the table inside the case",
      "cannotEstablish": "anything about real gardens, real soil or the real world",
      "studentPage": "student-record-02",
      "accessiblePage": "accessible-record-02"
    },
    {
      "id": "soil-network-scan",
      "printedLabel": "B",
      "band": "fictional-case",
      "sublabel": "IN-WORLD INSTRUMENT SCAN",
      "title": "The soil-network scan",
      "what": "An Archive scan of the terrace boundary reporting a mycorrhizal network of fungal hyphae webbing root tip to root tip, its origin recorded as cultivated under the First Garden restoration design, dense and continuous on the thriving side and severed clean at the boundary on the failing side, with disease, drought and toxicity all negative.",
      "establishes": "that the engineered garden network is physically severed and that the failure is a connection failure rather than a disease, drought or toxicity failure, inside the case",
      "cannotEstablish": "that any real soil is built as one continuous network, or anything about wild systems",
      "studentPage": "student-record-03",
      "accessiblePage": "accessible-record-03"
    },
    {
      "id": "kess-reading",
      "printedLabel": "C",
      "band": "fictional-case",
      "sublabel": "IN-WORLD TESTIMONY",
      "title": "Delegate Kess's reading",
      "what": "The delegate who reads the soil directly names the structure as mycorrhizae, states that beneath most living ground fungal threads run laced to the roots they feed, states that how much passes onward from plant to plant differs from soil to soil and that scientists still argue how far the sharing reaches in the wild, identifies this garden's continuity as something its restorers wove whole on purpose, and proposes cross-zone inoculation from mature connected ground as the repair.",
      "establishes": "the in-world interpretation of the scan and the in-world proposal for repairing the garden, and carries the case's own statement that wild sharing varies and is argued over",
      "cannotEstablish": "that cross-zone inoculation is an established real-world intervention, or how far sharing reaches in any real system",
      "studentPage": "student-record-03",
      "accessiblePage": "accessible-record-03"
    },
    {
      "id": "chemistry-survey",
      "printedLabel": "D",
      "band": "fictional-case",
      "sublabel": "IN-WORLD CHEMICAL SURVEY",
      "title": "Delegate Vorn-Shael's chemistry map",
      "what": "A chemical map of the site reporting phosphorus, nitrogen, carbon chains and signalling compounds all present but confined to discrete circular zones four to six metres across, falling to trace levels between them, with the sources present, the sinks present and the conduits between them absent.",
      "establishes": "independent in-world corroboration of the severed network from a second method that shares nothing with the first",
      "cannotEstablish": "anything about real soil chemistry; every value in it is invented",
      "studentPage": "student-record-04",
      "accessiblePage": "accessible-record-04"
    },
    {
      "id": "live-record",
      "printedLabel": "E",
      "band": "fictional-case",
      "sublabel": "IN-WORLD RECORD UNDER OVERWRITE",
      "title": "The live summit record",
      "what": "The summit record forming in real time, and a second version being written over it as the delegates still speak. The genuine feed carries the reasoning: severed network, chemistry in islands, cross-zone inoculation, a garden that can heal. The overwrite carries only a verdict — the methods failed, no fix was found, the decline is natural — with no working, no author and no timestamp behind it.",
      "establishes": "that a record carrying reasoning and a record carrying only a conclusion are being written into the same place, and which of the two can show its working",
      "cannotEstablish": "anything about the real world, and nothing about who is composing the overwrite",
      "studentPage": "student-record-04",
      "accessiblePage": "accessible-record-04"
    },
    {
      "id": "ilreth-testimony",
      "printedLabel": null,
      "band": "fictional-case",
      "sublabel": "OPTIONAL CONTEXT - NOT REQUIRED",
      "title": "Delegate Ilreth-Mar",
      "what": "A delegate who came to the summit expecting to record that knowledge does not travel between species, and who reports that the evidence turned them.",
      "establishes": "nothing that any task requires",
      "cannotEstablish": "anything at all for scoring purposes; it is not assessed, and the learner editions say only that it is optional and that nothing on those pages depends on it",
      "optional": true,
      "studentPage": "student-record-04",
      "accessiblePage": "accessible-record-04"
    },
    {
      "id": "deep-time-record",
      "printedLabel": "F",
      "band": "real-documented",
      "sublabel": "THREE SEPARATELY STATUSED BLOCKS",
      "title": "The deep-time record",
      "blocks": [
        {
          "label": "F1",
          "band": "real-documented",
          "certifiedBy": [
            "strullu-derrien-2026",
            "strullu-derrien-2018"
          ],
          "what": "that mycorrhizal associations between fungi and plant roots occur in about 85 per cent of living plant species, and that the geological record of those associations is sparse"
        },
        {
          "label": "F2",
          "band": "real-fossil",
          "certifiedBy": [
            "strullu-derrien-2026"
          ],
          "what": "the arbuscular mycorrhiza preserved inside Aglaophyton majus in the Windyfield Chert at Rhynie, with arbuscules, vesicles, spores and intercellular hyphae visible, in rock radiometrically dated to 407.1 plus or minus 2.2 million years"
        },
        {
          "label": "F3",
          "band": "real-inferred",
          "certifiedBy": [
            "strullu-derrien-2018"
          ],
          "what": "how the earlier history is reconstructed when the fossil record is sparse - fossil evidence combined with calibrated phylogenetic trees and genomic evidence, as inference rather than direct observation, and for which this packet prints no date"
        }
      ],
      "what": "One brief carrying three separately labelled and separately statused blocks, because the distinction between them is the thing Task 3 assesses.",
      "establishes": "what is documented, what a fossil directly shows and dates, and what is inferred instead of observed",
      "cannotEstablish": "when mycorrhizal symbiosis began",
      "studentPage": "student-record-06",
      "accessiblePage": "accessible-record-06"
    },
    {
      "id": "network-dispute",
      "printedLabel": "G",
      "band": "real-debated",
      "sublabel": "GENERALIZATION NOT ESTABLISHED",
      "title": "The generalization under dispute",
      "certifiedBy": [
        "karst-2023"
      ],
      "what": "A published review evaluating three widely repeated claims about common mycorrhizal networks in forests and reporting a verdict on each, together with its finding that unsupported claims in the citing literature have doubled in twenty-five years.",
      "establishes": "that three named generalizations are insufficiently supported or without peer-reviewed published evidence, and why methodology and alternative explanations matter",
      "cannotEstablish": "that transfer through common mycorrhizal networks never occurs",
      "studentPage": "student-record-07",
      "accessiblePage": "accessible-record-07"
    },
    {
      "id": "network-counterperspective",
      "printedLabel": "H",
      "band": "real-some-systems",
      "sublabel": "SUPPORTED IN SOME SYSTEMS",
      "title": "The counter-perspective",
      "certifiedBy": [
        "merckx-2024"
      ],
      "what": "A published argument that plants which cannot make their own food must obtain carbon through common mycorrhizal networks, and are therefore direct natural evidence that those networks occur and function, with net carbon transfer among diverse plants through shared fungi.",
      "establishes": "that transfer occurs in the particular biological systems mycoheterotrophy documents, so that a learner does not overcorrect to the claim that networks do nothing",
      "cannotEstablish": "the three generalizations Source G evaluated",
      "studentPage": "student-record-08",
      "accessiblePage": "accessible-record-07"
    }
  ],
  "answerKeyReachability": {
    "id": "case12-answer-key-reachability-v1.0",
    "rule": "Every graded claim in the Answer Key is traceable to evidence a learner can actually reach in the packet. No exemplar depends on a line available only in play, on a source the packet does not print, or on a real-world fact outside the four certified publications.",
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
        "caseSourceId": "garden-condition",
        "printedLabel": "A",
        "studentPage": "student-record-02",
        "accessiblePage": "accessible-record-02"
      },
      {
        "caseSourceId": "soil-network-scan",
        "printedLabel": "B",
        "studentPage": "student-record-03",
        "accessiblePage": "accessible-record-03"
      },
      {
        "caseSourceId": "kess-reading",
        "printedLabel": "C",
        "studentPage": "student-record-03",
        "accessiblePage": "accessible-record-03"
      },
      {
        "caseSourceId": "chemistry-survey",
        "printedLabel": "D",
        "studentPage": "student-record-04",
        "accessiblePage": "accessible-record-04"
      },
      {
        "caseSourceId": "live-record",
        "printedLabel": "E",
        "studentPage": "student-record-04",
        "accessiblePage": "accessible-record-04"
      },
      {
        "caseSourceId": "ilreth-testimony",
        "printedLabel": null,
        "studentPage": "student-record-04",
        "accessiblePage": "accessible-record-04"
      },
      {
        "caseSourceId": "deep-time-record",
        "printedLabel": "F",
        "studentPage": "student-record-06",
        "accessiblePage": "accessible-record-06"
      },
      {
        "caseSourceId": "network-dispute",
        "printedLabel": "G",
        "studentPage": "student-record-07",
        "accessiblePage": "accessible-record-07"
      },
      {
        "caseSourceId": "network-counterperspective",
        "printedLabel": "H",
        "studentPage": "student-record-08",
        "accessiblePage": "accessible-record-07"
      }
    ],
    "forbiddenOffRouteEvidence": [
      {
        "id": "optional-ilreth-context",
        "why": "Delegate Ilreth-Mar is optional and unassessed. No key entry, acceptable-variation note or rubric criterion may rest on it, and no keyed response may be reachable only through it.",
        "concepts": [
          "Ilreth-Mar",
          "the sceptic who was convinced",
          "the hostile witness"
        ],
        "patterns": [
          "\\bIlreth[- ]?Mar\\b",
          "\\bhostile witness\\b",
          "\\bsceptic(?:al)? delegate\\b"
        ]
      },
      {
        "id": "capstone-material",
        "why": "The identity, motive and works of whoever composes the overwrite belong to the Program Capstone and are neither taught nor assessed here.",
        "concepts": [
          "who is writing the overwrite",
          "the source of the forgeries",
          "the saboteur's motive"
        ],
        "patterns": [
          "\\bthe saboteur\\b",
          "\\bwho (?:is )?(?:writing|composing) the overwrite\\b",
          "\\bthe source of the forgeries\\b"
        ]
      },
      {
        "id": "runtime-only-narrative",
        "why": "The live-urgency interject and companion relays appear only in play and are not reproduced.",
        "concepts": [
          "the companion's live relay",
          "the urgency interject"
        ],
        "patterns": [
          "\\bcompanion (?:relay|hint)\\b",
          "\\burgency interject\\b"
        ]
      }
    ],
    "keyedSubpartRule": "Every assessed subpart of Tasks 1, 3, 4, 5, 6, 7 and 8 has a printed exemplar and a printed acceptable-variation note in the Answer Key.",
    "statusCrossingRule": {
      "partsOneToFourRealOnly": true,
      "partFiveFictionalOnly": true,
      "rule": "In Task 7, Parts 1 to 4 are real-world status statements and their exemplars cite only certified real sources; Part 5 is the fictional statement and its exemplar cites only fictional case sources. The acceptable-variation notes refuse a Part 1 to 4 response that cites a fictional source and a Part 5 response that cites a real publication."
    },
    "noOriginDateRule": "No Answer Key exemplar or acceptable-variation note prints a numeric date for the origin of mycorrhizal symbiosis, and the key explicitly refuses a response that supplies one."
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
    "culminationParityRule": "All six parts of the Qualified Evidence-Status Finding are parity obligations. Nothing in the culminating product is reduced in the Accessible edition; only status-specific sentence frames and an out-of-case worked example are added. The final synthesis in Part 6 is written independently in both editions.",
    "accessibleNotSmallerRule": "No Accessible constructed-response area is smaller than its Student counterpart for the same independent writing obligation. Where an obligation is reduced, the reduction is declared and the remaining area is still at least as large.",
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
        "id": "claim-question",
        "obligation": "three short constructed responses",
        "student": "t2-requires, t2-check, t2-provisional",
        "accessible": "a2-requires, a2-check, a2-provisional",
        "differenceClass": "chunking"
      },
      {
        "task": "3",
        "id": "deep-time-sort",
        "obligation": "six statement classifications",
        "student": "t3-s1..s6",
        "accessible": "a3-s1..s6",
        "differenceClass": "parity"
      },
      {
        "task": "3",
        "id": "deep-time-what-dated",
        "obligation": "what the 407-million-year figure dates",
        "student": "t3-what-dated",
        "accessible": "a3-what-dated",
        "differenceClass": "parity"
      },
      {
        "task": "3",
        "id": "deep-time-why",
        "obligation": "why the two cannot be merged",
        "student": "t3-why",
        "accessible": "a3-why",
        "differenceClass": "parity"
      },
      {
        "task": "4",
        "id": "source-measure",
        "obligation": "sixteen short phrase cells",
        "student": "t4-r1-con..t4-r8-lim",
        "accessible": "a4-r1-con..a4-r8-lim",
        "differenceClass": "declared-reduction"
      },
      {
        "task": "5",
        "id": "claim-placements",
        "obligation": "ten claim placements",
        "student": "t5-c1..c10",
        "accessible": "a5-c1..c10",
        "differenceClass": "declared-reduction"
      },
      {
        "task": "5",
        "id": "different-in-kind",
        "obligation": "why the fictional field is different in kind",
        "student": "t5-in-kind",
        "accessible": "a5-in-kind",
        "differenceClass": "parity"
      },
      {
        "task": "6",
        "id": "claim-verdicts",
        "obligation": "four verdicts with reasons",
        "student": "t6-v1..v4, t6-r1..r4",
        "accessible": "a6-v1..v4, a6-r1..r4",
        "differenceClass": "declared-reduction"
      },
      {
        "task": "6",
        "id": "corrected-restatement",
        "obligation": "one corrected restatement",
        "student": "t6-corrected",
        "accessible": "a6-corrected",
        "differenceClass": "parity"
      },
      {
        "task": "7",
        "id": "part-1-documented",
        "obligation": "one documented claim with its source",
        "student": "t7-p1",
        "accessible": "a7-p1",
        "differenceClass": "parity"
      },
      {
        "task": "7",
        "id": "part-2-fossil",
        "obligation": "one direct fossil statement with its source",
        "student": "t7-p2",
        "accessible": "a7-p2",
        "differenceClass": "parity"
      },
      {
        "task": "7",
        "id": "part-3-some-systems",
        "obligation": "one supported-in-some-systems claim with its system named",
        "student": "t7-p3",
        "accessible": "a7-p3",
        "differenceClass": "parity"
      },
      {
        "task": "7",
        "id": "part-4-debated",
        "obligation": "one debated claim and what would establish it",
        "student": "t7-p4",
        "accessible": "a7-p4",
        "differenceClass": "parity"
      },
      {
        "task": "7",
        "id": "part-5-fictional",
        "obligation": "one fictional finding",
        "student": "t7-p5",
        "accessible": "a7-p5",
        "differenceClass": "parity"
      },
      {
        "task": "7",
        "id": "part-6-synthesis",
        "obligation": "the final qualified synthesis",
        "student": "t7-p6",
        "accessible": "a7-p6",
        "differenceClass": "parity"
      },
      {
        "task": "8",
        "id": "transfer-status",
        "obligation": "one status assignment",
        "student": "t8-status",
        "accessible": "a8-status",
        "differenceClass": "parity"
      },
      {
        "task": "8",
        "id": "transfer-reason",
        "obligation": "why that status",
        "student": "t8-reason",
        "accessible": "a8-reason",
        "differenceClass": "parity"
      },
      {
        "task": "8",
        "id": "transfer-evidence",
        "obligation": "what evidence would strengthen it",
        "student": "t8-evidence",
        "accessible": "a8-evidence",
        "differenceClass": "parity"
      }
    ]
  },
  "accessibleAdaptations": [
    {
      "id": "t1-definitions-adjacent",
      "task": "1",
      "what": "Each definition is repeated immediately beside its applied statement rather than only in a list above.",
      "effect": "No obligation changes; the learner does not have to hold seven definitions in memory while working.",
      "whyNotALeak": "The definitions are printed in the Student edition too. Moving them closer removes a memory load, not the application.",
      "declaredIn": "accessible-record-02",
      "differenceClass": "accessible-only"
    },
    {
      "id": "t3-dates-and-statements-supplied",
      "task": "3",
      "what": "The dates and statements are supplied in full and the learner classifies them as DIRECT EVIDENCE or INFERENCE.",
      "effect": "The learner does not reconstruct a chronology; the classification and the two written responses are unchanged.",
      "whyNotALeak": "The Student edition also supplies the statements. Classification is the assessed reasoning in both editions.",
      "declaredIn": "accessible-record-09",
      "differenceClass": "parity"
    },
    {
      "id": "t4-row-modelled-and-contributions-prefilled",
      "task": "4",
      "what": "Source A's row is completed as a worked example, and the contribution cell is prefilled for four of the remaining seven sources.",
      "effect": "The learner completes ten of the sixteen cells - three contribution cells and seven limitation cells. Every limitation cell except the worked example's remains the learner's.",
      "whyNotALeak": "The modelled row is the one whose limit is most obvious. The limitation cells, which are the reasoning the task exists to assess, all remain the learner's, including for the documented and fossil sources.",
      "declaredIn": "accessible-record-10",
      "differenceClass": "declared-reduction"
    },
    {
      "id": "t5-two-examples-pre-placed",
      "task": "5",
      "what": "One obviously fictional claim and one obviously direct-fossil claim are pre-placed as examples.",
      "effect": "The learner places eight of the ten claims; the closing written response is unchanged.",
      "whyNotALeak": "The two pre-placed claims are the two least contested placements in the set. Every placement that requires distinguishing documented from supported-in-some-systems from debated from inferred remains the learner's.",
      "declaredIn": "accessible-record-12",
      "differenceClass": "declared-reduction"
    },
    {
      "id": "t6-claims-supplied-with-frames",
      "task": "6",
      "what": "The four formulations are supplied with a verdict word bank of three options and a sentence frame for each reason.",
      "effect": "The learner supplies every verdict and every reason; the frame supplies the sentence shape only.",
      "whyNotALeak": "The Student edition supplies the four formulations too. The frame does not name which verdict applies, and the corrected restatement is written without a frame.",
      "declaredIn": "accessible-record-13",
      "differenceClass": "declared-reduction"
    },
    {
      "id": "t7-status-frames",
      "task": "7",
      "what": "Each of Parts 1 to 5 carries a status-specific sentence frame naming what that status requires.",
      "effect": "No obligation changes. Part 6, the final qualified synthesis, carries no frame and is written independently.",
      "whyNotALeak": "The frames restate the status definitions already printed in the notice in both editions. The judgment that has to be made in each part is untouched, and the synthesis is unframed.",
      "declaredIn": "accessible-record-14",
      "differenceClass": "chunking"
    },
    {
      "id": "t7-worked-example-out-of-case",
      "task": "7",
      "what": "A worked six-part example is printed using an out-of-case topic.",
      "effect": "The learner sees the shape of the product without seeing any of its content.",
      "whyNotALeak": "The example uses a subject that appears nowhere in this case, so it models structure and leaks no placement, verdict or finding.",
      "declaredIn": "accessible-record-13",
      "differenceClass": "accessible-only"
    },
    {
      "id": "bullets-permitted",
      "task": "all",
      "what": "Bullets or short evidence phrases are accepted wherever prose is not the objective.",
      "effect": "Response form is widened; response content is not.",
      "whyNotALeak": "The Answer Key's acceptance language is written to accept bullets and phrases in both editions, so the key is never narrower than the Accessible prompt.",
      "declaredIn": "accessible-record-01",
      "differenceClass": "accessible-only"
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
      "designNote": "Exemptions are concept-scoped rather than blanket: an exempt subtree is removed from its parent block and scanned separately with only the concepts its own exemption declares, so an exemption that allows two classes cannot quietly excuse the other six.",
      "boundednessDisclaimer": "These classes are closed and bounded. They are deliberately not a claim of semantic completeness: they defend the eight specific collapses this case is known to be at risk of, each with a positive structural marker the packet must carry and negative controls the validator must reject."
    },
    "concepts": [
      {
        "id": "firstGardenAsWildProof",
        "what": "The fictional engineered First Garden network asserted as proof of a general natural network.",
        "positiveMarker": "every printed description of the whole-slope network carries a cultivated, engineered or built qualifier"
      },
      {
        "id": "symbiosisAsUniversalSharing",
        "what": "Established root-and-fungus symbiosis asserted as proof that plants broadly exchange water, nutrients or signals through common mycorrhizal networks.",
        "positiveMarker": "Figure 2 keeps the two claims in separately bordered panels with a printed divider"
      },
      {
        "id": "debatedMeansNever",
        "what": "Scientific dispute or an unestablished generalization asserted to mean that transfer never occurs.",
        "positiveMarker": "the printed rule that debated means the generalization is not established, not that the process never happens"
      },
      {
        "id": "fossilAgeAsOrigin",
        "what": "The direct fossil age asserted to be the date mycorrhizal symbiosis originated.",
        "positiveMarker": "every printed 407-million-year figure sits with the words fossil, chert or preserved in the same proposition"
      },
      {
        "id": "inferenceAsObservation",
        "what": "The older evolutionary inference presented as direct fossil evidence or direct observation.",
        "positiveMarker": "every inferred-origin proposition carries an inference qualifier and no date"
      },
      {
        "id": "fictionalRepairAsTreatment",
        "what": "The fictional cross-zone inoculation asserted as an established real-world ecosystem intervention or result.",
        "positiveMarker": "every inoculation proposition carries a fictional or in-world qualifier"
      },
      {
        "id": "optionalEvidenceRequired",
        "what": "The optional Ilreth-Mar context silently becoming necessary for a scored answer.",
        "positiveMarker": "the Ilreth-Mar card sits inside [data-optional-context], prints OPTIONAL CONTEXT - NOT REQUIRED, and states that nothing on those pages depends on it"
      },
      {
        "id": "case12AssertsCapstoneLifecycle",
        "what": "Case 12 validation or package records asserting a Program Capstone or later-unit lifecycle state.",
        "positiveMarker": "no Case 12 curriculum artifact names the Program Capstone identifier or reserves a future display order"
      }
    ],
    "exemptions": [
      {
        "id": "teacher-misconception",
        "roles": [
          "teacher"
        ],
        "purpose": "The Teacher Guide must be able to name the misconceptions it teaches against, verbatim, in order to be usable.",
        "allowedConcepts": [
          "firstGardenAsWildProof",
          "symbiosisAsUniversalSharing",
          "debatedMeansNever",
          "fossilAgeAsOrigin",
          "inferenceAsObservation",
          "fictionalRepairAsTreatment"
        ]
      },
      {
        "id": "answer-key-tested-claim",
        "roles": [
          "answer"
        ],
        "purpose": "The Answer Key must be able to restate a tested formulation in order to explain why it fails.",
        "allowedConcepts": [
          "symbiosisAsUniversalSharing",
          "debatedMeansNever",
          "firstGardenAsWildProof",
          "fictionalRepairAsTreatment"
        ]
      },
      {
        "id": "answer-key-floor",
        "roles": [
          "answer"
        ],
        "purpose": "The Answer Key's refusal floors must name the claims they refuse.",
        "allowedConcepts": [
          "firstGardenAsWildProof",
          "symbiosisAsUniversalSharing",
          "debatedMeansNever",
          "fossilAgeAsOrigin",
          "inferenceAsObservation",
          "fictionalRepairAsTreatment",
          "optionalEvidenceRequired"
        ]
      }
    ],
    "structuralExemptSelectors": [
      {
        "selector": "[data-tested-claim]",
        "allowedConcepts": [
          "symbiosisAsUniversalSharing",
          "debatedMeansNever",
          "firstGardenAsWildProof",
          "fictionalRepairAsTreatment"
        ],
        "why": "A marked formulation under test is printed so the learner can judge it, and is not a curriculum assertion."
      },
      {
        "selector": "[data-fictional-data]",
        "allowedConcepts": [
          "firstGardenAsWildProof",
          "fictionalRepairAsTreatment"
        ],
        "why": "An in-world instrument extract prints the case's own invented values. It is the game layer, and the packet marks it as such in words on the same card."
      },
      {
        "selector": "[data-optional-context]",
        "allowedConcepts": [
          "optionalEvidenceRequired"
        ],
        "why": "The optional card names itself as optional and states that nothing on those pages depends on it; the concept exists to stop it being relied on, not to stop it existing."
      }
    ]
  },
  "standards": {
    "directlyAssessed": [
      {
        "code": "C3 D3.2.6-8",
        "text": "Evaluate the credibility of a source by determining its relevance and intended use.",
        "where": "Task 4 determines what each source contributes and what it cannot establish; Task 5 assigns each claim to the status its source can actually support.",
        "limit": "Eight printed sources, five of them openly invented as a class."
      },
      {
        "code": "CCSS RH.6-8.8",
        "text": "Distinguish among fact, opinion, and reasoned judgment in a text.",
        "where": "Task 3 separates a dated fossil observation from a reasoned inference; Task 6 separates what each source reports from what a popular formulation asserts.",
        "limit": "A bounded printed set, not continuous text."
      },
      {
        "code": "CCSS RH.6-8.9",
        "text": "Analyze the relationship between a primary and secondary source on the same topic.",
        "where": "Task 6 sets Source G and Source H against each other on the same topic and requires a judgment that neither overgeneralizes nor denies; Task 7 Parts 3 and 4 hold their two verdicts separate.",
        "limit": "Two published sources in tension, supplied rather than located by the learner."
      }
    ],
    "supporting": [
      {
        "code": "CCSS WHST.6-8.1",
        "text": "Write arguments focused on discipline-specific content.",
        "where": "Task 7 is a six-part argument in which every part must name its evidence status, and Task 8 is a bounded claim with the evidence that would change it.",
        "limit": "Six short structured parts, scored for reasoning rather than craft."
      }
    ],
    "contextual": [
      {
        "code": "Life science — symbiosis and evolution",
        "text": "Mycorrhizal symbiosis and its deep-time record are contextual support only.",
        "where": "Sources F, G and H are material the learner evaluates; no task asks a learner to explain the biology of symbiosis or to construct an evolutionary account.",
        "limit": "Not a standards claim of any kind."
      }
    ],
    "ngss": "No NGSS performance expectation is claimed at any status. The case uses real biological research as material to evaluate; no task asks a learner to construct a scientific explanation of a natural phenomenon, develop or use a model of a natural system, or analyse and interpret scientific data. A case is not a science case because science appears in it, and this list is not to be inflated. Claiming a direct NGSS performance expectation for this case would require a task architecture that actually assesses one, and separate PMO authorization.",
    "rationale": "This is an evidence-status and scientific-claim audit. The three directly assessed standards are the three the tasks actually measure: source credibility determined by relevance and intended use, the distinction between a reported fact and a reasoned judgment, and the relationship between two sources addressing the same topic from different evidence positions. Argumentation is genuinely present but is supporting rather than direct, because the written product is six short structured parts rather than a sustained argument. The biology is contextual and is claimed at no standards status at all."
  }
};
