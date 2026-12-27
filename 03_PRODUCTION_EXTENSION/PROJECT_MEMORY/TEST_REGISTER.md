# TEST_REGISTER — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Rule:** Never mark untested functionality as PASS.

| Test ID | Module | Test type | Command executed | Result | Failure details | Last verified |
|---------|--------|-----------|------------------|--------|-----------------|---------------|
| MEM-001 | legacy skills | Integrity (SHA-256 baseline) | Python hash comparison vs `99_AUDIT_LOGS/legacy_skills_hash_manifest.csv` | PASS | None | 2026-12-26 |
| ORC-T01 | production-orchestrator | Unit tests | `unittest` discover on `engine/tests/test_orchestrator.py` | PASS | None | 2026-12-26 (per DOCTOR_REPORT / status report) |
| ORC-T02 | production-orchestrator | Doctor check | `orchestrator.py doctor` | PASS | 17/17 checks | 2026-12-26 |

| POC-INS-01 | character assets | Read-only inspection | ffprobe -show_format -show_streams on both PNGs | PASS | None | 2026-12-26 |
| POC-INS-02 | audio asset | Read-only inspection | ffprobe -show_format -show_streams on MP3 | PASS | None | 2026-12-26 |
| POC-INS-03 | screenplay | Read-only inspection | ZIP/XML text extraction of DOCX | PASS | None | 2026-12-26 |
No animation, rendering, audio, layer, or QC functionality has been tested — those modules do not yet exist as code.
