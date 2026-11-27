"""Generate high-resolution technical blueprint diagrams (`diagram_5` & `diagram_6`) for
Option A: Recessed Gothic Mortise & Tenon + Captive Double-Shear M5 + Universal `95A TPU`
Snap-On Bumper Sleeve (`U_SPLIT = -225.0 mm`, optimized for `354 x 370 mm` bed!).
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ART_DIR = Path("/home/alex/.gemini/antigravity/brain/da22fc7a-b146-4289-bc6a-5bada72034c3")
DOC_IMG_DIR = Path("/home/alex/Downloads/Pannier/docs/images")
DOC_IMG_DIR.mkdir(parents=True, exist_ok=True)


def get_font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/TTF/DejaVuSans.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


F_TITLE = get_font(25, bold=True)
F_SUB = get_font(19, bold=True)
F_DIM = get_font(15, bold=True)
F_NOTE = get_font(14, bold=False)
F_SMALL = get_font(13, bold=False)

BG = (250, 251, 253)
PANEL_BG = (255, 255, 255)
BORDER = (210, 218, 228)
UPPER_FILL = (42, 62, 84)
FOOT_FILL = (72, 96, 120)
TPU_FILL = (28, 32, 38)
TPU_ACCENT = (122, 42, 168)
BRASS_FILL = (214, 168, 56)
STEEL_FILL = (155, 165, 176)
GAP_FILL = (224, 242, 254)
OUTLINE = (20, 26, 34)
DIM_BLUE = (15, 92, 186)
DIM_ORANGE = (204, 82, 0)
SAFE_GREEN = (20, 132, 68)
LOCK_RED = (196, 38, 48)


def draw_arrow(draw: ImageDraw.ImageDraw, p1, p2, color=DIM_BLUE, width=2, head=9, both=True):
    draw.line([p1, p2], fill=color, width=width)
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy)
    if L < 1e-3:
        return
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    a2 = [
        p2,
        (p2[0] - ux * head + px * head * 0.42, p2[1] - uy * head + py * head * 0.42),
        (p2[0] - ux * head - px * head * 0.42, p2[1] - uy * head - py * head * 0.42),
    ]
    draw.polygon(a2, fill=color)
    if both:
        a1 = [
            p1,
            (p1[0] + ux * head + px * head * 0.42, p1[1] + uy * head + py * head * 0.42),
            (p1[0] + ux * head - px * head * 0.42, p1[1] + uy * head - py * head * 0.42),
        ]
        draw.polygon(a1, fill=color)


def pill(draw: ImageDraw.ImageDraw, center, text, color=DIM_BLUE, font=F_DIM, bg=(255, 255, 255)):
    bb = draw.textbbox((0, 0), text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    cx, cy = center
    pad_x, pad_y = 7, 4
    rect = [cx - tw // 2 - pad_x, cy - th // 2 - pad_y, cx + tw // 2 + pad_x, cy + th // 2 + pad_y]
    draw.rounded_rectangle(rect, radius=5, fill=bg, outline=color, width=2)
    draw.text((cx - tw // 2, cy - th // 2 - 1), text, fill=color, font=font)


def make_diagram_5():
    W, H = 1800, 1140
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.text((40, 22), "DIAGRAM 5: RECESSED GOTHIC JOINT + REMOVABLE 95A TPU BUMPER SLEEVE", fill=OUTLINE, font=F_TITLE)
    d.text((40, 58), "Split at Authentic OEM Bumper Zone (u = -225 mm) • 48 mm Recessed Snap Belt • Captive Double-Shear 2x M5 Joint", fill=(80, 90, 105), font=F_NOTE)

    # Left Panel: Longitudinal Cutaway Section (`s = -20 .. +58 mm`)
    d.rounded_rectangle([35, 92, 985, 1100], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((60, 110), "A. Longitudinal Cutaway: Recessed ASA Core + Snap-On TPU Sleeve", fill=OUTLINE, font=F_SUB)

    ox, oy = 530, 362
    sc = 9.5  # px per mm

    def pt_ls(x_mm, s_mm):
        return (ox + x_mm * sc, oy + s_mm * sc)

    # 1. Upper Arch (`s = -19..0` with +1.1 mm retention collar at s=-8..-5.8, recessed belt s=-4..0, + tenon s=0..40)
    upper_poly = [
        pt_ls(-7.0, -19), pt_ls(7.0, -19),
        pt_ls(10.9, -8.0), pt_ls(10.9, -5.8), pt_ls(9.8, -4.0), pt_ls(9.8, 0.0),
        pt_ls(6.0, 0.0), pt_ls(6.0, 38.4), pt_ls(4.9, 40.0),
        pt_ls(-4.9, 40.0), pt_ls(-6.0, 38.4), pt_ls(-6.0, 0.0),
        pt_ls(-15.4, 0.0), pt_ls(-15.4, -4.0), pt_ls(-16.5, -5.8), pt_ls(-16.5, -8.0),
    ]
    d.polygon(upper_poly, fill=UPPER_FILL, outline=OUTLINE)

    # Slip gap inside socket
    gap_poly = [
        pt_ls(-6.2, 0), pt_ls(-6.0, 0), pt_ls(-6.0, 38.4), pt_ls(-4.9, 40.0),
        pt_ls(4.9, 40.0), pt_ls(6.0, 38.4), pt_ls(6.0, 0), pt_ls(6.2, 0),
        pt_ls(6.2, 40.8), pt_ls(-6.2, 40.8),
    ]
    d.polygon(gap_poly, fill=GAP_FILL)

    # 2. Lower Foot (`s = 0..+44` recessed belt, `45.8..48` lower retention collar, `48..62` taper)
    foot_poly = [
        pt_ls(-15.4, 0.25), pt_ls(-6.2, 0.25), pt_ls(-6.2, 40.8), pt_ls(6.2, 40.8),
        pt_ls(6.2, 0.25), pt_ls(9.8, 0.25), pt_ls(9.8, 44.0),
        pt_ls(10.9, 45.8), pt_ls(10.9, 48.0), pt_ls(6.7, 62.0),
        pt_ls(-6.7, 62.0), pt_ls(-16.5, 48.0), pt_ls(-16.5, 45.8), pt_ls(-15.4, 44.0),
    ]
    d.polygon(foot_poly, fill=FOOT_FILL, outline=OUTLINE)

    # 3. Removable 95A TPU Snap-On Bumper Sleeve (`s = -9.0 .. +49.0`, 58.0 mm long, symmetric!)
    tpu_left = [
        pt_ls(-17.4, -9.0), pt_ls(-16.65, -9.0), pt_ls(-16.65, -5.4), pt_ls(-15.55, -3.6),
        pt_ls(-15.55, 43.6), pt_ls(-16.65, 45.4), pt_ls(-16.65, 49.0), pt_ls(-17.4, 49.0),
        pt_ls(-18.5, 45.8), pt_ls(-18.5, -5.8),
    ]
    tpu_right = [
        pt_ls(11.8, -9.0), pt_ls(11.05, -9.0), pt_ls(11.05, -5.4), pt_ls(9.95, -3.6),
        pt_ls(9.95, 3.0), pt_ls(11.2, 5.0), pt_ls(11.2, 35.0), pt_ls(9.95, 37.0),
        pt_ls(9.95, 43.6), pt_ls(11.05, 45.4), pt_ls(11.05, 49.0), pt_ls(11.8, 49.0),
        pt_ls(12.9, 45.8), pt_ls(12.9, -5.8),
    ]
    d.polygon(tpu_left, fill=TPU_FILL, outline=TPU_ACCENT)
    d.polygon(tpu_right, fill=TPU_FILL, outline=TPU_ACCENT)

    # 4. Two Double-Shear M5 Bolts + Captive Brass Inserts (100% trapped inside TPU sleeve!)
    for sb in (11.5, 29.5):
        d.rectangle([pt_ls(-15.4, sb - 2.7), pt_ls(9.8, sb + 2.7)], fill=(238, 242, 246), outline=OUTLINE)
        d.rectangle([pt_ls(8.2, sb - 4.8), pt_ls(9.9, sb + 4.8)], fill=PANEL_BG, outline=OUTLINE)
        d.rectangle([pt_ls(-15.4, sb - 3.3), pt_ls(-7.6, sb + 3.3)], fill=BRASS_FILL, outline=OUTLINE, width=2)
        d.rectangle([pt_ls(-14.8, sb - 2.4), pt_ls(8.2, sb + 2.4)], fill=STEEL_FILL, outline=OUTLINE, width=2)
        d.rounded_rectangle([pt_ls(8.2, sb - 4.3), pt_ls(10.8, sb + 4.3)], radius=3, fill=STEEL_FILL, outline=OUTLINE, width=2)
        d.rectangle([pt_ls(-7.6, sb - 5.0), pt_ls(-6.2, sb - 2.7)], fill=(215, 245, 225), outline=SAFE_GREEN, width=2)
        d.rectangle([pt_ls(-7.6, sb + 2.7), pt_ls(-6.2, sb + 5.0)], fill=(215, 245, 225), outline=SAFE_GREEN, width=2)

    # Callouts on Panel A
    draw_arrow(d, (210, oy - 65), pt_ls(-16.0, -6.9), color=TPU_ACCENT, both=False)
    pill(d, (205, oy - 88), "+1.1 mm Upper & Lower Snap Lips", color=TPU_ACCENT, font=F_SMALL)

    draw_arrow(d, (205, oy), pt_ls(-15.4, 0.0), color=SAFE_GREEN, both=False)
    pill(d, (195, oy - 24), "Flush 385 mm^2 Shoulder (u = -225)", color=SAFE_GREEN, font=F_SMALL)

    draw_arrow(d, (195, oy + 11.5 * sc - 35), pt_ls(-11.5, 11.5 - 3.3), color=DIM_ORANGE, both=False)
    pill(d, (195, oy + 11.5 * sc - 56), "M5x8 Brass Insert (Trapped by TPU!)", color=DIM_ORANGE, font=F_SMALL)

    draw_arrow(d, (200, oy + 29.5 * sc + 55), pt_ls(-6.9, 29.5 + 4.2), color=SAFE_GREEN, both=False)
    pill(d, (200, oy + 29.5 * sc + 75), "1.4 mm Solid Captive Stop Wall", color=SAFE_GREEN, font=F_SMALL)

    # Right-side dimensions: 58.0 mm TPU Sleeve & 40.0 mm Tenon
    xr_tpu = 815
    d.line([pt_ls(12.9, -9.0), (xr_tpu + 8, oy - 9.0 * sc)], fill=TPU_ACCENT, width=1)
    d.line([pt_ls(12.9, 49.0), (xr_tpu + 8, oy + 49.0 * sc)], fill=TPU_ACCENT, width=1)
    draw_arrow(d, (xr_tpu, oy - 9.0 * sc), (xr_tpu, oy + 49.0 * sc), color=TPU_ACCENT)
    pill(d, (xr_tpu + 82, oy + 20.0 * sc), "58.0 mm\n95A TPU\nSleeve", color=TPU_ACCENT, font=F_SMALL)

    xr_ten = 710
    draw_arrow(d, (xr_ten, oy), (xr_ten, oy + 40.0 * sc), color=DIM_BLUE)
    pill(d, (xr_ten + 46, oy + 35.0 * sc), "40 mm Tenon", color=DIM_BLUE, font=F_SMALL)

    draw_arrow(d, (658, oy + 15.0 * sc), pt_ls(11.0, 11.5), color=LOCK_RED, both=False)
    pill(d, (718, oy + 15.0 * sc), "Hidden M5 Screw\nin TPU Relief Flute", color=LOCK_RED, font=F_SMALL)

    # Bottom summary box on Panel A
    d.rounded_rectangle([58, 975, 962, 1082], radius=8, fill=(242, 246, 251), outline=BORDER)
    d.text((78, 986), "HOW THE SNAP-ON 95A TPU BUMPER SLEEVE IMPROVES THE JOINT:", fill=OUTLINE, font=F_DIM)
    d.text((78, 1012), "1. Slides up over the 13x22 mm dropout foot & clicks into the 48 mm recessed belt across BOTH halves.", fill=OUTLINE, font=F_SMALL)
    d.text((78, 1034), "2. Damps pannier lower-hook rattle, seals out water/grit, & physically traps both M5 bolts inside!", fill=OUTLINE, font=F_SMALL)
    d.text((78, 1056), "3. Pull sleeve down 60 mm anytime to access the 2x M5 screws and swap Short / Std / Tall feet.", fill=SAFE_GREEN, font=F_SMALL)

    # Right Panel: Transverse Cross-Section A-A (`~29.6 x 37.8 mm` Total Profile)
    d.rounded_rectangle([1005, 92, 1765, 1100], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((1030, 110), "B. Section A-A: Universal Symmetric 95A TPU Jacket", fill=OUTLINE, font=F_SUB)

    cx, cy = 1410, 515
    sc2 = 13.8

    def pt_cs(x_mm, z_mm):
        return (cx + x_mm * sc2, cy - z_mm * sc2)

    def gothic_pts(xi, xo, zf, zp, ap):
        xm = 0.5 * (xi + xo)
        return [
            pt_cs(xi, -zf), pt_cs(xm - ap, -zp), pt_cs(xm + ap, -zp), pt_cs(xo, -zf),
            pt_cs(xo, zf), pt_cs(xm + ap, zp), pt_cs(xm - ap, zp), pt_cs(xi, zf),
        ]

    # Outer 95A TPU Jacket (-18.5..+12.9 -> 31.4, or 29.6 at bevels; z = +/-18.9)
    d.polygon(gothic_pts(-18.5, 12.9, 11.0, 18.9, 2.8), fill=TPU_FILL, outline=TPU_ACCENT)
    # ASA Recessed Cuff (-15.4..+9.8 -> 25.2 mm; z = +/-15.8)
    d.polygon(gothic_pts(-15.4, 9.8, 9.0, 15.8, 2.1), fill=FOOT_FILL, outline=OUTLINE)
    # Female Socket (-6.2..+6.2)
    d.polygon(gothic_pts(-6.2, 6.2, 7.0, 12.4, 1.3), fill=GAP_FILL, outline=DIM_BLUE)
    # Male Tenon (-6.0..+6.0)
    d.polygon(gothic_pts(-6.0, 6.0, 6.8, 12.2, 1.3), fill=UPPER_FILL, outline=OUTLINE)
    # Internal TPU Screw-Head Relief Flute (+9.8..+11.2, z = -5.2..+5.2)
    d.rectangle([pt_cs(9.8, 5.2), pt_cs(11.3, -5.2)], fill=GAP_FILL, outline=TPU_ACCENT)

    pill(d, (cx, cy), "ASA Tenon\n12.0 x 24.4 mm", color=(255, 255, 255), font=F_SMALL, bg=UPPER_FILL)

    y_wdim = cy - 22.8 * sc2
    draw_arrow(d, (cx - 18.5 * sc2, y_wdim), (cx + 12.9 * sc2, y_wdim), color=TPU_ACCENT)
    pill(d, (cx - 2.8 * sc2, y_wdim - 24), "31.4 mm Outer TPU Cuff (25.2 mm ASA Core)", color=TPU_ACCENT, font=F_SMALL)

    draw_arrow(d, (1545, 265), pt_cs(3.5, 10.2), color=SAFE_GREEN, both=False)
    pill(d, (1505, 242), "49-deg Gothic Socket (0 Internal Supports!)", color=SAFE_GREEN, font=F_SMALL)

    x_hdim = cx + 16.0 * sc2
    draw_arrow(d, (x_hdim, cy - 18.9 * sc2), (x_hdim, cy + 18.9 * sc2), color=DIM_ORANGE)
    pill(d, (x_hdim + 56, cy), "37.8 mm\nTPU OD", color=DIM_ORANGE, font=F_SMALL)

    d.rounded_rectangle([1030, 825, 1740, 1082], radius=8, fill=(242, 246, 251), outline=BORDER)
    d.text((1050, 838), "UNIVERSAL 95A TPU SLEEVE & ASA JOINT SPECS:", fill=OUTLINE, font=F_DIM)
    notes = [
        "• Universal Symmetry: Top-to-bottom & fore-aft symmetric — 1 file fits Left & Right!",
        "• Vertical TPU Print: Prints standing on Z=0 (58 mm tall) with 0 mm^2 overhangs.",
        "• Recommended TPU Slicer Settings: 95A TPU, 3-4 walls, 25% gyroid (~24 g each).",
        "• ASA Male Tenon: 12.0 x 24.4 x 40.0 mm (Z_lat = 468 mm^3 — 2.8x baseline foot!).",
        "• ASA Female Socket: 12.4 x 24.8 x 40.8 mm (0.20 mm/side slip fit + 0.8 mm tip gap).",
        "• Hardware per Foot: 2x M5x22 or M5x25 button/low-head screws + 2x M5x8 brass inserts.",
    ]
    for idx, line in enumerate(notes):
        d.text((1050, 868 + idx * 33), line, fill=OUTLINE, font=F_SMALL)

    for out_dir in (DOC_IMG_DIR, ART_DIR):
        img.save(out_dir / "diagram_5_modular_joint_anatomy.png")


def make_diagram_6():
    W, H = 1800, 1040
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.text((40, 24), "DIAGRAM 6: SINGLE-PLATE 354 x 370 mm BED LAYOUT & SWAPPABLE FEET", fill=OUTLINE, font=F_TITLE)
    d.text((40, 60), "On your 354 x 370 mm bed, ALL 3 ASA arch pieces print flat on ONE build plate, while the 2x 95A TPU sleeves print vertically!", fill=(80, 90, 105), font=F_NOTE)

    # Left Panel: 354 x 370 mm Single-Plate ASA Layout + Small TPU Plate
    d.rounded_rectangle([35, 95, 895, 1000], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((60, 112), "A. 354 x 370 mm Build Plate Layout (ASA + TPU)", fill=OUTLINE, font=F_SUB)

    p1x, p1y = 75, 170
    sb = 1.15  # px per mm for 370 x 354 bed!
    # Draw 370 x 354 mm bed
    d.rectangle([p1x, p1y, p1x + 370 * sb, p1y + 354 * sb], fill=(244, 248, 252), outline=DIM_BLUE, width=3)
    d.text((p1x + 12, p1y + 10), "YOUR BED: 370 x 354 mm (1-Plate ASA!)", fill=DIM_BLUE, font=F_DIM)

    # Upper Arch (276 x 194 mm) in top-left of bed
    ax0, ay0 = p1x + 20 * sb, p1y + 35 * sb
    aw, ah = 276 * sb, 194 * sb
    d.arc([ax0 - aw * 0.65, ay0, ax0 + aw, ay0 + ah], start=-90, end=90, fill=UPPER_FILL, width=22)
    d.rectangle([ax0 + aw * 0.72, ay0 + ah * 0.17, ax0 + aw * 0.79, ay0 + ah * 0.32], fill=UPPER_FILL)
    d.rectangle([ax0 + aw * 0.72, ay0 + ah * 0.68, ax0 + aw * 0.79, ay0 + ah * 0.83], fill=UPPER_FILL)
    d.text((ax0 + 35, ay0 + ah // 2 - 10), "Upper Arch (276 x 194 x 80 mm)", fill=UPPER_FILL, font=F_SMALL)

    # Left + Right Feet (194 x 40 mm each) nested below on the SAME 370 x 354 plate!
    d.rounded_rectangle([p1x + 25 * sb, p1y + 245 * sb, p1x + 219 * sb, p1y + 285 * sb], radius=7, fill=FOOT_FILL, outline=OUTLINE, width=2)
    d.rounded_rectangle([p1x + 25 * sb, p1y + 298 * sb, p1x + 219 * sb, p1y + 338 * sb], radius=7, fill=FOOT_FILL, outline=OUTLINE, width=2)
    d.text((p1x + 42 * sb, p1y + 258 * sb), "Left Foot (194 x 40 mm)", fill=(255, 255, 255), font=F_SMALL)
    d.text((p1x + 42 * sb, p1y + 311 * sb), "Right Foot (194 x 40 mm)", fill=(255, 255, 255), font=F_SMALL)

    # Top Stay alongside on X=315..360 or separate note
    d.text((p1x + 445, p1y + 20), "ASA BATCH (1 Plate):", fill=OUTLINE, font=F_SUB)
    d.text((p1x + 445, p1y + 55), "• Upper Arch: 276 x 194 mm", fill=OUTLINE, font=F_SMALL)
    d.text((p1x + 445, p1y + 82), "• Left Foot: 194 x 40 mm", fill=OUTLINE, font=F_SMALL)
    d.text((p1x + 445, p1y + 109), "• Right Foot: 194 x 40 mm", fill=OUTLINE, font=F_SMALL)
    d.text((p1x + 445, p1y + 136), "• All 3 arch parts print", fill=SAFE_GREEN, font=F_DIM)
    d.text((p1x + 445, p1y + 158), "  together on 1 plate!", fill=SAFE_GREEN, font=F_DIM)
    d.text((p1x + 445, p1y + 195), "• Top Stay (372.5 x 90 mm)", fill=OUTLINE, font=F_SMALL)
    d.text((p1x + 445, p1y + 217), "  fits diagonally at 35 deg", fill=DIM_BLUE, font=F_SMALL)
    d.text((p1x + 445, p1y + 239), "  on 354 x 370 mm too!", fill=DIM_BLUE, font=F_SMALL)

    # TPU Print Box at bottom left
    d.rounded_rectangle([75, 620, 860, 975], radius=10, fill=(245, 242, 250), outline=TPU_ACCENT, width=2)
    d.text((100, 638), "95A TPU BATCH (~45 min, ZERO Supports):", fill=TPU_ACCENT, font=F_SUB)
    # Draw 2 vertical TPU sleeves standing on Z=0
    for idx_s, sx in enumerate((160, 290)):
        d.rounded_rectangle([sx - 35, 705, sx + 35, 925], radius=10, fill=TPU_FILL, outline=TPU_ACCENT, width=2)
        d.rounded_rectangle([sx - 22, 725, sx + 22, 905], radius=6, fill=(52, 58, 68), outline=TPU_ACCENT, width=1)
        d.text((sx - 28, 935), f"Sleeve #{idx_s+1}", fill=TPU_ACCENT, font=F_SMALL)

    tpu_notes = [
        "• File: `3MF/carbon_arch_tpu_bumper.3mf` (Print 2 copies)",
        "• Size: 31.4 x 37.8 x 58.0 mm tall (stands upright on Z = 0)",
        "• Overhangs < 45 deg: 0.0 mm^2 (zero supports anywhere!)",
        "• Universal Flip Symmetry: Identical sleeve fits Left & Right!",
        "• Material: Black 95A TPU (3-4 perimeters, 25% gyroid infill)",
    ]
    for i, ln in enumerate(tpu_notes):
        d.text((380, 695 + i * 44), ln, fill=OUTLINE, font=F_NOTE)

    # Right Panel: Swappable Frame-Sizing Foot Family (`foot_length_offset_mm`)
    d.rounded_rectangle([920, 95, 1765, 1000], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((945, 112), "B. OEM-Position Swappable Feet (`u = -225 mm` Split)", fill=OUTLINE, font=F_SUB)
    d.text((945, 145), "Placing the split at u = -225 mm aligns the 95A TPU bumper with lower pannier hooks & shortens each foot:", fill=(80, 90, 105), font=F_SMALL)

    cols = [
        ("SHORT (-20 mm)", -20.0, "398.0 mm", "174.2 mm", "650b / Small Road\nLow Aero Tire Gap", DIM_BLUE, 1060),
        ("STANDARD (0 mm)", 0.0, "418.0 mm", "194.2 mm", "OEM 700c Road &\nGravel (to 700x45c)", SAFE_GREEN, 1340),
        ("TALL (+20 mm)", 20.0, "438.0 mm", "214.2 mm", "29\" x 2.2-2.4\" MTB &\nLow Chainstay Eyelets", DIM_ORANGE, 1620),
    ]
    top_y = 278
    sc_f = 2.0
    d.text((955, 176), "Red Line = Authentic OEM Bumper Split Datum (u = -225.0 mm, inside 58 mm 95A TPU Sleeve)", fill=LOCK_RED, font=F_SMALL)
    d.line([(955, top_y), (1735, top_y)], fill=LOCK_RED, width=2)

    for title, off, arch_l, foot_l, desc, col, cx_col in cols:
        cuff_h = 48 * sc_f
        leg_h = (194.2 + off) * sc_f
        # TPU Sleeve outline dashed/tinted around cuff
        d.rounded_rectangle([cx_col - 30, top_y - 18, cx_col + 30, top_y + cuff_h + 4], radius=8, fill=(235, 228, 245), outline=TPU_ACCENT, width=2)
        d.rounded_rectangle([cx_col - 24, top_y, cx_col + 24, top_y + cuff_h], radius=5, fill=FOOT_FILL, outline=OUTLINE, width=2)
        d.rectangle([cx_col - 11, top_y, cx_col + 11, top_y + 40.8 * sc_f], fill=GAP_FILL, outline=DIM_BLUE)
        for sb in (11.5, 29.5):
            d.ellipse([cx_col - 4, top_y + sb * sc_f - 4, cx_col + 4, top_y + sb * sc_f + 4], fill=BRASS_FILL, outline=OUTLINE)
        d.polygon([
            (cx_col - 15, top_y + cuff_h),
            (cx_col + 15, top_y + cuff_h),
            (cx_col + 13, top_y + leg_h - 32),
            (cx_col - 13, top_y + leg_h - 32),
        ], fill=FOOT_FILL, outline=OUTLINE)
        d.rounded_rectangle([cx_col - 15, top_y + leg_h - 38, cx_col + 15, top_y + leg_h], radius=12, fill=UPPER_FILL, outline=OUTLINE, width=2)
        d.ellipse([cx_col - 4, top_y + leg_h - 15, cx_col + 4, top_y + leg_h - 7], fill=PANEL_BG, outline=OUTLINE)
        d.ellipse([cx_col - 4, top_y + leg_h - 32, cx_col + 4, top_y + leg_h - 24], fill=PANEL_BG, outline=OUTLINE)

        pill(d, (cx_col, top_y - 46), title, color=col, font=F_SMALL)
        d.text((cx_col - 72, top_y + leg_h + 14), f"Arch: {arch_l}", fill=col, font=F_DIM)
        d.text((cx_col - 72, top_y + leg_h + 36), f"Foot: {foot_l}", fill=OUTLINE, font=F_SMALL)
        for li, ln in enumerate(desc.split("\n")):
            d.text((cx_col - 78, top_y + leg_h + 60 + li * 20), ln, fill=(70, 80, 95), font=F_SMALL)

    d.rounded_rectangle([945, 865, 1740, 980], radius=8, fill=(242, 246, 251), outline=BORDER)
    d.text((965, 878), "ASSEMBLY & FOOT-SWAP WORKFLOW:", fill=OUTLINE, font=F_DIM)
    d.text((965, 906), "1. Slide the 95A TPU sleeve up from the bottom of each Lower Foot before inserting the Upper Arch.", fill=OUTLINE, font=F_SMALL)
    d.text((965, 930), "2. Seat the 40 mm Tenon flush against the u = -225 shoulder & torque 2x M5x25 screws (2.5-3.0 N*m).", fill=OUTLINE, font=F_SMALL)
    d.text((965, 954), "3. Slide the 95A TPU sleeve up until it clicks over both +1.1 mm retention collars to seal & lock!", fill=SAFE_GREEN, font=F_SMALL)

    for out_dir in (DOC_IMG_DIR, ART_DIR):
        img.save(out_dir / "diagram_6_bed_fit_and_foot_sizing.png")


if __name__ == "__main__":
    make_diagram_5()
    make_diagram_6()
    print("Generated updated diagram_5 and diagram_6 with 95A TPU sleeve & 354x370 mm layout!")
