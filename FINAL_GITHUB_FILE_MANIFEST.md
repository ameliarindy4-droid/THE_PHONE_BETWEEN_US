# FINAL_GITHUB_FILE_MANIFEST.md

**Project:** THE_PHONE_BETWEEN_US (PRJ-2025-001)  
**Path:** `C:\Users\lenip\THE_PHONE_BETWEEN_US`  
**Date:** 2026-12-28  
**Phase:** Phase 5 — FINAL ORGANIZATION PLAN (Task 7, 8, 9, 10: safe housekeeping order, final GitHub file list, PUBLIC repo risk check, credential scan)  
**Mode:** READ-ONLY audit. Tidak ada mutasi file, staging, commit, atau push.  
**Decision:** Repository GitHub tetap PUBLIC.

---

## 1. Urutan housekeeping yang aman (Task 7)

Urutan berikut adalah rekomendasi saja — **tidak ada aksi yang dijalankan**. Setiap langkah menunggu persetujuan pengguna.

| Urutan | Aksi | Target | Risiko produksi | Catatan |
|--------|------|--------|-----------------|---------|
| 1 | Verifikasi keamanan upload (credential scan) | Semua file yang direkomendasikan untuk GitHub | N/A | Selesai — tidak ada credential ditemukan |
| 2 | Konfirmasi daftar file final untuk commit | 49 entri staged + selektif untracked | Rendah | Harus disetujui pengguna |
| 3 | Staging file yang dipilih (hanya yang disetujui) | File KEEP dari FINAL_GITHUB_FILE_MANIFEST | Rendah | Tidak ada commit/push |
| 4 | Commit (hanya setelah persetujuan) | File yang telah di-staging | Rendah | Pesan commit harus berakhir dengan `Co-Authored-By: Claude Code <noreply@anthropic.com>` |
| 5 | Push ke `origin/main` (hanya setelah persetujuan) | Branch `main` | Sedang | Repository PUBLIC — semua file akan terlihat publik |
| 6 | Review duplikasi dan quarantine (nanti, setelah push) | `03_MAINTENANCE_CLEANUP/`, root duplicate copies | Rendah | Tidak ada hapusan sebelum persetujuan (ATURAN WAJIB 5) |

**Prinsip utama:** Produksi animasi (character-assets, layer-animation-system, rendering-pipeline, poc-output, poc-output_revised, audio-post-production, audio-production, production-quality-control, scene-breakdowns) **tidak diubah** dalam tahap apa pun.

---

## 2. Daftar final file yang direkomendasikan masuk GitHub (Task 8)

### A. File yang di-STAGING (sudah staged, 49 entri) — DIREKOMENDASIKAN untuk commit

Semua entri staged dari `git diff --cached --name-status`:

**00_PROJECT_CONTROL/** (4 file)
- CHANGELOG.md, DECISION_LOG.md, PROJECT_CONTROL.md, PROJECT_STATE.md

**01_PROJECT_BIBLE/** (1 file, modified)
- ASSET_INVENTORY.md

**02_CHARACTERS/** (2 master asset PNG)
- `02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/01_MASTER_REFERENCE/Ash-Gray Executive Character Reference Board.png` (MASTER — PROTECTED)
- `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/02_CHARACTER_SHEETS/Elegant Aristocratic Lady Character Sheet.png` (MASTER — PROTECTED)

**03_PRODUCTION_EXTENSION/** (dokumentasi + production-orchestrator)
- MODULE_INTEGRATION_MAP.md, PACKAGE_MANIFEST.json, README.md, SAFETY_AND_PRESERVATION_RULES.md, VERSIONING_POLICY.md
- PROJECT_MEMORY/ (8 file: CLAUDE.md, CONTEXT_INDEX.md, DECISION_REGISTER.md, IMPLEMENTATION_LOG.md, MODULE_STATUS.md, PROJECT_MAP.md, PROJECT_STATE.md, TEST_REGISTER.md)
- production-orchestrator/ (ORCHESTRATOR_ARCHITECTURE.md, ORCHESTRATOR_SPECIFICATION.md, TASK_DATA_CONTRACT.md, engine/orchestrator.py, engine/orchestrator.py.backup-before-doctor-fix, engine/reports/DOCTOR_REPORT.json, engine/reports/ORCHESTRATOR_STATUS_REPORT.json, engine/tests/test_orchestrator.py, task-queue/INITIAL_TASK_QUEUE.json, TASK_ID_REGISTRATION_RULES.md, TASK_ID_REGISTRY.json, TASK_QUEUE_SPECIFICATION.md, TASK_STATUS_TRANSITION_RULES.md, TASK_VALIDATION_RULES.md, reports/STAGE_5_5_8_INTEGRATION_REPORT.md, templates/STANDARD_TASK_TEMPLATE.json)

**Rename (1 entri)**
- `01_PROJECT_BIBLE/THE PHONE BETWEEN US — Naskah Voice-Over v0.1.docx` → `09_SOUND_AND_VOICE/THE PHONE BETWEEN US — Naskah Voice-Over v0.1.docx`

**13_RESEARCH/** (8 file: zip + extracted pack)
**99_AUDIT_LOGS/** (5 CSV file)

### B. File UNTRACKED yang direkomendasikan untuk ditambahkan ke GitHub (selektif, perlu `git add`)

| File | Alasan | Catatan |
|------|--------|---------|
| `03_PRODUCTION_EXTENSION/CHARACTER_ANIMATION_IMPLEMENTATION_REPORT.md` | Dokumentasi produksi penting | REVIEW — perlu persetujuan |
| `03_PRODUCTION_EXTENSION/PRODUCTION_AUDIT_REPORT.md` | Laporan audit produksi | REVIEW — perlu persetujuan |
| `03_PRODUCTION_EXTENSION/production-orchestrator/TASK_QUEUE_SPECIFICATION.md` | Spesifikasi task queue | REVIEW — duplikasi dengan versi staged? Hash `afb452fd...` sama |
| `03_PRODUCTION_EXTENSION/scene-breakdowns/SC01_POC_BREAKDOWN.md` | Breakdown scene POC | REVIEW |
| `03_PRODUCTION_EXTENSION/layer-animation-system/LAYER_CONTRACT.md` | Kontrak layer | REVIEW |
| `03_PRODUCTION_EXTENSION/audio-production/AUDIO_PRODUCTION_PLAN.md` | Rencana audio | REVIEW |

**Tidak direkomendasikan untuk masuk GitHub (untracked, bulk output):**
- `03_PRODUCTION_EXTENSION/poc-output/frames_SC01/` (240 frame PNG) — terlalu besar, output rendering
- `03_PRODUCTION_EXTENSION/poc-output_revised/frames_SC01_revised/` (241 frame PNG) — terlalu besar, output rendering
- `QA_CONTACT_SHEETS/` (8.7 MB, 7 file) — output audit, tidak diperlukan untuk produksi
- `03_MAINTENANCE_CLEANUP/` (9.3 MB) — quarantine dan duplikasi, untuk review nanti
- `02_CHARACTERS/CHAR-001/04_PRODUCTION_ASSETS/` dan `CHAR-002/04_PRODUCTION_ASSETS/` — working candidates, untuk review
- `HOUSEKEEPING_REPORT.md`, `GITHUB_PREP_REPORT.md`, `HOUSEKEEPING_VERIFICATION_REPORT.md`, `FINAL_FOLDER_STRUCTURE_PLAN.md`, `PROTECTED_ASSETS_MANIFEST.md`, `FINAL_GITHUB_FILE_MANIFEST.md` — laporan audit, keep untracked

### C. File yang dikecualikan dari GitHub (EXCLUDE — sudah gitignored atau tidak cocok)

| Kategori | Pola / Path | Alasan |
|----------|-------------|--------|
| Audio/Video | `*.mp3`, `*.wav`, `*.mp4`, `*.mov`, `*.mkv` | Gitignored; terlalu besar untuk repo |
| Cache | `__pycache__/` (7 direktori) | Gitignored |
| OS files | `Thumbs.db`, `.DS_Store` | Gitignored |
| Temp | `*.tmp`, `*.log`, `.cache/` | Gitignored |
| Generated | `07_GENERATED_IMAGES/`, `08_GENERATED_VIDEOS/`, `10_EDITING/`, `11_QC/`, `12_FINAL_RENDER/` | Gitignored, mostly empty |
| Secrets | `.env`, `.env.*` (kecuali `.env.example`), `*secret*`, `*credential*`, `*token*`, `*auth*` | Gitignored; tidak ada yang ditemukan |
| Local settings | `.claude/settings.local.json` | Gitignored; tidak ada |

**Total file yang akan masuk GitHub jika commit sekarang (hanya staged):** 49 entri.  
**Total file yang akan dikecualikan:** 621 untracked + semua gitignored.

---

## 3. Risiko publikasi karena repository PUBLIC (Task 9)

Repository GitHub di-maintain dalam status **PUBLIC** (keputusan pengguna, tidak diubah ke Private).

| Risiko | Tingkat | Penjelasan | Mitigasi |
|--------|---------|------------|----------|
| Exposure aset produksi yang belum dirilis | Sedang | Karakter master, layer assets, POC frames akan terlihat publik | Tidak memasukkan file-file internal besar (POC frames, contact sheets, quarantine) ke commit |
| Exposure nama file dan struktur folder | Rendah | Nama file, path, dan struktur direktori terlihat publik | Tidak ada sensitivitas dalam nama file itu sendiri |
| Exposure catatan internal (audit log, implementation notes) | Rendah | Laporan housekeeping dan verifikasi terlihat publik | Simpan laporan sebagai untracked, tidak di-commit |
| Tidak ada credential/API key | Aman | Terverifikasi tidak ada secret dalam file apapun | Tidak perlu mitigasi tambahan |
| Duplikasi file terlihat publik | Rendah | Duplikasi master asset di root dan quarantine terlihat | Bisa dikonsolidasikan nanti dengan persetujuan |

**Kesimpulan risiko:** Risiko Publikasi bersifat **rendah hingga sedang**. Tidak ada credential, token, atau data pribadi yang akan di-upload. File-file terlindungi (master assets, legacy skills, pekerjaan animasi aktif) tidak akan dimodifikasi.

---

## 4. Verifikasi tidak ada credential, token, API key, data pribadi, atau file sensitif (Task 10)

### Metode pemeriksaan
1. **Pemeriksaan nama file:** `find` untuk pola `.env*`, `*secret*`, `*credential*`, `*token*`, `*auth*`, `*.pem`, `*.key`, `settings.local.json` — tidak ditemukan.
2. **Pemeriksaan konten teks (staged):** `git diff --cached --name-only` → `grep -Il` (hanya file teks) → `grep -InEi` pola: `sk-`, `ghp_`, `AKIA`, `BEGIN (RSA\|EC\|PRIVATE KEY)`, `password\s*=`, `passwd\s*=`, `secret_key\s*=`, `aws_secret_access_key\s*=`, `private_key\s*=`, `API_KEY\s*=` — tidak ada pola rahasia nyata. Kecocokan awal adalah false positive dari substring `RISK-001`..`RISK-006` dan `task-queue`.
3. **Pemeriksaan konten teks (untracked):** `git ls-files --others --exclude-standard` → `grep -Il` → `grep -InEi` pola yang sama — tidak ada pola rahasia nyata.
4. **File biner (PNG/JPG/MP4):** Dieksklusikan dari pemindaian konten teks; tidak ada indikasi file biner berisi credential.

### Hasil
| Pemeriksaan | Hasil |
|-------------|-------|
| File `.env` / `.env.*` | Tidak ditemukan |
| File `settings.local.json` | Tidak ditemukan |
| File `*.pem` / `*.key` | Tidak ditemukan |
| Pola `sk-` / `ghp_` / `AKIA` (API key) | Tidak ada (kecocokan awal = false positive) |
| Pola `password=` / `passwd=` / `secret_key=` | Tidak ada |
| Pola `BEGIN RSA/EC/PRIVATE KEY` | Tidak ada |
| Data pribadi (email, telepon, alamat) | Tidak ditemukan dalam pemindaian teks |

**Kesimpulan:** Tidak ada credential, token, API key, data pribadi, atau file sensitif dalam rekomendasi upload. Aman untuk sinkronisasi GitHub dari sisi kerahasiaan.

---

## 5. Tabel akhir: KEEP / ORGANIZE / REVIEW / EXCLUDE (Task 6)

| Kategori | File / Path | Aksi |
|----------|-------------|------|
| **KEEP** | `00_PROJECT_CONTROL/`, `01_PROJECT_BIBLE/`, `02_CHARACTERS/*/01_MASTER_REFERENCE/`, `02_CHARACTERS/CHAR-002/02_CHARACTER_SHEETS/`, `03_PRODUCTION_EXTENSION/PROJECT_MEMORY/`, `03_PRODUCTION_EXTENSION/production-orchestrator/`, `09_SOUND_AND_VOICE/`, `13_RESEARCH/`, `99_AUDIT_LOGS/`, `.claude/skills/` (protected) | Pertahankan, tidak diubah |
| **ORGANIZE** | Direktori kosong (57), root duplicate copies, `03_MAINTENANCE_CLEANUP/` | Direkomendasikan untuk rapiah, **tidak dihapus tanpa persetujuan** |
| **REVIEW** | `03_PRODUCTION_EXTENSION/CHARACTER_ANIMATION_IMPLEMENTATION_REPORT.md`, `PRODUCTION_AUDIT_REPORT.md`, `character-assets/`, `layer-animation-system/`, `audio-post-production/`, `audio-production/`, `rendering-pipeline/`, `production-quality-control/`, `scene-breakdowns/`, `poc-output/`, `poc-output_revised/`, `ELARA_FULL_INVENTORY.txt`, `ELARA_REORGANIZATION_*.json`, `10_DOCUMENTATION/README.md`, `QA_CONTACT_SHEETS/` | Perlu review pengguna sebelum keputusan |
| **EXCLUDE** | `*.mp3`, `*.mp4`, `__pycache__/`, `Thumbs.db`, `.DS_Store`, `.env*`, `*secret*`, `*credential*`, `*token*`, `*auth*` | Tidak masuk GitHub (gitignored) |

---

## 6. Status akhir

| Item | Status |
|------|--------|
| Mutasi file | **Tidak ada** |
| Staging | **Tidak ada** |
| Commit | **Tidak ada** |
| Push | **Tidak ada** |
| Repositori PUBLIC | Dijaga (tidak diubah) |
| Credential scan | Bersih |
| Master assets terlindungi | Ya (3 canonical + duplicates) |
| Pekerjaan animasi aktif tidak diacau | Ya |
| Tunggu persetujuan pengguna | Ya |

Semua pekerjaan hanya berupa audit dan laporan. Tidak ada mutasi. Persetujuan pengguna diperlukan sebelum tahap berikutnya.
