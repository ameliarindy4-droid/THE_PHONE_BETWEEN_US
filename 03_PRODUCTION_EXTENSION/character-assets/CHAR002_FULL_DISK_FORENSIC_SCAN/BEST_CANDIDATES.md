# BEST CANDIDATES — CHAR-002 ELARA VALENCIA

## Ranked by Technical Quality (Read-Only Forensic Assessment)

### Rank 1: V4 Edge Refinement Candidate (Technically Best Alpha)
- **Path:** `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/05_WORKING/01_V4_EDGE_REFINEMENT/CHAR-002_ELARA_EDGE_REFINEMENT_V4_CANDIDATE.png`
- **Size:** 141×352 RGBA
- **White speckles:** 29 (lowest among RGBA candidates)
- **Gray halo:** 1,776 px
- **Reason:** Lowest white contamination, has alpha, edge-refined
- **Deficiency:** Too narrow (141px), gray halo present, visual QC never performed
- **Verdict:** TECHNICALLY BEST but NOT production-ready

### Rank 2: Downloaded See-through PSD Output (Highest Resolution)
- **Path:** `C:\Users\lenip\Downloads\seethrough_output.psd`
- **Size:** 768×768 (PIL reads as RGBA, 1 layer composite)
- **Reason:** Meets 768px minimum for See-through HF demo; PSD format
- **Deficiency:** psd-tools not installed; layer extraction not verified; visual QC not performed
- **Verdict:** POTENTIALLY BEST but UNVERIFIED — needs psd-tools and layer validation

### Rank 3: Downloaded Front Pose Crop (Largest Isolated Front View)
- **Path:** `C:\Users\lenip\Downloads\CHAR-002_Elara_front_pose_crop.png`
- **Size:** 396×1128 RGBA
- **White speckles:** 240
- **Gray halo:** 10,984
- **Reason:** Largest isolated front view found (396px wide); has alpha; full body visible (estimated)
- **Deficiency:** Gray halo 10,984 (6x V4), white speckles 240; visual QC not performed
- **Verdict:** LARGEST but CONTAMINATED — could be useful as See-through test input

### Rank 4: V7 Front Candidate
- **Path:** `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/03_V7/FRONT_AUTO/CHAR-002_ELARA_V7_FRONT_CANDIDATE.png`
- **Size:** 109×368 RGBA
- **White speckles:** 22
- **Gray halo:** 1,773
- **Reason:** Good alpha, low contamination, front pose specific
- **Deficiency:** Very narrow (109px); visual QC never performed
- **Verdict:** GOOD QUALITY but TOO SMALL

### Rank 5: V8 Upscaled (REJECTED for Production)
- **Path:** `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/04_V8/CHAR-002_ELARA_V8_2048PX.png`
- **Size:** 607×2048 RGBA
- **Gray halo:** 54,260 (worst)
- **Reason:** Largest dimensions but upscale amplified artifacts
- **Deficiency:** detail_reconstruction: false; gray halo 54,260 (30x V4)
- **Verdict:** REJECTED — upscaling adds no detail, only artifacts

### Rank 6: V10 FRONT (REJECTED — No Alpha)
- **Path:** `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_01_FRONT.png`
- **Size:** 130×380 RGB (NO ALPHA)
- **Reason:** None — no alpha channel makes it unusable for compositing
- **Verdict:** REJECTED — RGB only, no transparency

## Conclusion

No candidate is production-ready. The best technical candidate (V4) is too narrow and contaminated.
The See-through PSD (768×768) is the most promising for layer extraction but requires
psd-tools installation and visual QC verification.

**Recommendation:** Proceed with manual isolation from master reference (1254×1254)
to obtain a clean, full-body front pose at adequate resolution.
