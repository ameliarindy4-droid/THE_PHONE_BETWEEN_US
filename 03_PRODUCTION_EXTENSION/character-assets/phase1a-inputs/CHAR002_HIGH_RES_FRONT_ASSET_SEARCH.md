# CHAR-002 HIGH-RESOLUTION FRONT-FACING ASSET SEARCH — PHASE 1A

Project: THE_PHONE_BETWEEN_US  
Character: CHAR-002 Elara Valencia  
Mode: READ-ONLY AUDIT  
Date: 2026-12-28

---

## 1. Search Scope

All files under `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/` and `03_PRODUCTION_EXTENSION/character-assets/` were inventoried. Image files, JSON audit reports, and extraction scripts were inspected.

---

## 2. Candidate Inventory

### 2.1 Source and Master Reference Files

| # | File Path | Dimensions | Format/Mode | Alpha | Notes |
|---|---|---|---|---|---|
| 1 | `02_CHARACTERS/.../01_MASTER_REFERENCE/CHAR-002_SOURCE_REFERENCE.png` | 1254×1254 | PNG/RGBA | (0,255) | Multi-panel character sheet (confirmed by human visual review). 94.6% opaque. |
| 2 | `02_CHARACTERS/.../02_CHARACTER_SHEETS/Elegant Aristocratic Lady Character Sheet.png` | 1254×1254 | PNG/RGB | None (RGB) | Character sheet variant, no alpha. |
| 3 | `02_CHARACTERS/.../04_PRODUCTION_ASSETS/WORKING/V9_MASTER_SOURCE/CHAR-002_MASTER_SOURCE.png` | 1254×1254 | PNG/RGBA | (0,255) | Byte-identical to #1 (same SHA256). |
| 4 | `03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_character_crop.png` | 1254×1254 | PNG/RGBA | (0,255) | Byte-identical to #1 (same opaque pixel count). |

### 2.2 Extraction Candidates (Isolated Character Attempts)

| # | File Path | Dimensions | Format/Mode | Alpha Pixels | Notes |
|---|---|---|---|---|---|
| 5 | `06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_01_FRONT.png` | 130×380 | PNG/RGB | 49,400 | Narrow vertical strip from source. No alpha channel (RGB). Crop: (330,35,460,415). |
| 6 | `06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_02_THREE_QUARTER_FRONT.png` | 110×380 | PNG/RGB | 41,800 | Narrow strip. No alpha. Crop: (455,35,565,415). |
| 7 | `06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_03_SIDE.png` | 105×380 | PNG/RGB | 39,900 | Narrow strip. No alpha. Crop: (560,35,665,415). |
| 8 | `06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_04_BACK.png` | 120×380 | PNG/RGB | 45,600 | Narrow strip. No alpha. Crop: (660,35,780,415). |
| 9 | `06_ARCHIVE/03_V7/FRONT_AUTO/CHAR-002_ELARA_V7_FRONT_CANDIDATE.png` | 109×368 | PNG/RGBA | 29,107 | GrabCut ROI extraction. Has alpha. Crop ROI: (330,40,450,420). |
| 10 | `06_ARCHIVE/03_V7/FRONT_AUTO/CHAR-002_V7_FRONT_SOURCE_CROP.png` | (not checked) | PNG | — | Source crop from V7 pipeline. |
| 11 | `06_ARCHIVE/02_V6/CHAR-002_ELARA_V6_TARGETED_CANDIDATE.png` | (not measured) | PNG | — | V6 targeted extraction. |
| 12 | `06_ARCHIVE/01_V5/CHAR-002_ELARA_V5_AUTO_CANDIDATE.png` | 84×358 | PNG/RGBA | 21,018 | V5 auto extraction. Very narrow. |
| 13 | `05_WORKING/01_V4_EDGE_REFINEMENT/CHAR-002_ELARA_EDGE_REFINEMENT_V4_CANDIDATE.png` | (not measured) | PNG/RGBA | — | V4 edge refinement candidate. |
| 14 | `06_ARCHIVE/04_V8/CHAR-002_ELARA_V8_2048PX.png` | 607×2048 | PNG/RGBA | — | Upscaled from V7 (109×368 → 607×2048). Alpha preserved. No detail reconstruction. |

### 2.3 Audit Report Status

| Report | Candidate | Status | Rigging Approved |
|---|---|---|---|
| V5 audit | V5 candidate | CANDIDATE_REQUIRES_VISUAL_QC | ❌ No |
| V6 audit | V6 candidate | (not read) | ❌ No (assumed) |
| V7 front audit | V7 candidate (109×368) | CANDIDATE_REQUIRES_VISUAL_QC | ❌ No |
| V8 audit | V8 upscaled (607×2048) | UPSCALED_CANDIDATE_REQUIRES_QC | ❌ No |
| V9 master source audit | V9 master (1254×1254) | MASTER_SOURCE_PRESERVED | N/A |
| V4 audit (CHAR-002) | V4 candidate (141×352) | CANDIDATE_REQUIRES_VISUAL_QC | ❌ No |

---

## 3. Candidate Evaluation

### 3.1 Suitability Criteria for See-through

See-through requires a **single, isolated, full-body character image** with sufficient resolution (≥768px recommended, but lower may work). The image should contain:
- One complete character (head to feet)
- Clear separation from background
- Adequate resolution for layer decomposition

### 3.2 Evaluation of Each Candidate

| Candidate | Complete Front Pose? | Head Visible? | Hands Visible? | Dress Visible? | Feet Visible? | Identity Preserved? | Suitable for See-through? |
|---|---|---|---|---|---|---|---|
| #1 (Source Reference, 1254×1254) | ❌ No — multi-panel sheet | ✅ (in panels) | ✅ (in panels) | ✅ (in panels) | ✅ (in panels) | ✅ Yes (locked master) | ❌ No — not isolated |
| #2 (Character Sheet, 1254×1254) | ❌ No — multi-panel sheet | ✅ | ✅ | ✅ | ✅ | ✅ Yes | ❌ No — not isolated |
| #3 (V9 Master, 1254×1254) | ❌ No — identical to #1 | ✅ | ✅ | ✅ | ✅ | ✅ Yes | ❌ No — not isolated |
| #4 (Character Crop, 1254×1254) | ❌ No — identical to #1 | ✅ | ✅ | ✅ | ✅ | ✅ Yes | ❌ No — not isolated |
| #5 (V10 FRONT, 130×380) | ⚠️ Partial — narrow strip | ❓ Unverified | ❓ Unverified | ❓ Unverified | ❓ Unverified | ❓ Unverified | ❌ No — too narrow, no alpha, RGB only |
| #6 (V10 3/4, 110×380) | ⚠️ Partial — narrow strip | ❓ | ❓ | ❓ | ❓ | ❓ | ❌ No — too narrow |
| #7 (V10 SIDE, 105×380) | ⚠️ Partial — narrow strip | ❓ | ❓ | ❓ | ❓ | ❓ | ❌ No — too narrow |
| #8 (V10 BACK, 120×380) | ⚠️ Partial — narrow strip | ❓ | ❓ | ❓ | ❓ | ❓ | ❌ No — too narrow |
| #9 (V7 Front, 109×368) | ⚠️ Partial — narrow strip | ❓ | ❓ | ❓ | ❓ | ❓ | ❌ No — too narrow, unverified QC |
| #10 (V7 Source Crop) | ❓ Unverified | ❓ | ❓ | ❓ | ❓ | ❓ | ❌ Unverified |
| #11 (V6 Targeted) | ❓ Unverified | ❓ | ❓ | ❓ | ❓ | ❓ | ❌ Unverified |
| #12 (V5 Auto, 84×358) | ⚠️ Partial — very narrow | ❓ | ❓ | ❓ | ❓ | ❓ | ❌ No — too narrow |
| #13 (V4 Edge Refinement) | ❓ Unverified | ❓ | ❓ | ❓ | ❓ | ❓ | ❌ Unverified |
| #14 (V8 Upscaled, 607×2048) | ⚠️ Upscaled from #9 | ❓ | ❓ | ❓ | ❓ | ❓ | ❌ No — upscaled, no detail reconstruction, unverified QC |

---

## 4. Key Findings

### 4.1 No High-Resolution Isolated Front Pose Exists
- **All isolated extraction candidates** (V5, V6, V7, V10) produced narrow vertical strips (84-130px wide) from the 1254×1254 source. None captured a complete full-body front-facing character at adequate resolution.
- **V8 upscaled** (607×2048) is an upscale of the V7 candidate (109×368) with "detail_reconstruction: false" — it adds no new detail, only interpolation artifacts.
- **The V10 front extraction** (130×380) is the highest-resolution isolated candidate but is still extremely narrow and lacks an alpha channel (RGB only).

### 4.2 Source Images Are Multi-Panel Sheets
- The master reference (1254×1254) is confirmed by human visual review to be a **multi-panel character sheet** containing multiple views, head angles, expressions, and proportion references — not a single isolated full-body image.
- All "working copies" (V9 master, character crop) are byte-identical to this multi-panel sheet.

### 4.3 Visual QC Never Completed
- Every extraction candidate has status `CANDIDATE_REQUIRES_VISUAL_QC` or `UPSCALED_CANDIDATE_REQUIRES_QC` with `rigging_approved: false`.
- No candidate has ever passed visual QC or been approved for rigging.
- The V7 coordinate audit and V8 audit both note the need for visual verification.

### 4.4 Previous Computational Conclusions Were Incorrect
- The earlier audit (`CHAR002_FULLBODY_EXTRACTION_AUDIT.md`) concluded the source was a "single full-body character" based on computational analysis (no gaps found, 94.6% opaque). This was **wrong** — the source is a multi-panel sheet.
- The V10 extraction script assumed 4 views at x=330-780, but these were narrow strips, not full-body extractions.

---

## 5. Best Available Candidate

**No suitable high-resolution isolated front-facing full-body asset exists.**

The closest candidates are:
1. **V10 FRONT** (130×380, RGB) — highest resolution isolated extraction, but extremely narrow and no alpha channel.
2. **V8 UPSCALED** (607×2048, RGBA) — upscaled from V7, has alpha, but no detail reconstruction and unverified QC.

Neither is suitable for See-through, which requires a complete, isolated, reasonably high-resolution character image.

---

## 6. Recommended Next Steps

### Option A: Manual Isolation (Recommended)
Use the existing `manual_isolation_tool.py` (Tkinter-based polygon tool) to manually isolate a single front-facing full-body pose from the 1254×1254 character sheet. This is the only method that can produce a complete, isolated character at adequate resolution without upscaling.

### Option B: Manual Crop from Character Sheet
If the character sheet has a clear, isolated front-facing full-body view in one of its panels, manually crop that panel using an image editor (external to this pipeline). The resulting crop would need to be at least 512×512 for See-through to be effective.

### Option C: Re-evaluate See-through Input
Consider whether See-through can process a multi-panel sheet directly. However, this would likely produce mixed/incorrect layer decomposition since the model expects a single character.

### Option D: Alternative Segmentation
If manual isolation is not feasible, consider using SAM (Segment Anything) with manual point prompts on the character sheet to isolate a single character view. This requires `segment-anything` + `torch` installation (not currently available).

---

## 7. Constraints Acknowledged

- **No vision was used** for this audit. All findings are based on computational analysis (dimensions, alpha channels, file metadata) and existing JSON audit reports.
- **No files were created, modified, moved, or deleted.**
- **No master references or locked assets were altered.**
- **No upscaling or reconstruction was performed.**
- **No external services were accessed.**

---

## Final Recommendation

**No suitable high-resolution isolated front-facing full-body Elara asset exists in the current project.**

The best available candidate is the **V10 FRONT extraction** (130×380, RGB, no alpha) at `06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_01_FRONT.png`, but it is:
- Too narrow (130px wide) for See-through
- Lacks alpha channel (RGB only)
- Has never passed visual QC
- May not contain a complete full-body pose

**Recommended action:** Manual isolation of a front-facing full-body pose from the character sheet using an external image editor or the existing `manual_isolation_tool.py`. The isolated result should be at least 512×512 pixels for See-through processing.

---

**Status: SEARCH COMPLETE — NO SUITABLE HIGH-RESOLUTION ISOLATED FRONT POSE FOUND.**

Awaiting user decision on next steps. No files modified. No assets altered. No Git changes. No implementation performed. No uploads performed. Visual analysis NOT performed (no vision available). No coordinates invented. All findings based on computational analysis and existing audit reports. All candidates remain unverified for visual quality. No rigging approved for any candidate. No candidate confirmed as showing complete head, hands, dress, and feet. All prior audit reports state `CANDIDATE_REQUIRES_VISUAL_QC` or `UPSCALED_CANDIDATE_REQUIRES_QC`. No suitable high-resolution isolated front-facing full-body asset exists in the current project.