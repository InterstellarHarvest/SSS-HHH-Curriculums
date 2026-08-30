# SSS + HHH Curriculums

Curriculum library for **Space Sprout Sleuth (SSS)** and **Hunger, Harvest, & History (HHH)** — two connected educational game series built around science investigation, evidence, and problem solving.

Both curriculum programs are complete and frozen. This repository preserves their released classroom materials, shared curriculum system, authoring tools, standards, and release history.

## Start Here

| | Space Sprout Sleuth | Hunger, Harvest, & History |
| --- | --- | --- |
| **Curriculum** | [Browse SSS](sss/) | [Browse HHH](hhh/) |
| **Play** | [Play Space Sprout Sleuth](https://interstellarharvest.github.io/Space-Sprout-Sleuth/) | [Play Hunger, Harvest, & History](https://interstellarharvest.github.io/Hunger-Harvest-History/) |
| **Game repository** | [InterstellarHarvest/Space-Sprout-Sleuth](https://github.com/InterstellarHarvest/Space-Sprout-Sleuth) | [InterstellarHarvest/Hunger-Harvest-History](https://github.com/InterstellarHarvest/Hunger-Harvest-History) |

### Curriculum Editor

The repository includes a local Curriculum Editor for viewing, editing, printing, and exporting every released curriculum unit.

On macOS, from a local clone of this repository, double-click:

`apps/curriculum-editor/launcher.app`

The launcher starts the repository-local server and opens the editor in your browser.

The repository must be present locally; the launcher is not a standalone copy of the editor.

[Curriculum Editor documentation](apps/curriculum-editor/README.md)

---

## The Projects

### Space Sprout Sleuth

**Space Sprout Sleuth** is a retro-pixel science detective game about growing food beyond Earth.

Students investigate crop failures across space habitats by questioning crew members, examining plants, reading mission records, interpreting sensor data, gathering evidence, and diagnosing what went wrong.

The science includes topics such as:

- gravitropism;
- pollination;
- light quality and light stress;
- radiation;
- plant signaling and symbiosis;
- circadian biology;
- hormesis;
- ecosystem and mycorrhizal relationships.

The released curriculum contains **13 cases across two campaigns**:

- **Campaign 1:** 7 cases
- **Campaign 2:** 6 cases

**Play:** [Space Sprout Sleuth](https://interstellarharvest.github.io/Space-Sprout-Sleuth/)<br>
**Game repository:** [InterstellarHarvest/Space-Sprout-Sleuth](https://github.com/InterstellarHarvest/Space-Sprout-Sleuth)<br>
**Curriculum:** [Browse the SSS curriculum](sss/)

---

### Hunger, Harvest, & History

**Hunger, Harvest, & History** follows the same universe into the history and science of agriculture.

As an agent of the **Temporal Agricultural Archive (TAA)**, the player investigates pivotal moments in humanity's relationship with food, farming, ecosystems, and agricultural knowledge — separating evidence from distorted or incomplete versions of the historical record.

Topics include:

- plant domestication and selection;
- irrigation and soil salinization;
- monoculture and plant disease;
- nitrogen fixation and fertilizer;
- soil conservation;
- vertical and closed-loop farming;
- chinampa agriculture;
- seed preservation;
- the Green Revolution;
- ecological relationships and agricultural knowledge.

The released curriculum contains **15 instructional units across two campaigns**:

- 1 Archive Orientation;
- 12 numbered Core Cases;
- 1 Campaign 1 Synthesis;
- 1 Program Capstone — **The Source**.

The Program Capstone is the terminal HHH instructional unit.

**Play:** [Hunger, Harvest, & History](https://interstellarharvest.github.io/Hunger-Harvest-History/)<br>
**Game repository:** [InterstellarHarvest/Hunger-Harvest-History](https://github.com/InterstellarHarvest/Hunger-Harvest-History)<br>
**Curriculum:** [Browse the HHH curriculum](hhh/)

---

## The Curriculum Library

Together, SSS and HHH contain **28 released instructional units**, all maintained as `APPROVED_STABLE`.

- **Space Sprout Sleuth:** 13 released cases
- **Hunger, Harvest, & History:** 15 released instructional units

Every curriculum package is built around four classroom roles:

**Student** — the primary student-facing investigation materials.

**Teacher** — instructional guidance, task references, facilitation support, source support, and grading guidance.

**Answer Key** — concise expected responses and acceptable alternatives.

**Accessible** — a supported version of the student investigation that reduces barriers while preserving the intended learning goal.

The curriculum is designed as a companion to the games rather than a transcript of them. Students work with evidence, models, records, explanations, and decisions that extend the game investigations into classroom learning.

---

## How the Curriculum Works

Each instructional unit is a self-contained curriculum package connected to a specific game investigation or program milestone.

A package contains the instructional content, presentation rules, task definitions, layout information, referenced assets, and release history needed to reproduce its approved classroom materials.

The central Curriculum Editor reads those packages and presents them through one common interface.

The four roles remain separate instructional documents, while shared design and production rules keep the programs visually and structurally consistent.

### Student

Student editions contain the primary investigation tasks, evidence work, models, written explanations, and response spaces.

### Teacher

Teacher editions provide the instructional route for the same investigation, including facilitation guidance, task references, instructional notes, source support, grading criteria, and expected reasoning.

### Answer Key

Answer Keys provide concise expected responses and acceptable alternatives without turning the key into a second Teacher Edition.

### Accessible

Accessible editions provide additional scaffolding, reduced response demands, guided structures, and other task-specific support while preserving the central learning goal of the investigation.

---

## Curriculum Editor

The **SSS/HHH Curriculum Editor** is the common interface for all 28 released curriculum units.

It supports:

- curriculum, campaign, and unit selection;
- Student, Teacher, Answer Key, and Accessible editions;
- color and grayscale presentation;
- response entry;
- instructional text editing;
- worksheet export;
- editable HTML export;
- browser printing and Save as PDF;
- controlled Student and Accessible response-area adjustment.

### Launching the Editor

The editor runs from a **local copy of this repository**.

On macOS, use:

`apps/curriculum-editor/launcher.app`

The launcher starts the local Curriculum Editor server automatically and opens the editor in a browser.

For debugging, the command launcher is also available:

`apps/curriculum-editor/Open Curriculum Editor.command`

The direct server command remains available for development use:

```bash
python3 apps/curriculum-editor/serve.py
```

The editor is then available at:

`http://127.0.0.1:8000/apps/curriculum-editor/`

The normal launcher prefers Firefox when it is installed and otherwise uses the system default browser.

### Using the Editor on Another Computer

The launcher does **not** contain the curriculum or editor by itself.

To use the Curriculum Editor on another Mac:

1. clone or download the full `SSS-HHH-Curriculums` repository;
2. open the local repository;
3. double-click `apps/curriculum-editor/launcher.app`.

For computers that will be used to edit curriculum and preserve those changes through Git, a normal Git clone is preferred over a downloaded ZIP.

See [the Curriculum Editor documentation](apps/curriculum-editor/README.md) for the full editor workflow.

---

## Repository Structure

```text
SSS-HHH-Curriculums/
├── sss/
│   ├── campaign-1/
│   ├── campaign-2/
│   ├── blueprint/
│   └── audit/
│
├── hhh/
│   ├── campaign-1/
│   ├── campaign-2/
│   ├── blueprint/
│   ├── audit/
│   └── production/
│
├── apps/
│   └── curriculum-editor/
│
└── shared/
    ├── curriculum-bible/
    ├── visual-style-guide/
    ├── implementation/
    ├── validation/
    └── assets/
```

The SSS and HHH directories intentionally do not have identical supporting structures. Each retains the records and production areas required by that program.

---

## Curriculum Package Structure

Released instructional units use a canonical package structure similar to:

```text
case-or-unit/
├── README.md
├── source/
│   ├── case-package.json
│   ├── content.html
│   ├── presentation.css
│   ├── task-registry.js
│   ├── layout-overrides.json
│   └── referenced assets
└── history/
    ├── release-vX.json
    └── owner-approval records
```

The files under `source/` are the active curriculum source for that package.

The `history/` directory preserves release provenance and approval records for completed releases.

Historical releases are preserved rather than rewritten.

---

## Shared Curriculum System

SSS and HHH use the same underlying curriculum architecture and production standards.

Important shared resources include:

- [Curriculum Bible](shared/curriculum-bible/SSS_HHH_CURRICULUM_BIBLE_v1.3.md)
- [Visual Style Guide](shared/visual-style-guide/VISUAL_STYLE_GUIDE_v1.0.md)
- [Case Registry](shared/implementation/case-registry.v2.json)
- [Curriculum Editor Architecture](shared/implementation/CURRICULUM_EDITOR_ARCHITECTURE_v1.0.md)
- [Repository Curriculum Library Architecture](shared/implementation/REPOSITORY_CURRICULUM_LIBRARY_ARCHITECTURE.md)

Additional shared implementation, accessibility, production, validation, and historical records remain in their respective repository directories.

The versioned records are intentionally retained so the final curriculum can be traced through its production and approval history.

---

## Quick Links

### Curriculum

- [Space Sprout Sleuth curriculum](sss/)
- [Hunger, Harvest, & History curriculum](hhh/)
- [Curriculum Editor](apps/curriculum-editor/)
- [Shared curriculum resources](shared/)

### Space Sprout Sleuth

- [Play the game](https://interstellarharvest.github.io/Space-Sprout-Sleuth/)
- [Game repository](https://github.com/InterstellarHarvest/Space-Sprout-Sleuth)

### Hunger, Harvest, & History

- [Play the game](https://interstellarharvest.github.io/Hunger-Harvest-History/)
- [Game repository](https://github.com/InterstellarHarvest/Hunger-Harvest-History)
