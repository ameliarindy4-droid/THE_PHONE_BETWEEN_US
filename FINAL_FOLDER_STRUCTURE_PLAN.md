# FINAL_FOLDER_STRUCTURE_PLAN.md

**Project:** THE_PHONE_BETWEEN_US (PRJ-2025-001)  
**Path:** `C:\Users\lenip\THE_PHONE_BETWEEN_US`  
**Date:** 2026-12-28  
**Phase:** Phase 5 — FINAL ORGANIZATION PLAN (Task 2: folder structure mapping & recommendation)  
**Mode:** READ-ONLY audit. Tidak ada mutasi file, staging, commit, atau push.  
**Decision:** Repository GitHub tetap PUBLIC (tidak diubah visibilitas).

---

## 1. Ringkasan eksekutif

| Metrik | Nilai |
|--------|-------|
| Total direktori (termasuk `.git`) | 187 |
| Direktori kosong | 57 |
| Direktori non-kosong (ada file) | ~40 |
| File non-git terlacak | 765 |
| File untracked | 621 |
| File staged | 49 entri |
| File di-modifikasi (unstaged) | 4 |

Struktur folder saat ini terlampaui kebutuhan: banyak direktori kosong sebagai placeholder, duplikasi folder audit/report di CHAR-002 (06_AUDIT_REPORTS dan 08_AUDIT_REPORTS), serta folder duplikasi di root (`01_PROJECT_BIBLE` vs `03_PROJECT_BIBLE`, `02_PRODUCTION_EXTENSION` vs `03_PRODUCTION_EXTENSION`, dll.).

---

## 2. Pemetaan struktur folder saat ini (Current Structure)

Direktori non-kosong yang memuat file:

```
.
├── .claude/
│   └── skills/
│       ├── anime-animation-production-lab/  (28 files: references, templates, tests)
│       ├── anime-production-director/       (19 files)
│       └── character-audio-asset-studio/    (25 files)
├── 00_PROJECT_CONTROL/                      (4 files: CHANGELOG, DECISION_LOG, PROJECT_CONTROL, PROJECT_STATE)
├── 01_PROJECT_BIBLE/                        (7 files: story bible, asset inventory, etc.)
├── 02_CHARACTERS/
│   ├── CHAR-001_ARSEN_KHAYDEN/
│   │   ├── 01_MASTER_REFERENCE/             (1 file: Arsen board PNG - MASTER)
│   │   ├── 04_PRODUCTION_ASSETS/            (untracked: working candidates, edge refinement V2-V4, QC test, rig prep)
│   │   └── 06_AUDIT_REPORTS/                (untracked: 4 audit report images)
│   └── CHAR-002_ELARA_VALENCIA/
│       ├── 01_MASTER_REFERENCE/             (untracked: CHAR-002_SOURCE_REFERENCE.png - MASTER)
│       ├── 02_CHARACTER_SHEETS/             (1 file: Elara sheet PNG - MASTER, staged)
│       ├── 04_PRODUCTION_ASSETS/            (untracked: working V5-V10, V9_MASTER_SOURCE)
│       ├── 05_WORKING/                      (untracked: V4 edge refinement)
│       ├── 06_ARCHIVE/                      (untracked: V5-V10 archive candidates)
│       ├── 06_AUDIT_REPORTS/                (untracked)
│       ├── 08_AUDIT_REPORTS/                (untracked)
│       ├── ELARA_FULL_INVENTORY.txt         (untracked)
│       └── ELARA_REORGANIZATION_20261227_033443.json (untracked)
├── 03_AUDIO_ASSETS/                         (1 file: ElevenLabs MP3 - gitignored *.mp3)
├── 03_MAINTENANCE_CLEANUP/                  (untracked: 7 files - quarantine + audit CSVs)
│   ├── 01_AUDIT_REPORTS/                    (3 CSV files)
│   └── 02_QUARANTINE/                       (4 files: duplicates + misnamed file)
├── 03_PRODUCTION_EXTENSION/                 (407 MB, 528 untracked + staged files)
│   ├── CHARACTER_ANIMATION_IMPLEMENTATION_REPORT.md (untracked)
│   ├── PRODUCTION_AUDIT_REPORT.md           (untracked)
│   ├── README.md, SAFETY_AND_PRESERVATION_RULES.md, VERSIONING_POLICY.md, PACKAGE_MANIFEST.json, MODULE_INTEGRATION_MAP.md (staged)
│   ├── PROJECT_MEMORY/                      (8 files staged, 4 unstaged modifications)
│   ├── audio-post-production/               (untracked: aud.py + __pycache__)
│   ├── audio-production/                    (untracked: AUDIO_PRODUCTION_PLAN.md)
│   ├── character-assets/                    (untracked: 31 files - layers, manifests, QC, manual-isolation)
│   ├── layer-animation-system/              (untracked: 4 files - las.py, segment.py, generate_manifests.py, LAYER_CONTRACT.md)
│   ├── poc-output/                          (untracked: 240 frames + 5 videos/audio, mostly gitignored media)
│   ├── poc-output_revised/                  (untracked: 241 frames + 1 MP4 + 1 inspection PNG)
│   ├── production-orchestrator/             (staged engine, tests, task-queue; untracked TASK_QUEUE_SPECIFICATION.md)
│   ├── production-quality-control/          (untracked: qc.py + __pycache__)
│   ├── rendering-pipeline/                  (untracked: animate.py, animate_revised.py, ren.py + __pycache__)
│   ├── scene-breakdowns/                    (untracked: SC01_POC_BREAKDOWN.md)
│   └── tests/                               (untracked)
├── 09_SOUND_AND_VOICE/                      (1 file: voice-over DOCX - staged, renamed from 01_PROJECT_BIBLE)
├── 10_DOCUMENTATION/                        (1 file: README.md - potential duplicate of root README)
├── 13_RESEARCH/                             (staged: zip + extracted pack, 8 files)
├── 99_AUDIT_LOGS/                           (staged: 5 CSV files)
├── README.md                                (root, tracked)
└── QA_CONTACT_SHEETS/                       (untracked: 7 files - 4 contact sheets, 2 manifests, 1 generator)
```

**Placeholder direktori kosong (57) — tidak ada file, tidak perlu diubah tanpa persetujuan:**

`01_LEGACY_SKILLS`, `02_PRODUCTION_EXTENSION`, `03_PROJECT_BIBLE`, `04_CHARACTERS`, `04_VISUAL_REFERENCES`, `05_STORYBOARD`, `05_VISUAL_ASSETS`, `06_AUDIO`, `06_COMFYUI_WORKFLOWS`, `07_GENERATED_IMAGES`, `07_STORYBOARD`, `08_ANIMATION`, `08_GENERATED_VIDEOS`, `09_RENDER_OUTPUT`, `10_EDITING`, `11_QC`, `11_RESEARCH`, `12_FINAL_RENDER`, `12_TEMPLATES`, `13_ARCHIVE`, dan banyak sub-direktori kosong di bawah `02_CHARACTERS/*/` dan `04_CHARACTERS/*/`.

---

## 3. Struktur folder yang direkomendasikan (Recommended Structure)

Rekomensasi ini **tidak diimplementasikan** — hanya dokumen rencana. Tidak ada file yang dipindahkan, dihapus, atau diubah.

```
THE_PHONE_BETWEEN_US/
├── README.md                                      (root, keep)
├── .claude/
│   └── skills/                                    (PROTECTED: legacy skills, read-only)
│       ├── anime-production-director/
│       ├── character-audio-asset-studio/
│       └── anime-animation-production-lab/
├── 00_PROJECT_CONTROL/                            (KEEP: project control docs)
│   ├── CHANGELOG.md
│   ├── DECISION_LOG.md
│   ├── PROJECT_CONTROL.md
│   └── PROJECT_STATE.md
├── 01_PROJECT_BIBLE/                              (KEEP: story/asset bible)
│   ├── ASSET_INVENTORY.md
│   ├── STORY_BIBLE.md
│   └── ...
├── 02_CHARACTERS/                                 (KEEP: character master assets)
│   ├── CHAR-001_ARSEN_KHAYDEN/
│   │   ├── 01_MASTER_REFERENCE/                   (PROTECTED: Arsen board PNG)
│   │   ├── 02_CHARACTER_SHEETS/                   (empty placeholder - keep)
│   │   ├── 04_PRODUCTION_ASSETS/                  (REVIEW: working candidates)
│   │   └── 06_AUDIT_REPORTS/                      (REVIEW: audit reports)
│   └── CHAR-002_ELARA_VALENCIA/
│       ├── 01_MASTER_REFERENCE/                   (PROTECTED: source reference PNG)
│       ├── 02_CHARACTER_SHEETS/                   (PROTECTED: Elara sheet PNG)
│       ├── 04_PRODUCTION_ASSETS/                  (REVIEW: working + V9_MASTER_SOURCE)
│       ├── 05_WORKING/                            (REVIEW)
│       ├── 06_ARCHIVE/                            (REVIEW: V5-V10 archive)
│       ├── 06_AUDIT_REPORTS/                      (REVIEW)
│       ├── 08_AUDIT_REPORTS/                      (REVIEW: possible duplicate of 06_AUDIT_REPORTS)
│       ├── ELARA_FULL_INVENTORY.txt               (REVIEW)
│       └── ELARA_REORGANIZATION_*.json            (REVIEW)
├── 03_AUDIO_ASSETS/                               (EXCLUDE from git: *.mp3 gitignored)
├── 03_MAINTENANCE_CLEANUP/                        (REVIEW: quarantine + audit CSVs)
│   ├── 01_AUDIT_REPORTS/
│   └── 02_QUARANTINE/
├── 03_PRODUCTION_EXTENSION/                       (KEEP/REVIEW mix)
│   ├── PROJECT_MEMORY/                            (KEEP: CLAUDE.md, PROJECT_STATE.md, etc.)
│   ├── production-orchestrator/                   (KEEP: engine, tests, task-queue)
│   ├── character-assets/                          (REVIEW: layers, manifests)
│   ├── layer-animation-system/                    (REVIEW: las.py, segment.py)
│   ├── audio-post-production/                     (REVIEW: aud.py)
│   ├── audio-production/                          (REVIEW: AUDIO_PRODUCTION_PLAN.md)
│   ├── rendering-pipeline/                        (REVIEW: animate.py, animate_revised.py)
│   ├── production-quality-control/                (REVIEW: qc.py)
│   ├── scene-breakdowns/                          (REVIEW: SC01_POC_BREAKDOWN.md)
│   ├── poc-output/                                (REVIEW: frames + media, mostly gitignored)
│   ├── poc-output_revised/                        (REVIEW: frames + media + inspection PNG)
│   ├── CHARACTER_ANIMATION_IMPLEMENTATION_REPORT.md (REVIEW)
│   ├── PRODUCTION_AUDIT_REPORT.md                 (REVIEW)
│   ├── README.md                                  (KEEP)
│   ├── SAFETY_AND_PRESERVATION_RULES.md           (KEEP)
│   ├── VERSIONING_POLICY.md                       (KEEP)
│   └── PACKAGE_MANIFEST.json                      (KEEP)
├── 09_SOUND_AND_VOICE/                            (KEEP: voice-over DOCX)
├── 10_DOCUMENTATION/                              (REVIEW: possible duplicate of root README)
├── 13_RESEARCH/                                   (KEEP: research zip + pack)
├── 99_AUDIT_LOGS/                                 (KEEP: audit CSVs)
├── HOUSEKEEPING_REPORT.md                         (REVIEW: audit output, keep untracked)
├── GITHUB_PREP_REPORT.md                          (REVIEW: audit output, keep untracked)
├── HOUSEKEEPING_VERIFICATION_REPORT.md            (REVIEW: audit output, keep untracked)
├── FINAL_FOLDER_STRUCTURE_PLAN.md                 (REVIEW: this file)
├── PROTECTED_ASSETS_MANIFEST.md                   (REVIEW: this file)
├── FINAL_GITHUB_FILE_MANIFEST.md                  (REVIEW: this file)
└── QA_CONTACT_SHEETS/                             (REVIEW: 8.7 MB audit output, keep untracked)
```

**Perubahan struktur yang direkomendasikan (hanya rekomendasi, belum dilakukan):**

1. **Hapus direktori kosong placeholder** (57 direktori) — hanya jika disetujui pengguna; tidak ada file yang terpengaruh.
2. **Consolidasi duplikasi folder audit:** `02_CHARACTERS/CHAR-002/06_AUDIT_REPORTS/` dan `08_AUDIT_REPORTS/` berisi file yang sama (`CHAR-002_V4_AUDIT_REPORT.json` hash `76c22dbf...` — duplikasi).
3. **Consolidasi `10_DOCUMENTATION/README.md`** dengan root `README.md` (hash `7ef41ffd...` — duplikasi utuh).
4. **`03_MAINTENANCE_CLEANUP/02_QUARANTINE/`** — simpan sebagai karantina historis, tidak dihapus tanpa persetujuan.

---

## 4. Rekonsiliasi 621 untracked files (Task 1)

| Kategori | Jumlah | Detail |
|----------|--------|--------|
| `03_PRODUCTION_EXTENSION/` | 528 | poc-output (240 frames), poc-output_revised (241 frames), character-assets (31), layer-animation-system (4), dan lainnya |
| `02_CHARACTERS/` | 75 | CHAR-001 (35), CHAR-002 (40) |
| `03_MAINTENANCE_CLEANUP/` | 7 | 01_AUDIT_REPORTS (3 CSV), 02_QUARANTINE (4 files) |
| `QA_CONTACT_SHEETS/` | 7 | 4 contact sheets, 2 manifests, 1 generator script |
| `10_DOCUMENTATION/` | 1 | README.md |
| Root-level reports | 3 | HOUSEKEEPING_REPORT.md, GITHUB_PREP_REPORT.md, HOUSEKEEPING_VERIFICATION_REPORT.md |
| **Total** | **621** | |

**Selisih kategori:** Tidak ada selisih — 621 = 528 + 75 + 7 + 7 + 1 + 3. Semua terakumulasi dengan lengkap. Tidak ada file "hilang" atau tidak terakomodasi.

---

## 5. Catatan tentang repository PUBLIC

Keputusan pengguna: repository tetap **PUBLIC**, tidak diubah ke Private.

**Implikasi:** Semua file yang di-push akan terlihat publik. Tidak ada file sensitif dalam rekomendasi upload (terverifikasi dalam Task 10). Namun, karena PUBLIC, disarankan untuk:
- Tidak memasukkan file-file internal (audit logs, implementation notes, contact sheets) kecuali jika disengaja.
- Memastikan `.gitignore` melindungi semua media besar dan cache.

---

Sekarang menulis PROTECTED_ASSETS_MANIFEST.md: