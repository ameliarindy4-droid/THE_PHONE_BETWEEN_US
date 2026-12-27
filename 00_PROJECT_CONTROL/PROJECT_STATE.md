# PROJECT_STATE.md — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Version:** 1.0.0  
**Status:** Draft  
**Source of truth level:** 3 (Central Project Control documents)  
**Last updated:** 2026-12-25  
**Updated by:** Claude Code (audit and control setup)

---

## 1. Current Production Phase

**Phase:** Intake (Stage 0)  
**Project status:** Active  
**Current stage:** Intake  
**Creative lock:** Draft  
**Script lock:** Draft  
**Asset readiness:** Pending  
**Next action:** Collect brief and source assets; invoke character-audio-asset-studio when assets available

---

## 2. Confirmed Project Specifications (Verified)

| Specification | Value | Source | Verification |
|---------------|-------|--------|--------------|
| Project ID | PRJ-2025-001 | PROJECT_BRIEF.md | Verified |
| Title | THE PHONE BETWEEN US | PROJECT_BRIEF.md | Verified |
| Format | Cinematic anime psychoeducational short film | PROJECT_BRIEF.md | Verified |
| Target runtime | 00:05:00.000 | PROJECT_BRIEF.md | Verified |
| Theme | Partner phubbing and emotional disconnection | PROJECT_BRIEF.md | Verified |
| Genre | Psychoeducational drama / slice-of-life anime | PROJECT_BRIEF.md | Verified |
| Tone | Intimate, observational, emotionally restrained | PROJECT_BRIEF.md | Verified |
| Owner | user_and_director | PROJECT_BRIEF.md | Verified |
| Scope (in) | Concept, story, character references, audio, storyboard, animatic, shot plan, prompts, edit, QC, final render 5-min short | PROJECT_BRIEF.md | Verified |
| Scope (out) | Image/video generation, tool installation, external distribution | PROJECT_BRIEF.md | Verified |

---

## 3. Project Specifications (Assumptions / Unverified)

| Specification | Value | Status | Notes |
|---------------|-------|--------|-------|
| Audience | NOT_PROVIDED | Unverified | To be confirmed by user |
| Language | NOT_PROVIDED | Unverified | To be confirmed by user |
| Resolution | 1920 × 1080 | Approved | Per DEC-TECH-01 |
| Aspect ratio | NOT_PROVIDED | Unverified | To be confirmed by user |
| Frame rate | 24 FPS | Approved | Per DEC-TECH-02 |
| Codec/container | MP4 H.264 | Approved | Per DEC-TECH-03 |
| Delivery specs | 1920 × 1080, MP4 H.264, 24 FPS | Approved | Per DEC-TECH-01/02/03; language still pending |

**Research proposal (NOT approved):** 1920x1080, 16:9, 24 fps (master); 1280x720, 24 fps (preview). Source: `13_RESEARCH/.../MASTER_ARCHITECTURE.md`. Not an approved decision.

---

## 4. Current Status of Each Production Stage

| Stage | Name | Status | Exit Criteria | Blocker |
|-------|------|--------|---------------|---------|
| 0 | Intake | In progress | User confirms intent or explicitly allows assumptions | None |
| 1 | Development | Not started | Concept approved | Depends on Stage 0 |
| 2 | Story lock | Not started | Script/story version approved or provisionally marked | Depends on Stage 1 |
| 3 | Asset readiness | Not started | Required assets approved or gaps explicitly accepted | Depends on Stage 2; source assets NOT_ANALYZED |
| 4 | Pre-production | Not started | Storyboard/animatic approved | Depends on Stage 3 |
| 5 | Production | Not started | All shots have selected takes or documented exceptions | Depends on Stage 4 |
| 6 | Post-production | Not started | Technical and creative QC passed | Depends on Stage 5 |
| 7 | Delivery | Not started | User acceptance closes project | Depends on Stage 6 |

---

## 5. Completed Tasks

| Task | Date | Owner | Artifact |
|------|------|-------|----------|
| Initial project setup | 2025 | user | PROJECT_BRIEF.md, PROJECT_STATE.md, PROJECT_MEMORY.md |
| Project brief created (ART-0001) | 2025 | user | 01_PROJECT_BIBLE/PROJECT_BRIEF.md |
| Story Bible draft created (ART-0002) | 2025 | user | 01_PROJECT_BIBLE/STORY_BIBLE.md |
| Decision log initialized (DEC-001 to DEC-003) | 2025 | user | 01_PROJECT_BIBLE/DECISION_LOG.md |
| Risk register created (RISK-001 to RISK-006) | 2025 | user | 01_PROJECT_BIBLE/RISK_REGISTER.md |
| Asset inventory created | 2025 | user | 01_PROJECT_BIBLE/ASSET_INVENTORY.md |
| Character references placed in 02_CHARACTERS/ | Unknown | user | 2 PNG files |
| Voice-over audio placed in 03_AUDIO_ASSETS/ | Unknown | user | 1 MP3 file |
| Voice-over script placed in 09_SOUND_AND_VOICE/ | 2026-12-25 | user | DOCX file (moved from 01_PROJECT_BIBLE/) |
| Research pack placed in 13_RESEARCH/ | 2026-12-25 | user | ZIP + extracted folder (moved from .claude/) |
| Three Claude skills installed (v2.0.0) | Unknown | user | .claude/skills/*/SKILL.md |
| PROJECT_CONTROL.md created | 2026-12-25 | Claude Code | Root |
| PROJECT_STATE.md created | 2026-12-25 | Claude Code | Root |
| DECISION_LOG.md created | 2026-12-25 | Claude Code | Root |
| CHANGELOG.md created | 2026-12-25 | Claude Code | Root |

---

## 6. In-Progress Tasks

| Task | Owner | Start Date | Expected Completion | Notes |
|------|-------|------------|---------------------|-------|
| Intake stage completion | user_and_director | 2026-12-25 | Not set | Awaiting user confirmation of intent |
| Source asset inventory verification | character-audio-asset-studio | Not started | Not set | Assets marked NOT_ANALYZED |

---

## 7. Pending Tasks

| Task | Owner | Priority | Depends On | Notes |
|------|-------|----------|------------|-------|
| Confirm delivery specs (language only; resolution, fps, codec approved) | user | High | Stage 0 exit | RISK-001 partially resolved |
| Confirm audience and language | user | High | Stage 0 exit | Open question in PROJECT_BRIEF.md |
| Run character-audio-asset-studio intake | character-audio-asset-studio | High | Stage 0 exit | RISK-002 |
| Confirm speaker-to-character mapping | user | Medium | Asset intake | RISK-003 |
| Verify generator profile | anime-production-director | Medium | Pre-production | RISK-004 |
| Lock scope and beat count | user | Medium | Story lock | RISK-005 |
| Validate APHC handoff envelope on receipt | All skills | Medium | Each handoff | RISK-006 |

---

## 8. Known Technical Limitations

| Limitation | Impact | Source |
|------------|--------|--------|
| No media inspection performed | All assets marked NOT_ANALYZED | ASSET_INVENTORY.md |
| No generator profile verified | Platform-specific prompts blocked | RISK-004 |
| No rendering/generation software installed | Cannot generate images or video | Audit observation |
| Skill-to-skill invocation is manual only | Handoff requires user copy-paste | SKILL.md (all three skills) |
| Claude Web ↔ Claude Code integration not verified | No shared live conversation | Audit observation |
| Hardware: Ryzen 3 3250U, 6 GB RAM, Radeon integrated | May limit real-time rendering | MASTER_ARCHITECTURE.md (reported, not re-verified) |

---

## 9. Blockers

| Blocker ID | Description | Severity | Required Action | Owner |
|------------|-------------|----------|-----------------|-------|
| None currently blocking | All risks are open but not yet blocking | — | — | — |

---

## 10. Required Approvals

| Approval ID | Description | Stage | Owner | Status |
|-------------|-------------|-------|-------|--------|
| User intent confirmation | Confirm project intent or allow assumptions | Stage 0 | user | Pending |
| Delivery specs confirmation | Resolution, fps, codec approved (DEC-TECH-01/02/03); language pending | Stage 0 | user | Partially approved |
| Concept approval | Premise, logline, synopsis approved | Stage 1 | user_and_director | Pending |
| Script/story approval | Script version approved | Stage 2 | user_and_director | Pending |
| Asset approval | Character Bible, Audio Bible approved | Stage 3 | user_and_director | Pending |
| Storyboard/animatic approval | Pre-production approved | Stage 4 | user_and_director | Pending |
| Final acceptance | Delivery accepted | Stage 7 | user_and_director | Pending |

---

## 11. Next Recommended Action

1. User confirms project intent and explicitly allows assumptions (Stage 0 exit).
2. User confirms language for delivery specs (resolution, frame rate, codec already approved).
3. Invoke `character-audio-asset-studio` with APHC 2.0.0 handoff to inspect source assets in `02_CHARACTERS/` and `03_AUDIO_ASSETS/`.
4. Record asset inspection results in `01_PROJECT_BIBLE/ASSET_INVENTORY.md`.

---

## 12. Verified vs Unverified Summary

| Category | Verified | Unverified / Assumption |
|----------|----------|-------------------------|
| Project identity | Project ID, title, format, theme, owner | Creation date (NOT_PROVIDED) |
| Production specs | Format, runtime, genre, tone, resolution, fps, codec | Audience, language |
| Source assets | 2 character images, 1 audio file, 1 script DOCX exist | Content NOT_ANALYZED, rights UNKNOWN |
| Skills | 3 skills installed at v2.0.0 | No auto-invocation, no executable pipeline |
| GitHub | Remote origin configured, main branch synced | No Claude Web / Web Code integration verified |

---

## 13. Document Relationships

- `PROJECT_CONTROL.md` — Central project control (this document's companion)
- `DECISION_LOG.md` — Decision register (root level)
- `CHANGELOG.md` — Change history (root level)
- `01_PROJECT_BIBLE/PROJECT_STATE.md` — Project Bible state (different scope, same filename)
- `01_PROJECT_BIBLE/PROJECT_MEMORY.md` — Project Bible memory
- `.claude/skills/*/PROJECT_STATE.md` — Skill-local state (do not confuse with root)
- `01_PROJECT_BIBLE/ASSET_INVENTORY.md` — Verified asset filenames (read before referencing any character or audio file)

---

## 14. Cross-Reference Rules

| From Document | References | Rule |
|---------------|------------|------|
| `PROJECT_STATE.md` | `PROJECT_CONTROL.md` | Read operational rules and source-of-truth hierarchy |
| `PROJECT_STATE.md` | `01_PROJECT_BIBLE/PROJECT_STATE.md` | Read Project Bible state (different scope, same filename) — do not confuse with root |
| `PROJECT_STATE.md` | `.claude/skills/*/PROJECT_STATE.md` | Skill-local state only — do not read as project state |
| `PROJECT_STATE.md` | `01_PROJECT_BIBLE/ASSET_INVENTORY.md` | Read for verified asset filenames before referencing any character or audio file |

---

## 15. Skill File Access Rules

- **Do not read** `.claude/skills/*/PROJECT_STATE.md` or `.claude/skills/*/PROJECT_MEMORY.md` as the active project state. These are skill-local templates and internal state only.
- **Do read** root `PROJECT_STATE.md` for the current project phase, blockers, and next action.
- **Do read** `01_PROJECT_BIBLE/ASSET_INVENTORY.md` for verified asset filenames before referencing any character or audio file in prompts or handoffs.
- **Do not assume** filenames such as `CHAR-001_REFERENCE.webp` or `MASTER_VOICE_OVER.mp3` exist. Always cross-check against `01_PROJECT_BIBLE/ASSET_INVENTORY.md` and the filesystem.

---

*End of PROJECT_STATE.md*
