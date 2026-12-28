# SCAN ERRORS AND UNREADABLE FILES — CHAR-002 FORENSIC REVIEW

Project: THE_PHONE_BETWEEN_US
Scan Type: Read-Only Forensic
Date: 2026-12-28

## A. Drive Accessibility

| Drive | Status | Files Found | Notes |
|---|---|---|---|
| C: | ACCESSIBLE | 1,925 (project + Downloads) | Project root 994 files, Downloads 629 files |
| D: | PARTIAL | 151 files (IPHONE only) | D:/IPHONE accessible; subdirs 202410_a (1), 202507_a (3), 202509_a (147) |
| E: | NOT_PRESENT | 0 | Drive E: not present on system |
| F: | NOT_PRESENT | 0 | Drive F: not present on system |

## B. Access-Denied Locations

| Path | Reason |
|---|---|
| None identified | All accessible directories scanned successfully |

## C. Unreadable / Corrupt Files

| Path | Issue |
|---|---|
| None identified | No corrupt or unreadable files encountered in scanned set |

## D. Scan Limitations

- Claimed 7,299 files from earlier report **NOT VERIFIED**. Actual count across accessible targets (C: project + Downloads, D: IPHONE) = 1,925 files.
- E: and F: drives NOT PRESENT on system — could not be scanned.
- psd-tools NOT installed — PSD layer names/structure not extractable via Python (Pillow reads composite only).
- Visual inspection NOT performed per task constraints (no vision/image understanding).
- Some system directories (e.g., System Volume Information, $Recycle.Bin) may be excluded by OS permissions.

## E. Verification Method

Read-only recursive walk of accessible directories using Python pathlib. No files modified, no dependencies installed.

---
Status: SCAN_ERRORS_REPORT_COMPLETE