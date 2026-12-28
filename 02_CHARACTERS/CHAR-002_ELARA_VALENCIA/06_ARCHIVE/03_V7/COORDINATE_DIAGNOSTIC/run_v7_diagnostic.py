import cv2
import json
from pathlib import Path

src = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\03_PRODUCTION_EXTENSION\character-assets\layers\CHAR-002_character_crop.png")
out = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-002_ELARA_VALENCIA\04_PRODUCTION_ASSETS\WORKING\V7_COORDINATE_DIAGNOSTIC")
out.mkdir(parents=True, exist_ok=True)

img = cv2.imread(str(src))
if img is None:
    raise RuntimeError("Source image tidak ditemukan.")

h, w = img.shape[:2]
preview = img.copy()

# Grid setiap 50 piksel
step = 50
for x in range(0, w, step):
    cv2.line(preview, (x, 0), (x, h), (90, 210, 90), 1)
    cv2.putText(preview, str(x), (x + 3, 18),
                cv2.FONT_HERSHEY_SIMPLEX, 0.4, (50, 255, 50), 1)

for y in range(0, h, step):
    cv2.line(preview, (0, y), (w, y), (90, 210, 90), 1)
    cv2.putText(preview, str(y), (3, y + 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.4, (50, 255, 50), 1)

# Garis bantu untuk area turnaround
cv2.putText(preview, "SOURCE GRID - CHAR-002",
            (20, h - 20), cv2.FONT_HERSHEY_SIMPLEX,
            0.7, (0, 255, 255), 2)

path = out / "CHAR-002_SOURCE_COORDINATE_GRID.jpg"
cv2.imwrite(str(path), preview, [cv2.IMWRITE_JPEG_QUALITY, 98])

report = {
    "source": str(src),
    "width": w,
    "height": h,
    "grid_step": step,
    "preview": str(path),
    "purpose": "Coordinate verification only; no source modification."
}

(out / "V7_COORDINATE_AUDIT.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8"
)

print("=== V7 DIAGNOSTIC COMPLETE ===")
print(json.dumps(report, indent=2))
