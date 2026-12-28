#!/usr/bin/env python3
"""Generate QC contact sheets for THE_PHONE_BETWEEN_US image audit (2026-12-27).

READ-ONLY with respect to all source assets: this script only READS source
images and WRITES new files into QA_CONTACT_SHEETS/. It never modifies,
moves, renames, or deletes source assets, and it refuses to run if any of its
output files already exist (no overwrites, ever).

Outputs (all in QA_CONTACT_SHEETS/):
  CHAR-001_Arsen_Khayden_contact_sheet.png
  CHAR-002_Elara_Valencia_contact_sheet.png
  POC_original_contact_sheet.jpg
  POC_revised_contact_sheet.jpg
  Contact_Sheet_Manifest.json
  Contact_Sheet_Manifest.csv
"""
import csv, glob, json, math, os, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = r"C:\Users\lenip\THE_PHONE_BETWEEN_US"
OUT = os.path.join(ROOT, "QA_CONTACT_SHEETS")

def rp(rel_path):
    return os.path.join(ROOT, rel_path)

# ---------------- Source image lists (from completed asset audit) ----------------

CHAR001 = [
    # master references + duplicates + quarantine copies
    "02_CHARACTERS/Ash-Gray Executive Character Reference Board.png",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/01_MASTER_REFERENCE/Ash-Gray Executive Character Reference Board.png",
    "03_MAINTENANCE_CLEANUP/02_QUARANTINE/DOWNLOAD_DUPLICATES_20261226_233818/Ash-Gray Executive Character Reference Board.png",
    "03_MAINTENANCE_CLEANUP/02_QUARANTINE/DOWNLOAD_DUPLICATES_20261226_233818/Aloof Anime Gentleman in Monochrome.png",
    # production assets / working
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/CHAR-001_ARSEN_FULLBODY_BASE.png",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/CHAR-001_ARSEN_FULLBODY_WORKING.png",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_CLEANUP/CHAR-001_EDGE_CLEANUP_TEST.png",
    # edge refinement V2
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V2/CHAR-001_EDGE_REFINEMENT_V2.png",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V2/QC_BLACK_V2.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V2/QC_GRAY_V2.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V2/QC_WHITE_V2.jpg",
    # edge refinement V3
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V3/CHAR-001_EDGE_REFINEMENT_V3.png",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V3/QC_BLACK_V3.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V3/QC_GRAY_V3.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V3/QC_WHITE_V3.jpg",
    # edge refinement V4
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V4/CHAR-001_EDGE_REFINEMENT_V4_CANDIDATE.png",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V4/QC_BLACK_V4.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V4/QC_GRAY_V4.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V4/QC_WHITE_V4.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V4/QC_EDGE_ARMS_WAIST_V4.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V4/QC_EDGE_HAIR_V4.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V4/QC_EDGE_LEGS_SHOES_V4.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V4/QC_EDGE_SHOULDERS_V4.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/EDGE_REFINEMENT_V4/QC_SEGMENTATION_MASK.png",
    # QC test / rig prep
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/QC_TEST/CHAR-001_ALPHA_NORMALIZATION_TEST.png",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/QC_TEST/QC_DARK.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/QC_TEST/QC_GRAY.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/QC_TEST/QC_WHITE.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/04_PRODUCTION_ASSETS/WORKING/RIG_PREPARATION/14_QC_REPORTS/CHAR001_ANATOMY_ZONE_GUIDE.jpg",
    # audit reports
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/06_AUDIT_REPORTS/ARSEN_ALPHA_RESIDUE_DIAGNOSTIC.png",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/06_AUDIT_REPORTS/ARSEN_ASSET_CONTACT_SHEET.jpg",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/06_AUDIT_REPORTS/ARSEN_BOUNDING_BOX_AUDIT.png",
    "02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/06_AUDIT_REPORTS/ARSEN_EDGE_QUALITY_PREVIEW.png",
    # extracted crop + placeholder layers
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_character_crop.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Accessories.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Background.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Body.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Clothing_Details.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Eyebrows.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Eyes.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Face_Base.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Hair.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Hands.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Head.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-001_Mouth.png",
    # QC previews
    "03_PRODUCTION_EXTENSION/character-assets/QC_PREVIEW/CHAR-001_EDGE_REFINEMENT_V4_CANDIDATE_QC.jpg",
    "03_PRODUCTION_EXTENSION/character-assets/QC_PREVIEW/CHAR-001_character_crop_QC.jpg",
]

CHAR002 = [
    # master references + duplicates + quarantine copy
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/01_MASTER_REFERENCE/CHAR-002_SOURCE_REFERENCE.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/02_CHARACTER_SHEETS/Elegant Aristocratic Lady Character Sheet.png",
    "02_CHARACTERS/Elegant Aristocratic Lady Character Sheet.png",
    "03_MAINTENANCE_CLEANUP/02_QUARANTINE/DOWNLOAD_DUPLICATES_20261226_233818/Elegant Aristocratic Lady Character Sheet.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/04_PRODUCTION_ASSETS/WORKING/V9_MASTER_SOURCE/CHAR-002_MASTER_SOURCE.png",
    # working V4
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/05_WORKING/01_V4_EDGE_REFINEMENT/CHAR-002_ELARA_EDGE_REFINEMENT_V4_CANDIDATE.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/05_WORKING/01_V4_EDGE_REFINEMENT/CHAR-002_V4_EDGE_PREVIEW.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/05_WORKING/01_V4_EDGE_REFINEMENT/CHAR-002_V4_QC_TRIPLE_BACKGROUND.jpg",
    # archive V5
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/01_V5/CHAR-002_ELARA_V5_AUTO_CANDIDATE.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/01_V5/CHAR-002_V5_AUTO_EDGE.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/01_V5/CHAR-002_V5_AUTO_QC.jpg",
    # archive V6
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/02_V6/CHAR-002_ELARA_V6_TARGETED_CANDIDATE.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/02_V6/CHAR-002_V6_TARGETED_QC.jpg",
    # archive V7
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/03_V7/COORDINATE_DIAGNOSTIC/CHAR-002_SOURCE_COORDINATE_GRID.jpg",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/03_V7/FRONT_AUTO/CHAR-002_ELARA_V7_FRONT_CANDIDATE.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/03_V7/FRONT_AUTO/CHAR-002_V7_FRONT_QC.jpg",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/03_V7/FRONT_AUTO/CHAR-002_V7_FRONT_SOURCE_CROP.png",
    # archive V8
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/04_V8/CHAR-002_ELARA_V8_2048PX.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/04_V8/CHAR-002_ELARA_V8_QC.jpg",
    # archive V10 raw extraction
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_01_FRONT.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_02_THREE_QUARTER_FRONT.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_03_SIDE.png",
    "02_CHARACTERS/CHAR-002_ELARA_VALENCIA/06_ARCHIVE/05_V10_RAW_EXTRACTION/CHAR-002_ELARA_04_BACK.png",
    # extracted crop + placeholder layers
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_character_crop.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Accessories.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Background.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Body.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Clothing_Details.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Eyebrows.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Eyes.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Face_Base.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Hair.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Hands.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Head.png",
    "03_PRODUCTION_EXTENSION/character-assets/layers/CHAR-002_Mouth.png",
    # QC preview
    "03_PRODUCTION_EXTENSION/character-assets/QC_PREVIEW/CHAR-002_character_crop_QC.jpg",
]

POC_ORIGINAL = sorted(glob.glob(rp("03_PRODUCTION_EXTENSION/poc-output/frames_SC01/frame_*.png")))
POC_REVISED = sorted(glob.glob(rp("03_PRODUCTION_EXTENSION/poc-output_revised/frames_SC01_revised/frame_*.png"))) + [
    rp("03_PRODUCTION_EXTENSION/poc-output_revised/SC01_Storyboard_Frame_Inspection.png"),
]

SHEETS = [
    ("CHAR-001_Arsen_Khayden_contact_sheet.png", "PNG",
     "CHAR-001 Arsen Khayden - image asset audit contact sheet",
     "Master refs, production assets, edge refinement V2-V4, QC reports, audit reports, extracted crop, placeholder layers",
     [rp(p) for p in CHAR001]),
    ("CHAR-002_Elara_Valencia_contact_sheet.png", "PNG",
     "CHAR-002 Elara Valencia - image asset audit contact sheet",
     "Master refs, working V4, archive V5-V10 extractions, extracted crop, placeholder layers, QC preview",
     [rp(p) for p in CHAR002]),
    ("POC_original_contact_sheet.jpg", "JPEG",
     "POC original output - poc-output/frames_SC01 (superseded first POC)",
     "240 rendered frames - superseded visual-FAIL output (full reference boards on black bg), kept for QC record",
     POC_ORIGINAL),
    ("POC_revised_contact_sheet.jpg", "JPEG",
     "POC revised output - poc-output_revised/frames_SC01_revised + storyboard inspection",
     "240 rendered frames (living-room scene POC) + SC01_Storyboard_Frame_Inspection.png",
     POC_REVISED),
]

# ---------------- helpers ----------------

FONTS = [r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\tahoma.ttf"]

def load_font(sz):
    for f in FONTS:
        if os.path.exists(f):
            try:
                return ImageFont.truetype(f, sz)
            except Exception:
                pass
    return ImageFont.load_default()

def checkerboard(w, h, sq=16):
    im = Image.new("RGB", (w, h), (205, 205, 205))
    d = ImageDraw.Draw(im)
    for y in range(0, h, sq):
        for x in range(0, w, sq):
            if ((x // sq) + (y // sq)) % 2:
                d.rectangle([x, y, min(x + sq, w), min(y + sq, h)], fill=(235, 235, 235))
    return im

def fit_text(draw, text, font, max_w):
    if draw.textlength(text, font=font) <= max_w:
        return text
    s = text
    while s and draw.textlength(s + "...", font=font) > max_w:
        s = s[:-1]
    return s + "..."

def wrap_label(draw, text, font, max_w, max_lines=2):
    if draw.textlength(text, font=font) <= max_w:
        return [text]
    seps = [i for i, ch in enumerate(text) if ch in "_- ."]
    if not seps:
        mid = len(text) // 2
        l1, l2 = text[:mid], text[mid:]
    else:
        best = min(seps, key=lambda i: abs(i - len(text) // 2))
        l1, l2 = text[:best + 1], text[best + 1:]
    return [fit_text(draw, l1, font, max_w), fit_text(draw, l2, font, max_w)]

def build_sheet(filename, fmt, title, subtitle, items, box_w=260, box_h=360, cols=None):
    out_path = os.path.join(OUT, filename)
    if os.path.exists(out_path):
        sys.exit("REFUSING to overwrite existing file: " + out_path)

    # pass 1: header-only reads for sizing (no full decode kept in memory)
    metas = []
    for p in items:
        if not os.path.exists(p):
            print("  [WARN] missing source: " + p)
            continue
        try:
            with Image.open(p) as im:
                w, h = im.size
                src_fmt, src_mode = im.format, im.mode
            scale = min(box_w / w, box_h / h)
            tw, th = max(1, round(w * scale)), max(1, round(h * scale))
            metas.append({"path": p, "w": w, "h": h, "fmt": src_fmt, "mode": src_mode,
                          "bytes": os.path.getsize(p), "tw": tw, "th": th})
        except Exception as e:
            print("  [WARN] unreadable " + p + ": " + str(e))

    n = len(metas)
    if n == 0:
        sys.exit("no readable images for " + filename)
    if cols is None:
        cols = max(1, math.ceil(math.sqrt(n)))
    rows = math.ceil(n / cols)
    max_th = max(m["th"] for m in metas)

    gap, pad, header_h, label_h = 14, 18, 96, 52
    sheet_w = pad + cols * (box_w + gap)
    sheet_h = header_h + pad + rows * (max_th + label_h + gap) + pad

    sheet = Image.new("RGB", (sheet_w, sheet_h), (244, 244, 244))
    d = ImageDraw.Draw(sheet)
    d.rectangle([0, 0, sheet_w, header_h], fill=(28, 58, 110))
    d.text((pad, 12), title, font=load_font(30), fill=(255, 255, 255))
    d.text((pad, 58),
           subtitle + "   |   images: " + str(n) + "   |   grid: " + str(cols) + "x" + str(rows)
           + "   |   thumb box " + str(box_w) + "x" + str(box_h) + "px, aspect preserved"
           + "   |   checkerboard = transparency   |   #N links to manifest",
           font=load_font(16), fill=(215, 228, 245))

    f_label = load_font(15)
    f_badge = load_font(13)
    entries = []
    for idx, m in enumerate(metas):
        r, c = divmod(idx, cols)
        cx = pad + c * (box_w + gap)
        cy = header_h + pad + r * (max_th + label_h + gap)
        ox = cx + (box_w - m["tw"]) // 2
        with Image.open(m["path"]) as im:
            thumb = im.convert("RGBA").resize((m["tw"], m["th"]), Image.LANCZOS)
        cb = checkerboard(m["tw"], m["th"])
        cb.paste(thumb, (0, 0), thumb)
        sheet.paste(cb, (ox, cy))
        # index badge
        d.rectangle([cx, cy, cx + 46, cy + 20], fill=(28, 58, 110))
        d.text((cx + 4, cy + 3), "#" + str(idx + 1).zfill(3), font=f_badge, fill=(255, 255, 255))
        # readable filename label (wrapped, <= 2 lines)
        lines = wrap_label(d, os.path.basename(m["path"]), f_label, box_w - 8)
        ty = cy + m["th"] + 6
        for ln in lines:
            d.text((cx + 4, ty), ln, font=f_label, fill=(25, 25, 25))
            ty += 19
        entries.append({
            "thumbnail_index": idx + 1,
            "source_relative_path": os.path.relpath(m["path"], ROOT),
            "source_absolute_path": m["path"],
            "cell_row": r, "cell_col": c,
            "thumb_width": m["tw"], "thumb_height": m["th"],
            "source_width": m["w"], "source_height": m["h"],
            "source_format": m["fmt"], "source_mode": m["mode"],
            "source_bytes": m["bytes"],
        })
        if (idx + 1) % 60 == 0:
            print("    ... " + str(idx + 1) + "/" + str(n))

    if fmt == "PNG":
        sheet.save(out_path)
    else:
        sheet.save(out_path, "JPEG", quality=92)
    print("  [OK] " + filename + ": " + str(sheet_w) + "x" + str(sheet_h) + " px, " + str(n) + " images, grid " + str(cols) + "x" + str(rows))
    return {"filename": filename, "path": out_path, "title": title, "subtitle": subtitle,
            "image_count": n, "cols": cols, "rows": rows, "entries": entries}

# ---------------- main ----------------

if __name__ == "__main__":
    if not os.path.isdir(OUT):
        os.makedirs(OUT, exist_ok=True)

    planned = [s[0] for s in SHEETS] + ["Contact_Sheet_Manifest.json", "Contact_Sheet_Manifest.csv"]
    for f in planned:
        if os.path.exists(os.path.join(OUT, f)):
            sys.exit("REFUSING: output file already exists: " + os.path.join(OUT, f))

    print("POC original frames found: " + str(len(POC_ORIGINAL)) + " (expected 240)")
    print("POC revised frames + inspection found: " + str(len(POC_REVISED)) + " (expected 241)")

    all_sheets = []
    for filename, fmt, title, subtitle, items in SHEETS:
        print("Building " + filename + " (" + str(len(items)) + " source images)...")
        all_sheets.append(build_sheet(filename, fmt, title, subtitle, items))

    total = sum(s["image_count"] for s in all_sheets)
    manifest = {
        "project": "THE_PHONE_BETWEEN_US",
        "project_id": "PRJ-2025-001",
        "generated": "2026-12-27",
        "purpose": "Visual QC preparation - contact sheets linking every thumbnail to its exact source path",
        "root": ROOT,
        "output_directory": OUT,
        "total_images_represented": total,
        "poc_frame_images": len(POC_ORIGINAL) + (len(POC_REVISED) - 1),
        "sheets": all_sheets,
    }
    jp = os.path.join(OUT, "Contact_Sheet_Manifest.json")
    with open(jp, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    cp = os.path.join(OUT, "Contact_Sheet_Manifest.csv")
    with open(cp, "w", newline="", encoding="utf-8") as f:
        wtr = csv.writer(f)
        wtr.writerow(["contact_sheet", "thumbnail_index", "cell_row", "cell_col",
                      "source_relative_path", "thumb_w", "thumb_h",
                      "source_w", "source_h", "source_format", "source_mode", "source_bytes"])
        for s in all_sheets:
            for e in s["entries"]:
                wtr.writerow([s["filename"], e["thumbnail_index"], e["cell_row"], e["cell_col"],
                              e["source_relative_path"], e["thumb_width"], e["thumb_height"],
                              e["source_width"], e["source_height"], e["source_format"],
                              e["source_mode"], e["source_bytes"]])

    print("")
    print("Total images represented: " + str(total))
    print("Output directory: " + OUT)
    for s in all_sheets:
        print("  " + s["filename"] + " : " + str(s["image_count"]) + " images (" + str(s["cols"]) + "x" + str(s["rows"]) + ")")
    print("Manifest: Contact_Sheet_Manifest.json, Contact_Sheet_Manifest.csv")
