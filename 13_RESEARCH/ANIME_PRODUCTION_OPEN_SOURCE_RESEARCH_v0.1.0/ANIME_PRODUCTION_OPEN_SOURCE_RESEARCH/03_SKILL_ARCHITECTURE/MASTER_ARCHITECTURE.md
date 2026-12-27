# Proposed modular architecture

## Production target
- 2D anime
- Maximum practical automation with explicit approval gates
- Hybrid toolchain
- Master target: 1920x1080, 16:9, 24 fps
- Preview: 1280x720, 24 fps
- Previously reported hardware: Ryzen 3 3250U, 6 GB RAM, Radeon integrated graphics; re-verify.

## Existing skills to retain and improve
01 anime-production-director
02 character-audio-asset-studio
03 anime-animation-production-lab

## Proposed technical skills
04 blender-production-engineer — Blender scene setup, Grease Pencil evaluation, camera, parallax, compositor, Python API.
05 2d-character-rigging-motion-engineer — layer contract, rig topology, pose library, keyframes, interpolation, motion review.
06 dialogue-lip-sync-engineer — audio segmentation, mouth cues, manual correction, Indonesian-language confidence labels.
07 animation-pipeline-automation-engineer — Python/PowerShell orchestration, job queue, dependency checks, retries, logs, resumability.
08 compositing-editing-audio-engineer — scene assembly, transitions, audio mix, subtitles, FFmpeg encode and mux.
09 asset-version-control-engineer — asset registry, provenance, checksums, dependency graph, version pinning, backup/recovery.
10 animation-technical-director-render-qc — technical validation, frame/audio checks, defect logs, release gate.
11 animation-research-standards-engineer — open-source research, license audit, compatibility matrix, benchmarks, standards.

## Orchestration layer
Master Production Orchestrator routes work and tracks state. Skills provide domain instructions and structured handoffs. Subagents perform isolated tasks. Hooks enforce deterministic checks. Python/PowerShell scripts perform repeatable local actions. MCP connects external tools where supported. GitHub is the versioned exchange point, not a shared live conversation.

## Tool responsibilities
- OpenToonz: primary candidate for drawn 2D animation.
- Synfig: optional cut-out/tweening candidate after prototype.
- Blender: environment, camera, Grease Pencil evaluation, compositing, Python automation.
- Krita: drawing and layered asset preparation.
- FFmpeg/FFprobe: media assembly, encoding, technical inspection.
- Rhubarb: optional mouth-cue generator, subject to Indonesian accuracy testing.

## Approval gates
1 STORY_LOCK
2 CHARACTER_LOCK
3 ANIMATIC_LOCK
4 FINAL_APPROVAL

Routine deterministic operations may proceed automatically between gates, but publishing requires final approval.

## Critical rule
Do not make every application mandatory. The orchestrator selects the lightest suitable tool per shot. Every shot declares a production method and fallback before rendering.
