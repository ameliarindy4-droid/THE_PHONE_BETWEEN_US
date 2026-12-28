import cv2, json, hashlib
import numpy as np
from pathlib import Path

src = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\03_PRODUCTION_EXTENSION\character-assets\layers\CHAR-002_character_crop.png")
out = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-002_ELARA_VALENCIA\04_PRODUCTION_ASSETS\WORKING\V6_TARGETED")
out.mkdir(parents=True, exist_ok=True)

img = cv2.imread(str(src), cv2.IMREAD_COLOR)
if img is None:
    raise RuntimeError("Source image tidak ditemukan.")

h, w = img.shape[:2]

# Target pose depan, berdasarkan proporsi reference sheet.
# Koordinat dinormalisasi agar mengikuti resolusi sumber.
x1, x2 = round(w * 0.525), round(w * 0.695)
y1, y2 = round(h * 0.055), round(h * 0.385)

crop = img[y1:y2, x1:x2].copy()
ch, cw = crop.shape[:2]

if cw < 50 or ch < 100:
    raise RuntimeError("Area target terlalu kecil.")

mask = np.zeros((ch, cw), np.uint8)
bg = np.zeros((1, 65), np.float64)
fg = np.zeros((1, 65), np.float64)

rect = (2, 2, cw - 4, ch - 4)

cv2.grabCut(crop, mask, rect, bg, fg, 10, cv2.GC_INIT_WITH_RECT)

alpha = np.where(
    (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD),
    255, 0
).astype(np.uint8)

# Bersihkan noise kecil, tetapi jangan menghapus komponen terpisah.
num, labels, stats, _ = cv2.connectedComponentsWithStats(
    (alpha > 0).astype(np.uint8), 8
)

clean = np.zeros_like(alpha)
if num > 1:
    areas = stats[1:, cv2.CC_STAT_AREA]
    largest = 1 + np.argmax(areas)
    main = labels == largest
    clean[main] = 255

    # Pertahankan detail yang berdekatan dengan siluet utama.
    nearby = cv2.dilate(main.astype(np.uint8), np.ones((9, 9), np.uint8))
    clean[(alpha > 0) & (nearby > 0)] = 255

alpha = cv2.GaussianBlur(clean, (3, 3), 0.5)

ys, xs = np.where(alpha > 8)
if len(xs) == 0:
    raise RuntimeError("Foreground tidak ditemukan.")

bx1, bx2 = xs.min(), xs.max() + 1
by1, by2 = ys.min(), ys.max() + 1

rgba = cv2.cvtColor(crop, cv2.COLOR_BGR2BGRA)
rgba[:, :, 3] = alpha
result = rgba[by1:by2, bx1:bx2]

candidate = out / "CHAR-002_ELARA_V6_TARGETED_CANDIDATE.png"
cv2.imwrite(str(candidate), result)

# QC tiga latar
rgb = cv2.cvtColor(result, cv2.COLOR_BGRA2RGBA)
a = rgb[:, :, 3:4].astype(np.float32) / 255
panels = []
for value in (255, 145, 25):
    background = np.full_like(rgb[:, :, :3], value)
    panels.append((rgb[:, :, :3] * a + background * (1-a)).astype(np.uint8))

qc = np.concatenate(panels, axis=1)
cv2.imwrite(str(out / "CHAR-002_V6_TARGETED_QC.jpg"),
            cv2.cvtColor(qc, cv2.COLOR_RGB2BGR),
            [cv2.IMWRITE_JPEG_QUALITY, 95])

report = {
    "character": "CHAR-002 ELARA VALENCIA",
    "pipeline": "V6_TARGETED",
    "source_resolution": [w, h],
    "selected_region": [x1, y1, x2, y2],
    "candidate_resolution": [int(result.shape[1]), int(result.shape[0])],
    "alpha_nontransparent": int(np.count_nonzero(result[:, :, 3])),
    "candidate_sha256": hashlib.sha256(candidate.read_bytes()).hexdigest(),
    "status": "CANDIDATE_REQUIRES_VISUAL_QC",
    "rigging_approved": False
}

(out / "CHAR-002_V6_TARGETED_AUDIT.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8"
)

print("=== V6 TARGETED COMPLETE ===")
print(json.dumps(report, indent=2))
print("QC:", out / "CHAR-002_V6_TARGETED_QC.jpg")
