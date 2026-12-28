import cv2
import numpy as np
import json
import hashlib
import shutil
from pathlib import Path
from PIL import Image, ImageDraw

BASE = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-002_ELARA_VALENCIA")
SOURCE = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\03_PRODUCTION_EXTENSION\character-assets\layers\CHAR-002_character_crop.png")
OUT = BASE / "04_PRODUCTION_ASSETS" / "WORKING" / "EDGE_REFINEMENT_V4"
MASTER = BASE / "01_MASTER_REFERENCE"
REPORTS = BASE / "06_AUDIT_REPORTS"

OUT.mkdir(parents=True, exist_ok=True)
MASTER.mkdir(parents=True, exist_ok=True)
REPORTS.mkdir(parents=True, exist_ok=True)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

if not SOURCE.exists():
    raise SystemExit("ERROR: Source image tidak ditemukan.")

# Preserve original source without modifying it.
master_copy = MASTER / "CHAR-002_SOURCE_REFERENCE.png"
if not master_copy.exists():
    shutil.copy2(SOURCE, master_copy)

image = cv2.imread(str(SOURCE), cv2.IMREAD_COLOR)
if image is None:
    raise SystemExit("ERROR: Gagal membaca gambar.")

print("\n=== CHAR-002 ONE-RUN V4 ===")
print("Pilih satu pose Elara tampak depan dari rambut sampai kaki.")
print("Pilih area karakter saja, jangan seluruh reference sheet.")
roi = cv2.selectROI("SELECT ELARA FULL BODY", image, False, False)
cv2.destroyAllWindows()

x, y, w, h = map(int, roi)
if w < 40 or h < 80:
    raise SystemExit("ROI tidak valid. Proses dihentikan.")

# GrabCut segmentation
mask = np.zeros(image.shape[:2], np.uint8)
bgd = np.zeros((1, 65), np.float64)
fgd = np.zeros((1, 65), np.float64)

cv2.grabCut(
    image, mask, (x, y, w, h),
    bgd, fgd, 10, cv2.GC_INIT_WITH_RECT
)

alpha = np.where(
    (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD),
    255, 0
).astype(np.uint8)

# Restrict segmentation to selected ROI.
roi_mask = np.zeros_like(alpha)
roi_mask[y:y+h, x:x+w] = 255
alpha = cv2.bitwise_and(alpha, roi_mask)

# Keep connected components near the largest character component.
count, labels, stats, centroids = cv2.connectedComponentsWithStats(alpha, 8)
if count <= 1:
    raise SystemExit("Segmentasi gagal menemukan foreground.")

areas = stats[1:, cv2.CC_STAT_AREA]
largest = 1 + int(np.argmax(areas))
main = np.where(labels == largest, 255, 0).astype(np.uint8)

# Preserve nearby detached details such as hair strands and accessories.
near = cv2.dilate(main, np.ones((21, 21), np.uint8), iterations=1)
alpha = cv2.bitwise_and(alpha, near)

# Light edge refinement without erasing fine details.
alpha = cv2.morphologyEx(
    alpha, cv2.MORPH_CLOSE,
    np.ones((3, 3), np.uint8)
)
alpha = cv2.GaussianBlur(alpha, (3, 3), 0.45)

ys, xs = np.where(alpha > 8)
if len(xs) == 0:
    raise SystemExit("Tidak ada objek hasil segmentasi.")

pad = 12
x1 = max(0, int(xs.min()) - pad)
x2 = min(image.shape[1], int(xs.max()) + pad + 1)
y1 = max(0, int(ys.min()) - pad)
y2 = min(image.shape[0], int(ys.max()) + pad + 1)

rgba = cv2.cvtColor(image, cv2.COLOR_BGR2BGRA)
rgba[:, :, 3] = alpha
candidate_array = rgba[y1:y2, x1:x2]

candidate = OUT / "CHAR-002_ELARA_EDGE_REFINEMENT_V4_CANDIDATE.png"
if not cv2.imwrite(str(candidate), candidate_array):
    raise SystemExit("Gagal menyimpan V4.")

# Generate triple-background QC.
result = Image.open(candidate).convert("RGBA")
w_img, h_img = result.size
qc = Image.new("RGB", (w_img * 3, h_img + 50), (220, 220, 220))
draw = ImageDraw.Draw(qc)

backgrounds = [
    ("WHITE", (255, 255, 255)),
    ("GRAY", (150, 150, 150)),
    ("DARK", (35, 35, 35))
]

for i, (name, color) in enumerate(backgrounds):
    bg = Image.new("RGBA", result.size, color + (255,))
    bg.alpha_composite(result)
    qc.paste(bg.convert("RGB"), (i * w_img, 50))
    draw.text((i * w_img + 12, 15), name, fill=(0, 0, 0))

qc_path = OUT / "CHAR-002_V4_QC_TRIPLE_BACKGROUND.jpg"
qc.save(qc_path, quality=95)

# Edge zoom previews.
edge = result.getchannel("A")
edge_preview = result.copy()
edge_preview.thumbnail((900, 1200))
edge_preview.save(OUT / "CHAR-002_V4_EDGE_PREVIEW.png")

# Full audit.
a = np.array(result.getchannel("A"))
report = {
    "character": "CHAR-002 ELARA VALENCIA",
    "pipeline": "ONE_RUN_V4",
    "source": str(SOURCE),
    "source_sha256": sha256(SOURCE),
    "candidate": str(candidate),
    "candidate_sha256": sha256(candidate),
    "resolution": list(result.size),
    "selected_roi": [x, y, w, h],
    "source_resolution": list(Image.open(SOURCE).size),
    "alpha_min": int(a.min()),
    "alpha_max": int(a.max()),
    "transparent_pixels": int(np.sum(a == 0)),
    "partial_alpha_pixels": int(np.sum((a > 0) & (a < 255))),
    "opaque_pixels": int(np.sum(a == 255)),
    "nontransparent_pixels": int(np.sum(a > 0)),
    "bbox_source": [x1, y1, x2, y2],
    "qc_preview": str(qc_path),
    "edge_preview": str(OUT / "CHAR-002_V4_EDGE_PREVIEW.png"),
    "components_detected": int(count - 1),
    "status": "CANDIDATE_REQUIRES_VISUAL_QC",
    "rigging_approved": False
}

report_path = OUT / "CHAR-002_V4_AUDIT_REPORT.json"
report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

shutil.copy2(report_path, REPORTS / "CHAR-002_V4_AUDIT_REPORT.json")

print("\n=== V4 PROCESS COMPLETE ===")
print(json.dumps(report, indent=2))
print("\nQC FILE:", qc_path)
print("AUDIT FILE:", report_path)
