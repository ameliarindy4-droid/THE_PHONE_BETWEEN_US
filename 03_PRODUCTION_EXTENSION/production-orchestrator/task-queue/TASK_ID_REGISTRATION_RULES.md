# TASK ID REGISTRATION RULES

**Project:** THE PHONE BETWEEN US  
**Document Version:** 0.1.0  
**Status:** ACTIVE  
**Related Registry:** TASK_ID_REGISTRY.json

---

## 1. PURPOSE

Dokumen ini menetapkan aturan pemberian, pencatatan, dan penggunaan Task ID dalam proyek THE PHONE BETWEEN US.

Setiap task wajib memiliki identitas unik agar proses produksi, koordinasi modul, pelacakan pekerjaan, dan audit dapat berjalan secara konsisten.

## 2. OFFICIAL TASK ID FORMAT

Format resmi:

`TPBU-[MODULE]-[SCENE]-[SEQUENCE]`

Contoh:

`TPBU-ORC-SC01-001`

Komponen ID:

| Komponen | Keterangan |
|---|---|
| TPBU | Identitas proyek |
| MODULE | Kode modul yang menangani task |
| SCENE | Kode scene atau GEN untuk task umum |
| SEQUENCE | Nomor urut tiga digit |

## 3. MODULE CODE

Gunakan kode modul yang telah ditetapkan dalam TASK_ID_REGISTRY.json.

| Code | Module |
|---|---|
| ORC | production-orchestrator |
| LAS | layer-animation-system |
| AUD | audio-post-production |
| REN | rendering-pipeline |
| QC | production-quality-control |

Kode modul tidak boleh diganti atau dibuat sendiri tanpa pembaruan resmi pada registry.

## 4. SCENE CODE

Kode scene mengikuti struktur berikut:

| Code | Meaning |
|---|---|
| SC01 | Scene 1 |
| SC02 | Scene 2 |
| SC03 | Scene 3 |
| SC04 | Scene 4 |
| SC05 | Scene 5 |
| SC06 | Scene 6 |
| SC07 | Scene 7 |
| GEN | General task, tidak terikat pada satu scene |

Untuk task yang berkaitan dengan scene tertentu, gunakan kode scene yang sesuai.

Untuk task lintas-scene atau administratif, gunakan GEN.

Penambahan kode scene baru harus mengikuti struktur storyboard resmi.

## 5. SEQUENCE RULES

1. Gunakan tiga digit untuk nomor urut.
2. Nomor awal adalah 001.
3. Setiap nomor harus unik dalam seluruh proyek.
4. Nomor yang sudah digunakan tidak boleh digunakan kembali.
5. Task yang dibatalkan tetap mempertahankan ID.
6. Task yang selesai tetap mempertahankan ID.
7. Perubahan status tidak mengubah ID.
8. Revisi task yang sama tetap menggunakan ID yang sama.
9. Task baru yang memiliki tujuan dan keluaran berbeda harus memperoleh ID baru.

Contoh nomor urut:

- 001
- 002
- 003
- 004

## 6. REGISTRATION PROCEDURE

Sebelum membuat task baru:

1. Periksa TASK_ID_REGISTRY.json.
2. Pastikan kombinasi ID belum pernah digunakan.
3. Tentukan kode modul yang bertanggung jawab.
4. Tentukan kode scene atau GEN.
5. Tentukan nomor urut berikutnya yang belum pernah digunakan.
6. Buat Task ID sesuai format resmi.
7. Catat task ke registered_tasks dalam registry.
8. Simpan file task pada folder status yang sesuai.
9. Pastikan metadata task menggunakan ID yang sama.

Task tidak dianggap terdaftar sebelum pencatatannya berhasil diverifikasi.

## 7. UNIQUENESS AND DUPLICATE PREVENTION

Registry merupakan sumber utama identitas task.

Sebelum registrasi, sistem wajib memeriksa:

- Apakah Task ID sudah pernah digunakan.
- Apakah format ID sesuai.
- Apakah kode modul terdaftar.
- Apakah kode scene valid.
- Apakah nomor urut sesuai ketentuan.
- Apakah Task ID sudah tercatat pada task lain.

Jika ditemukan duplikasi, registrasi harus dihentikan sampai konflik diselesaikan.

## 8. TASK LIFECYCLE

Task ID tidak berubah ketika status task berpindah.

Status yang digunakan:

- BACKLOG
- READY
- IN_PROGRESS
- BLOCKED
- REVIEW
- REVISION
- DONE
- CANCELLED

Perubahan status harus mengikuti aturan pada TASK_QUEUE_SPECIFICATION.md.

## 9. EXAMPLES

Contoh format yang benar:

| Task ID | Description |
|---|---|
| TPBU-ORC-GEN-001 | General production coordination |
| TPBU-LAS-SC01-002 | Scene 1 layer animation |
| TPBU-AUD-SC02-003 | Scene 2 audio post-production |
| TPBU-REN-SC03-004 | Scene 3 rendering |
| TPBU-QC-SC04-005 | Scene 4 quality control |

Contoh di atas hanya ilustrasi format. Nomor tersebut belum dianggap sebagai task yang terdaftar.

## 10. INVALID ID CONDITIONS

Task ID tidak valid apabila:

- Tidak mengikuti format resmi.
- Menggunakan kode modul yang tidak terdaftar.
- Menggunakan kode scene yang tidak dikenal.
- Tidak menggunakan tiga digit pada sequence.
- Menggunakan nomor yang pernah dipakai.
- Tidak tercatat dalam registry setelah proses registrasi.

## 11. CHANGE CONTROL

Perubahan terhadap format ID, kode modul, kode scene, atau kebijakan sequence memerlukan persetujuan Production Director.

Setiap perubahan harus:

1. Didokumentasikan.
2. Memiliki versi dokumen yang jelas.
3. Memperbarui registry jika diperlukan.
4. Mempertahankan seluruh riwayat ID sebelumnya.
5. Tidak menghapus atau mengganti ID task lama.

## 12. IMPLEMENTATION STATUS

Dokumen ini menetapkan aturan registrasi.

Otomatisasi pembuatan ID, validasi duplikasi, dan sinkronisasi registry belum dianggap tersedia sampai implementasi teknis dan pengujiannya selesai.

---

**Document Owner:** Production Orchestrator  
**Project Authority:** Claude Web / Production Director  
**Technical Implementation:** Claude Code  
**Registry Source of Truth:** TASK_ID_REGISTRY.json
