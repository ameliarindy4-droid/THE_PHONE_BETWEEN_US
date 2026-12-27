# Versioning Policy

## 1. Purpose

Dokumen ini mengatur versi paket ekstensi dan seluruh modul tambahannya.

## 2. Version Format

Gunakan format:

MAJOR.MINOR.PATCH

Contoh: 0.1.0

- MAJOR: perubahan besar yang memengaruhi struktur atau kompatibilitas.
- MINOR: penambahan fitur atau modul baru.
- PATCH: perbaikan kecil tanpa mengubah fungsi utama.

## 3. Additive Development

- Pengembangan baru ditempatkan di paket ekstensi.
- Skill lama tidak ditimpa.
- Versi lama tetap dipertahankan.
- Perubahan harus memiliki catatan yang dapat ditelusuri.
- File yang sudah ada tidak boleh diganti secara otomatis.

## 4. Change Documentation

Setiap perubahan perlu mencatat:
- Tanggal perubahan.
- Versi sebelum dan sesudah perubahan.
- Nama modul.
- Deskripsi perubahan.
- Alasan perubahan.
- Dampak terhadap modul lain.
- Hasil pengujian.

## 5. Release Status

Gunakan status:
- INITIALIZED
- DEVELOPMENT
- TESTING
- APPROVED
- RELEASED
- DEPRECATED

Status DEPRECATED tidak berarti file boleh dihapus.

## 6. Approval

Perubahan yang memengaruhi struktur utama, identitas karakter, spesifikasi kreatif, atau aset yang telah disetujui membutuhkan persetujuan Project Owner.
