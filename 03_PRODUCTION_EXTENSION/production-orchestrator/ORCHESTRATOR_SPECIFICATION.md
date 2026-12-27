# PRODUCTION ORCHESTRATOR SPECIFICATION

**Project:** THE PHONE BETWEEN US  
**Module:** production-orchestrator  
**Package:** 03_PRODUCTION_EXTENSION  
**Document Type:** Technical and Production Specification  
**Status:** DRAFT FOR REVIEW  
**Version:** 0.1.0

---

## 1. PURPOSE

Production Orchestrator coordinates the production workflow of THE PHONE BETWEEN US.

The module connects production planning, character and audio assets, animation, rendering, and quality control.

It provides a structured workflow while preserving the existing legacy skills.

## 2. PROJECT CONTEXT

THE PHONE BETWEEN US is a cinematic anime psychoeducational short film about partner phubbing and emotional disconnection.

The target output is a coherent animated film with consistent characters, natural movement, synchronized dialogue, and controlled audiovisual quality.

## 3. AUTHORITY AND RESPONSIBILITIES

### Claude Web: Producer and Production Director

Claude Web determines creative and production requirements.

Responsibilities:
- Define production objectives.
- Prepare scene specifications.
- Define visual direction and character continuity requirements.
- Prepare audio and performance direction.
- Review technical implementation results.
- Evaluate production quality.
- Approve or request revisions to production specifications.

### Claude Code: Technical Assistant and Pipeline Engineer

Claude Code implements the technical production requirements.

Responsibilities:
- Develop scripts and technical tools.
- Implement animation and compositing workflows.
- Manage audio synchronization.
- Configure rendering pipelines.
- Run technical validation and tests.
- Document implementation results.
- Report errors and technical limitations.

### GitHub: Shared Project Hub

GitHub serves as the shared source of truth for approved project documents, tasks, assets, code, and implementation reports.

Repository access and synchronization must be verified before assuming that either Claude environment can access the latest files.

## 4. OFFICIAL PRODUCTION WORKFLOW

1. Claude Web prepares production specifications.
2. Approved specifications are recorded in GitHub.
3. Claude Code receives and implements technical tasks.
4. Claude Code tests the implementation.
5. Implementation results and reports are stored in GitHub.
6. Claude Web reviews the results.
7. Claude Web determines the next production step.

No implementation should silently change an approved creative decision.

## 5. LEGACY SKILLS PRESERVATION

The following legacy skills must remain intact:

1. anime-production-director
2. character-audio-asset-studio
3. anime-animation-production-lab

This extension module must not overwrite, rename, delete, or modify the legacy skills.

New functionality must be developed additively inside the new extension package.

## 6. MODULE SCOPE

Production Orchestrator coordinates the following extension modules:

- production-orchestrator
- layer-animation-system
- audio-post-production
- rendering-pipeline
- production-quality-control

Each module must have a defined input, output, responsibility, and validation process.

## 7. INPUT REQUIREMENTS

The orchestrator may receive:

- Approved project specifications.
- Scene breakdowns and storyboards.
- Character reference assets.
- Dialogue scripts and voice-over files.
- Audio timing information.
- Animation requirements.
- Rendering requirements.
- Quality-control criteria.

The orchestrator must identify missing inputs before assigning dependent tasks.

## 8. OUTPUT REQUIREMENTS

The orchestrator should produce:

- Production task breakdowns.
- Module execution instructions.
- Dependency records.
- Production status reports.
- Validation summaries.
- Error and revision reports.
- Links or references to generated assets.

The orchestrator must not claim that an asset exists unless its existence has been verified.

## 9. CHARACTER CONTINUITY

Character identity must remain consistent across scenes.

The orchestrator must respect the approved character references and existing character documentation.

It must not independently change facial identity, hairstyle, eye color, body proportions, or other established visual characteristics.

Unresolved character details must be marked for review rather than invented.

## 10. AUDIO AND DIALOGUE CONTINUITY

Audio tasks must identify speakers by character name and voice identity.

Character IDs alone must not be used as the only speaker verification method.

Audio validation should consider:
- Correct speaker assignment.
- Dialogue completeness.
- Timing and synchronization.
- Emotional delivery.
- Audio continuity.
- Background music and sound effects balance.

## 11. ANIMATION AND LAYER COORDINATION

Animation tasks should define:
- Required character actions.
- Starting and ending poses.
- Motion continuity.
- Camera movement.
- Scene composition.
- Foreground and background layers.
- Timing and frame requirements.

The pipeline should prioritize natural movement and consistent character proportions.

## 12. RENDERING COORDINATION

Rendering tasks must define:
- Resolution.
- Frame rate.
- Aspect ratio.
- Output format.
- Audio integration.
- Render destination.
- File naming convention.

The target delivery format is 1920 x 1080 unless an approved specification states otherwise.

## 13. QUALITY CONTROL

Every production stage should include relevant validation.

Quality-control categories include:

- Character identity.
- Visual continuity.
- Animation smoothness.
- Lip synchronization.
- Audio clarity.
- Dialogue accuracy.
- Scene transitions.
- Rendering integrity.
- Final output completeness.

Critical errors must be reported before the workflow advances.

## 14. TASK STATUS

Use the following task statuses:

- NOT_STARTED
- READY
- IN_PROGRESS
- BLOCKED
- NEEDS_REVIEW
- REVISION_REQUIRED
- APPROVED
- COMPLETED

A task must not be marked COMPLETED without verifiable output.

## 15. ERROR HANDLING

When an error occurs:

1. Record the affected task.
2. Describe the error.
3. Identify its impact.
4. Record available diagnostic information.
5. Identify the responsible module.
6. Propose a corrective action.
7. Request review when the error affects an approved creative decision.

The orchestrator must not conceal failed tasks or fabricate successful results.

## 16. FILE AND VERSION CONTROL

All new functionality belongs inside the new extension package.

Existing legacy files must remain unchanged.

Before creating or updating a file:
- Check whether the destination already exists.
- Avoid silent overwrites.
- Preserve existing versions.
- Record meaningful changes.
- Maintain version history.

Git commit, push, repository settings changes, and destructive operations require explicit authorization.

## 17. IMPLEMENTATION STATUS

Current status:

- Legacy skill preservation: VERIFIED, 72 files.
- Extension directory structure: CREATED.
- Extension control documents: CREATED.
- Production Orchestrator specification: PENDING CREATION.
- Other extension modules: PENDING IMPLEMENTATION.
- Integration testing: NOT STARTED.
- End-to-end production validation: NOT STARTED.

This document is a specification, not evidence that the orchestrator has already been implemented.

---

**End of Specification**
