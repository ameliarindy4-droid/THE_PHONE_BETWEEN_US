#!/usr/bin/env python3
"""Manual Character Isolation Tool — THE PHONE BETWEEN US.

GUI tool built with Python Tkinter (standard library) + Pillow (approved).
Allows manual polygon selection around a character pose in a reference board,
generates an alpha mask, previews against checkerboard, and exports isolated PNG.

Usage:
    python manual_isolation_tool.py --image <path-to-reference-png> --character CHAR-001

Outputs are saved under:
    03_PRODUCTION_EXTENSION/character-assets/manual-isolation/

No semantic segmentation is performed. All isolation is manual via polygon drawing.
Original reference images are never overwritten.
"""

import json
import math
import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from pathlib import Path
from datetime import datetime, timezone
from PIL import Image, ImageDraw, ImageTk


class IsolationTool:
    """Manual polygon-based character isolation tool."""

    def __init__(self, root, image_path, character_id, project_root):
        self.root = root
        self.image_path = Path(image_path).resolve()
        self.character_id = character_id
        self.project_root = Path(project_root).resolve()

        # Output directory
        self.iso_dir = self.project_root / "03_PRODUCTION_EXTENSION" / "character-assets" / "manual-isolation"
        self.iso_dir.mkdir(parents=True, exist_ok=True)

        # Load source image
        self.source_image = Image.open(self.image_path).convert("RGBA")
        self.src_w, self.src_h = self.source_image.size

        # Polygon state
        self.polygon_points = []  # list of (x, y) in source image coordinates
        self.dragging_point = None  # index of point being dragged
        self.show_polygon = True

        # Zoom and pan state
        self.zoom = 1.0
        self.pan_x = 0
        self.pan_y = 0
        self.canvas_offset_x = 0
        self.canvas_offset_y = 0

        # Canvas display image (resized for zoom)
        self.display_image = None
        self.display_photo = None

        # Checkerboard pattern for transparency preview
        self.checker_size = 20
        self.checker_colors = [(240, 240, 240), (220, 220, 220)]

        self._setup_ui()
        self._load_image()
        self._redraw()

    def _setup_ui(self):
        self.root.title(f"Character Isolation — {self.character_id}")
        self.root.geometry("1200x800")

        # Menu bar
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Open Image", command=self._open_image)
        file_menu.add_command(label="Export Isolated PNG", command=self._export_isolated)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        edit_menu = tk.Menu(menubar, tearoff=0)
        edit_menu.add_command(label="Clear Polygon", command=self._clear_polygon)
        edit_menu.add_command(label="Undo Last Point", command=self._undo_point)
        menubar.add_cascade(label="Edit", menu=edit_menu)

        view_menu = tk.Menu(menubar, tearoff=0)
        view_menu.add_command(label="Zoom In", command=self._zoom_in)
        view_menu.add_command(label="Zoom Out", command=self._zoom_out)
        view_menu.add_command(label="Fit to Window", command=self._fit_to_window)
        menubar.add_cascade(label="View", menu=view_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Instructions", command=self._show_instructions)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

        # Top info bar
        self.info_var = tk.StringVar()
        self.info_label = tk.Label(self.root, textvariable=self.info_var, relief=tk.SUNKEN, anchor=tk.W)
        self.info_label.pack(side=tk.BOTTOM, fill=tk.X)

        # Button bar
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        tk.Button(btn_frame, text="Clear Polygon", command=self._clear_polygon, bg="#ff6b6b", fg="white").pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame, text="Undo Point", command=self._undo_point, bg="#feca57", fg="black").pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame, text="Preview Mask", command=self._preview_mask, bg="#48dbfb", fg="black").pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame, text="Export PNG", command=self._export_isolated, bg="#2ed573", fg="white").pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame, text="Zoom In (+)", command=self._zoom_in).pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame, text="Zoom Out (-)", command=self._zoom_out).pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame, text="Fit", command=self._fit_to_window).pack(side=tk.LEFT, padx=2)

        # Canvas with scrollbars
        canvas_frame = tk.Frame(self.root)
        canvas_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.canvas = tk.Canvas(canvas_frame, bg="#1e1e1e", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        v_scroll = tk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        h_scroll = tk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)

        self.canvas.config(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)

        # Mouse bindings
        self.canvas.bind("<Button-1>", self._on_click)
        self.canvas.bind("<B1-Motion>", self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<MouseWheel>", self._on_wheel)
        self.canvas.bind("<Button-4>", self._on_wheel)  # Linux
        self.canvas.bind("<Button-5>", self._on_wheel)  # Linux
        self.canvas.bind("<Configure>", self._on_resize)

        self._update_info()

    def _load_image(self):
        """Load and prepare the source image for display."""
        self.display_image = self.source_image.copy()
        self._update_display()

    def _update_display(self):
        """Resize image according to current zoom and update photo."""
        if self.source_image is None:
            return
        disp_w = max(1, int(self.src_w * self.zoom))
        disp_h = max(1, int(self.src_h * self.zoom))
        self.display_image = self.source_image.resize((disp_w, disp_h), Image.LANCZOS)
        self.display_photo = ImageTk.PhotoImage(self.display_image)

    def _redraw(self):
        """Redraw the canvas with background, image, polygon, and points."""
        self.canvas.delete("all")
        if self.display_photo is None:
            return

        # Draw checkerboard background behind the image
        disp_w = self.display_image.width
        disp_h = self.display_image.height
        self.canvas.config(scrollregion=(0, 0, disp_w, disp_h))

        # Draw checkerboard pattern on canvas
        cw = int(self.checker_size * self.zoom)
        for y in range(0, disp_h, cw * 2):
            for x in range(0, disp_w, cw * 2):
                color1 = "#f0f0f0"
                color2 = "#dcdcdc"
                self.canvas.create_rectangle(x, y, x + cw, y + cw, fill=color1, outline="")
                self.canvas.create_rectangle(x + cw, y, x + cw * 2, y + cw, fill=color2, outline="")
                self.canvas.create_rectangle(x, y + cw, x + cw, y + cw * 2, fill=color2, outline="")
                self.canvas.create_rectangle(x + cw, y + cw, x + cw * 2, y + cw * 2, fill=color1, outline="")

        # Draw the image
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.display_photo)

        # Draw polygon
        if len(self.polygon_points) > 0:
            # Convert source coords to display coords
            disp_points = [(int(x * self.zoom), int(y * self.zoom)) for x, y in self.polygon_points]

            # Draw filled polygon with semi-transparent overlay
            if len(disp_points) >= 3:
                self.canvas.create_polygon(
                    [coord for pt in disp_points for coord in pt],
                    fill="#4caf50", stipple="gray50", outline="#2e7d32", width=2, tags="polygon"
                )

            # Draw edges and points
            for i, (dx, dy) in enumerate(disp_points):
                # Point marker
                r = 6
                self.canvas.create_oval(dx - r, dy - r, dx + r, dy + r, fill="#ff6b6b", outline="white", width=2, tags="point")
                self.canvas.create_text(dx + 8, dy - 8, text=str(i + 1), fill="#ff6b6b", font=("Arial", 10, "bold"), tags="point")

            # Edges
            for i in range(len(disp_points)):
                x1, y1 = disp_points[i]
                x2, y2 = disp_points[(i + 1) % len(disp_points)]
                self.canvas.create_line(x1, y1, x2, y2, fill="#2e7d32", width=2, tags="edge")

            # Close line indicator
            if len(disp_points) >= 3:
                x1, y1 = disp_points[-1]
                x2, y2 = disp_points[0]
                self.canvas.create_line(x1, y1, x2, y2, fill="#2e7d32", width=1, dash=(4, 4), tags="edge")

        self.canvas.tag_raise("point")
        self._update_info()

    def _update_info(self):
        """Update the info bar with current state."""
        n = len(self.polygon_points)
        status = f"Image: {self.image_path.name} | {self.src_w}×{self.src_h} | "
        status += f"Zoom: {self.zoom:.1f}x | Polygon points: {n}"
        if n >= 3:
            status += " | Ready to preview/export"
        else:
            status += " | Need 3+ points"
        self.info_var.set(status)

    # --- Mouse interaction ---

    def _canvas_to_source(self, cx, cy):
        """Convert canvas coordinates to source image coordinates."""
        return (cx / self.zoom, cy / self.zoom)

    def _source_to_canvas(self, sx, sy):
        """Convert source image coordinates to canvas coordinates."""
        return (sx * self.zoom, sy * self.zoom)

    def _on_click(self, event):
        """Handle mouse click: add point or drag existing point."""
        cx, cy = event.x, event.y
        sx, sy = self._canvas_to_source(cx, cy)

        # Check if clicking near an existing point (to drag it)
        if len(self.polygon_points) > 0:
            nearest_idx = self._nearest_point(sx, sy)
            if nearest_idx is not None:
                px, py = self.polygon_points[nearest_idx]
                dist = math.hypot(sx - px, sy - py)
                if dist < 15 / self.zoom:  # 15px in source coords
                    self.dragging_point = nearest_idx
                    return

        # Otherwise add a new point
        if sx < 0 or sx > self.src_w or sy < 0 or sy > self.src_h:
            return  # outside image bounds
        self.polygon_points.append((sx, sy))
        self.dragging_point = None
        self._redraw()

    def _on_drag(self, event):
        """Handle drag: move a polygon point."""
        if self.dragging_point is None:
            return
        sx, sy = self._canvas_to_source(event.x, event.y)
        # Clamp to image bounds
        sx = max(0, min(self.src_w, sx))
        sy = max(0, min(self.src_h, sy))
        self.polygon_points[self.dragging_point] = (sx, sy)
        self._redraw()

    def _on_release(self, event):
        self.dragging_point = None

    def _on_motion(self, event):
        """Update cursor info on motion."""
        pass

    def _on_wheel(self, event):
        """Handle mouse wheel zoom."""
        if event.num == 5 or event.delta < 0:
            self._zoom_out()
        else:
            self._zoom_in()

    def _on_resize(self, event):
        self._redraw()

    def _nearest_point(self, sx, sy):
        """Find index of nearest polygon point to (sx, sy)."""
        if not self.polygon_points:
            return None
        best_idx = None
        best_dist = float("inf")
        for i, (px, py) in enumerate(self.polygon_points):
            dist = math.hypot(sx - px, sy - py)
            if dist < best_dist:
                best_dist = dist
                best_idx = i
        return best_idx

    # --- Actions ---

    def _clear_polygon(self):
        self.polygon_points = []
        self.dragging_point = None
        self._redraw()

    def _undo_point(self):
        if self.polygon_points:
            self.polygon_points.pop()
            self.dragging_point = None
            self._redraw()

    def _zoom_in(self):
        self.zoom = min(4.0, self.zoom * 1.25)
        self._update_display()
        self._redraw()

    def _zoom_out(self):
        self.zoom = max(0.25, self.zoom / 1.25)
        self._update_display()
        self._redraw()

    def _fit_to_window(self):
        self.root.update_idletasks()
        canvas_w = self.canvas.winfo_width()
        canvas_h = self.canvas.winfo_height()
        if canvas_w < 50 or canvas_h < 50:
            return
        zoom_w = canvas_w / self.src_w
        zoom_h = canvas_h / self.src_h
        self.zoom = min(zoom_w, zoom_h, 1.0) * 0.95
        self._update_display()
        self._redraw()

    def _open_image(self):
        path = filedialog.askopenfilename(
            title="Open Character Reference",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
        )
        if path:
            self.image_path = Path(path)
            self.source_image = Image.open(self.image_path).convert("RGBA")
            self.src_w, self.src_h = self.source_image.size
            self.polygon_points = []
            self.zoom = 1.0
            self._update_display()
            self._redraw()

    def _preview_mask(self):
        """Preview the isolated character with alpha mask on checkerboard."""
        if len(self.polygon_points) < 3:
            messagebox.showwarning("Not enough points", "Draw a polygon with at least 3 points first.")
            return

        mask = self._generate_mask()
        # Composite source with mask alpha on checkerboard
        preview = self._apply_mask_to_preview(mask)

        # Show in a new window
        preview_win = tk.Toplevel(self.root)
        preview_win.title(f"Mask Preview — {self.character_id}")
        preview_win.geometry("900x700")

        c_frame = tk.Frame(preview_win)
        c_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        c = tk.Canvas(c_frame, bg="#1e1e1e")
        c.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        pw, ph = preview.size
        c.config(scrollregion=(0, 0, pw, ph))
        photo = ImageTk.PhotoImage(preview)
        c.create_image(0, 0, anchor=tk.NW, image=photo)
        c.photo = photo  # keep reference

        tk.Label(preview_win, text="Green = isolated character. Transparent areas show checkerboard.",
                 relief=tk.SUNKEN, anchor=tk.W).pack(side=tk.BOTTOM, fill=tk.X)

    def _generate_mask(self):
        """Generate an alpha mask image (L mode) from the polygon."""
        mask = Image.new("L", (self.src_w, self.src_h), 0)
        draw = ImageDraw.Draw(mask)
        if len(self.polygon_points) >= 3:
            draw.polygon(self.polygon_points, fill=255)
        return mask

    def _apply_mask_to_preview(self, mask):
        """Apply mask alpha to source image for preview (checkerboard background)."""
        result = Image.new("RGBA", (self.src_w, self.src_h), (0, 0, 0, 0))
        src = self.source_image
        for y in range(self.src_h):
            for x in range(self.src_w):
                alpha = mask.getpixel((x, y))
                r, g, b, _ = src.getpixel((x, y))
                result.putpixel((x, y), (r, g, b, alpha))

        # Composite onto checkerboard for preview
        preview = Image.new("RGB", (self.src_w, self.src_h), (240, 240, 240))
        pdraw = ImageDraw.Draw(preview)
        cs = 40
        for y in range(0, self.src_h, cs * 2):
            for x in range(0, self.src_w, cs * 2):
                pdraw.rectangle([x, y, x + cs, y + cs], fill=(240, 240, 240))
                pdraw.rectangle([x + cs, y, x + cs * 2, y + cs], fill=(220, 220, 220))
                pdraw.rectangle([x, y + cs, x + cs, y + cs * 2], fill=(220, 220, 220))
                pdraw.rectangle([x + cs, y + cs, x + cs * 2, y + cs * 2], fill=(240, 240, 240))

        preview.paste(result, (0, 0), result)
        # Downscale for preview if too large
        if preview.width > 1200 or preview.height > 900:
            preview.thumbnail((1200, 900), Image.LANCZOS)
        return preview

    def _export_isolated(self):
        """Export the isolated character as PNG with transparent background."""
        if len(self.polygon_points) < 3:
            messagebox.showwarning("Not enough points", "Draw a polygon with at least 3 points first.")
            return

        mask = self._generate_mask()

        # Create isolated image: source RGB + mask alpha
        isolated = Image.new("RGBA", (self.src_w, self.src_h), (0, 0, 0, 0))
        src = self.source_image
        for y in range(self.src_h):
            for x in range(self.src_w):
                alpha = mask.getpixel((x, y))
                if alpha > 0:
                    r, g, b, _ = src.getpixel((x, y))
                    isolated.putpixel((x, y), (r, g, b, alpha))

        # Compute bounding box of non-transparent pixels
        bbox = isolated.getbbox()
        if bbox is None:
            messagebox.showerror("Empty result", "The polygon encloses no visible pixels. Try again.")
            return
        left, top, right, bottom = bbox

        # Ask for export filename
        default_name = f"{self.character_id}_isolated_pose.png"
        export_path = filedialog.asksaveasfilename(
            title="Export Isolated Character",
            initialdir=str(self.iso_dir),
            initialfile=default_name,
            defaultextension=".png",
            filetypes=[("PNG files", "*.png")]
        )
        if not export_path:
            return

        export_path = Path(export_path)
        isolated.save(export_path, format="PNG")

        # Save metadata
        meta = {
            "character_id": self.character_id,
            "source_image": str(self.image_path),
            "source_size": [self.src_w, self.src_h],
            "export_path": str(export_path),
            "export_size": [isolated.width, isolated.height],
            "bounding_box": {"left": left, "top": top, "right": right, "bottom": bottom},
            "polygon_points": [{"x": round(p[0], 2), "y": round(p[1], 2)} for p in self.polygon_points],
            "polygon_point_count": len(self.polygon_points),
            "exported_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
            "tool": "manual_isolation_tool.py",
            "method": "manual_polygon_alpha_mask",
            "note": "Manual isolation — no semantic segmentation performed. Original reference image preserved.",
        }

        meta_path = export_path.with_suffix(".json")
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2, ensure_ascii=False)

        # Also save the mask image
        mask_path = export_path.with_stem(export_path.stem + "_mask")
        mask.save(mask_path, format="PNG")

        # Validate
        validation = self._validate_export(export_path)

        messagebox.showinfo(
            "Export Complete",
            f"Exported: {export_path.name}\n"
            f"Size: {isolated.width}×{isolated.height}\n"
            f"Bounding box: {left},{top},{right},{bottom}\n"
            f"Polygon points: {len(self.polygon_points)}\n"
            f"Validation: {validation['status']}\n"
            f"Metadata: {meta_path.name}\n"
            f"Mask: {mask_path.name}"
        )

    def _validate_export(self, path):
        """Validate exported PNG for transparency and bounding box."""
        try:
            img = Image.open(path).convert("RGBA")
            w, h = img.size
            alpha_bbox = img.getbbox()
            opaque_count = 0
            transparent_count = 0
            for y in range(h):
                for x in range(w):
                    if img.getpixel((x, y))[3] > 0:
                        opaque_count += 1
                    else:
                        transparent_count += 1
            total = w * h
            return {
                "status": "PASS" if alpha_bbox and opaque_count > 0 else "FAIL",
                "size": [w, h],
                "opaque_pixels": opaque_count,
                "transparent_pixels": transparent_count,
                "opaque_percentage": round(100 * opaque_count / total, 2) if total > 0 else 0,
                "has_transparency": transparent_count > 0,
                "bounding_box": alpha_bbox,
            }
        except Exception as e:
            return {"status": "ERROR", "error": str(e)}

    def _show_instructions(self):
        """Show usage instructions."""
        instructions = """CHARACTER ISOLATION TOOL — INSTRUCTIONS

1. LOAD IMAGE
   - File > Open Image, or the image loads automatically on startup.
   - Open the original Arsen or Elara reference board PNG.

2. DRAW POLYGON
   - Click around the character to place polygon points.
   - Click once per point around the character's outline.
   - You need at least 3 points to form a polygon.
   - Points are numbered in order.

3. ADJUST POLYGON
   - Drag any numbered point to reposition it.
   - "Undo Point" removes the last point added.
   - "Clear Polygon" starts over.

4. PREVIEW
   - Click "Preview Mask" to see the isolated character
     against a checkerboard background.
   - Green overlay shows the selected polygon area.

5. EXPORT
   - Click "Export PNG" to save the isolated character
     with a transparent background.
   - A metadata JSON and mask PNG are saved alongside.

6. GUIDELINES
   - Select ONE usable character pose per export.
   - Do not fabricate missing body parts.
   - Do not redraw or regenerate character details.
   - Original reference images are never overwritten.
   - Export to: 03_PRODUCTION_EXTENSION/character-assets/manual-isolation/

7. NEXT STEPS
   - After exporting isolated Arsen and Elara poses,
     use them as character assets for animation production.
   - Pillow cannot perform semantic segmentation — this
     manual tool is the only isolation method available.
"""

        win = tk.Toplevel(self.root)
        win.title("Instructions")
        win.geometry("700x600")
        text = tk.Text(win, wrap=tk.WORD, padx=10, pady=10)
        text.pack(fill=tk.BOTH, expand=True)
        text.insert(tk.END, instructions)
        text.config(state=tk.DISABLED)


def main():
    if len(sys.argv) < 2:
        # Default: open with a file dialog
        root = tk.Tk()
        app = IsolationTool(root, None, "CHAR-UNKNOWN", Path.cwd())
        root.mainloop()
        return

    image_path = None
    character_id = "CHAR-UNKNOWN"
    project_root = Path.cwd()

    i = 1
    while i < len(sys.argv):
        if sys.argv[i] == "--image" and i + 1 < len(sys.argv):
            image_path = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "--character" and i + 1 < len(sys.argv):
            character_id = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "--project" and i + 1 < len(sys.argv):
            project_root = Path(sys.argv[i + 1]).resolve()
            i += 2
        else:
            i += 1

    root = tk.Tk()
    app = IsolationTool(root, image_path, character_id, project_root)
    root.mainloop()


if __name__ == "__main__":
    main()