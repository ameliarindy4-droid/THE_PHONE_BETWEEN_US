# Production Extension Package

Package ini menampung seluruh pengembangan tambahan untuk proyek THE PHONE BETWEEN US.

## Tujuan
- Mengembangkan kemampuan produksi tanpa mengubah skill lama.
- Menyediakan modul tambahan yang terintegrasi.
- Menjaga konsistensi produksi, aset, audio, animasi, rendering, dan quality control.

## Struktur Modul
1. production-orchestrator
2. layer-animation-system
3. audio-post-production
4. rendering-pipeline
5. production-quality-control

## Pembagian Peran

### Claude Web
Bertindak sebagai Producer dan Production Director.
Menentukan kebutuhan produksi, arahan kreatif, spesifikasi adegan, kontinuitas karakter, arahan audio, dan evaluasi hasil.

### Claude Code
Bertindak sebagai Technical Assistant dan Technical Pipeline Engineer.
Mengimplementasikan skrip, kode, compositing, sistem layer, FFmpeg, sinkronisasi audio, rendering, otomasi, dan pengujian teknis.

### GitHub
Menjadi Project Hub dan sumber utama dokumen, spesifikasi, antrean tugas, kode, aset, status produksi, dan laporan implementasi.

## Alur Kerja
1. Claude Web menyusun spesifikasi produksi dan brief teknis.
2. GitHub menyimpan spesifikasi yang telah disetujui.
3. Claude Code mengimplementasikan dan menguji tugas teknis.
4. GitHub menyimpan hasil implementasi dan laporan.
5. Claude Web mengevaluasi hasil dan menentukan langkah berikutnya.

## Prinsip Utama
Semua pengembangan dilakukan secara aditif. Skill lama tetap dipertahankan dan tidak boleh ditimpa atau dihapus tanpa persetujuan eksplisit pengguna.
