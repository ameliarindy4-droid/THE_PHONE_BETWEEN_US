import cv2, json, hashlib
import numpy as np
from pathlib import Path

src = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\03_PRODUCTION_EXTENSION\character-assets\layers\CHAR-002_character_crop.png")
out = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-002_ELARA_VALENCIA\04_PRODUCTION_ASSETS\WORKING\V7_FRONT_AUTO")
out.mkdir(parents=True, exist_ok=True)

img = cv2.imread(str(src), cv2.IMREAD_COLOR)
if img is None:
    raise RuntimeError("Source tidak ditemukan.")

h, w = img.shape[:2]

# Area pose depan berdasarkan grid sumber.
x1, x2 = 330, 450
y1, y2 = 40, 420

if x2 > w or y2 > h:
    raise RuntimeError("Koordinat berada di luar gambar.")

crop = img[y1:y2, x1:x2].copy()
ch, cw = crop.shape[:2]

# Simpan crop asli untuk audit.
cv2.imwrite(str(out / "CHAR-002_V7_FRONT_SOURCE_CROP.png"), crop)

# GrabCut otomatis.
mask = np.zeros((ch, cw), np.uint8)
bg_model = np.zeros((1, 65), np.float64)
fg_model = np.zeros((1, 65), np.float64)

rect = (3, 3, cw - 6, ch - 6)

cv2.grabCut(
    crop, mask, rect, bg_model, fg_model,
    12, cv2.GC_INIT_WITH_RECT
)

alpha = np.where(
    (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD),
    255, 0
).astype(np.uint8)

# Pertahankan semua komponen hasil segmentasi.
alpha = cv2.morphologyEx(
    alpha, cv2.MORPH_CLOSE,
    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
)
alpha = cv2.GaussianBlur(alpha, (3, 3), 0.5)

ys, xs = np.where(alpha > 8)
if len(xs) == 0:
    raise RuntimeError("Segmentasi tidak menemukan foreground.")

bx1, bx2 = int(xs.min()), int(xs.max()) + 1
by1, by2 = int(ys.min()), int(ys.max()) + 1

rgba = cv2.cvtColor(crop, cv2.COLOR_BGR2BGRA)
rgba[:, :, 3] = alpha
result = rgba[by1:by2, bx1:bx2]

candidate = out / "CHAR-002_ELARA_V7_FRONT_CANDIDATE.png"
cv2.imwrite(str(candidate), result)

# QC tiga latar.
rgb = cv2.cvtColor(result, cv2.COLOR_BGRA2RGBA)
a = rgb[:, :, 3:4].astype(np.float32) / 255.0
panels = []

for value in (255, 145, 25):
    bg = np.full_like(rgb[:, :, :3], value)
    comp = (rgb[:, :, :3] * a + bg * (1 - a)).clip(0, 255)
    panels.append(comp.astype(np.uint8))

qc = np.concatenate(panels, axis=1)
qc_path = out / "CHAR-002_V7_FRONT_QC.jpg"
cv2.imwrite(
    str(qc_path),
    cv2.cvtColor(qc, cv2.COLOR_RGB2BGR),
    [cv2.IMWRITE_JPEG_QUALITY, 97]
)

report = {
    "character": "CHAR-002 ELARA VALENCIA",
    "pipeline": "V7_FRONT_AUTO",
    "source_resolution": [w, h],
    "selected_roi": [x1, y1, x2, y2],
    "candidate_resolution": [int(result.shape[1]), int(result.shape[0])],
    "alpha_nontransparent": int(np.count_nonzero(result[:, :, 3])),
    "candidate_sha256": hashlib.sha256(candidate.read_bytes()).hexdigest(),
    "status": "CANDIDATE_REQUIRES_VISUAL_QC",
    "rigging_approved": False
}

(out / "CHAR-002_V7_FRONT_AUDIT.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8"
)

print("=== V7 FRONT AUTO COMPLETE ===")
print(json.dumps(report, indent=2))
print("QC:", qc_path)
print("CANDIDATE:", candidate)
