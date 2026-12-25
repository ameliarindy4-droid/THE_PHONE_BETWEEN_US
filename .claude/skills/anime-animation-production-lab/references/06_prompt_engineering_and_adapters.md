# Prompt engineering and generator adapters

## Generator-neutral shot prompt
Subject/identity references; scene and environment; framing/composition; action and acting beats; motion mechanics; camera behavior; lighting; style; duration; audio relationship; continuity constraints; prohibited changes; output target.

## Per-shot prompt structure
1. Identity/reference binding.
2. Spatial and visual setup.
3. Action in chronological phases.
4. Camera and composition.
5. Acting and secondary motion.
6. Lighting/material/style.
7. Temporal continuity and end pose.
8. Negative constraints and failure prevention.

## Adapter profile
Record exact platform/model/version, tested date, accepted duration/aspect ratios/resolutions, reference-image behavior, audio support, camera controls, seed/control options, prompt limits, known failures, and source of verification. Use `UNVERIFIED` for unknown capabilities.

## Prompt quality
Avoid contradictory instructions, overloaded actions, ambiguous pronouns, and unsupported technical syntax. One shot should contain one primary action with manageable secondary motion. Split complex action into multiple shots or generations.

## Iteration
Record prompt version, inputs, settings, output/take ID, observed defect, change made, and result. Never label a prompt proven without a recorded test.
