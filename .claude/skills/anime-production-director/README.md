# Anime Production Director v2.0.0

Primary orchestrator for an anime production project. Install this skill as the project lead. It owns creative direction, story canon, scope, approvals, project state, milestones, change control, and final acceptance.

## Start
Invoke `anime-production-director` and provide a one-prompt brief plus any existing materials. If continuing, provide the latest project state or ask the skill to inspect available project files.

## Works with
- `character-audio-asset-studio`: character image references, voice/speaker mapping, audio metadata, transcript, cue and sync data.
- `anime-animation-production-lab`: scene/shot plans, storyboard, animatic, animation prompts, edit and QC.

Skills may not invoke each other automatically. Transfer the generated APHC handoff by invoking the receiving skill and pasting the payload.

## Package map
See `references/README.md`. Keep project-specific artifacts outside the installed skill folder.
