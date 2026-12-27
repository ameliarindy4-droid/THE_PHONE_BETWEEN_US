# DECISION_LOG.md — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Version:** 1.0.0  
**Status:** Draft  
**Source of truth level:** 3 (Central Project Control documents)  
**Last updated:** 2026-12-25  
**Rule:** Do not convert proposals into approved decisions. All decisions below are PROPOSED unless explicitly APPROVED by the user.

---

## 1. Decision Register

| Decision ID | Date | Subject | Decision | Rationale | Impact | Status |
|-------------|------|---------|----------|-----------|--------|--------|
| DEC-001 | 2025 | Initial project setup | Create project PRJ-2025-001 with brief, state, and memory | Establish project foundation | Project brief, state, memory | PROPOSED |
| DEC-002 | 2025 | Film format | Cinematic anime psychoeducational short film, 5 minutes | Defines production scope and target runtime | Project brief, all downstream stages | PROPOSED |
| DEC-003 | 2025 | Theme | Partner phubbing and emotional disconnection | Core psychoeducational message | Story bible, creative direction | PROPOSED |
| DEC-004 | 2026-12-25 | Central project control documents | Create PROJECT_CONTROL.md, PROJECT_STATE.md, DECISION_LOG.md, CHANGELOG.md in repository root | Establish centralized source of truth | All project documentation | PROPOSED |
| DEC-005 | 2026-12-25 | Source-of-truth hierarchy | User decisions > Project Bible > Central Control > Skill instructions > Research > Proposals | Prevent conflicting instructions | All decision-making | PROPOSED |
| DEC-006 | 2026-12-25 | Research pack location | Move ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0 from .claude/ to 13_RESEARCH/ | Keep research out of Claude Code configuration area | .claude/, 13_RESEARCH/ | PROPOSED |
| DEC-007 | 2026-12-25 | Voice-over script location | Move naskah DOCX from 01_PROJECT_BIBLE/ to 09_SOUND_AND_VOICE/ | Correct asset categorization | 01_PROJECT_BIBLE/, 09_SOUND_AND_VOICE/ | PROPOSED |

---

## 2. Decisions Requiring User Approval

The following decisions are currently PROPOSED and require explicit user approval:

| Decision ID | Subject | Why Approval Needed |
|-------------|---------|---------------------|
| DEC-001 | Initial project setup | Establishes project foundation; user is the owner |
| DEC-002 | Film format | Defines production scope; 5-minute runtime constraint |
| DEC-003 | Theme | Core psychoeducational message; user-declared theme |
| DEC-004 | Central control documents | Creates new project-level artifacts; affects all documentation |
| DEC-005 | Source-of-truth hierarchy | Governs all future decision-making; conflicts must be resolved explicitly |
| DEC-006 | Research pack location | Reorganizes repository structure; affects file paths |
| DEC-007 | Voice-over script location | Reorganizes repository structure; affects asset categorization |

---

## 3. Conflict Register

| Conflict ID | Source A | Source B | Description | Resolution | Status |
|-------------|----------|----------|-------------|------------|--------|
| None recorded | — | — | — | — | — |

**Rule:** If two sources conflict, do not silently choose one. Record the conflict here and request user clarification.

---

## 4. Superseded Decisions

| Decision ID | Date Superseded | Reason | Replaced By |
|-------------|-----------------|--------|-------------|
| None | — | — | — |

---

## 5. Change Notes

- 2025: Project initialized. All canon in draft status.
- 2026-12-25: Central project control documents created (PROPOSED).
- 2026-12-25: Repository reorganization performed (DOCX and research pack moved; PROPOSED).

---

## 6. Rule

A revision creates a new version and a change note. Keep prior versions and record downstream rework. On conflict, stop and ask. Never convert a PROPOSED decision into APPROVED without explicit user authorization.

---

*End of DECISION_LOG.md*
