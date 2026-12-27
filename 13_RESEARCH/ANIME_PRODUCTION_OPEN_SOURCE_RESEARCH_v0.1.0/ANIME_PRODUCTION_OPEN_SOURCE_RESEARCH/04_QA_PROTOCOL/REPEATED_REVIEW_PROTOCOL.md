# Repeated review and validation protocol

Absolute zero-defect guarantees are not realistic. The objective is to find, fix, and re-test defects systematically, recording residual risks.

## Pass 0 — Source verification
Confirm official source, release/stable status, license, redistribution terms, security advisories, artifact provenance, review date.

## Pass 1 — Skill structure
Validate SKILL.md frontmatter, directory/name match, description and trigger conditions, inputs/outputs/preconditions/failure behavior, supported tool names, and secret-free content.

## Pass 2 — Contract and schema
Validate APHC 2.0.0, required fields, statuses, JSON/YAML parsing, IDs, versions, timestamps, source-of-truth references, cross-skill schemas, duplicate state files.

## Pass 3 — Static code review
Python syntax, PowerShell parser, dependencies, paths, safe overwrite protection, no destructive defaults, no hidden downloads, no automatic installer execution, secret-redacted logs.

## Pass 4 — Unit tests
Valid/missing/malformed inputs, duplicate jobs, interrupted process, retry limit, existing output, low disk space, cancellation and resume.

## Pass 5 — Integration tests
Asset Studio -> Animation Lab; Animation Lab -> DCC adapter; render -> QC; QC PASS -> compositing; audio -> lip-sync -> assembly; GitHub synchronization with approval; Claude Web and Code reading the same committed revision.

## Pass 6 — Runtime prototype
One character, background, facial change, head/eye movement, hand/body movement, camera move, one audio line and mouth cue, preview render, QC, encode, playback inspection.

## Pass 7 — Regression
Re-run failed tests and dependent tests after fixes. Compare hashes where deterministic. Inspect visual/audio output manually. Record unresolved issues.

## Release criteria
No unresolved critical/high severity defects; required tests pass; limitations documented; dependency versions pinned; license inventory complete; rollback/recovery exists; user approves release candidate.

## Severity
Critical: data loss, secret exposure, unsafe execution, corrupted project.
High: pipeline cannot complete or output invalid.
Medium: unreliable feature or manual workaround.
Low: cosmetic/documentation issue.
