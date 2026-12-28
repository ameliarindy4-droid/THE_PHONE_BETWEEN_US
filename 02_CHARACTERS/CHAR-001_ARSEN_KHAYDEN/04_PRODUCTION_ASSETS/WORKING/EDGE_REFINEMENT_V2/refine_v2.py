from PIL import Image, ImageDraw
from pathlib import Path

source = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-001_ARSEN_KHAYDEN\04_PRODUCTION_ASSETS\CHAR-001_ARSEN_FULLBODY_BASE.png")
outdir = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-001_ARSEN_KHAYDEN\04_PRODUCTION_ASSETS\WORKING\EDGE_REFINEMENT_V2")

if not source.exists():
    raise FileNotFoundError(f"Source tidak ditemukan: {source}")

im = Image.open(source).convert("RGBA")
alpha = im.getchannel("A")

# Tentukan siluet utama berdasarkan alpha >= 8
mask = alpha.point(lambda p: 255 if p >= 8 else 0)
bbox = mask.getbbox()

if bbox is None:
    raise RuntimeError("Siluet tidak ditemukan.")

# Bersihkan piksel di luar batas siluet utama.
left, top, right, bottom = bbox
rect = Image.new("L", im.size, 0)
ImageDraw.Draw(rect).rectangle(
    (left, top, right - 1, bottom - 1), fill=255
)

from PIL import ImageChops
new_alpha = ImageChops.multiply(alpha, rect)
im.putalpha(new_alpha)

final_path = outdir / "CHAR-001_EDGE_REFINEMENT_V2.png"
im.save(final_path)

# Buat preview pada tiga latar
for name, color in [
    ("BLACK", (20, 20, 20)),
    ("WHITE", (245, 245, 245)),
    ("GRAY", (128, 128, 128))
]:
    bg = Image.new("RGBA", im.size, color + (255,))
    preview = Image.alpha_composite(bg, im).convert("RGB")
    preview.save(outdir / f"QC_{name}_V2.jpg", quality=95)

print("REFINEMENT SELESAI")
print("SOURCE:", source)
print("OUTPUT:", final_path)
print("RESOLUTION:", im.size)
print("SILHOUETTE BBOX:", bbox)
print("ALPHA EXTREMA:", im.getchannel("A").getextrema())
print("PREVIEW:", outdir)
