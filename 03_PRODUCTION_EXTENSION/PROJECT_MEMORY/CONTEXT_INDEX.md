# CONTEXT_INDEX — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Purpose:** Prevent unnecessary loading of unrelated files. Read only what the task requires.

| Topic | Exact file path | Contains | Read when |
|-------|-----------------|----------|-----------|
| Project memory entry point | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/CLAUDE.md` | Identity, specs, roles, preservation rules, reading instructions | Every session start |
| Current project state | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/PROJECT_STATE.md` | Stage, phase, component status, blockers, next action | Every session start |
| Approved decisions | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/DECISION_REGISTER.md` | Decision ID, subject, value, status, impact | When a decision is referenced |
| Directory map | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/PROJECT_MAP.md` | All dirs classified, key file paths | When locating a file |
| Module status | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/MODULE_STATUS.md` | Per-module status, dependencies, tests, next action | Before touching a module |
| Implementation history | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/IMPLEMENTATION_LOG.md` | Chronological change log | Before making changes |
| Test results | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/TEST_REGISTER.md` | Test IDs, commands, results | Before/after tests |
| Project brief | `01_PROJECT_BIBLE/PROJECT_BRIEF.md` | Format, runtime, theme, scope, open questions | Story/scope questions |
| Story bible | `01_PROJECT_BIBLE/STORY_BIBLE.md` | Premise, theme, characters (NOT_PROVIDED), locations, props | Story questions |
| Asset inventory | `01_PROJECT_BIBLE/ASSET_INVENTORY.md` | Observed filenames, NOT_ANALYZED status | Before referencing any asset |
| Risk register | `01_PROJECT_BIBLE/RISK_REGISTER.md` | RISK-001..006 | Risk questions |
| Decision log (Bible) | `01_PROJECT_BIBLE/DECISION_LOG.md` | DEC-001..003 (draft) | Bible-scope decisions |
| Central control | `00_PROJECT_CONTROL/PROJECT_CONTROL.md` | Source-of-truth hierarchy, roles, workflow, QC rules | Operational questions |
| Central state | `00_PROJECT_CONTROL/PROJECT_STATE.md` | Stage 0 intake, next actions, limitations | Phase questions |
| Central decisions | `00_PROJECT_CONTROL/DECISION_LOG.md` | DEC-001..007 (PROPOSED) | Root-scope decisions |
| Changelog | `00_PROJECT_CONTROL/CHANGELOG.md` | Change history, structural changes, skill changes | History questions |
| Arsen reference | `02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/01_MASTER_REFERENCE/Ash-Gray Executive Character Reference Board.png` | CHAR-001 visual reference | Character work |
| Elara reference | `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/02_CHARACTER_SHEETS/Elegant Aristocratic Lady Character Sheet.png` | CHAR-002 visual reference | Character work |
| Voice MP3 | `03_AUDIO_ASSETS/ElevenLabs_2026-12-24T19_23_18__s50_sim75_v4 (1).mp3` | Voice-over source | Audio work |
| Voice DOCX | `09_SOUND_AND_VOICE/THE PHONE BETWEEN US — Naskah Voice-Over v0.1.docx` | Voice-over script | Audio/story work |
| Orchestrator engine | `03_PRODUCTION_EXTENSION/production-orchestrator/engine/orchestrator.py` | Task create/transition/status/doctor CLI | Task work |
| Orchestrator spec | `03_PRODUCTION_EXTENSION/production-orchestrator/ORCHESTRATOR_SPECIFICATION.md` | Module scope, workflow, QC, status model | Orchestrator questions |
| Task data contract | `03_PRODUCTION_EXTENSION/production-orchestrator/TASK_DATA_CONTRACT.md` | Task fields, statuses, transitions | Task design |
| Task ID rules | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_ID_REGISTRATION_RULES.md` | TPBU ID format, module codes, scene codes | Creating tasks |
| Task registry | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_ID_REGISTRY.json` | Registered tasks (0) | Task bookkeeping |
| Legacy skill manifest | `99_AUDIT_LOGS/legacy_skills_hash_manifest.csv` | SHA-256 baseline for 72 skill files | Integrity checks |
| Research architecture | `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH/03_SKILL_ARCHITECTURE/MASTER_ARCHITECTURE.md` | Proposed toolchain, gates, hardware (NOT approved) | Tooling research only |
