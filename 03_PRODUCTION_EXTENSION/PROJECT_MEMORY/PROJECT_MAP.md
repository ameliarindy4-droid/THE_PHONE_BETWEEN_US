# PROJECT_MAP — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Root:** `C:\Users\lenip\THE_PHONE_BETWEEN_US`  
**Classification rule:** Do not move or delete anything during mapping.

## Directory map

| Path | Classification | Notes |
|------|---------------|-------|
| `00_PROJECT_CONTROL/` | CANONICAL | Central control docs (4 md files) |
| `01_PROJECT_BIBLE/` | CANONICAL | Canon project docs (brief, state, memory, story, risk, decision, asset inventory) |
| `01_LEGACY_SKILLS/` | EMPTY / MISLEADING | Empty dir; legacy skills actually in `.claude/skills/` |
| `02_CHARACTERS/` | CANONICAL | Character references: 2 root PNGs + CHAR-001/CHAR-002 subdirs |
| `02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/` | CANONICAL | Arsen; 01_MASTER_REFERENCE has 1 PNG; other subdirs empty |
| `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/` | CANONICAL | Elara; 02_CHARACTER_SHEETS has 1 PNG; other subdirs empty |
| `02_PRODUCTION_EXTENSION/` | EMPTY / MISLEADING | Empty dir; real extension is `03_PRODUCTION_EXTENSION/` |
| `03_AUDIO_ASSETS/` | CANONICAL | 1 ElevenLabs MP3 |
| `03_PRODUCTION_EXTENSION/` | CANONICAL | Extension package v0.1.0; 5 modules |
| `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/` | CANONICAL | New memory system (this session) |
| `03_PRODUCTION_EXTENSION/production-orchestrator/` | CANONICAL | Implemented task engine |
| `03_PRODUCTION_EXTENSION/layer-animation-system/` | EMPTY | No code |
| `03_PRODUCTION_EXTENSION/audio-post-production/` | EMPTY | No code |
| `03_PRODUCTION_EXTENSION/rendering-pipeline/` | EMPTY | No code |
| `03_PRODUCTION_EXTENSION/production-quality-control/` | EMPTY | No code |
| `03_PROJECT_BIBLE/` | EMPTY / DUPLICATE | Empty; name collides with `01_PROJECT_BIBLE/` |
| `04_CHARACTERS/` | EMPTY / DUPLICATE | Mirrors `02_CHARACTERS/` structure, no files |
| `04_VISUAL_REFERENCES/` | EMPTY | |
| `05_STORYBOARD/` | EMPTY | |
| `05_VISUAL_ASSETS/` | EMPTY | |
| `06_AUDIO/` | EMPTY | |
| `06_COMFYUI_WORKFLOWS/` | EMPTY | |
| `07_GENERATED_IMAGES/` | GENERATED / EMPTY | gitignored |
| `07_STORYBOARD/` | EMPTY | |
| `08_ANIMATION/` | EMPTY | |
| `08_GENERATED_VIDEOS/` | GENERATED / EMPTY | gitignored |
| `09_RENDER_OUTPUT/` | EMPTY | |
| `09_SOUND_AND_VOICE/` | CANONICAL | Voice-over DOCX (moved here from 01_PROJECT_BIBLE/) |
| `10_DOCUMENTATION/` | DUPLICATE | README.md identical to root README.md |
| `10_EDITING/` | GENERATED / EMPTY | gitignored |
| `11_QC/` | GENERATED / EMPTY | gitignored |
| `11_RESEARCH/` | EMPTY | |
| `12_FINAL_RENDER/` | GENERATED / EMPTY | gitignored |
| `12_TEMPLATES/` | EMPTY | |
| `13_ARCHIVE/` | EMPTY | |
| `13_RESEARCH/` | CANONICAL | Research pack ZIP + extracted folder (moved from .claude/) |
| `99_AUDIT_LOGS/` | CANONICAL | 5 CSV audit manifests |
| `.claude/skills/` | LEGACY / PROTECTED | 3 skills, v2.0.0, 72 files, hash-verified |

## Key file paths

- Project brief: `01_PROJECT_BIBLE/PROJECT_BRIEF.md`
- Story bible: `01_PROJECT_BIBLE/STORY_BIBLE.md`
- Asset inventory: `01_PROJECT_BIBLE/ASSET_INVENTORY.md`
- Risk register: `01_PROJECT_BIBLE/RISK_REGISTER.md`
- Arsen reference: `02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/01_MASTER_REFERENCE/Ash-Gray Executive Character Reference Board.png` (also at `02_CHARACTERS/` root — duplicate)
- Elara reference: `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/02_CHARACTER_SHEETS/Elegant Aristocratic Lady Character Sheet.png` (also at `02_CHARACTERS/` root — duplicate)
- Voice MP3: `03_AUDIO_ASSETS/ElevenLabs_2026-12-24T19_23_18__s50_sim75_v4 (1).mp3`
- Voice DOCX: `09_SOUND_AND_VOICE/THE PHONE BETWEEN US — Naskah Voice-Over v0.1.docx`
- Orchestrator engine: `03_PRODUCTION_EXTENSION/production-orchestrator/engine/orchestrator.py`
- Orchestrator tests: `03_PRODUCTION_EXTENSION/production-orchestrator/engine/tests/test_orchestrator.py`
- Task registry: `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_ID_REGISTRY.json`
- Skill manifests: `.claude/skills/*/PACKAGE_MANIFEST.json`
- Hash baseline: `99_AUDIT_LOGS/legacy_skills_hash_manifest.csv`
