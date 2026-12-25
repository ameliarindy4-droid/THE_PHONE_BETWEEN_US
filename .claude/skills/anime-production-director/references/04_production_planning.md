# Production planning

## Breakdown hierarchy
`Project → Episode/Film → Sequence → Scene → Shot → Take/Version`. Assign stable IDs and parent links.

## Schedule
Track task, owner, dependency, planned start/end, actual status, approval gate, and blocker. Separate creative work from generation/render wait time.

## Budget and credits
Track generator/tool, plan or unit cost if known, estimated attempts, actual attempts, duration/credits, storage, voice/music licensing if applicable. Use `UNKNOWN` when price is unavailable. Present low/base/high scenarios rather than false precision.

## Dependency map
For each artifact, list upstream inputs and downstream dependents. A script change may affect scene breakdown, dialogue audio, storyboard, shot prompts, edit, and subtitles. A character design change may affect all shots containing that character.

## Risk register
Record probability, impact, detectability, mitigation, owner, trigger, and status. Prioritize identity drift, audio timing uncertainty, generator limitations, missing rights, and schedule/credit overrun.

## Production status
Use `not_started`, `blocked`, `in_progress`, `review`, `approved`, `locked`, `superseded`. Never equate generated with approved.
