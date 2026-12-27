# TASK VALIDATION RULES

**Project:** THE PHONE BETWEEN US  
**Document Version:** 0.1.0  
**Status:** ACTIVE  
**Related Documents:** TASK_DATA_CONTRACT.md, TASK_QUEUE_SPECIFICATION.md, TASK_ID_REGISTRATION_RULES.md, TASK_STATUS_TRANSITION_RULES.md

---

## 1. PURPOSE

Dokumen ini menetapkan standar validasi task dalam proyek THE PHONE BETWEEN US.

Validasi memastikan setiap task memiliki identitas, deskripsi, penanggung jawab, input, output, dependensi, dan kriteria penyelesaian yang jelas.

## 2. VALIDATION STAGES

Setiap task harus melewati empat tahap validasi:

| Stage | Validation | Purpose |
|---|---|---|
| V1 | Registration Validation | Memastikan identitas dan metadata task valid. |
| V2 | Readiness Validation | Memastikan task siap dikerjakan. |
| V3 | Submission Validation | Memastikan hasil implementasi siap direview. |
| V4 | Completion Validation | Memastikan seluruh kriteria penyelesaian terpenuhi. |

## 3. V1: REGISTRATION VALIDATION

Sebelum task dicatat dalam registry, periksa:

- Task ID mengikuti format resmi.
- Task ID belum pernah digunakan.
- Kode modul terdaftar.
- Kode scene valid.
- Task title tersedia.
- Task description tersedia.
- Task memiliki tujuan yang jelas.
- Task type telah ditentukan.
- Priority telah ditentukan.
- Created date tercatat.

Jika pemeriksaan gagal, task tidak boleh diregistrasikan.

## 4. V2: READINESS VALIDATION

Sebelum task berpindah dari BACKLOG ke READY, periksa:

- Objective jelas dan terukur.
- Scope pekerjaan telah ditentukan.
- Input tersedia atau memiliki sumber yang jelas.
- Output yang diharapkan telah ditentukan.
- Acceptance criteria tersedia.
- Dependencies telah diidentifikasi.
- Dependencies wajib telah terpenuhi.
- Responsible role telah ditentukan.
- Tidak ada konflik dengan keputusan proyek yang telah disetujui.

Task yang belum memenuhi persyaratan tetap berada di BACKLOG.

## 5. V3: SUBMISSION VALIDATION

Sebelum task berpindah dari IN_PROGRESS ke REVIEW, periksa:

- Implementasi sesuai task description.
- Output tersedia pada lokasi yang ditentukan.
- File output dapat dibuka atau diakses.
- Tidak ada file lama yang tertimpa tanpa persetujuan.
- Test results tersedia.
- Implementation report tersedia.
- Known issues telah dicatat.
- Acceptance criteria telah diperiksa oleh pelaksana.

Task yang gagal memenuhi persyaratan tidak boleh diajukan untuk REVIEW.

## 6. V4: COMPLETION VALIDATION

Sebelum task dinyatakan DONE, reviewer harus memastikan:

- Seluruh acceptance criteria terpenuhi.
- Output sesuai production specification.
- Tidak ada critical error yang belum diselesaikan.
- Hasil pengujian dapat diverifikasi.
- File dan dokumentasi pendukung tersedia.
- Character continuity terjaga jika task melibatkan karakter.
- Audio dan visual synchronization diperiksa jika relevan.
- QC report tersedia jika diwajibkan.
- Production Director atau reviewer yang ditunjuk memberikan persetujuan.

## 7. VALIDATION RESULT

Setiap validasi harus menghasilkan salah satu status berikut:

| Result | Meaning |
|---|---|
| PASS | Seluruh persyaratan wajib terpenuhi. |
| FAIL | Terdapat persyaratan wajib yang tidak terpenuhi. |
| NEEDS_REVIEW | Membutuhkan keputusan atau pemeriksaan manusia. |
| NOT_APPLICABLE | Pemeriksaan tidak relevan dengan jenis task. |

NOT_APPLICABLE harus disertai alasan.

## 8. SEVERITY LEVEL

Temuan validasi dibagi menjadi:

| Severity | Description | Required Action |
|---|---|---|
| CRITICAL | Risiko kehilangan data, kerusakan aset, atau pelanggaran aturan proyek. | Hentikan proses dan eskalasi. |
| HIGH | Kegagalan yang menghambat hasil utama task. | Perbaiki sebelum melanjutkan. |
| MEDIUM | Ketidaksesuaian yang memengaruhi kualitas atau konsistensi. | Perbaiki sesuai arahan reviewer. |
| LOW | Masalah minor yang tidak menghambat fungsi utama. | Catat dan tindak lanjuti. |

## 9. VALIDATION REPORT

Setiap validasi harus mencatat:

- Task ID.
- Validation stage.
- Validation result.
- Validator.
- Timestamp.
- Passed checks.
- Failed checks.
- Severity.
- Corrective action.
- Evidence location.

Riwayat validasi harus dipertahankan untuk kebutuhan audit.

## 10. ROLE AND AUTHORITY

| Role | Responsibility |
|---|---|
| Claude Web / Production Director | Menentukan standar produksi dan mengevaluasi kesesuaian hasil. |
| Claude Code / Technical Pipeline Engineer | Menjalankan validasi teknis dan menyediakan bukti implementasi. |
| GitHub / Project Hub | Menyimpan task, validation report, dan bukti hasil. |

Validasi teknis oleh Claude Code tidak menggantikan persetujuan Production Director pada tahap yang memerlukan evaluasi produksi.

## 11. FAILURE HANDLING

Jika validasi menghasilkan FAIL:

1. Catat seluruh temuan.
2. Tentukan severity.
3. Identifikasi penyebab kegagalan.
4. Tentukan corrective action.
5. Perbarui task sesuai aturan status.
6. Jalankan validasi ulang.
7. Simpan hasil validasi sebelumnya.

Temuan CRITICAL harus segera dieskalasikan dan tidak boleh diabaikan.

## 12. IMPLEMENTATION REQUIREMENTS

Implementasi teknis harus mendukung:

1. Required field validation.
2. Task ID validation.
3. Module and scene validation.
4. Dependency validation.
5. Acceptance criteria validation.
6. Output existence checks.
7. Status transition validation.
8. Validation report generation.
9. Audit history preservation.
10. Error and severity reporting.

Dokumen ini menetapkan aturan validasi. Otomatisasi belum dianggap tersedia sebelum implementasi dan pengujian selesai.

## 13. CHANGE CONTROL

Perubahan terhadap standar validasi memerlukan persetujuan Production Director.

Setiap perubahan harus didokumentasikan dan memiliki versi yang jelas.

---

**Document Owner:** Production Orchestrator  
**Project Authority:** Claude Web / Production Director  
**Technical Implementation:** Claude Code  
**Validation Record:** Task Validation Report
