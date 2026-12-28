from pathlib import Path
from PIL import Image
import numpy as np
import cv2
import json

src = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-001_ARSEN_KHAYDEN\04_PRODUCTION_ASSETS\CHAR-001_ARSEN_FULLBODY_BASE.png")
out = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-001_ARSEN_KHAYDEN\04_PRODUCTION_ASSETS\WORKING\EDGE_REFINEMENT_V4")
out.mkdir(parents=True, exist_ok=True)

im = Image.open(src).convert("RGBA")
rgba = np.array(im)
rgb = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2BGR)
alpha = rgba[:, :, 3]
h, w = alpha.shape

# Trimap berdasarkan alpha master.
mask = np.full((h, w), cv2.GC_PR_BGD, dtype=np.uint8)
mask[alpha == 0] = cv2.GC_BGD
mask[(alpha > 0) & (alpha <= 8)] = cv2.GC_PR_BGD
mask[(alpha > 8) & (alpha < 220)] = cv2.GC_PR_FGD
mask[alpha >= 220] = cv2.GC_FGD

if np.count_nonzero(mask == cv2.GC_FGD) < 100:
    raise RuntimeError("Foreground pasti terlalu sedikit. Proses dihentikan.")

if np.count_nonzero(mask == cv2.GC_BGD) < 100:
    raise RuntimeError("Background pasti tidak cukup. Proses dihentikan.")

bgd = np.zeros((1, 65), np.float64)
fgd = np.zeros((1, 65), np.float64)

cv2.grabCut(
    rgb, mask, None, bgd, fgd,
    5, cv2.GC_INIT_WITH_MASK
)

seg = np.where(
    (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD),
    255, 0
).astype(np.uint8)

# Buang hanya komponen sangat kecil yang terpisah.
count, labels, stats, centroids = cv2.connectedComponentsWithStats(
    seg, connectivity=8
)

if count <= 1:
    raise RuntimeError("Segmentasi tidak menghasilkan siluet.")

areas = stats[1:, cv2.CC_STAT_AREA]
largest = int(areas.max())
minimum_area = max(12, int(largest * 0.0001))

keep = np.zeros(count, dtype=np.uint8)
for i in range(1, count):
    if stats[i, cv2.CC_STAT_AREA] >= minimum_area:
        keep[i] = 255

refined_mask = keep[labels]
new_alpha = ((alpha.astype(np.uint16) * refined_mask.astype(np.uint16)) // 255).astype(np.uint8)

if np.count_nonzero(new_alpha) < np.count_nonzero(alpha) * 0.5:
    raise RuntimeError("Segmentasi menghapus terlalu banyak piksel. Output tidak disimpan.")

result = rgba.copy()
result[:, :, 3] = new_alpha

target = out / "CHAR-001_EDGE_REFINEMENT_V4_CANDIDATE.png"
Image.fromarray(result, "RGBA").save(target)

# Mask visual untuk audit.
Image.fromarray(refined_mask, "L").save(out / "QC_SEGMENTATION_MASK.png")

# Preview tiga latar.
for name, color in [
    ("BLACK", (20, 20, 20)),
    ("WHITE", (245, 245, 245)),
    ("GRAY", (128, 128, 128))
]:
    bg = Image.new("RGBA", (w, h), color + (255,))
    fg = Image.fromarray(result, "RGBA")
    Image.alpha_composite(bg, fg).convert("RGB").save(
        out / f"QC_{name}_V4.jpg", quality=96
    )

# Pembesaran area penting untuk inspeksi tepi.
ys, xs = np.where(new_alpha > 0)
if len(xs) == 0:
    raise RuntimeError("Alpha hasil kosong.")

bbox = [int(xs.min()), int(ys.min()), int(xs.max()+1), int(ys.max()+1)]
regions = {
    "HAIR": (0.00, 0.00, 1.00, 0.25),
    "SHOULDERS": (0.15, 0.12, 0.85, 0.42),
    "ARMS_WAIST": (0.10, 0.30, 0.90, 0.65),
    "LEGS_SHOES": (0.15, 0.58, 0.85, 1.00)
}

for name, (x1, y1, x2, y2) in regions.items():
    crop = result[
        int(h*y1):int(h*y2),
        int(w*x1):int(w*x2)
    ]
    if crop.size:
        crop_img = Image.fromarray(crop, "RGBA")
        bg = Image.new("RGBA", crop_img.size, (128, 128, 128, 255))
        preview = Image.alpha_composite(bg, crop_img).convert("RGB")
        preview.resize(
            (preview.width*3, preview.height*3),
            Image.Resampling.LANCZOS
        ).save(out / f"QC_EDGE_{name}_V4.jpg", quality=96)

report = {
    "source": str(src),
    "output": str(target),
    "resolution": [w, h],
    "source_alpha_extrema": [int(alpha.min()), int(alpha.max())],
    "output_alpha_extrema": [int(new_alpha.min()), int(new_alpha.max())],
    "source_nonzero_alpha": int(np.count_nonzero(alpha)),
    "output_nonzero_alpha": int(np.count_nonzero(new_alpha)),
    "removed_pixels": int(np.count_nonzero(alpha) - np.count_nonzero(new_alpha)),
    "components_detected": int(count - 1),
    "minimum_component_area": minimum_area,
    "output_bbox": bbox,
    "visual_qc_required": True,
    "rigging_approved": False
}

(out / "V4_AUDIT_REPORT.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8"
)

print("\nV4 CANDIDATE BERHASIL DIBUAT")
print(json.dumps(report, indent=2))
print("\nOUTPUT:", out)
