# STAGING_EXECUTION_PLAN.md

**Project:** THE_PHONE_BETWEEN_US (PRJ-2025-001)  
**Path:** `C:\Users\lenip\THE_PHONE_BETWEEN_US`  
**Date:** 2026-12-28  
**Phase:** Phase 7 — PREPARE SAFE STAGING PLAN (read-only, no execution)  
**Mode:** READ-ONLY. Tidak ada git add, git restore, git reset, git rm, git commit, atau git push yang dijalankan. Tidak ada file yang diubah, dihapus, atau dipindah.

---

## A. Tujuan staging

| Target | Jumlah | Keterangan |
|--------|--------|------------|
| File Daftar A yang dipertahankan staged | 46 | Dokumentasi, skrip, JSON, CSV, DOCX, manifest |
| Master asset Arsen ditahan (di-unstage) | 1 | Perlu persetujuan khusus |
| Master asset Elara ditahan (di-unstage) | 1 | Perlu persetujuan khusus |
| Backup orchestrator dikeluarkan (di-unstage) | 1 | Tidak diperlukan dalam commit |
| Unstaged modifications tetap unstaged | 4 | Tidak di-`git add` |
| **Akhir: staged yang siap commit** | **46** | |

---

## B. Daftar 46 file Daftar A (akan tetap staged)

### 1. Dokumentasi kontrol proyek (4 file)
| # | Path |
|---|------|
| A1 | `00_PROJECT_CONTROL/CHANGELOG.md` |
| A2 | `00_PROJECT_CONTROL/DECISION_LOG.md` |
| A3 | `00_PROJECT_CONTROL/PROJECT_CONTROL.md` |
| A4 | `00_PROJECT_CONTROL/PROJECT_STATE.md` |

### 2. Asset inventory (1 file)
| # | Path |
|---|------|
| A5 | `01_PROJECT_BIBLE/ASSET_INVENTORY.md` |

### 3. Dokumentasi production-orchestrator (19 file)
| # | Path |
|---|------|
| A6 | `03_PRODUCTION_EXTENSION/MODULE_INTEGRATION_MAP.md` |
| A7 | `03_PRODUCTION_EXTENSION/PACKAGE_MANIFEST.json` |
| A8 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/CLAUDE.md` |
| A9 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/CONTEXT_INDEX.md` |
| A10 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/DECISION_REGISTER.md` |
| A11 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/IMPLEMENTATION_LOG.md` (versi staged) |
| A12 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/MODULE_STATUS.md` (versi staged) |
| A13 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/PROJECT_MAP.md` |
| A14 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/PROJECT_STATE.md` (versi staged) |
| A15 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/TEST_REGISTER.md` |
| A16 | `03_PRODUCTION_EXTENSION/README.md` |
| A17 | `03_PRODUCTION_EXTENSION/SAFETY_AND_PRESERVATION_RULES.md` |
| A18 | `03_PRODUCTION_EXTENSION/VERSIONING_POLICY.md` |
| A19 | `03_PRODUCTION_EXTENSION/production-orchestrator/ORCHESTRATOR_ARCHITECTURE.md` |
| A20 | `03_PRODUCTION_EXTENSION/production-orchestrator/ORCHESTRATOR_SPECIFICATION.md` |
| A21 | `03_PRODUCTION_EXTENSION/production-orchestrator/TASK_DATA_CONTRACT.md` |
| A22 | `03_PRODUCTION_EXTENSION/production-orchestrator/engine/orchestrator.py` |
| A23 | `03_PRODUCTION_EXTENSION/production-orchestrator/engine/reports/DOCTOR_REPORT.json` (versi staged) |
| A24 | `03_PRODUCTION_EXTENSION/production-orchestrator/engine/reports/ORCHESTRATOR_STATUS_REPORT.json` |
| A25 | `03_PRODUCTION_EXTENSION/production-orchestrator/engine/tests/test_orchestrator.py` |
| A26 | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/INITIAL_TASK_QUEUE.json` |
| A27 | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_ID_REGISTRATION_RULES.md` |
| A28 | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_ID_REGISTRY.json` |
| A29 | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_QUEUE_SPECIFICATION.md` |
| A30 | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_STATUS_TRANSITION_RULES.md` |
| A31 | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/TASK_VALIDATION_RULES.md` |
| A32 | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/reports/STAGE_5_5_8_INTEGRATION_REPORT.md` |
| A33 | `03_PRODUCTION_EXTENSION/production-orchestrator/task-queue/templates/STANDARD_TASK_TEMPLATE.json` |

### 4. Rename DOCX (1 entri)
| # | Path |
|---|------|
| A34 | `09_SOUND_AND_VOICE/THE PHONE BETWEEN US — Naskah Voice-Over v0.1.docx` (rename dari `01_PROJECT_BIBLE/`) |

### 5. Riset (8 file)
| # | Path |
|---|------|
| A35 | `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0.zip` |
| A36 | `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH/02_DOWNLOAD_CATALOG/OFFICIAL_DOWNLOAD_CATALOG.md` |
| A37 | `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH/02_DOWNLOAD_CATALOG/SOURCE_REGISTER.json` |
| A38 | `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH/03_SKILL_ARCHITECTURE/MASTER_ARCHITECTURE.md` |
| A39 | `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH/04_QA_PROTOCOL/REPEATED_REVIEW_PROTOCOL.md` |
| A40 | `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH/PACKAGE_MANIFEST.json` |
| A41 | `13_RESEARCH/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH_v0.1.0/ANIME_PRODUCTION_OPEN_SOURCE_RESEARCH/README.md` |

### 6. Audit logs (5 file)
| # | Path |
|---|------|
| A42 | `99_AUDIT_LOGS/file_hash_manifest.csv` |
| A43 | `99_AUDIT_LOGS/legacy_skills_hash_manifest.csv` |
| A44 | `99_AUDIT_LOGS/legacy_skills_integrity_check.csv` |
| A45 | `99_AUDIT_LOGS/organization_report.csv` |
| A46 | `99_AUDIT_LOGS/pre_reorganization_inventory.csv` |

**Total Daftar A: 46 file.**

---

## C. Tiga file yang akan di-unstage (Daftar B — tidak masuk staging akhir)

| # | Path | Alasan |
|---|------|--------|
| B1 | `02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/01_MASTER_REFERENCE/Ash-Gray Executive Character Reference Board.png` | Master asset CHAR-001 — perlu persetujuan khusus |
| B2 | `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/02_CHARACTER_SHEETS/Elegant Aristocratic Lady Character Sheet.png` | Master asset CHAR-002 — perlu persetujuan khusus |
| B3 | `03_PRODUCTION_EXTENSION/production-orchestrator/engine/orchestrator.py.backup-before-doctor-fix` | Backup historis — tidak diperlukan dalam commit |

Setelah di-unstage, 3 file ini akan kembali ke status **untracked** (karena belum pernah ada di commit sebelumnya) atau **modified but not staged** tergantung pada keadaan awal. Karena semua 49 entri saat ini adalah status `A` (new file) atau `R100` (rename), di-unstage akan membuatnya muncul di `git status` sebagai untracked atau modified-not-staged.

---

## D. Empat unstaged modifications (tidak diubah)

| # | Path | Tindakan |
|---|------|----------|
| U1 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/IMPLEMENTATION_LOG.md` | Biarkan unstaged — tidak di-`git add` |
| U2 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/MODULE_STATUS.md` | Biarkan unstaged — tidak di-`git add` |
| U3 | `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/PROJECT_STATE.md` | Biarkan unstaged — tidak di-`git add` |
| U4 | `03_PRODUCTION_EXTENSION/production-orchestrator/engine/reports/DOCTOR_REPORT.json` | Biarkan unstaged — tidak di-`git add` |

---

## E. Rencana perintah Git (urutan eksekusi, HANYA DOKUMENTASI)

Perintah berikut adalah **rencana saja**, tidak akan dijalankan dalam mode read-only ini. Setiap perintah dilengkapi dengan verifikasi dampak yang seharusnya dilakukan sebelum eksekusi.

### Langkah 1: Unstage master asset Arsen

**Perintah:**
```bash
git restore --staged "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/01_MASTER_REFERENCE/Ash-Gray Executive Character Reference Board.png"
```

**Dampak yang diharapkan:**
- File keluar dari staging area (tidak lagi dalam `git diff --cached`)
- File tetap ada di working tree (tidak dihapus)
- File muncul sebagai untracked atau modified-not-staged dalam `git status`
- Tidak ada perubahan pada isi file
- Tidak ada perubahan pada Git history

**Verifikasi sebelum lanjut ke langkah berikutnya:**
```bash
git diff --cached --name-status | grep "Ash-Gray"
# Harus mengembalikan output kosong (file sudah tidak di-staging)
```

---

### Langkah 2: Unstage master asset Elara

**Perintah:**
```bash
git restore --staged "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/02_CHARACTER_SHEETS/Elegant Aristocratic Lady Character Sheet.png"
```

**Dampak yang diharapkan:**
- File keluar dari staging area
- File tetap ada di working tree
- File muncul sebagai untracked atau modified-not-staged
- Tidak ada perubahan pada isi file
- Tidak ada perubahan pada Git history

**Verifikasi sebelum lanjut ke langkah berikutnya:**
```bash
git diff --cached --name-status | grep "Elegant Aristocratic"
# Harus mengembalikan output kosong
```

---

### Langkah 3: Unstage backup file orchestrator

**Perintah:**
```bash
git restore --staged "03_PRODUCTION_EXTENSION/production-orchestrator/engine/orchestrator.py.backup-before-doctor-fix"
```

**Dampak yang diharapkan:**
- File keluar dari staging area
- File tetap ada di working tree
- File muncul sebagai untracked
- Tidak ada perubahan pada isi file
- Tidak ada perubahan pada Git history

**Verifikasi sebelum lanjut ke langkah berikutnya:**
```bash
git diff --cached --name-status | grep "backup-before-doctor-fix"
# Harus mengembalikan output kosong
```

---

### Langkah 4: Verifikasi akhir staging (46 file)

**Perintah:**
```bash
git diff --cached --name-status
```

**Hasil yang diharapkan:**
- 46 entri (49 awal dikurangi 3 yang di-unstage)
- Tidak ada entri dengan path B1, B2, atau B3
- Tidak ada entri U1, U2, U3, U4 (4 unstaged modifications tetap tidak muncul dalam staged)
- Semua entri adalah `A` atau `R100` (tidak ada `M` dari unstaged modifications)

**Perhitungan:**
```bash
git diff --cached --name-status | wc -l
# Harus mengembalikan: 46
```

---

### Langkah 5: Commit (HANYA setelah persetujuan pengguna)

**Perintah:**
```bash
git commit -m "feat: initial project setup and production assets

- Add 00_PROJECT_CONTROL docs (CHANGELOG, DECISION_LOG, PROJECT_CONTROL, PROJECT_STATE)
- Add 01_PROJECT_BIBLE asset inventory
- Add 03_PRODUCTION_EXTENSION documentation and production-orchestrator engine
- Add 13_RESEARCH zip and extracted pack
- Add 99_AUDIT_LOGS audit CSVs
- Rename voice-over DOCX to 09_SOUND_AND_VOICE

Co-Authored-By: Claude Code <noreply@anthropic.com>"
```

**Dampak:**
- 46 file staged akan di-commit ke branch `main`
- 3 file di-unstage (B1, B2, B3) tetap tidak di-commit
- 4 unstaged modifications (U1–U4) tetap tidak di-commit
- Git history ditambahkan dengan 1 commit baru (tidak ditimpa, tidak di-reset)

**Catatan:** Commit hanya akan dijalankan setelah persetujuan eksplisit pengguna.

---

### Langkah 6: Push ke origin/main (HANYA setelah persetujuan pengguna)

**Perintah:**
```bash
git push origin main
```

**Dampak:**
- Commit dari Langkah 5 akan di-upload ke remote `origin`
- Branch `main` di GitHub akan diperbarui
- Repository tetap dalam status PUBLIC (tidak diubah)

**Catatan:** Push hanya akan dijalankan setelah commit berhasil dan persetujuan pengguna.

---

## F. Verifikasi bahwa tidak ada mutasi yang melanggar batasan

| Batasan | Status dalam rencana ini |
|---------|-------------------------|
| Tidak mengubah isi file | Terpenuhi — `git restore --staged` hanya mengubah index, isi file working tree tidak berubah |
| Tidak menghapus file | Terpenuhi — tidak ada `git rm` atau `rm` |
| Tidak mengubah Git history | Terpenuhi — tidak ada `git reset`, `git rebase`, atau `git commit --amend` |
| Master assets tidak ikut staging | Terpenuhi — B1 dan B2 akan di-unstage |
| Backup tidak ikut staging | Terpenuhi — B3 akan di-unstage |
| 4 unstaged modifications tetap unstaged | Terpenuhi — tidak ada `git add` untuk U1–U4 |
| Repository tetap PUBLIC | Terpenuhi — tidak ada perintah mengubah visibilitas repo |

---

## G. Risiko dan catatan

| Item | Detail |
|------|--------|
| Path dengan spasi dan em-dash | Semua path dalam perintah menggunakan tanda kutip ganda untuk menangani spasi dan karakter khusus |
| File B1 dan B2 setelah di-unstage | Akan muncul sebagai untracked dalam `git status` — tidak akan ter-akomodasi dalam commit 46 file |
| File B3 setelah di-unstage | Akan muncul sebagai untracked — backup historis tidak akan masuk ke repo |
| 4 unstaged modifications | Tetap sebagai modified-not-staged — tidak akan masuk dalam commit |
| Commit message | Harus diakhiri dengan `Co-Authored-By: Claude Code <noreply@anthropic.com>` per atributi yang berlaku |
| Push success | Tidak boleh diklaim berhasil sebelum push sebenarnya dilakukan |

---

## H. Ringkasan akhir

| Metrik | Nilai |
|--------|-------|
| Staged awal | 49 entri |
| Akan di-unstage | 3 entri (B1, B2, B3) |
| Akan tetap staged | 46 entri (Daftar A) |
| Unstaged modifications yang tidak diubah | 4 entri (U1–U4) |
| Commit yang akan dilakukan | 1 commit (setelah persetujuan) |
| Push yang akan dilakukan | 1 push ke `origin/main` (setelah persetujuan) |
| Repository visibility | PUBLIC (tidak diubah) |

Semua perintah di atas adalah **rencana dokumentasi saja**. Tidak ada perintah Git yang dieksekusi dalam fase ini. Persetujuan pengguna diperlukan sebelum eksekusi Langkah 1–6.
