# PROJECT_CONTROL.md — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Version:** 1.0.0  
**Status:** Draft  
**Source of truth level:** 3 (Central Project Control documents)  
**Last updated:** 2026-12-25

---

## 1. Project Identity and Objectives

| Field | Value |
|-------|-------|
| Project ID | PRJ-2025-001 |
| Title | THE PHONE BETWEEN US |
| Format | Cinematic anime psychoeducational short film |
| Target runtime | 5 minutes (00:05:00.000) |
| Theme | Partner phubbing and emotional disconnection |
| Purpose | Illustrate the impact of excessive smartphone use on communication, emotional closeness, and couple relationships |
| Owner | user_and_director |
| Created | 2025 (exact date NOT_PROVIDED) |
| Creative lock | Draft |
| Script lock | Draft |

**Primary objective:** Produce a 5-minute cinematic anime short film that educates viewers about partner phubbing (phone snubbing) and its effect on emotional disconnection in romantic relationships.

---

## 2. Film Format and Production Specifications

| Specification | Value | Source | Verification |
|---------------|-------|--------|--------------|
| Format | Cinematic anime psychoeducational short film | PROJECT_BRIEF.md | Verified |
| Target runtime | 00:05:00.000 | PROJECT_BRIEF.md | Verified |
| Genre | Psychoeducational drama / slice-of-life anime | PROJECT_BRIEF.md | Verified |
| Tone | Intimate, observational, emotionally restrained | PROJECT_BRIEF.md | Verified |
| Audience | NOT_PROVIDED | PROJECT_BRIEF.md | Unverified |
| Language | NOT_PROVIDED | PROJECT_BRIEF.md | Unverified |
| Resolution | 1920 × 1080 | Approved (DEC-TECH-01) | Approved |
| Aspect ratio | NOT_PROVIDED | PROJECT_BRIEF.md | Unverified |
| Frame rate | 24 FPS | Approved (DEC-TECH-02) | Approved |
| Codec/container | MP4 H.264 | Approved (DEC-TECH-03) | Approved |
| Delivery specs | 1920 × 1080, MP4 H.264, 24 FPS | Approved (DEC-TECH-01/02/03) | Approved |

**Research reference (NOT production-verified):** `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH/03_SKILL_ARCHITECTURE/MASTER_ARCHITECTURE.md` proposes master target 1920x1080, 16:9, 24 fps; preview 1280x720, 24 fps. This is a research proposal, not an approved decision.

---

## 3. Canonical Directory Structure

```text
THE_PHONE_BETWEEN_US/
├── PROJECT_CONTROL.md          <- Central project control (this file)
├── PROJECT_STATE.md            <- Current project state
├── DECISION_LOG.md             <- Decision register
├── CHANGELOG.md                <- Change history
├── README.md                   <- Project overview
├── .gitignore                  <- Git ignore rules
├── 01_PROJECT_BIBLE/           <- Project Bible (canonical project documents)
│   ├── PROJECT_BRIEF.md
│   ├── PROJECT_STATE.md        <- Project Bible state (duplicate name, different scope)
│   ├── PROJECT_MEMORY.md       <- Project Bible memory
│   ├── STORY_BIBLE.md
│   ├── DECISION_LOG.md         <- Project Bible decision log (duplicate name, different scope)
│   ├── RISK_REGISTER.md
│   └── ASSET_INVENTORY.md
├── 02_CHARACTERS/              <- Character visual references
├── 03_AUDIO_ASSETS/            <- Audio source files
├── 04_VISUAL_REFERENCES/       <- Visual reference materials (empty)
├── 05_STORYBOARD/              <- Storyboard panels and animatics (empty)
├── 06_COMFYUI_WORKFLOWS/       <- AI generation workflows (empty)
├── 07_GENERATED_IMAGES/        <- Generated image outputs (empty, gitignored)
├── 08_GENERATED_VIDEOS/        <- Generated video outputs (empty, gitignored)
├── 09_SOUND_AND_VOICE/         <- Voice-over scripts and audio assets
│   └── THE PHONE BETWEEN US — Naskah Voice-Over v0.1.docx
├── 10_EDITING/                 <- Editing and compositing work (empty, gitignored)
├── 11_QC/                      <- Quality control reports (empty, gitignored)
├── 12_FINAL_RENDER/            <- Final delivery files (empty, gitignored)
└── 13_RESEARCH/                <- Research and technical documentation
    └── ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/
└── .claude/
    └── skills/                 <- Claude Code skills (do not modify)
        ├── anime-production-director/
        ├── character-audio-asset-studio/
        └── anime-animation-production-lab/
```

---

## 4. Source-of-Truth Hierarchy

| Priority | Source | Description |
|----------|--------|-------------|
| 1 | Explicitly approved user decisions | User-confirmed decisions override all other sources |
| 2 | Current canonical Project Bible documents | `01_PROJECT_BIBLE/` documents (PROJECT_BRIEF.md, STORY_BIBLE.md, etc.) |
| 3 | Central Project Control documents | `PROJECT_CONTROL.md`, `PROJECT_STATE.md`, `DECISION_LOG.md`, `CHANGELOG.md` (this level) |
| 4 | Approved skill instructions | `SKILL.md` and references inside `.claude/skills/` |
| 5 | Research and technical references | `13_RESEARCH/` documents |
| 6 | Proposals and working notes | Unverified drafts, assumptions, proposals |

**Conflict rule:** If two sources conflict, do not silently choose one. Record the conflict in `DECISION_LOG.md` as PROPOSED and request user clarification.

---

## 5. Roles of Claude Web, Claude Code, and Individual Skills

| Role | Responsibility | Location |
|------|---------------|----------|
| **Claude Code** | Local development environment, file operations, Git integration, skill invocation | Local machine (Windows 11) |
| **Claude Web** | Web-based conversation interface | Not configured in this repository |
| **anime-production-director** | Primary orchestrator. Owns creative direction, story canon, scope, approvals, project state, milestones, change control, final acceptance. | `.claude/skills/anime-production-director/` |
| **character-audio-asset-studio** | Source-asset analyst. Character image/reference inspection, voice/speaker mapping, audio metadata, transcripts, cue and sync data. | `.claude/skills/character-audio-asset-studio/` |
| **anime-animation-production-lab** | Visual production specialist. Storyboard, animatic, shot design, animation prompts, editing, QC. | `.claude/skills/anime-animation-production-lab/` |

**Skill-to-skill communication:** Manual handoff via APHC 2.0.0 envelope. Skills do not invoke each other automatically. The user must invoke the receiving skill and paste the payload.

**Claude Web ↔ Claude Code:** No verified integration. GitHub is the versioned exchange point, not a shared live conversation.

---

## 6. Production Workflow from Script to Final Rendering

| Stage | Gate | Responsible Skill | Output | Status |
|-------|------|-------------------|--------|--------|
| 0. Intake | User confirms intent | anime-production-director | Project ID, source inventory, initial brief | In progress |
| 1. Development | Concept approved | anime-production-director | Premise, logline, synopsis, beat sheet, outline | Pending |
| 2. Story lock | Script/story approved | anime-production-director | Script/treatment, scene list, estimated runtime | Pending |
| 3. Asset readiness | Assets approved | character-audio-asset-studio | Character Bible, Audio Bible, asset register | Pending |
| 4. Pre-production | Storyboard/animatic approved | anime-animation-production-lab | Scene & Shot Bible, storyboard, animatic, style guide | Pending |
| 5. Production | All shots have selected takes | anime-animation-production-lab + director tracking | Generated takes, selected takes, costs/credits | Pending |
| 6. Post-production | Technical + creative QC passed | anime-animation-production-lab | Edit timeline, compositing, mix, subtitles, export | Pending |
| 7. Delivery | User acceptance | anime-production-director | Manifest, versions, runtime, format, archive | Pending |

**Approval gates (from research):** STORY_LOCK → CHARACTER_LOCK → ANIMATIC_LOCK → FINAL_APPROVAL. Publishing requires final user approval.

---

## 7. Automation Architecture

**Current state:** Manual handoff only. No automated skill-to-skill invocation. No executable pipeline scripts.

**Proposed (from research, NOT implemented):**
- Master Production Orchestrator routes work and tracks state
- Python/PowerShell scripts for repeatable local actions
- Hooks enforce deterministic checks
- MCP connects external tools where supported
- GitHub is the versioned exchange point

**Proposed technical skills (NOT implemented):**
- 04 blender-production-engineer
- 05 2d-character-rigging-motion-engineer
- 06 dialogue-lip-sync-engineer
- 07 animation-pipeline-automation-engineer
- 08 compositing-editing-audio-engineer
- 09 asset-version-control-engineer
- 10 animation-technical-director-render-qc
- 11 animation-research-standards-engineer

**Critical rule:** Do not make every application mandatory. The orchestrator selects the lightest suitable tool per shot.

---

## 8. Communication and Handoff Protocol

**Contract:** APHC 2.0.0 (Anime Production Handoff Contract)

**Envelope fields:** contract_id, project_id, package_id, artifact_type, artifact_id, version, status, created_at, updated_at, source_of_truth, upstream_artifacts, open_questions, assumptions, change_summary

**Status flow:** draft → review → approved → locked → superseded

**Transfer mechanism:**
1. Sending skill emits a self-contained handoff with APHC envelope
2. User invokes the receiving skill and pastes the payload
3. If skill-to-skill invocation is unavailable, explain manual transfer in one sentence and provide complete payload
4. Receiving skill validates contract_id, required fields, status, and upstream references before proceeding

**Provenance labels:** USER_CONFIRMED, ASSET_OBSERVED, METADATA_MEASURED, TRANSCRIPT_VERBATIM, MODEL_INFERRED, ESTIMATED, NOT_ANALYZED, NOT_PROVIDED

---

## 9. File Naming and Versioning Rules

**ID format:** `CHAR-001`, `AUD-001`, `SCN-001`, `SHOT-001`, `DEC-001`, `REV-001`, `CUE-001`, `UTT-001`, `DEF-001`, `PNL-001`

**Time format:** `HH:MM:SS.mmm`; frame references include frame rate, e.g. `00:00:12.400 @ 24 fps`

**Versioning:** Semantic versioning — major = approved structural change, minor = additive change, patch = correction that does not alter meaning. Preserve source and previous approved version.

**Skill state files:** Each skill maintains its own `PROJECT_STATE.md` and `PROJECT_MEMORY.md` inside its folder. These are skill-local state, not the central project state.

**Document naming:** Use descriptive names with version suffix where appropriate. Do not rename existing files without explicit approval.

---

## 10. Approval Gates

| Gate | Criteria | Owner | Status |
|------|----------|-------|--------|
| STORY_LOCK | Script/story version approved or marked intentionally provisional | user_and_director | Pending |
| CHARACTER_LOCK | Required assets approved or gaps explicitly accepted | user_and_director | Pending |
| ANIMATIC_LOCK | Storyboard/animatic approved | user_and_director | Pending |
| FINAL_APPROVAL | User acceptance closes project | user_and_director | Pending |

**Rule:** Approval applies only to the artifact version reviewed. New edits create a new version and invalidate downstream approvals only where impact analysis says they depend on changed content.

---

## 11. Quality Assurance Requirements

**QC review passes (from anime-animation-production-lab):**
1. Story and shot intent
2. Character identity and design stability
3. Spatial and screen-direction continuity
4. Motion naturalness and temporal stability
5. Camera, composition, lighting, and style
6. Audio clarity and audiovisual sync
7. Subtitle/caption correctness
8. Technical playback and export metadata

**Defect severity:** BLOCKER (prevents delivery), MAJOR (materially damages comprehension/continuity), MINOR (noticeable but tolerable), NOTE (optional polish)

**Delivery status:** PASS, PASS_WITH_NOTES, or FAIL

**Evidence rule:** Do not claim a pass for media not viewed/listened to. A take can be generated but not approved.

---

## 12. Rules for Updating Project State

- Record date, change, reason, owner, approval status, and affected artifacts
- Never overwrite history; keep prior versions
- If persistence unavailable, return an updated copy-ready state block
- Clearly distinguish verified information from assumptions and unverified information
- Update `PROJECT_STATE.md` (root) after each meaningful stage
- Skill-local `PROJECT_STATE.md` files are updated independently by each skill

---

## 13. Rules for Preventing Conflicting Instructions

1. **Source-of-truth hierarchy applies:** Priority 1 (user decisions) > Priority 2 (Project Bible) > Priority 3 (Central Control) > Priority 4 (skill instructions) > Priority 5 (research) > Priority 6 (proposals)
2. **On conflict:** Record the conflict in `DECISION_LOG.md` as PROPOSED. Do not silently choose one source. Request user clarification.
3. **No silent overrides:** A lower-priority source cannot override a higher-priority source without explicit user approval.
4. **Change control:** A revision creates a new version and a change note. Keep prior versions and record downstream rework.
5. **Locked canon:** Any change to locked identity requires user approval and impact analysis of all dependent shots.

---

## 14. Known Limitations

- Delivery specs (resolution, fps, codec) are approved (DEC-TECH-01/02/03); language and aspect ratio remain NOT_PROVIDED
- Audience and language are NOT_PROVIDED
- No media inspection has been performed (all assets marked NOT_ANALYZED)
- No generator profile is verified (all capabilities UNVERIFIED)
- No rendering or generation software is installed or verified
- Skill-to-skill invocation is manual only
- Claude Web ↔ Claude Code integration is not verified

---

## 15. Document Relationships

```
USER DECISIONS (Priority 1)
    │
    ▼
01_PROJECT_BIBLE/ (Priority 2) ──────────────────┐
├── PROJECT_BRIEF.md                              │
├── STORY_BIBLE.md                                │
├── PROJECT_STATE.md (Bible scope)                │
├── PROJECT_MEMORY.md                             │
├── DECISION_LOG.md (Bible scope)                 │
├── RISK_REGISTER.md                              │
└── ASSET_INVENTORY.md                            │
                                                  ▼
ROOT CONTROL DOCUMENTS (Priority 3)               │
├── PROJECT_CONTROL.md ◄──────────────────────────┘ (this file)
├── PROJECT_STATE.md                              │
├── DECISION_LOG.md                               │
└── CHANGELOG.md                                  │
                                                  ▼
SKILL INSTRUCTIONS (Priority 4)
.claude/skills/*/SKILL.md, references/, templates/

RESEARCH (Priority 5)
13_RESEARCH/*.md, *.json
```

---

## 16. Cross-Reference Rules

| From Document | References | Rule |
|---------------|------------|------|
| `PROJECT_CONTROL.md` | `01_PROJECT_BIBLE/PROJECT_BRIEF.md` | Read project identity, format, scope, delivery specs |
| `PROJECT_CONTROL.md` | `01_PROJECT_BIBLE/ASSET_INVENTORY.md` | Read actual asset filenames and inventory status |
| `PROJECT_STATE.md` | `PROJECT_CONTROL.md` | Read operational rules and source-of-truth hierarchy |
| `PROJECT_STATE.md` | `01_PROJECT_BIBLE/PROJECT_STATE.md` | Read Project Bible state (different scope, same filename) — do not confuse with root |
| `PROJECT_STATE.md` | `.claude/skills/*/PROJECT_STATE.md` | Skill-local state only — do not read as project state |
| `character-audio-asset-studio` | `01_PROJECT_BIBLE/ASSET_INVENTORY.md` | Read for actual asset filenames before intake |
| `anime-animation-production-lab` | `01_PROJECT_BIBLE/STORY_BIBLE.md` | Read for approved story before shot design |
| `anime-production-director` | `PROJECT_STATE.md` (root) | Read for current operational phase and next action |

---

## 17. Skill File Access Rules

- **Do not read** `.claude/skills/*/PROJECT_STATE.md` or `.claude/skills/*/PROJECT_MEMORY.md` as the active project state. These are skill-local templates and internal state only.
- **Do read** root `PROJECT_STATE.md` for the current project phase, blockers, and next action.
- **Do read** `01_PROJECT_BIBLE/ASSET_INVENTORY.md` for verified asset filenames before referencing any character or audio file in prompts or handoffs.
- **Do not assume** filenames such as `CHAR-001_REFERENCE.webp` or `MASTER_VOICE_OVER.mp3` exist. Always cross-check against `01_PROJECT_BIBLE/ASSET_INVENTORY.md` and the filesystem.

---

*End of PROJECT_CONTROL.md*
