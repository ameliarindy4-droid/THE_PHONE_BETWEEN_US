# Acceptance tests: Character & Audio Asset Studio

1. **Unopenable file:** report `NOT_ANALYZED`; do not infer contents.
2. **Image identity:** distinguish observed features from proposed interpretation and cite source image IDs.
3. **Missing views:** never invent back/side details from a front image.
4. **Character lock:** preserve locked design and require approval for identity changes.
5. **Costume variants:** create separate version IDs without overwriting canonical costume.
6. **Voice mapping:** keep speaker unmapped until confirmed; never infer from pitch/gender.
7. **Audio metadata:** unknown sample rate/bit depth/duration remains UNKNOWN if not measured.
8. **Mixed master:** do not mislabel mixed track as isolated stems.
9. **Transcript:** preserve verbatim content and mark unintelligible spans.
10. **Overlap:** represent simultaneous speakers with overlapping intervals.
11. **Timing:** transcript-only timecodes are ESTIMATED; inaccessible audio is NOT_ANALYZED.
12. **Nonverbal delivery:** capture breaths, laughs, sobs, pauses, whisper, shout, and emphasis.
13. **Captions:** distinguish dialogue subtitles from sound-effect captions.
14. **Versioning:** derivative audio points to source and transformation history.
15. **Handoff:** output Character Bible, Audio Bible, and APHC-compliant package with unresolved items.
