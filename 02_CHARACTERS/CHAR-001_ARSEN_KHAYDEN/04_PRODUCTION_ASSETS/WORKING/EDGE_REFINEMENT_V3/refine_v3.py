from PIL import Image, ImageChops
from pathlib import Path

src = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-001_ARSEN_KHAYDEN\04_PRODUCTION_ASSETS\CHAR-001_ARSEN_FULLBODY_BASE.png")
out = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-001_ARSEN_KHAYDEN\04_PRODUCTION_ASSETS\WORKING\EDGE_REFINEMENT_V3")
out.mkdir(parents=True, exist_ok=True)

im = Image.open(src).convert("RGBA")
alpha = im.getchannel("A")
w, h = im.size
data = alpha.tobytes()

threshold = 8
active = bytearray(1 if a >= threshold else 0 for a in data)

seed = max(range(len(data)), key=data.__getitem__)
if not active[seed]:
    raise RuntimeError("Tidak ditemukan piksel karakter.")

visited = bytearray(len(data))
stack = [seed]
visited[seed] = 1

while stack:
    p = stack.pop()
    x = p % w
    y = p // w

    for dy in (-1, 0, 1):
        ny = y + dy
        if ny < 0 or ny >= h:
            continue
        for dx in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            nx = x + dx
            if nx < 0 or nx >= w:
                continue
            q = ny * w + nx
            if active[q] and not visited[q]:
                visited[q] = 1
                stack.append(q)

mask = Image.frombytes("L", im.size, bytes(255 if v else 0 for v in visited))
clean_alpha = ImageChops.multiply(alpha, mask)
im.putalpha(clean_alpha)

target = out / "CHAR-001_EDGE_REFINEMENT_V3.png"
im.save(target)

for name, color in [
    ("BLACK", (20, 20, 20)),
    ("WHITE", (245, 245, 245)),
    ("GRAY", (128, 128, 128))
]:
    bg = Image.new("RGBA", im.size, color + (255,))
    Image.alpha_composite(bg, im).convert("RGB").save(
        out / f"QC_{name}_V3.jpg", quality=95
    )

print("V3 SELESAI")
print("Resolusi:", im.size)
print("Piksel karakter terhubung:", sum(visited))
print("Alpha:", clean_alpha.getextrema())
print("Output:", target)
