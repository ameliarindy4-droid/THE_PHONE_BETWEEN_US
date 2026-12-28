from PIL import Image, ImageDraw
from pathlib import Path
import json

source = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-001_ARSEN_KHAYDEN\04_PRODUCTION_ASSETS\WORKING\EDGE_REFINEMENT_V4\CHAR-001_EDGE_REFINEMENT_V4_CANDIDATE.png")
out = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-001_ARSEN_KHAYDEN\04_PRODUCTION_ASSETS\WORKING\RIG_PREPARATION\14_QC_REPORTS")
out.mkdir(parents=True, exist_ok=True)

im = Image.open(source).convert("RGBA")
w, h = im.size

background = Image.new("RGBA", im.size, (128,128,128,255))
background.alpha_composite(im)
guide = background.convert("RGB")
draw = ImageDraw.Draw(guide)

regions = [
    ("HEAD / HAIR", 0.00, 0.00, 1.00, 0.19),
    ("NECK / SHOULDERS", 0.20, 0.13, 0.80, 0.31),
    ("TORSO / ARMS", 0.20, 0.20, 0.80, 0.52),
    ("PELVIS / HANDS", 0.25, 0.43, 0.75, 0.64),
    ("LEGS", 0.25, 0.58, 0.75, 0.94),
    ("SHOES", 0.25, 0.91, 0.75, 1.00)
]

for name, x1, y1, x2, y2 in regions:
    box = (int(w*x1), int(h*y1), int(w*x2), int(h*y2))
    draw.rectangle(box, outline=(255,180,0), width=3)
    draw.text((box[0]+5, box[1]+5), name, fill=(255,255,0), stroke_width=2, stroke_fill=(0,0,0))

guide.save(out / "CHAR001_ANATOMY_ZONE_GUIDE.jpg", quality=95)

report = {
    "source": str(source),
    "resolution": [w,h],
    "regions": [r[0] for r in regions],
    "pose_observations": [
        "Both hands are inside trouser pockets.",
        "Arms overlap torso silhouette.",
        "Legs are in a straight standing pose.",
        "Hidden anatomy requires reconstruction before independent movement."
    ],
    "status": "ANATOMY_MAPPING_ONLY_NOT_RIGGING_APPROVED"
}
(out / "CHAR001_RIG_FEASIBILITY.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
print("GUIDE:", out / "CHAR001_ANATOMY_ZONE_GUIDE.jpg")
