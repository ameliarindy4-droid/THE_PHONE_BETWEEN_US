import cv2
import numpy as np
import json
import hashlib
from pathlib import Path

source = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\03_PRODUCTION_EXTENSION\character-assets\layers\CHAR-002_character_crop.png")
out = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-002_ELARA_VALENCIA\04_PRODUCTION_ASSETS\WORKING\V5_AUTO")
out.mkdir(parents=True, exist_ok=True)

print("=== CHAR-002 V5 AUTO ===")

img = cv2.imread(str(source), cv2.IMREAD_COLOR)
if img is None:
    raise RuntimeError("Gambar sumber tidak ditemukan.")

h, w = img.shape[:2]
print("Source:", w, "x", h)

# Convert to LAB for foreground/background contrast analysis
lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detect likely character regions using edge density and color contrast
edges = cv2.Canny(gray, 35, 110)
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
closed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel, iterations=2)

contours, _ = cv2.findContours(
    closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

# Generate candidate boxes with tall character-like proportions
candidates = []
for c in contours:
    x, y, bw, bh = cv2.boundingRect(c)
    area = bw * bh
    ratio = bh / max(bw, 1)

    if area > 10000 and ratio > 1.25 and bh > h * 0.25:
        candidates.append((x, y, bw, bh, area))

# Fallback: use central image region if contour detection is inconclusive
if not candidates:
    print("Contour detection inconclusive. Using central-region fallback.")
    x, y = int(w * 0.15), int(h * 0.04)
    bw, bh = int(w * 0.70), int(h * 0.92)
else:
    # Select the strongest tall candidate, preserving source coordinates
    candidates.sort(key=lambda item: item[4], reverse=True)
    x, y, bw, bh, _ = candidates[0]

# Add padding
pad_x = int(bw * 0.06)
pad_y = int(bh * 0.035)
x1 = max(0, x - pad_x)
y1 = max(0, y - pad_y)
x2 = min(w, x + bw + pad_x)
y2 = min(h, y + bh + pad_y)

crop = img[y1:y2, x1:x2].copy()
ch, cw = crop.shape[:2]

# GrabCut automatic initialization, no manual ROI
mask = np.zeros((ch, cw), np.uint8)
bg_model = np.zeros((1, 65), np.float64)
fg_model = np.zeros((1, 65), np.float64)

rect = (
    max(1, int(cw * 0.04)),
    max(1, int(ch * 0.02)),
    max(2, int(cw * 0.92)),
    max(2, int(ch * 0.95))
)

try:
    cv2.grabCut(
        crop, mask, rect, bg_model, fg_model,
        8, cv2.GC_INIT_WITH_RECT
    )
    alpha = np.where(
        (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD),
        255, 0
    ).astype(np.uint8)
except cv2.error:
    print("GrabCut failed. Creating conservative fallback mask.")
    alpha = np.zeros((ch, cw), np.uint8)
    alpha[int(ch*0.02):int(ch*0.98), int(cw*0.04):int(cw*0.96)] = 255

# Remove small isolated components
num, labels, stats, _ = cv2.connectedComponentsWithStats(
    (alpha > 0).astype(np.uint8), 8
)

clean = np.zeros_like(alpha)
if num > 1:
    largest = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
    clean[labels == largest] = 255

# Keep nearby components to avoid losing detached hair or dress details
near = cv2.dilate(clean, np.ones((17, 17), np.uint8), iterations=1)
clean[(alpha > 0) & (near > 0)] = 255

# Smooth alpha edges
clean = cv2.morphologyEx(
    clean, cv2.MORPH_CLOSE,
    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
)
soft = cv2.GaussianBlur(clean, (3, 3), 0.6)

# Crop to resulting foreground bounds
ys, xs = np.where(soft > 8)
if len(xs) == 0:
    raise RuntimeError("Foreground tidak ditemukan. Tidak ada kandidat disimpan.")

bx1, bx2 = xs.min(), xs.max() + 1
by1, by2 = ys.min(), ys.max() + 1

rgb = cv2.cvtColor(crop, cv2.COLOR_BGR2BGRA)
rgb[:, :, 3] = soft
result = rgb[by1:by2, bx1:bx2]

candidate = out / "CHAR-002_ELARA_V5_AUTO_CANDIDATE.png"
cv2.imwrite(str(candidate), result)

# QC backgrounds
rgb_result = cv2.cvtColor(result, cv2.COLOR_BGRA2RGBA)
a = rgb_result[:, :, 3:4] / 255.0
fg = rgb_result[:, :, :3].astype(np.float32)

panels = []
for bg_value in (255, 145, 25):
    bg = np.full_like(fg, bg_value)
    composite = (fg * a + bg * (1 - a)).clip(0, 255).astype(np.uint8)
    panels.append(composite)

qc = np.concatenate(panels, axis=1)
cv2.imwrite(
    str(out / "CHAR-002_V5_AUTO_QC.jpg"),
    cv2.cvtColor(qc, cv2.COLOR_RGB2BGR),
    [cv2.IMWRITE_JPEG_QUALITY, 95]
)

# Edge preview
cv2.imwrite(
    str(out / "CHAR-002_V5_AUTO_EDGE.png"),
    result[:, :, 3]
)

sha = hashlib.sha256(candidate.read_bytes()).hexdigest()

report = {
    "character": "CHAR-002 ELARA VALENCIA",
    "pipeline": "V5_AUTO",
    "source": str(source),
    "candidate": str(candidate),
    "candidate_sha256": sha,
    "source_resolution": [w, h],
    "candidate_resolution": [int(result.shape[1]), int(result.shape[0])],
    "detected_candidates": len(candidates),
    "detected_bounds": [int(x), int(y), int(bw), int(bh)],
    "alpha_min": int(result[:, :, 3].min()),
    "alpha_max": int(result[:, :, 3].max()),
    "nontransparent_pixels": int(np.count_nonzero(result[:, :, 3])),
    "status": "CANDIDATE_REQUIRES_VISUAL_QC",
    "rigging_approved": False
}

report_path = out / "CHAR-002_V5_AUTO_AUDIT.json"
report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

print("\n=== V5 AUTO COMPLETE ===")
print(json.dumps(report, indent=2))
print("\nQC:", out / "CHAR-002_V5_AUTO_QC.jpg")
print("AUDIT:", report_path)
