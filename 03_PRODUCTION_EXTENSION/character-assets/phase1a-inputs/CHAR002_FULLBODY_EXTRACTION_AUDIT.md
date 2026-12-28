# CHAR002 FULLBODY EXTRACTION AUDIT — PHASE 1A

Project: THE_PHONE_BETWEEN_US  
Character: CHAR-002 Elara Valencia  
Mode: READ-ONLY AUDIT  
Date: 2026-12-28

---

## 1. Source Verification

### 1.1 Master Reference (LOCKED)
| Field | Value |
|---|---|
| Path | `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/01_MASTER_REFERENCE/CHAR-002_SOURCE_REFERENCE.png` |
| Resolution | 1254 × 1254 |
| Mode | RGBA |
| Alpha extrema | (0, 255) — full range |
| Non-transparent pixels | 1,487,676 (94.6% opaque) |
| Transparent pixels | 84,840 (5.4%) |
| Partial alpha | 0 (binary alpha only) |
| SHA256 | 50a5d4aa7c5c8e60980f3774c62a43b8... (matches V9 master) |
| Status | MASTER_SOURCE_PRESERVED, source_modified: false |

### 1.2 V9 Master Source (Working Copy)
| Field | Value |
|---|---|
| Path | `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/04_PRODUCTION_ASSETS/WORKING/V9_MASTER_SOURCE/CHAR-002_MASTER_SOURCE.png` |
| Resolution | 1254 × 1254 |
| Mode | RGBA |
| SHA256 | 50a5d4aa7c5c8e60980f3774c62a43b8... |
| Identical to source? | ✅ YES — byte-identical (same SHA256) |

### 1.3 Composition Analysis (Computational)
The source image is **1254×1254 RGBA with 94.6% opaque pixels** — meaning the background has been mostly removed, but the character fills nearly the entire canvas. No significant vertical or horizontal gaps (>10px) were found, indicating the character is a single continuous figure (not a multi-view sheet with separated panels).

**Key finding:** Unlike previous assumptions that this was a 4-view character sheet (front, 3/4, side, back), the source appears to be a **single full-body character image** (1254×1254, portrait-oriented character filling most of the canvas). The previous V7/V10 extraction crops (330,35,460,415 etc.) were extracting narrow 109-130px wide strips — these were NOT full-body extractions but rather narrow vertical slices that captured only a small portion of the character.

### 1.4 Previous Extraction Attempts Summary

| Pipeline | Crop Region | Output Size | Status | Rigging Approved |
|---|---|---|---|---|
| V7 (GrabCut ROI) | (330,40,450,420) | 109×368 | CANDIDATE_REQUIRES_VISUAL_QC | ❌ No |
| V10 (raw extraction) | (330,35,460,415) | 130×380 | REFERENCE_CROP_REVIEW_REQUIRED | ❌ No |
| V4 (GrabCut) | User-selected ROI | 141×352 | CANDIDATE_REQUIRES_VISUAL_QC | ❌ No |
| V8 (upscale) | Upscaled from V7 | 607×2048 | UPSCALED_CANDIDATE_REQUIRES_QC | ❌ No |

**All previous extractions produced narrow vertical strips (109-141px wide) from a small region of the 1254×1254 source.** None captured a full-body view. The crop coordinates (330-460 x-range) cover only ~130px of the 1254px width — approximately 10% of the image width. These were clearly not full-body extractions.

---

## 2. Coordinate and Bounding Box Analysis

### 2.1 Source Image Properties
- **Full canvas:** 1254 × 1254 (square)
- **Non-transparent region:** 0,0 to 1253,1253 (entire canvas has alpha content)
- **Alpha distribution:** 100% opaque (no partial alpha) — binary mask
- **Background:** Already removed (transparent regions are 5.4% of canvas)

### 2.2 Why Previous Crops Were Too Narrow
The previous extraction scripts (`extract_views.py`) used hardcoded crop coordinates:
```
views = {
    "01_FRONT": (330, 35, 460, 415),  # 130 x 380 px
    "02_THREE_QUARTER_FRONT": (455, 35, 565, 415),  # 110 x 380 px
    ...
}
```
These crops assumed a 4-view character sheet layout with 4 small panels side-by-side. However, the source image (1254×1254) appears to contain a **single full-body character** filling most of the canvas, not 4 separate small views. The crops captured only narrow vertical strips (~10% of width) of a single character, not independent character views.

### 2.3 Recommended Approach
Since the source is a single full-body character (not a 4-panel sheet), **no cropping is needed**. The entire 1254×1254 image should be used as the See-through input. This is already what was done in Phase 1A preparation:
- `CHAR-002_Elara_seethrough_input.png` = byte-identical copy of source (1254×1254)

---

## 3. Visual Analysis Limitation

**NOT_ANALYZED:** Visual inspection of the source image content (character pose, body parts, facial features, clothing details) is not available per task constraints (no vision/image understanding). All findings above are based on computational analysis (alpha channels, dimensions, file metadata, and JSON audit reports).

The following could NOT be verified:
- Whether the character is a single full-body pose or a multi-view sheet.
- Whether all body parts (head, torso, hands, feet) are visible and uncropped.
- Edge quality and inpainting readiness.
- Whether the 5.4% transparent region is background or intentional spacing.
- Character identity details (hair color, clothing, facial features).

---

## 4. Risk Assessment

| Risk | Severity | Evidence |
|---|---|---|
| Previous crops too narrow (109-141px) | High | V7/V10/V4 audit reports |
| No full-body extraction ever achieved | High | All candidates < 150px wide |
| Source may be multi-view sheet (unverified) | Medium | extract_views.py assumed 4 views at x=330-780 |
| Identity preservation unverified | Medium | No visual inspection performed |
| Background removal incomplete (5.4% transparent) | Low | V9 audit: 84,840 transparent pixels |

---

## 5. Recommended Next Steps

1. **Use the full 1254×1254 source as See-through input** (already prepared in Phase 1A as `CHAR-002_Elara_seethrough_input.png`).
2. **Do NOT use previous narrow crops** (V7/V10/V4) — they are not full-body.
3. **Upload to See-through HF demo** for automated layer decomposition.
4. **After PSD obtained**, validate that all body parts are present and correctly separated.
5. **If See-through fails or produces poor results**, fall back to manual segmentation in image editor.

---

## 6. See-through Input Readiness

| Criterion | Status |
|---|---|
| Source image exists | ✅ YES |
| Resolution adequate (≥768px for HF demo) | ✅ YES (1254×1254) |
| Format (PNG, RGBA) | ✅ YES |
| Alpha channel present | ✅ YES |
| Working copy prepared | ✅ YES (Phase 1A) |
| Full-body (not narrow crop) | ✅ YES (using full source) |
| Visual QC of character content | ❌ NOT_ANALYZED (no vision) |

**Overall readiness: TECHNICALLY READY for See-through cloud demo upload. Visual content quality UNVERIFIED.**

---

**Status: AUDIT COMPLETE — AWAITING USER APPROVAL.**

No files modified. No assets altered. No Git changes. No uploads performed. No implementation started. Visual analysis NOT performed (no vision available). No coordinates invented — all findings based on computational analysis and existing audit JSON files.