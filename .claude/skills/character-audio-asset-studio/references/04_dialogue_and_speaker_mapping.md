# Dialogue, narration, and speaker mapping

## Transcript segmentation
Use utterance IDs `UTT-001`; retain verbatim wording, language, speaker label, delivery, overlap, confidence, and timing. Segment by phrase/utterance, not arbitrary paragraph. Mark unintelligible sections; do not fabricate words.

## Speaker mapping
Map `SPK-ID` to `CHAR-ID` only with user confirmation or explicit evidence. Status: `confirmed`, `provisional`, `unmapped`. A voice actor may voice multiple characters; a character may have multiple voice versions.

## Performance annotation
Mark neutral, whisper, shout, cry, laugh, breath, gasp, sigh, sob, hesitation, emphasis, pause, and emotional intent. Distinguish audible performance from suggested direction. Add pronunciation and stress guide for names and unusual words.

## Overlap
Record overlapping utterances with independent time ranges and foreground/background intent. Do not serialize simultaneous speech as if sequential.

## Narration type
Distinguish diegetic presenter, voice-over narrator, internal monologue, off-screen dialogue, and character speaking on screen. State whether the speaker is visible.
