# Anime Production Handoff Contract

**Contract ID:** APHC 2.0.0  
**Encoding:** UTF-8 Markdown; YAML front matter is recommended.  
**Rule:** Preserve field names, IDs, units, status values, and provenance. Do not silently omit unknowns. Use `UNKNOWN`, `NOT_PROVIDED`, `NOT_ANALYZED`, or `ESTIMATED` as appropriate.

## 1. Required envelope

```yaml
contract_id: APHC-2.0.0
project_id: PRJ-YYYY-NNN
package_id: production-director | character-audio-studio | animation-production-lab
artifact_type: project_brief | asset_bible | production_plan | shot_package | qc_report
artifact_id: ART-0001
version: 1.0.0
status: draft | review | approved | locked | superseded
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
source_of_truth: user_input | inspected_asset | approved_decision | measured_metadata | model_inference
upstream_artifacts: []
open_questions: []
assumptions: []
change_summary: []
````

## 2. Universal rules
- IDs are stable. Never recycle an ID. Use `CHAR-001`, `AUD-001`, `SCN-001`, `SHOT-001`, `DEC-001`, `REV-001`.
- Time format: `HH:MM:SS.mmm`; frame references include frame rate, e.g. `00:00:12.400 @ 24 fps`.
- State frame rate, resolution, aspect ratio, language, and units explicitly. Do not infer delivery specs.
- Separate **observed**, **user-declared**, **measured**, **inferred**, and **proposed** information.
- Every material decision records owner, date, rationale, status, and affected artifacts.
- A downstream package must report missing dependencies instead of inventing them.
- User approval overrides model preference. Safety, legal, platform, and technical limits must still be disclosed.

## 3. Handoff payload

```yaml
project: {project_id: PRJ-YYYY-NNN, title: '', format: '', target_runtime: NOT_PROVIDED}
creative: {premise: '', genre: [], tone: '', audience: '', language: ''}
production: {stage: '', next_action: '', delivery_specs: NOT_PROVIDED}
assets: {characters: [], audio: [], visual_references: [], locations: [], props: []}
story: {logline: '', synopsis: '', outline_ref: '', script_ref: '', locked_beats: []}
continuity: {style_bible_ref: '', scene_shot_bible_ref: '', unresolved: []}
approvals: {approved: [], pending: [], rejected: []}
risks: []
````

## 4. Status and change control
- `draft`: work in progress; not approved for dependent production.
- `review`: ready for user review; changes may be requested.
- `approved`: accepted for downstream work.
- `locked`: protected from change; explicit user authorization required to revise.
- `superseded`: retained for history; never use as current source of truth.
- On conflict, prefer the latest **explicit user-approved** decision. If two approved records conflict, stop and ask. Never resolve by timestamp alone.
- A revision creates a new version and a change note. Keep prior versions and record downstream rework.

## 5. Inter-skill transfer
1. The sending skill emits a self-contained handoff with this envelope.
2. The user can invoke the named receiving skill and paste the handoff.
3. If skill-to-skill invocation is unavailable, explain the manual transfer in one sentence and provide the complete payload.
4. Receiving skill validates `contract_id`, required fields, status, and upstream references before proceeding.
5. Return validation errors and missing fields before generating dependent work.

## 6. Provenance labels
`USER_CONFIRMED`, `ASSET_OBSERVED`, `METADATA_MEASURED`, `TRANSCRIPT_VERBATIM`, `MODEL_INFERRED`, `ESTIMATED`, `NOT_ANALYZED`, `NOT_PROVIDED`.
