# TASK QUEUE SPECIFICATION
Version: 0.1.0
Status: DESIGN SPECIFICATION
Project: THE PHONE BETWEEN US

## 1. PURPOSE

Task Queue mengatur distribusi pekerjaan antara Claude Web sebagai Production Director dan Claude Code sebagai Technical Pipeline Engineer.

Task Queue menjadi catatan terstruktur untuk setiap pekerjaan produksi.

Dokumen ini merupakan spesifikasi desain. Sistem antrean otomatis belum diimplementasikan.

## 2. CORE PRINCIPLES

1. Setiap tugas memiliki Task ID yang unik.
2. Setiap tugas memiliki satu tujuan utama yang jelas.
3. Setiap tugas mencantumkan sumber input dan hasil yang diharapkan.
4. Setiap tugas memiliki prioritas dan status.
5. Tugas yang memiliki dependensi tidak boleh dikerjakan sebelum dependensinya terpenuhi.
6. Claude Code tidak boleh mengubah aset atau dokumen yang dilindungi tanpa izin.
7. Hasil implementasi harus disertai laporan dan bukti verifikasi.
8. Claude Web mengevaluasi hasil sebelum menentukan langkah produksi berikutnya.

## 3. TASK IDENTIFICATION

Format Task ID:

TPBU-TASK-YYYYMMDD-XXX

Contoh:

TPBU-TASK-20261226-001

Task ID tidak boleh digunakan kembali.

## 4. TASK PRIORITY

- CRITICAL: Menghambat produksi atau menyebabkan risiko serius.
- HIGH: Harus diselesaikan sebelum pekerjaan terkait dilanjutkan.
- MEDIUM: Pekerjaan penting dalam alur produksi normal.
- LOW: Penyempurnaan yang tidak menghambat produksi.

## 5. TASK STATUS

- BACKLOG: Tugas tercatat tetapi belum siap dikerjakan.
- READY: Tugas sudah memiliki instruksi dan seluruh input tersedia.
- IN_PROGRESS: Tugas sedang dikerjakan.
- BLOCKED: Tugas terhambat oleh dependensi atau masalah teknis.
- REVIEW: Implementasi selesai dan menunggu evaluasi Claude Web.
- REVISION: Hasil membutuhkan perbaikan.
- DONE: Hasil telah diterima dan diverifikasi.
- CANCELLED: Tugas dihentikan melalui keputusan yang tercatat.

Status harus mengikuti alur yang valid. Status DONE memerlukan bukti penyelesaian dan persetujuan evaluasi.

## 6. STANDARD TASK TEMPLATE

Setiap tugas wajib menggunakan struktur berikut:

- Task ID:
- Title:
- Objective:
- Created Date:
- Created By:
- Assigned To:
- Priority:
- Status:
- Dependencies:
- Input Files:
- Protected Files:
- Instructions:
- Expected Output:
- Acceptance Criteria:
- Validation Method:
- Risk Level:
- Approval Requirements:
- Implementation Notes:
- Result Location:
- Completion Report:
- Review Decision:

## 7. TASK OWNERSHIP

### Claude Web
- Menentukan kebutuhan produksi.
- Menyusun instruksi dan acceptance criteria.
- Menentukan prioritas berdasarkan kebutuhan produksi.
- Mengevaluasi hasil implementasi.
- Menyetujui atau meminta revisi.

### Claude Code
- Membaca spesifikasi tugas.
- Memeriksa dependensi dan input.
- Mengimplementasikan instruksi teknis.
- Menjalankan pengujian.
- Melaporkan hasil dan kendala.

### GitHub
- Menyimpan spesifikasi dan catatan tugas.
- Menjadi sumber informasi bersama.
- Menyimpan hasil implementasi dan laporan.
- Menyediakan riwayat perubahan.

## 8. DEPENDENCY MANAGEMENT

Setiap dependensi harus merujuk pada Task ID yang valid.

Aturan:
1. Tugas tidak boleh berstatus READY jika dependensi wajib belum selesai.
2. Tugas yang terhambat harus berstatus BLOCKED.
3. Dependensi yang tidak valid harus dilaporkan.
4. Circular dependency harus ditolak.
5. Perubahan dependensi harus dicatat.

## 9. COMPLETION REQUIREMENTS

Tugas hanya dapat diajukan ke REVIEW jika:

- Seluruh instruksi telah ditangani.
- Output tersedia di lokasi yang ditentukan.
- Acceptance criteria telah diperiksa.
- Pengujian yang relevan telah dijalankan.
- Tidak ada perubahan tidak sah pada file yang dilindungi.
- Implementation report tersedia.

Claude Web menentukan apakah hasil diterima, direvisi, atau ditolak.

## 10. SAFETY RULES

- Dilarang menghapus file lama tanpa persetujuan.
- Dilarang menimpa file tanpa pemeriksaan dan persetujuan.
- Dilarang mengubah tiga legacy skills.
- Penambahan modul harus berada di package extension.
- Git commit dan push memerlukan otorisasi eksplisit.
- Jika instruksi tidak jelas, Claude Code harus berhenti dan meminta klarifikasi.
- Jika terjadi kegagalan, file sumber harus tetap dipertahankan.

## 11. IMPLEMENTATION STATUS

Current status: SPECIFICATION ONLY.

Belum tersedia:
- Automated task parser.
- Task queue database.
- Automatic task assignment.
- Automatic status synchronization.
- GitHub API integration.
- Automated completion reporting.

Implementasi teknis dilakukan pada tahap berikutnya setelah spesifikasi disetujui.

## 12. CHANGE CONTROL

Setiap perubahan spesifikasi harus:
- Memiliki alasan yang jelas.
- Menggunakan versioning.
- Memiliki catatan perubahan.
- Mempertahankan versi terdahulu.
- Tidak mengubah legacy skills.

End of Specification.
