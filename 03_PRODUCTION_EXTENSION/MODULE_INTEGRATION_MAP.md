# Module Integration Map

## Overview

Kelima modul bekerja sebagai satu sistem pendukung produksi. Setiap modul memiliki tanggung jawab yang berbeda.

## 1. Production Orchestrator
Fungsi:
- Mengatur urutan kerja produksi.
- Menerjemahkan arahan produksi menjadi tugas.
- Menghubungkan kebutuhan kreatif dengan implementasi teknis.
- Melacak status dan dependensi tugas.

Input:
- Production brief.
- Scene specification.
- Asset requirements.

Output:
- Task breakdown.
- Production workflow.
- Task status.

## 2. Layer Animation System
Fungsi:
- Mengatur struktur layer visual.
- Mendukung pemisahan foreground, character, background, dan effects.
- Menyiapkan kebutuhan compositing dan pergerakan.
- Menjaga konsistensi aset antarlayer.

Input:
- Character assets.
- Background assets.
- Storyboard dan animation specification.

Output:
- Layer structure.
- Animation-ready assets.
- Compositing requirements.

## 3. Audio Post Production
Fungsi:
- Mengelola dialog, voice-over, ambience, dan sound effects.
- Menyusun kebutuhan sinkronisasi audio.
- Memeriksa kualitas dan konsistensi audio.
- Mendukung audio mixing dan mastering.

Input:
- Voice recordings.
- Dialogue scripts.
- Audio direction.

Output:
- Audio edit specification.
- Synchronization data.
- Audio quality report.

## 4. Rendering Pipeline
Fungsi:
- Mengatur proses rendering.
- Menentukan kebutuhan format dan parameter output.
- Mengintegrasikan hasil animasi, visual, dan audio.
- Mendukung proses encoding dan export.

Input:
- Composited scenes.
- Animation outputs.
- Final audio assets.

Output:
- Rendered scenes.
- Final video output.
- Render logs.

## 5. Production Quality Control
Fungsi:
- Memeriksa kontinuitas karakter.
- Memeriksa kesesuaian adegan dengan spesifikasi.
- Memeriksa sinkronisasi audio dan visual.
- Memeriksa kualitas render dan integritas file.
- Mendokumentasikan temuan dan revisi.

Input:
- Production specifications.
- Animation outputs.
- Audio outputs.
- Render outputs.

Output:
- QC checklist.
- Issue report.
- Approval status.
- Revision requirements.

## Integration Workflow

1. Production Orchestrator menerima dan membagi kebutuhan produksi.
2. Layer Animation System menyiapkan kebutuhan visual dan animasi.
3. Audio Post Production menyiapkan dan memproses kebutuhan audio.
4. Rendering Pipeline menggabungkan dan menghasilkan output.
5. Production Quality Control memeriksa hasil.
6. Temuan QC dikembalikan ke modul terkait untuk revisi.
7. Claude Web mengevaluasi hasil akhir.

## Integration Principles

- Setiap modul harus memiliki tanggung jawab yang jelas.
- Tidak boleh ada perubahan pada legacy skills secara otomatis.
- Perubahan spesifikasi harus memiliki catatan versi.
- Output modul harus dapat ditelusuri.
- Kegagalan satu modul harus dilaporkan, bukan disembunyikan.
