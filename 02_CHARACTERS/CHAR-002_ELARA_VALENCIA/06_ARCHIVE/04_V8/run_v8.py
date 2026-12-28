import cv2, json, hashlib
import numpy as np
from pathlib import Path

src = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-002_ELARA_VALENCIA\04_PRODUCTION_ASSETS\WORKING\V7_FRONT_AUTO\CHAR-002_ELARA_V7_FRONT_CANDIDATE.png")
out = Path(r"C:\Users\lenip\THE_PHONE_BETWEEN_US\02_CHARACTERS\CHAR-002_ELARA_VALENCIA\04_PRODUCTION_ASSETS\WORKING\V8_SUPERRES_ASSET")
out.mkdir(parents=True, exist_ok=True)

img = cv2.imread(str(src), cv2.IMREAD_UNCHANGED)
if img is None:
    raise RuntimeError("V7 candidate tidak ditemukan.")

h, w = img.shape[:2]
target_h = 2048
target_w = round(w * target_h / h)

# Upscale dengan Lanczos. Tidak mengarang detail baru.
result = cv2.resize(
    img, (target_w, target_h),
    interpolation=cv2.INTER_LANCZOS4
)

candidate = out / "CHAR-002_ELARA_V8_2048PX.png"
cv2.imwrite(str(candidate), result)

# QC pada tiga latar
if result.shape[2] == 4:
    rgb = cv2.cvtColor(result, cv2.COLOR_BGRA2RGBA)
    alpha = rgb[:, :, 3:4].astype(np.float32) / 255
    foreground = rgb[:, :, :3].astype(np.float32)
else:
    rgb = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)
    alpha = np.ones((*rgb.shape[:2], 1), dtype=np.float32)
    foreground = rgb.astype(np.float32)

panels = []
for value in (255, 145, 25):
    background = np.full_like(foreground, value)
    comp = foreground * alpha + background * (1 - alpha)
    panels.append(comp.clip(0, 255).astype(np.uint8))

qc = np.concatenate(panels, axis=1)
qc_path = out / "CHAR-002_ELARA_V8_QC.jpg"
cv2.imwrite(
    str(qc_path),
    cv2.cvtColor(qc, cv2.COLOR_RGB2BGR),
    [cv2.IMWRITE_JPEG_QUALITY, 96]
)

report = {
    "character": "CHAR-002 ELARA VALENCIA",
    "pipeline": "V8_LANCZOS_UPSCALE",
    "input_resolution": [w, h],
    "output_resolution": [target_w, target_h],
    "method": "OpenCV INTER_LANCZOS4",
    "alpha_preserved": bool(result.shape[2] == 4),
    "sha256": hashlib.sha256(candidate.read_bytes()).hexdigest(),
    "status": "UPSCALED_CANDIDATE_REQUIRES_QC",
    "rigging_approved": False,
    "detail_reconstruction": False
}

(out / "CHAR-002_ELARA_V8_AUDIT.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8"
)

print("=== V8 COMPLETE ===")
print(json.dumps(report, indent=2))
print("QC:", qc_path)
