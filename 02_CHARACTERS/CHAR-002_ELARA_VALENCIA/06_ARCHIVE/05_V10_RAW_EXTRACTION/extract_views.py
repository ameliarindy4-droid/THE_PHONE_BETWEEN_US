from PIL import Image
from pathlib import Path
import json

src = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-002_ELARA_VALENCIA\04_PRODUCTION_ASSETS\WORKING\V9_MASTER_SOURCE\CHAR-002_MASTER_SOURCE.png")
out = src.parents[0].parent / "V10_VIEW_EXTRACTION"

im = Image.open(src).convert("RGB")
W, H = im.size

# Crop berdasarkan posisi empat tampilan full-body pada character sheet.
views = {
    "01_FRONT": (330, 35, 460, 415),
    "02_THREE_QUARTER_FRONT": (455, 35, 565, 415),
    "03_SIDE": (560, 35, 665, 415),
    "04_BACK": (660, 35, 780, 415),
}

manifest = []
for name, box in views.items():
    x1, y1, x2, y2 = box
    if x2 > W or y2 > H:
        raise ValueError(f"Crop {name} melewati batas gambar: {im.size}")
    path = out / f"CHAR-002_ELARA_{name}.png"
    im.crop(box).save(path, "PNG")
    manifest.append({
        "asset": path.name,
        "crop": list(box),
        "size": list(Image.open(path).size),
        "status": "REFERENCE_CROP_REVIEW_REQUIRED"
    })
    print(f"CREATED: {path.name}")

(out / "V10_EXTRACTION_MANIFEST.json").write_text(
    json.dumps(manifest, indent=2), encoding="utf-8"
)
print("\nV10 EXTRACTION COMPLETE. MASTER SOURCE UNCHANGED.")
