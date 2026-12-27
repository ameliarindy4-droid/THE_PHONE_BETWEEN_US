# MODULE_STATUS — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Status values:** NOT_STARTED | IN_PROGRESS | NEEDS_REVIEW | APPROVED | COMPLETED | BLOCKED

## Production extension modules

| Module ID | Module name | Location | Version | Status | Dependencies | Test status | Known limitations | Next action |
|-----------|-------------|----------|---------|--------|--------------|-------------|-------------------|-------------|
| ORC | production-orchestrator | `03_PRODUCTION_EXTENSION/production-orchestrator/` | 0.1.0 | COMPLETED (engine exists, 0 tasks) | None | 5 unit tests PASS (doctor: 17/17) | Two conflicting status models; two conflicting Task ID formats; `engine/modules/` empty | Register first POC tasks; align status/ID formats |
| LAS | layer-animation-system | `03_PRODUCTION_EXTENSION/layer-animation-system/` | — | NOT_STARTED | ORC | None | No code; empty dir; no segmentation assets | Build LAYER_CONTRACT.md + SC01 layer plan |
| AUD | audio-post-production | `03_PRODUCTION_EXTENSION/audio-post-production/` | — | NOT_STARTED | ORC | None | No code; empty dir; MP3 metadata known | Build AUDIO_CUE_MAP.md + SC01 sync map |
| REN | rendering-pipeline | `03_PRODUCTION_EXTENSION/rendering-pipeline/` | — | NOT_STARTED | ORC, LAS, AUD | None | No code; FFmpeg v9.1 available but not wired | Define RENDER_CONFIG_SC01.json |
| QC | production-quality-control | `03_PRODUCTION_EXTENSION/production-quality-control/` | — | NOT_STARTED | ORC | None | No code; empty dir | Define QC_CHECKLIST_SC01.md |

## Legacy skills (protected, read-only)

| Skill | Location | Version | Status | Notes |
|-------|----------|---------|--------|-------|
| anime-production-director | `.claude/skills/anime-production-director/` | 2.0.0 | COMPLETED (instruction pack) | No auto-invocation; manual APHC handoff |
| character-audio-asset-studio | `.claude/skills/character-audio-asset-studio/` | 2.0.0 | COMPLETED (instruction pack) | No auto-invocation; manual APHC handoff |
| anime-animation-production-lab | `.claude/skills/anime-animation-production-lab/` | 2.0.0 | COMPLETED (instruction pack) | No auto-invocation; manual APHC handoff |
