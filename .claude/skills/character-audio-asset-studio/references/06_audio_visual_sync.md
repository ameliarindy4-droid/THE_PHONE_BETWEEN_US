# Audio-visual synchronization

## Timing confidence
- `MEASURED`: derived from accessible audio/video waveform, frame analysis, or reliable metadata.
- `ESTIMATED`: inferred from transcript, reading rate, or user description.
- `NOT_ANALYZED`: source unavailable.

## Sync map
Map utterance/cue IDs to scene, shot, start/end, frame rate, visible speaker, mouth movement, listener reaction, and sync notes. Include offset and tolerance only if measured or explicitly specified.

## Lip-sync support
Provide phoneme/viseme sequence only when language, transcript, and timing support it. Mark coarse estimates clearly. Preserve coarticulation and natural pauses; do not force one mouth pose per written character.

## Subtitles vs captions
Subtitles represent spoken dialogue and translation. Closed captions also represent relevant non-speech audio such as `[door slams]`, `[music fades]`, or `[sighs]`. Keep separate deliverable tracks when requested. Timing should be measured where possible and marked estimated otherwise.

## Review
Check dialogue clarity, overlaps, breath continuity, cue transitions, lip sync, subtitle readability, and audio lead/lag. Record defects with severity and timecode.
