# TASK DATA CONTRACT
# PRODUCTION ORCHESTRATOR

Project: THE PHONE BETWEEN US
Module: production-orchestrator
Version: 0.1.0
Status: DRAFT FOR REVIEW

---

## 1. PURPOSE

This document defines the standard data structure for production tasks.

All modules must use a consistent task format to support coordination, traceability, validation, and reporting.

## 2. TASK IDENTIFICATION

Every task must have a unique identifier.

Recommended format:

TPBU-[MODULE]-[SCENE]-[SEQUENCE]

Examples:

- TPBU-ORC-GLOBAL-001
- TPBU-LAS-S01-001
- TPBU-AUD-S01-001
- TPBU-REN-S01-001
- TPBU-QC-S01-001

Module codes:

- ORC: Production Orchestrator
- LAS: Layer Animation System
- AUD: Audio Post Production
- REN: Rendering Pipeline
- QC: Production Quality Control

Task IDs must not be reused.

## 3. REQUIRED TASK FIELDS

Every task must contain the following fields:

### 3.1 Identification

- task_id
- project_id
- task_name
- module
- scene_id
- version

### 3.2 Task Description

- objective
- description
- scope
- priority

### 3.3 Assignment

- assigned_role
- responsible_module
- reviewer

### 3.4 Inputs

- input_references
- source_specification
- required_assets
- prerequisites

### 3.5 Outputs

- expected_outputs
- output_location
- output_format

### 3.6 Dependencies

- dependencies
- dependent_tasks
- dependency_status

### 3.7 Validation

- validation_criteria
- validation_method
- validation_result
- reviewer_approval

### 3.8 Execution Tracking

- status
- created_at
- updated_at
- started_at
- completed_at

### 3.9 Error Reporting

- error_code
- error_description
- error_impact
- recovery_action

Fields that do not yet have a value must be explicitly marked null or pending.

## 4. STANDARD TASK TEMPLATE

The following template defines the minimum task structure.

```json
{
  "task_id": "TPBU-LAS-S01-001",
  "project_id": "THE_PHONE_BETWEEN_US",
  "task_name": "Scene 1 Layer Preparation",
  "module": "layer-animation-system",
  "scene_id": "SCENE-01",
  "version": "0.1.0",
  "objective": "Prepare approved visual layers for Scene 1",
  "description": "Prepare character and background layers according to the approved scene specification.",
  "scope": [],
  "priority": "HIGH",
  "assigned_role": "Claude Code",
  "responsible_module": "layer-animation-system",
  "reviewer": "Claude Web",
  "input_references": [],
  "source_specification": null,
  "required_assets": [],
  "prerequisites": [],
  "expected_outputs": [],
  "output_location": null,
  "output_format": [],
  "dependencies": [],
  "dependent_tasks": [],
  "dependency_status": "PENDING",
  "validation_criteria": [],
  "validation_method": null,
  "validation_result": "PENDING",
  "reviewer_approval": "PENDING",
  "status": "NOT_STARTED",
  "created_at": null,
  "updated_at": null,
  "started_at": null,
  "completed_at": null,
  "error_code": null,
  "error_description": null,
  "error_impact": null,
  "recovery_action": null
}
```

## 5. TASK STATUS DEFINITIONS

### NOT_STARTED

Task has been registered but execution has not begun.

### READY

All required inputs and dependencies are available.

### IN_PROGRESS

Task execution is underway.

### BLOCKED

Task cannot proceed because of an unresolved issue or dependency.

### NEEDS_REVIEW

Execution has produced an output that requires review.

### REVISION_REQUIRED

The reviewer has identified issues requiring correction.

### APPROVED

The reviewer has accepted the output.

### COMPLETED

The task has passed required validation and its completion evidence has been recorded.

## 6. STATUS TRANSITION RULES

Standard transition:

NOT_STARTED -> READY -> IN_PROGRESS -> NEEDS_REVIEW -> APPROVED -> COMPLETED

Alternative transitions:

- READY -> BLOCKED
- IN_PROGRESS -> BLOCKED
- NEEDS_REVIEW -> REVISION_REQUIRED
- REVISION_REQUIRED -> IN_PROGRESS
- BLOCKED -> READY

A task must not skip required review or validation gates.

COMPLETED requires verifiable output and recorded validation.

## 7. PRIORITY DEFINITIONS

Supported priority values:

- CRITICAL
- HIGH
- MEDIUM
- LOW

CRITICAL:
A task that blocks essential production progress or creates a major integrity risk.

HIGH:
A task required for the next production milestone.

MEDIUM:
A task that supports production but does not immediately block progress.

LOW:
A task that can be scheduled after higher-priority requirements.

## 8. DEPENDENCY RULES

A task may depend on one or more other tasks.

Before execution, the orchestrator must verify that required dependencies are available.

Rules:

1. A task cannot become READY if mandatory dependencies are unresolved.
2. Missing dependencies must be reported.
3. Circular dependencies must be detected and escalated.
4. Dependency changes must be recorded.
5. Completed dependencies must have verifiable outputs.

## 9. INPUT AND OUTPUT VALIDATION

Input validation:

- Confirm file existence.
- Confirm file accessibility.
- Confirm source version.
- Confirm asset identity.
- Confirm approval status.
- Confirm required dependencies.

Output validation:

- Confirm output existence.
- Confirm expected file format.
- Confirm destination.
- Confirm integrity where applicable.
- Confirm compliance with task requirements.

## 10. REVIEW AND APPROVAL

Claude Code reports implementation results.

Claude Web reviews creative and production compliance.

Technical validation and creative approval must be recorded separately.

A successful script execution does not automatically mean that the creative output is approved.

## 11. ERROR REPORTING FORMAT

Every reported error should contain:

- error_id
- task_id
- module
- timestamp
- error_code
- error_description
- severity
- affected_files
- error_impact
- recovery_action
- resolution_status

Error reports must preserve diagnostic evidence.

## 12. TASK CHANGE CONTROL

Changes to an existing task must preserve traceability.

Record:

- Previous value.
- Updated value.
- Reason for change.
- Change author.
- Change timestamp.
- Approval reference when required.

Approved creative requirements cannot be silently changed by technical implementation.

## 13. COMPLETION REQUIREMENTS

A task can be marked COMPLETED only when:

1. Required outputs exist.
2. Output references are recorded.
3. Required validation has passed.
4. Dependencies are satisfied.
5. Errors are resolved or formally accepted.
6. Required approval is recorded.

## 14. IMPLEMENTATION STATUS

- Task identification standard: DEFINED.
- Required fields: DEFINED.
- Task template: DEFINED.
- Status definitions: DEFINED.
- Dependency rules: DEFINED.
- Validation requirements: DEFINED.
- Automated task management: NOT IMPLEMENTED.
- Task database: NOT IMPLEMENTED.
- Integration testing: NOT STARTED.

This document defines a data contract.
It does not claim that an automated task management system is operational.

---

END OF DOCUMENT
