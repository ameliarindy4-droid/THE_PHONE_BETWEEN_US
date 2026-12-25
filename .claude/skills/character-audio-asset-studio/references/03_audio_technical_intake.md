# Audio technical intake

## Per-file metadata
Record `AUD-ID`, exact filename, container/codec, duration, sample rate, bit depth, channel count/layout, loudness/peak if measured, file size, version, source, and analysis status. Use `UNKNOWN` when unavailable.

## Asset classes
Dialogue, narration/voice-over, internal monologue, music, SFX, Foley, ambience, room tone, mixed master, stem, guide track, or other. One file may contain multiple classes; describe the mixture.

## Track/stem map
For multitrack projects, map track ID, channel, content, speaker/source, pan, intended bus, and whether isolated. Do not call a mixed master a stem.

## Inspection levels
`METADATA_ONLY`, `PLAYBACK_REVIEWED`, `TRANSCRIBED`, `TIMECODED`, `NOT_ANALYZED`. State exactly what was inspected.

## Integrity
Keep source file unchanged. Derived cleanup, denoise, EQ, compression, or edits require a new derivative ID and approval. Record clipping, noise, distortion, silence, and possible sync offset only when observed/measured.
