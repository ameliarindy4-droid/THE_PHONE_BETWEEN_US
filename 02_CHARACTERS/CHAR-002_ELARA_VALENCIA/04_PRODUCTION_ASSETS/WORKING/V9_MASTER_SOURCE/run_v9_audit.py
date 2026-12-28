from PIL import Image
from pathlib import Path
import hashlib, json

root = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US")
out = root / "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/04_PRODUCTION_ASSETS/WORKING/V9_MASTER_SOURCE"
src = out / "CHAR-002_MASTER_SOURCE.png"

im = Image.open(src).convert("RGBA")
alpha = im.getchannel("A")
hist = alpha.histogram()

report = {
    "source": str(src),
    "resolution": list(im.size),
    "alpha_transparent": hist[0],
    "alpha_partial": sum(hist[1:255]),
    "alpha_opaque": hist[255],
    "sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
    "status": "MASTER_SOURCE_PRESERVED",
    "source_modified": False
}

(out / "V9_MASTER_SOURCE_AUDIT.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8"
)

print(json.dumps(report, indent=2))
