# PROTECTED_ASSETS_MANIFEST.md

**Project:** THE_PHONE_BETWEEN_US (PRJ-2025-001)  
**Path:** `C:\Users\lenip\THE_PHONE_BETWEEN_US`  
**Date:** 2026-12-28  
**Phase:** Phase 5 — FINAL ORGANIZATION PLAN (Task 4: master assets & LOCKED files protection manifest)  
**Mode:** READ-ONLY audit. Tidak ada mutasi file.  
**Constraint:** Master assets dan file LOCKED tidak boleh dihapus, dipindah, diubah nama, atau diedit.

---

## 1. Master Assets (wajib dilindungi)

Master asset adalah file sumber karakter yang menjadi identitas visual resmi dan tidak boleh diganti atau dimodifikasi.

| # | Path | Hash (MD5) | Ukuran | Deskripsi | Status Git |
|---|------|------------|--------|-----------|------------|
| 1 | `02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/01_MASTER_REFERENCE/Ash-Gray Executive Character Reference Board.png` | `848e3e325861f4c047487fc924f22389` | 2,322,636 B | CHAR-001 Arsen — master reference board | Staged (A) |
| 2 | `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/02_CHARACTER_SHEETS/Elegant Aristocratic Lady Character Sheet.png` | `cd658460ae2ec647251c9741d823cc9f` | 2,929,312 B | CHAR-002 Elara — master character sheet | Staged (A) |
| 3 | `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/01_MASTER_REFERENCE/CHAR-002_SOURCE_REFERENCE.png` | `50a5d4aa7c5c8e60980f3774c62a43b8` | 2,968,407 B | CHAR-002 Elara — master source reference | Untracked |

**Duplikasi master asset (tetap dilindungi, bukan kandidat penghapusan tanpa persetujuan):**

| Hash | Kopi | Path |
|------|------|------|
| `848e3e32...` | 3 | Root `Ash-Gray Executive Character Reference Board.png`; canonical `02_CHARACTERS/CHAR-001/01_MASTER_REFERENCE/`; quarantine `03_MAINTENANCE_CLEANUP/02_QUARANTINE/...` |
| `cd658460...` | 3 | Root `Elegant Aristocratic Lady Character Sheet.png`; canonical `02_CHARACTERS/CHAR-002/02_CHARACTER_SHEETS/`; quarantine `03_MAINTENANCE_CLEANUP/02_QUARANTINE/...` |
| `50a5d4aa...` | 3 | `02_CHARACTERS/CHAR-002/01_MASTER_REFERENCE/CHAR-002_SOURCE_REFERENCE.png`; `02_CHARACTERS/CHAR-002/04_PRODUCTION_ASSETS/WORKING/V9_MASTER_SOURCE/CHAR-002_MASTER_SOURCE.png`; `03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_character_crop.png` |

---

## 2. File LOCKED Status

Pemeriksaan terhadap `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/MODULE_STATUS.md` menunjukkan nilai status yang resmi adalah:

```
NOT_STARTED | IN_PROGRESS | NEEDS_REVIEW | APPROVED | COMPLETED | BLOCKED
```

Tidak ada file yang secara eksplisit ditetapkan dengan status `LOCKED` dalam tabel modul atau status proyek. Kata "LOCKED" muncul hanya dalam konteks:
- Transisi stage gate (`APPROVED → LOCKED`) dalam `.claude/skills/anime-production-director/references/02_stage_gates_and_workflow.md`
- Risiko terkait lock scope/beat count dalam `00_PROJECT_CONTROL/PROJECT_STATE.md` dan `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/PROJECT_STATE.md`

**Daftar file yang mengandung kata "LOCKED" (referensi, bukan status file itu sendiri):**

| Path | Konteks "LOCKED" |
|------|------------------|
| `.claude/skills/anime-production-director/references/02_stage_gates_and_workflow.md` | Stage gate transition |
| `03_PRODUCTION_EXTENSION/CHARACTER_ANIMATION_IMPLEMENTATION_REPORT.md` | Referensi laporan implementasi |
| `03_PRODUCTION_EXTENSION/PRODUCTION_AUDIT_REPORT.md` | Referensi laporan audit |
| `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/MODULE_STATUS.md` | Definisi nilai status |
| `03_PRODUCTION_EXTENSION/production-orchestrator/ORCHESTRATOR_ARCHITECTURE.md` | Referensi arsitektur |
| `03_PRODUCTION_EXTENSION/production-orchestrator/ORCHESTRATOR_SPECIFICATION.md` | Referensi spesifikasi |
| `03_PRODUCTION_EXTENSION/production-orchestrator/TASK_DATA_CONTRACT.md` | Referensi data contract |
| `03_PRODUCTION_EXTENSION/production-orchestrator/TASK_QUEUE_SPECIFICATION.md` | Referensi task queue |
| `03_PRODUCTION_EXTENSION/production-orchestrator/engine/reports/DOCTOR_REPORT.json` | Laporan doctor |
| `03_PRODUCTION_EXTENSION/production-orchestrator/engine/reports/ORCHESTRATOR_STATUS_REPORT.json` | Laporan status |
| `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/INITIAL_TASK_QUEUE.json` | Antrian tugas awal |
| `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_ID_REGISTRATION_RULES.md` | Aturan registrasi ID |
| `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_QUEUE_SPECIFICATION.md` | Spesifikasi task queue |
| `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_STATUS_TRANSITION_RULES.md` | Aturan transisi status |
| `03_PRODUCTION_EXTENSION/scene-breakdowns/SC01_POC_BREAKDOWN.md` | Breakdown scene |
| `HOUSEKEEPING_REPORT.md` | Referensi laporan housekeeping |
| `HOUSEKEEPING_VERIFICATION_REPORT.md` | Referensi laporan verifikasi |

**Kesimpulan:** Tidak ada file dengan status LOCKED eksplisit yang perlu dilindungi sebagai kategori terpisah. Namun, semua master asset (tabel di atas) berlaku sebagai file yang wajib dilindungi sama seperti LOCKED.

---

## 3. File yang terkait protected legacy skills (tidak boleh dimodifikasi)

| Skill | Path | Versi | Jumlah file | Status |
|-------|------|-------|-------------|--------|
| anime-production-director | `.claude/skills/anime-production-director/` | 2.0.0 | 19 | Protected, read-only |
| character-audio-asset-studio | `.claude/skills/character-audio-asset-studio/` | 2.0.0 | 25 | Protected, read-only |
| anime-animation-production-lab | `.claude/skills/anime-animation-production-lab/` | 2.0.0 | 28 | Protected, read-only |

Integritas hash-verified vs `99_AUDIT_LOGS/legacy_skills_hash_manifest.csv` (2026-12-26). Semua 72 file cocok baseline.

---

## 4. Pekerjaan animasi aktif yang tidak boleh disentuh (Task 5)

File-file berikut merupakan bagian dari produksi animasi yang sedang berjalan dan tidak boleh diubah:

| Path | Deskripsi |
|------|-----------|
| `03_PRODUCTION_EXTENSION/layer-animation-system/las.py` | Layer animation system core |
| `03_PRODUCTION_EXTENSION/layer-animation-system/segment.py` | Segmentation logic |
| `03_PRODUCTION_EXTENSION/layer-animation-system/generate_manifests.py` | Manifest generation |
| `03_PRODUCTION_EXTENSION/layer-animation-system/LAYER_CONTRACT.md` | Layer contract |
| `03_PRODUCTION_EXTENSION/character-assets/manual-isolation/manual_isolation_tool.py` | Manual isolation tool (Tkinter+Pillow) |
| `03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_character_crop.png` | CHAR-001 character crop |
| `03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_character_crop.png` | CHAR-002 character crop |
| `03_PRODUCTION_EXTENSION/character-assets/layers/*_layer_manifest.json` | Layer manifests (11 per character) |
| `03_PRODUCTION_EXTENSION/character-assets/layers/*_*.png` | Placeholder layers (transparent ~6KB) |
| `03_PRODUCTION_EXTENSION/audio-post-production/aud.py` | Speaker mapping (CONFIRMED) |
| `03_PRODUCTION_EXTENSION/audio-production/AUDIO_PRODUCTION_PLAN.md` | Audio production plan |
| `03_PRODUCTION_EXTENSION/rendering-pipeline/animate.py` | First POC animation |
| `03_PRODUCTION_EXTENSION/rendering-pipeline/animate_revised.py` | Revised POC animation |
| `03_PRODUCTION_EXTENSION/rendering-pipeline/ren.py` | Render pipeline |
| `03_PRODUCTION_EXTENSION/production-quality-control/qc.py` | QC checks (6 checks PASS) |
| `03_PRODUCTION_EXTENSION/scene-breakdowns/SC01_POC_BREAKDOWN.md` | Scene breakdown |
| `03_PRODUCTION_EXTENSION/poc-output/frames_SC01/frame_*.png` | 240 POC frames (original) |
| `03_PRODUCTION_EXTENSION/poc-output/SC01_POC_10s.mp4` | First POC video (visual FAIL, superseded) |
| `03_PRODUCTION_EXTENSION/poc-output/SC01_POC_10s_with_audio.mp4` | First POC with audio |
| `03_PRODUCTION_EXTENSION/poc-output_revised/frames_SC01_revised/frame_*.png` | 241 POC frames (revised) |
| `03_PRODUCTION_EXTENSION/poc-output_revised/SC01_POC_Revised_10s.mp4` | Revised POC (QC PASS 6/6) |
| `03_PRODUCTION_EXTENSION/poc-output_revised/SC01_Storyboard_Frame_Inspection.png` | Storyboard inspection |
| `03_PRODUCTION_EXTENSION/production-orchestrator/engine/orchestrator.py` | Production orchestrator engine |
| `03_PRODUCTION_EXTENSION/production-orchestrator/engine/tests/test_orchestrator.py` | Unit tests (15/15 PASS) |

---

## 5. Ringkasan proteksi

| Kategori | Jumlah file | Aksi yang diizinkan |
|----------|-------------|---------------------|
| Master assets | 3 canonical + duplicates | **Tidak boleh dihapus, dipindah, diubah nama, atau diedit** |
| Legacy skills | 72 files | Read-only, tidak boleh dimodifikasi |
| File LOCKED | 0 (tidak ada eksplisit) | N/A |
| Pekerjaan animasi aktif | ~30 file | Tidak boleh diubah |
| Semua protected file | ~105 files | Proteksi penuh |

**Kesimpulan:** Tidak ada master assets atau file LOCKED dalam daftar kandidat penghapusan dari HOUSEKEEPING_REPORT.md. Semua protected asset aman dan tidak akan terpengaruh oleh housekeeping apa pun yang tidak disetujui.
