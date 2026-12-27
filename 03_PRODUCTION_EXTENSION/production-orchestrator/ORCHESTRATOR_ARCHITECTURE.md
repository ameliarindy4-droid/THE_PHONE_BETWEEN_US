# PRODUCTION ORCHESTRATOR
# TECHNICAL ARCHITECTURE

Project: THE PHONE BETWEEN US
Module: production-orchestrator
Version: 0.1.0
Status: DRAFT FOR REVIEW

---

## 1. ARCHITECTURE OBJECTIVE

This architecture defines how Production Orchestrator coordinates production modules, technical implementation, project documentation, and quality control.

The architecture follows a modular, additive, and traceable design.

It must preserve all existing legacy skills.

## 2. SYSTEM ACTORS

### 2.1 Claude Web

Role: Producer and Production Director.

Responsibilities:
- Define production requirements.
- Prepare production briefs.
- Establish creative direction.
- Review technical outputs.
- Evaluate production quality.
- Approve or request revisions.

### 2.2 Claude Code

Role: Technical Assistant and Pipeline Engineer.

Responsibilities:
- Interpret approved technical briefs.
- Implement technical tasks.
- Execute scripts and production pipelines.
- Validate technical outputs.
- Generate implementation reports.
- Record errors and limitations.

### 2.3 GitHub

Role: Shared Project Hub.

Responsibilities:
- Store approved specifications.
- Maintain task records.
- Store source code and documentation.
- Preserve version history.
- Provide implementation reports.
- Support traceability between production stages.

GitHub synchronization must be verified before relying on repository content.

## 3. HIGH-LEVEL ARCHITECTURE

The system contains five coordinated modules.

1. Production Orchestrator
2. Layer Animation System
3. Audio Post Production
4. Rendering Pipeline
5. Production Quality Control

Production Orchestrator acts as the coordination layer.

It does not replace the specialized responsibilities of the other modules.

## 4. MODULE RESPONSIBILITIES

### 4.1 Production Orchestrator

Primary function:
Coordinate production tasks and dependencies.

Inputs:
- Approved production specifications.
- Scene requirements.
- Asset inventory.
- Task dependencies.
- Module status reports.

Outputs:
- Task breakdowns.
- Execution briefs.
- Dependency records.
- Production status reports.

### 4.2 Layer Animation System

Primary function:
Coordinate layered visual animation.

Inputs:
- Character references.
- Scene compositions.
- Background assets.
- Motion specifications.
- Camera instructions.

Outputs:
- Layered scene assets.
- Animation sequences.
- Motion validation reports.

### 4.3 Audio Post Production

Primary function:
Coordinate dialogue and audio processing.

Inputs:
- Approved dialogue scripts.
- Voice recordings.
- Speaker assignments.
- Timing references.
- Music and sound effects.

Outputs:
- Processed audio.
- Dialogue synchronization data.
- Audio mix.
- Audio validation reports.

### 4.4 Rendering Pipeline

Primary function:
Combine approved visual and audio components into rendered outputs.

Inputs:
- Animation sequences.
- Audio assets.
- Scene timing.
- Render specifications.

Outputs:
- Rendered scenes.
- Intermediate video files.
- Final video output.
- Render logs.

### 4.5 Production Quality Control

Primary function:
Validate production outputs against approved requirements.

Inputs:
- Production specifications.
- Character references.
- Animation outputs.
- Audio outputs.
- Rendered files.

Outputs:
- QC reports.
- Error records.
- Revision requests.
- Approval recommendations.

## 5. MODULE COMMUNICATION FLOW

The default coordination flow is:

1. Production Orchestrator receives an approved production brief.
2. It identifies required tasks and dependencies.
3. It assigns tasks to relevant modules.
4. Specialized modules process their assigned tasks.
5. Modules return outputs and status reports.
6. Production Orchestrator consolidates the results.
7. Production Quality Control validates the outputs.
8. Claude Web reviews the results and determines the next step.

Modules must communicate through documented inputs and outputs.

Direct modification of another module's files is not permitted without an approved task.

## 6. TASK DATA CONTRACT

Each production task should contain:

- task_id
- project_id
- task_name
- module
- objective
- input_references
- expected_outputs
- dependencies
- assigned_role
- status
- validation_criteria
- error_log
- created_at
- updated_at

The task record must identify the source specification.

Missing information must be reported rather than invented.

## 7. TASK STATUS MODEL

Supported statuses:

- NOT_STARTED
- READY
- IN_PROGRESS
- BLOCKED
- NEEDS_REVIEW
- REVISION_REQUIRED
- APPROVED
- COMPLETED

Status transitions must be traceable.

A task cannot become COMPLETED without verified outputs.

A task requiring creative approval must remain NEEDS_REVIEW until reviewed.

## 8. PRODUCTION DATA FLOW

The standard data flow is:

PRODUCTION BRIEF
    |
    v
PRODUCTION ORCHESTRATOR
    |
    v
TASK DECOMPOSITION
    |
    v
SPECIALIZED MODULES
    |
    v
OUTPUT CONSOLIDATION
    |
    v
PRODUCTION QUALITY CONTROL
    |
    v
CLAUDE WEB REVIEW
    |
    v
APPROVAL OR REVISION

The workflow may repeat when revisions are required.

## 9. GITHUB INTEGRATION

GitHub is the shared project record.

Recommended document categories:

- Production specifications
- Technical task briefs
- Task status records
- Module documentation
- Implementation reports
- QC reports
- Version history

The system must distinguish between:
- Draft documents.
- Documents under review.
- Approved documents.
- Superseded documents.

No automatic push or destructive repository operation is authorized by this architecture.

## 10. VALIDATION GATES

### Gate 1: Input Validation

Check:
- Required files exist.
- References are accessible.
- Specifications are identifiable.
- Dependencies are available.

### Gate 2: Implementation Validation

Check:
- Implementation follows the approved brief.
- Outputs exist.
- File integrity is maintained.
- Technical errors are documented.

### Gate 3: Integration Validation

Check:
- Module outputs are compatible.
- Scene timing is consistent.
- Audio and video references align.
- Required assets are available.

### Gate 4: Production Quality Control

Check:
- Character continuity.
- Visual consistency.
- Animation quality.
- Dialogue synchronization.
- Audio clarity.
- Render integrity.

### Gate 5: Final Review

Claude Web evaluates whether the production output satisfies the approved creative requirements.

## 11. ERROR AND RECOVERY MODEL

When a module fails:

1. Preserve existing source files.
2. Record the failed task.
3. Capture diagnostic information.
4. Identify affected dependencies.
5. Mark the task BLOCKED.
6. Prepare a recovery recommendation.
7. Request review when creative approval is affected.

The orchestrator must not silently skip failed tasks.

## 12. FILE OWNERSHIP AND SAFETY

Each module owns its implementation files and documentation.

Shared files require an explicit update procedure.

The architecture must follow these rules:

- Never overwrite legacy skills.
- Never delete original assets during routine processing.
- Never silently replace approved references.
- Never fabricate successful execution reports.
- Never modify GitHub settings without authorization.
- Never commit or push without explicit authorization.

New functionality belongs in the new extension package.

## 13. CHARACTER AND ASSET REFERENCES

Character references must use stable identifiers.

Approved character identities:
- CHAR-001: ARSEN KHAYDEN
- CHAR-002: ELARA VALENCIA

The system must preserve approved character identity and distinguish confirmed details from unresolved details.

Asset references should include:
- Asset identifier.
- File path.
- Asset type.
- Version.
- Source.
- Approval status.
- Integrity information when available.

## 14. RENDER CONFIGURATION

Default target:
- Resolution: 1920 x 1080
- Aspect ratio: 16:9

Frame rate, codec, bitrate, audio format, and delivery settings must follow the approved production specification.

The architecture does not assume that rendering has already been implemented.

## 15. IMPLEMENTATION PHASES

Phase 1:
Architecture and documentation.

Phase 2:
Task data contract and status management.

Phase 3:
Module coordination interfaces.

Phase 4:
GitHub documentation and task synchronization.

Phase 5:
Validation and error reporting.

Phase 6:
Integration testing.

Phase 7:
End-to-end production testing.

Each phase requires documented verification before progression.

## 16. CURRENT IMPLEMENTATION STATUS

- Architecture document: PENDING CREATION.
- Module responsibilities: DEFINED.
- Task data contract: DEFINED.
- Communication flow: DEFINED.
- Validation gates: DEFINED.
- Executable orchestration engine: NOT IMPLEMENTED.
- Automated GitHub synchronization: NOT IMPLEMENTED.
- Integration tests: NOT STARTED.

This document describes the intended architecture.
It does not claim that the technical system is operational.

---

END OF DOCUMENT
