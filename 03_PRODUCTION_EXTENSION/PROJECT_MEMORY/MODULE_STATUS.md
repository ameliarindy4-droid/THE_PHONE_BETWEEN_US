# MODULE_STATUS — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Status values:** NOT_STARTED | IN_PROGRESS | NEEDS_REVIEW | APPROVED | COMPLETED | BLOCKED

## Production extension modules

| Module ID | Module name | Location | Version | Status | Dependencies | Test status | Known limitations | Next action |
|-----------|-------------|----------|---------|--------|--------------|-------------|-------------------|-------------|
| ORC | production-orchestrator | `03_PRODUCTION_EXTENSION/production-orchestrator/` | 0.1.0 | COMPLETED (engine exists, 0 tasks) | None | 5 unit tests PASS (doctor: 17/17) | Two conflicting status models; two conflicting Task ID formats; `engine/modules/` empty | Register first POC tasks; align status/ID formats |
| LAS | layer-animation-system | `03_PRODUCTION_EXTENSION/layer-animation-system/` | 0.1.0 | PARTIALLY IMPLEMENTED | ORC | 5 unit tests PASS | Pillow cannot perform semantic segmentation; layers are PLACEHOLDER; manual mask required | Manual isolation tool (Tkinter+Pillow) built and core logic TESTED; complete manual isolation pending user review |
| MANUAL | manual-isolation-tool | `03_PRODUCTION_EXTENSION/character-assets/manual-isolation/` | 0.1.0 | IMPLEMENTED AND TESTED (core logic) | — | Python syntax OK; mask generation/export/validation PASS on CHAR-001 (1217×1293) and CHAR-002 (1254×1254) references | Tkinter GUI not human-usable headless; manual polygon editing is slow; GUI runs but requires interactive window | Run GUI, manually isolate one Arsen pose + one Elara pose, await manual asset review before animation |
| AUD | audio-post-production | `03_PRODUCTION_EXTENSION/audio-post-production/` | 0.1.0 | PARTIALLY IMPLEMENTED | ORC | 5 unit tests PASS | No phoneme extraction tool; speaker mapping CONFIRMED (CHAR-001=M, CHAR-002=F, NARRATOR=N) | Segment POC audio per line; implement lip-sync timing |
| REN | rendering-pipeline | `03_PRODUCTION_EXTENSION/rendering-pipeline/` | 0.1.0 | PARTIALLY IMPLEMENTED | ORC, LAS, AUD | Frame generation + FFmpeg render tested | No semantic layer assets; first POC used full reference boards (visual FAIL); revised POC uses living room background + character crops with visible interaction (animate_revised.py) | Add semantic layer masks; add camera movement; add per-shot sequence |
| QC | production-quality-control | `03_PRODUCTION_EXTENSION/production-quality-control/` | 0.1.0 | IMPLEMENTED AND TESTED | ORC | All 6 QC checks PASS on POC video | Audio sync check requires audio track present | Run QC on final POC |

## Legacy skills (protected, read-only)

| Skill | Location | Version | Status | Notes |
|-------|----------|---------|--------|-------|
| anime-production-director | `.claude/skills/anime-production-director/` | 2.0.0 | COMPLETED (instruction pack) | No auto-invocation; manual APHC handoff |
| character-audio-asset-studio | `.claude/skills/character-audio-asset-studio/` | 2.0.0 | COMPLETED (instruction pack) | No auto-invocation; manual APHC handoff |
| anime-animation-production-lab | `.claude/skills/anime-animation-production-lab/` | 2.0.0 | COMPLETED (instruction pack) | No auto-invocation; manual APHC handoff |
