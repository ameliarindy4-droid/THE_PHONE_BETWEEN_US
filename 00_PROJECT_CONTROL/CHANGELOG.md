# CHANGELOG.md — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Version:** 1.0.0  
**Status:** Draft  
**Source of truth level:** 3 (Central Project Control documents)  
**Last updated:** 2026-12-25  
**Rule:** Do not claim changes that were not actually performed.

---

## 1. Change History

| Date | Change Type | Description | Files Affected | Performed By | Verification |
|------|-------------|-------------|----------------|--------------|--------------|
| 2025 | Files created | Initial project setup: project brief, state, memory, decision log, story bible, risk register, asset inventory | `01_PROJECT_BIBLE/PROJECT_BRIEF.md`, `01_PROJECT_BIBLE/PROJECT_STATE.md`, `01_PROJECT_BIBLE/PROJECT_MEMORY.md`, `01_PROJECT_BIBLE/DECISION_LOG.md`, `01_PROJECT_BIBLE/STORY_BIBLE.md`, `01_PROJECT_BIBLE/RISK_REGISTER.md`, `01_PROJECT_BIBLE/ASSET_INVENTORY.md` | user | Verified (files exist in repository) |
| 2025 | Files added | Character references: 2 PNG files | `02_CHARACTERS/Ash-Gray Executive Character Reference Board.png`, `02_CHARACTERS/Elegant Aristocratic Lady Character Sheet.png` | user | Verified (files exist in repository) |
| 2025 | Files added | Audio source: 1 MP3 file | `03_AUDIO_ASSETS/ElevenLabs_2026-12-24T19_23_18__s50_sim75_v4 (1).mp3` | user | Verified (file exists in repository) |
| Unknown | Skills installed | Three Claude skills at v2.0.0 | `.claude/skills/anime-production-director/`, `.claude/skills/character-audio-asset-studio/`, `.claude/skills/anime-animation-production-lab/` | user | Verified (directories and SKILL.md exist) |
| 2025 | Git commits | `fd6f15c` Initial commit, `5cceb43` Initial project setup and production assets, `d04df5c` Merge remote-tracking branch 'origin/main' | Git history | user | Verified (git log) |
| 2026-12-25 | Files moved | Voice-over DOCX moved from `01_PROJECT_BIBLE/` to `09_SOUND_AND_VOICE/` | `01_PROJECT_BIBLE/THE PHONE BETWEEN US — Naskah Voice-Over v0.1.docx` → `09_SOUND_AND_VOICE/THE PHONE BETWEEN US — Naskah Voice-Over v0.1.docx` | Claude Code (reorganization) | Verified (SHA-256 matched before and after) |
| 2026-12-25 | Files moved | Research ZIP and extracted folder moved from `.claude/` to `13_RESEARCH/` | `.claude/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0.zip` → `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0.zip`; `.claude/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/` → `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/` | Claude Code (reorganization) | Verified (SHA-256 matched before and after) |
| 2026-12-25 | Files created | Central project control documents | `PROJECT_CONTROL.md`, `PROJECT_STATE.md`, `DECISION_LOG.md`, `CHANGELOG.md` | Claude Code | Verified (files exist in repository) |

---

## 2. Structural Changes

| Date | Description | Files/Directories Affected |
|------|-------------|---------------------------|
| 2026-12-25 | Created root-level control documents | `PROJECT_CONTROL.md`, `PROJECT_STATE.md`, `DECISION_LOG.md`, `CHANGELOG.md` |
| 2026-12-25 | Created research directory | `13_RESEARCH/` |
| 2026-12-25 | Populated sound and voice directory | `09_SOUND_AND_VOICE/` |
| 2026-12-25 | Removed research pack from Claude configuration area | `.claude/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0.zip`, `.claude/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/` |
| 2026-12-25 | Removed voice-over script from Project Bible | `01_PROJECT_BIBLE/THE PHONE BETWEEN US — Naskah Voice-Over v0.1.docx` |

---

## 3. Skill Changes

| Date | Skill | Change | Version |
|------|-------|--------|---------|
| None | — | No skill changes performed | — |

**Note:** All three existing skills (anime-production-director, character-audio-asset-studio, anime-animation-production-lab) remain at v2.0.0 with no modifications.

---

## 4. Technical Changes

| Date | Description | Files Affected |
|------|-------------|----------------|
| None | No technical changes performed | — |

---

## 5. Validation Results

| Date | Validation | Result | Details |
|------|------------|--------|---------|
| 2026-12-25 | SHA-256 integrity check (moved files) | PASS | All 8 moved files (1 DOCX, 1 ZIP, 6 research files) matched before and after move |
| 2026-12-25 | File existence check (target control files) | PASS | All 4 control files created successfully |
| 2026-12-25 | Name conflict check | PASS | No existing files conflicted with new control file names |
| 2026-12-25 | Git status check | PASS | Repository on main, up to date with origin/main; uncommitted changes from reorganization only |

---

## 6. Upcoming Changes (Planned, Not Performed)

| Date | Planned Change | Rationale | Status |
|------|---------------|-----------|--------|
| Not scheduled | Stage 0 exit: user confirms intent | Required before Development stage | Pending user approval |
| Not scheduled | Delivery specs confirmation | Required to resolve RISK-001 | Pending user approval |
| Not scheduled | Character-audio-asset-studio intake | Required to analyze source assets | Pending asset availability |

---

*End of CHANGELOG.md*
