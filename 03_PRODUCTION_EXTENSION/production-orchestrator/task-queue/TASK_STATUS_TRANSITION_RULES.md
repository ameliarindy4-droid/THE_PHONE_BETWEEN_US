# TASK STATUS TRANSITION RULES

**Project:** THE PHONE BETWEEN US  
**Document Version:** 0.1.0  
**Status:** ACTIVE  
**Related Documents:** TASK_QUEUE_SPECIFICATION.md, TASK_DATA_CONTRACT.md

---

## 1. PURPOSE

Dokumen ini menetapkan aturan perpindahan status task dalam proyek THE PHONE BETWEEN US.

Setiap task harus mengikuti alur status yang konsisten agar Production Director dapat memantau progres dan Technical Pipeline Engineer dapat menjalankan pekerjaan sesuai prioritas.

## 2. OFFICIAL TASK STATUSES

| Status | Description |
|---|---|
| BACKLOG | Task telah dicatat, tetapi belum siap dikerjakan. |
| READY | Task memenuhi persyaratan untuk mulai dikerjakan. |
| IN_PROGRESS | Task sedang dikerjakan. |
| BLOCKED | Task terhenti karena hambatan atau dependensi. |
| REVIEW | Hasil implementasi menunggu evaluasi. |
| REVISION | Hasil memerlukan perbaikan berdasarkan evaluasi. |
| DONE | Task telah memenuhi seluruh kriteria penyelesaian. |
| CANCELLED | Task dibatalkan berdasarkan keputusan yang berwenang. |

## 3. ALLOWED STATUS TRANSITIONS

Perpindahan status yang diperbolehkan:

| Current Status | Allowed Next Status |
|---|---|
| BACKLOG | READY, CANCELLED |
| READY | IN_PROGRESS, BACKLOG, CANCELLED |
| IN_PROGRESS | BLOCKED, REVIEW, CANCELLED |
| BLOCKED | IN_PROGRESS, CANCELLED |
| REVIEW | DONE, REVISION, BLOCKED |
| REVISION | IN_PROGRESS, BLOCKED, CANCELLED |
| DONE | Tidak ada perpindahan |
| CANCELLED | Tidak ada perpindahan |

Perpindahan di luar daftar tersebut harus ditolak.

## 4. TRANSITION REQUIREMENTS

### 4.1 BACKLOG to READY

Task dapat masuk READY jika:

- Task ID telah terdaftar.
- Task memiliki tujuan yang jelas.
- Scope pekerjaan telah ditentukan.
- Input dan output telah diidentifikasi.
- Acceptance criteria telah tersedia.
- Dependensi wajib telah terpenuhi.

### 4.2 READY to IN_PROGRESS

Task dapat mulai dikerjakan jika:

- Task telah memperoleh penugasan.
- Input tersedia.
- Dependensi telah terpenuhi.
- Tidak ada konflik atau hambatan yang belum diselesaikan.

### 4.3 IN_PROGRESS to BLOCKED

Task harus masuk BLOCKED jika:

- Input penting tidak tersedia.
- Dependensi belum selesai.
- Terjadi kegagalan teknis yang menghentikan pekerjaan.
- Ditemukan masalah yang membutuhkan keputusan Production Director.

Alasan pemblokiran wajib dicatat.

### 4.4 IN_PROGRESS to REVIEW

Task dapat masuk REVIEW jika:

- Implementasi telah selesai.
- Output telah disimpan pada lokasi yang ditentukan.
- Hasil pengujian tersedia.
- Implementation report telah dibuat.
- Acceptance criteria telah diperiksa oleh pelaksana.

### 4.5 REVIEW to DONE

Task dapat masuk DONE setelah Production Director atau reviewer yang ditunjuk menyetujui hasil dan seluruh acceptance criteria terpenuhi.

### 4.6 REVIEW to REVISION

Task masuk REVISION jika hasil belum memenuhi persyaratan atau memerlukan perbaikan.

Catatan evaluasi dan daftar perbaikan wajib disertakan.

### 4.7 REVISION to IN_PROGRESS

Task dapat kembali dikerjakan setelah catatan revisi dipahami dan pekerjaan perbaikan siap dimulai.

## 5. STATUS CHANGE METADATA

Setiap perubahan status harus mencatat:

- Task ID.
- Previous status.
- New status.
- Timestamp.
- Changed by.
- Reason for transition.
- Related evidence or report, if applicable.

Riwayat status tidak boleh dihapus.

## 6. ROLE AND AUTHORITY

| Role | Responsibility |
|---|---|
| Claude Web / Production Director | Menetapkan prioritas, mengevaluasi hasil, dan menyetujui penyelesaian. |
| Claude Code / Technical Pipeline Engineer | Melaksanakan pekerjaan, melaporkan progres, dan mengajukan perubahan status teknis. |
| GitHub / Project Hub | Menyimpan task, status, bukti implementasi, dan riwayat perubahan. |

Claude Code tidak boleh menetapkan task menjadi DONE hanya berdasarkan keberhasilan eksekusi teknis tanpa evaluasi yang diwajibkan.

## 7. TERMINAL STATUSES

DONE dan CANCELLED merupakan status terminal.

Task dengan status terminal tidak boleh dibuka kembali atau diubah statusnya.

Jika pekerjaan baru diperlukan setelah task DONE atau CANCELLED, buat task baru dengan Task ID baru dan cantumkan hubungan dengan task sebelumnya.

## 8. INVALID TRANSITIONS

Sistem harus menolak:

- Perpindahan ke status yang tidak diizinkan.
- Perubahan status tanpa Task ID valid.
- Perubahan status tanpa identitas pelaksana.
- Perubahan status tanpa alasan yang diperlukan.
- Penghapusan riwayat perubahan status.
- Perubahan task terminal.

Setiap penolakan harus menghasilkan catatan error.

## 9. IMPLEMENTATION REQUIREMENTS

Implementasi teknis nantinya harus menyediakan:

1. Status validation.
2. Allowed transition validation.
3. Required metadata validation.
4. Transition history logging.
5. Terminal status protection.
6. Error reporting.
7. Task queue synchronization.

Dokumen ini menetapkan aturan. Otomatisasi validasi status belum dianggap tersedia sebelum kode diimplementasikan dan diuji.

## 10. CHANGE CONTROL

Perubahan terhadap status, aturan transisi, atau kewenangan harus mendapat persetujuan Production Director.

Setiap perubahan harus didokumentasikan dan memiliki versi yang jelas.

---

**Document Owner:** Production Orchestrator  
**Project Authority:** Claude Web / Production Director  
**Technical Implementation:** Claude Code  
**Status Source:** Task Queue
