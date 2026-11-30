"""Generate dedicated, self-contained technical blueprint diagrams (`mod_blueprint_1..3`)
specifically for the Latest 6-Piece Modular Split-at-Bumper ASA + `95A TPU` + A-Truss Rack.
"""

import math
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ART_DIR = Path("/home/alex/.gemini/antigravity/brain/da22fc7a-b146-4289-bc6a-5bada72034c3")
MOD_IMG_DIR = Path("/home/alex/Downloads/Pannier/docs/modular_images")
OLD_IMG_DIR = Path("/home/alex/Downloads/Pannier/docs/images")
MOD_IMG_DIR.mkdir(parents=True, exist_ok=True)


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
F_MONO = get_font(13, bold=False)

BG = (250, 251, 253)
PANEL_BG = (255, 255, 255)
BORDER = (210, 218, 228)
UPPER_FILL = (42, 62, 84)
FOOT_FILL = (72, 96, 120)
STAY_FILL = (48, 76, 98)
TPU_FILL = (28, 32, 38)
TPU_ACCENT = (122, 42, 168)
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


def make_blueprint_1_assembled():
    W, H = 1800, 1060
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.text((40, 22), "BLUEPRINT 1: 6-PIECE MODULAR ASA + 95A TPU SYSTEM DATUMS & GEOMETRY", fill=OUTLINE, font=F_TITLE)
    d.text((40, 58), "Bike-Mounted Side & Rear Elevations • All Mounting Interfaces Standardized on M5 Bolts & Ø6.4 mm Brass Heatset Inserts", fill=(80, 90, 105), font=F_NOTE)

    # Left Panel: Side Elevation (+X Rear, +Z Up)
    d.rounded_rectangle([35, 92, 1040, 1020], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((60, 110), "A. Side Elevation (17.5-deg Forward Arch Rake & Pivot Kinematics)", fill=OUTLINE, font=F_SUB)

    # Origin at top pivot (X=0, Z=398.8) -> px (775, 250)
    px0, pz0 = 785, 260
    sc = 1.55

    def side_pt(xb, zb):
        return (px0 + xb * sc, pz0 - (zb - 398.8) * sc)

    # Draw Top Wishbone Stay (-360.5..+12, Z = 390.8..406.8)
    s_tl = side_pt(-360.5, 406.8)
    s_br = side_pt(12.0, 390.8)
    d.rounded_rectangle([s_tl[0], s_tl[1], s_br[0], s_br[1]], radius=5, fill=STAY_FILL, outline=OUTLINE, width=2)
    # Front seatpost hole (-351, 398.8) & Rear pivot hole (0, 398.8)
    for xh in (-351.0, 0.0):
        c = side_pt(xh, 398.8)
        d.ellipse([c[0] - 5, c[1] - 5, c[0] + 5, c[1] + 5], fill=PANEL_BG, outline=LOCK_RED, width=2)

    # Draw raked Arch Leg (from crown (3.4, 410) down along 17.5 deg to dropout (-122.3, 11.0))
    # Split u = -225 -> X_bike = -225*sin(17.5) = -67.7, Z_bike = 398.8 - 225*cos(17.5) = 184.2
    p_crown = side_pt(3.4, 410.0)
    p_split = side_pt(-67.7, 184.2)
    p_drop = side_pt(-122.3, 11.0)

    d.line([p_crown, p_split], fill=UPPER_FILL, width=28)
    d.line([p_split, p_drop], fill=FOOT_FILL, width=22)
    # TPU Sleeve around split (-65, 193) to (-83, 136)
    p_tpu1 = side_pt(-65.0, 193.0)
    p_tpu2 = side_pt(-82.5, 137.0)
    d.line([p_tpu1, p_tpu2], fill=TPU_FILL, width=34)
    d.line([p_tpu1, p_tpu2], fill=TPU_ACCENT, width=2)

    # Pannier cross-tube tilted 17.5 deg at u = -61 -> center (-18.3, 340.6), +/-40 mm along (-cos17.5, +sin17.5)
    p_pan_f = side_pt(-18.3 - 40 * 0.9537, 340.6 + 40 * 0.3007)
    p_pan_r = side_pt(-18.3 + 40 * 0.9537, 340.6 - 40 * 0.3007)
    d.line([p_pan_f, p_pan_r], fill=UPPER_FILL, width=18)

    # Dropout shoe
    d.rounded_rectangle([p_drop[0] - 18, p_drop[1] - 28, p_drop[0] + 18, p_drop[1] + 18], radius=12, fill=FOOT_FILL, outline=OUTLINE, width=2)
    d.ellipse([p_drop[0] - 4, p_drop[1] - 4, p_drop[0] + 4, p_drop[1] + 4], fill=PANEL_BG, outline=LOCK_RED, width=2)
    d.ellipse([p_drop[0] + 1, p_drop[1] - 26, p_drop[0] + 9, p_drop[1] - 18], fill=PANEL_BG, outline=OUTLINE, width=2)

    # Dimensions on Side Elevation
    y_span_dim = 195
    c_front = side_pt(-351.0, 398.8)
    c_rear = side_pt(0.0, 398.8)
    d.line([c_front, (c_front[0], y_span_dim - 8)], fill=DIM_BLUE, width=1)
    d.line([c_rear, (c_rear[0], y_span_dim - 8)], fill=DIM_BLUE, width=1)
    draw_arrow(d, (c_front[0], y_span_dim), (c_rear[0], y_span_dim), color=DIM_BLUE)
    pill(d, ((c_front[0] + c_rear[0]) // 2, y_span_dim - 22), "351.0 mm Top Stay M5 Pivot Span", color=DIM_BLUE)

    # 418.0 mm slant length
    draw_arrow(d, (p_crown[0] + 65, p_crown[1]), (p_drop[0] + 65, p_drop[1]), color=SAFE_GREEN)
    pill(d, (p_split[0] + 145, p_split[1] - 25), "418.0 mm Std Arch\n(398 Short / 438 Tall)", color=SAFE_GREEN, font=F_SMALL)

    # Rake angle callout
    d.line([p_drop, (p_drop[0], p_crown[1])], fill=(160, 170, 185), width=1)
    pill(d, (p_drop[0] - 85, p_drop[1] - 120), "17.5-deg Forward Rake", color=DIM_ORANGE, font=F_SMALL)

    # TPU sleeve callout
    draw_arrow(d, (395, p_tpu1[1] + 35), ((p_tpu1[0] + p_tpu2[0]) // 2 - 16, (p_tpu1[1] + p_tpu2[1]) // 2), color=TPU_ACCENT, both=False)
    pill(d, (265, p_tpu1[1] + 35), "58 mm 95A TPU Bumper Sleeve\n(u = -225 mm Split + 2x M5 Joint)", color=TPU_ACCENT, font=F_SMALL)

    # Pannier tube callout
    draw_arrow(d, (460, p_pan_f[1] + 10), p_pan_f, color=DIM_BLUE, both=False)
    pill(d, (335, p_pan_f[1] + 10), "Ø16 x 80 mm Pannier Tube\n(4x M5 Heatset Bores in Ends)", color=DIM_BLUE, font=F_SMALL)

    # Pivot range note
    pill(d, (c_front[0] + 80, c_front[1] + 45), "Revolute Travel: -10 deg to +45 deg", color=DIM_ORANGE, font=F_SMALL)

    # Right Panel: Rear Elevation (Y Lateral vs U Height)
    d.rounded_rectangle([1065, 92, 1765, 1020], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((1090, 110), "B. Rear Elevation (Key Lateral Spans)", fill=OUTLINE, font=F_SUB)

    rx0, ry0 = 1415, 250
    sr = 1.60

    def rear_pt(yb, u_val):
        return (rx0 + yb * sr, ry0 - u_val * sr)

    # Draw U-arch legs
    pts_half = [
        (0.0, -1.1), (13.5, -6.5), (24.5, -16.5), (34.8, -31.0), (48.4, -61.0),
        (61.9, -105.0), (73.9, -160.0), (83.4, -220.0), (90.3, -280.0), (95.2, -335.0), (98.5, -384.0), (98.5, -406.6)
    ]
    for sgn in (-1, 1):
        for k in range(len(pts_half) - 1):
            p1 = rear_pt(sgn * pts_half[k][0], pts_half[k][1])
            p2 = rear_pt(sgn * pts_half[k + 1][0], pts_half[k + 1][1])
            col = UPPER_FILL if pts_half[k][1] > -225 else FOOT_FILL
            d.line([p1, p2], fill=col, width=20)
        # TPU Sleeve on each leg (u = -216..-274)
        tp1 = rear_pt(sgn * 83.0, -216.0)
        tp2 = rear_pt(sgn * 89.5, -274.0)
        d.line([tp1, tp2], fill=TPU_FILL, width=30)
        # Pannier boss at Y = +/-55.5, u = -61
        pb = rear_pt(sgn * 55.5, -61.0)
        d.ellipse([pb[0] - 13, pb[1] - 13, pb[0] + 13, pb[1] + 13], fill=UPPER_FILL, outline=OUTLINE, width=2)
        d.ellipse([pb[0] - 5, pb[1] - 5, pb[0] + 5, pb[1] + 5], fill=PANEL_BG, outline=DIM_ORANGE, width=2)
        # Dropout foot
        df1 = rear_pt(sgn * 92.0, -382.0)
        df2 = rear_pt(sgn * 105.0, -417.6)
        d.rectangle([min(df1[0], df2[0]), df1[1], max(df1[0], df2[0]), df2[1]], fill=FOOT_FILL, outline=OUTLINE, width=2)

    # Top pivot bosses (Y = -37..+37) + Stay lugs (-45..+45)
    b1, b2 = rear_pt(-37.0, 0.0), rear_pt(37.0, 0.0)
    d.rectangle([b1[0], b1[1] - 12, b2[0], b2[1] + 12], fill=UPPER_FILL, outline=OUTLINE, width=2)
    for sgn in (-1, 1):
        l1, l2 = rear_pt(sgn * 37.0, 8.0), rear_pt(sgn * 45.0, -8.0)
        d.rectangle([min(l1[0], l2[0]), l1[1], max(l1[0], l2[0]), l2[1]], fill=STAY_FILL, outline=OUTLINE, width=2)

    # Lateral span arrows
    # 90 mm outer / 74 mm inner stay pivot
    draw_arrow(d, (rear_pt(-45.0, 0)[0], 195), (rear_pt(45.0, 0)[0], 195), color=DIM_BLUE)
    pill(d, (rx0, 172), "90.0 mm Stay Outer / 74.0 mm Boss Span", color=DIM_BLUE, font=F_SMALL)

    # 111.0 mm pannier span
    yp_px = rear_pt(0, -61.0)[1]
    draw_arrow(d, (rear_pt(-55.5, -61)[0], yp_px - 34), (rear_pt(55.5, -61)[0], yp_px - 34), color=DIM_ORANGE)
    pill(d, (rx0, yp_px - 56), "111.0 mm Pannier Mount Centers", color=DIM_ORANGE, font=F_SMALL)

    # 184.0 mm inner dropout span
    yd_px = rear_pt(0, -406.6)[1]
    draw_arrow(d, (rear_pt(-92.0, -406.6)[0], yd_px), (rear_pt(92.0, -406.6)[0], yd_px), color=SAFE_GREEN)
    pill(d, (rx0, yd_px - 26), "184.0 mm Inner Frame Dropout Spacing", color=SAFE_GREEN, font=F_SMALL)

    pill(d, (rx0, yd_px + 44), "Solid 13.0 x 22.6 mm Feet (210.0 mm Outer Span)", color=OUTLINE, font=F_SMALL)

    for out_dir in (MOD_IMG_DIR, ART_DIR):
        img.save(out_dir / "mod_blueprint_1_assembled_datums.png")


def make_blueprint_2_upper_arch():
    W, H = 1800, 1080
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.text((40, 22), "BLUEPRINT 2: MODULAR UPPER ARCH (`carbon_arch_asa_modular_upper`)", fill=OUTLINE, font=F_TITLE)
    d.text((40, 58), "Overall Print Bounds: 276.7 x 190.2 x 80.0 mm (~344 g ASA) • 6x Ø6.4 x 9.0 mm M5 Heatset Bores • 2x 40 mm Gothic Tenons", fill=(80, 90, 105), font=F_NOTE)

    # Left Panel: Dimensioned Upper Arch Plan View
    d.rounded_rectangle([35, 92, 1010, 1045], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((60, 110), "A. Upper Arch Geometry (u = +11.4 down to -264.6 mm)", fill=OUTLINE, font=F_SUB)

    cx, cy = 520, 235
    sc = 2.45

    def ap(y_mm, u_mm):
        return (cx + y_mm * sc, cy - u_mm * sc)

    stations = [
        (-1.1,   0.0,   25.0, 34.0),
        (-6.5,   13.5,  21.0, 35.0),
        (-16.5,  24.5,  18.4, 36.4),
        (-31.0,  34.8,  17.4, 37.6),
        (-61.0,  48.4,  16.6, 38.0),
        (-105.0, 61.9,  15.5, 36.0),
        (-160.0, 73.9,  14.6, 33.2),
        (-209.0, 81.6,  14.1, 30.8),
        (-225.0, 84.1,  25.2, 31.6),
    ]
    for sgn in (-1, 1):
        for k in range(len(stations) - 1):
            p1 = ap(sgn * stations[k][1], stations[k][0])
            p2 = ap(sgn * stations[k + 1][1], stations[k + 1][0])
            d.line([p1, p2], fill=UPPER_FILL, width=int(stations[k][2] * sc * 0.9))
        # Retention collar + recessed belt + 40 mm tenon
        p_sh = ap(sgn * 84.1, -225.0)
        p_tn = ap(sgn * 89.2, -264.6)
        d.line([ap(sgn * 83.2, -217.0), p_sh], fill=UPPER_FILL, width=54)
        d.line([p_sh, p_tn], fill=FOOT_FILL, width=28)
        # 2x Ø5.4 cross-bolt holes
        for sb in (11.5, 29.5):
            pb = ap(sgn * (84.1 + sb * 0.13), -225.0 - sb * 0.99)
            d.ellipse([pb[0] - 5, pb[1] - 5, pb[0] + 5, pb[1] + 5], fill=PANEL_BG, outline=LOCK_RED, width=2)
        # Pannier boss
        pp = ap(sgn * 55.5, -61.0)
        d.ellipse([pp[0] - 24, pp[1] - 24, pp[0] + 24, pp[1] + 24], fill=UPPER_FILL, outline=OUTLINE, width=2)
        d.ellipse([pp[0] - 18, pp[1] - 18, pp[0] + 18, pp[1] + 18], fill=FOOT_FILL, outline=OUTLINE, width=2)
        d.ellipse([pp[0] - 7, pp[1] - 7, pp[0] + 7, pp[1] + 7], fill=PANEL_BG, outline=DIM_ORANGE, width=2)

    # Top Ø16.0 mm bosses (Y = +/-37.0)
    d.rounded_rectangle([ap(-37.0, 8.0)[0], ap(-37.0, 8.0)[1], ap(37.0, -8.0)[0], ap(37.0, -8.0)[1]], radius=8, fill=UPPER_FILL, outline=OUTLINE, width=2)

    # Key dimensions
    draw_arrow(d, (ap(-37.0, 0)[0], 185), (ap(37.0, 0)[0], 185), color=DIM_BLUE)
    pill(d, (cx, 162), "74.0 mm Boss Span (Ø16.0 OD, R2.5 Fillet, 2x Ø6.4x9 M5 Insert)", color=DIM_BLUE, font=F_SMALL)

    draw_arrow(d, (ap(-55.5, -61)[0], ap(0, -61)[1] + 45), (ap(55.5, -61)[0], ap(0, -61)[1] + 45), color=DIM_ORANGE)
    pill(d, (cx, ap(0, -61)[1] + 68), "111.0 mm Pannier Span (Ø21.6 Collar -> Ø16.0 Stub, R2.8 Fillet)", color=DIM_ORANGE, font=F_SMALL)

    # Vertical datums on right
    xd = 865
    d.line([ap(0, 11.4), (xd + 8, ap(0, 11.4)[1])], fill=SAFE_GREEN, width=1)
    d.line([ap(84.1, -225.0), (xd + 8, ap(0, -225.0)[1])], fill=SAFE_GREEN, width=1)
    d.line([ap(89.2, -264.6), (xd + 8, ap(0, -264.6)[1])], fill=DIM_BLUE, width=1)
    draw_arrow(d, (xd, ap(0, 11.4)[1]), (xd, ap(0, -225.0)[1]), color=SAFE_GREEN)
    pill(d, (xd - 88, (ap(0, 11.4)[1] + ap(0, -225.0)[1]) // 2), "236.4 mm\nto Shoulder\n(u = -225)", color=SAFE_GREEN, font=F_SMALL)
    draw_arrow(d, (xd, ap(0, -225.0)[1]), (xd, ap(0, -264.6)[1]), color=DIM_BLUE)
    pill(d, (xd - 72, (ap(0, -225.0)[1] + ap(0, -264.6)[1]) // 2), "40.0 mm\nTenon", color=DIM_BLUE, font=F_SMALL)

    # Right Panel: Exact CAD Rebuild Station Table & Boss Specs
    d.rounded_rectangle([1035, 92, 1765, 1045], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((1060, 110), "B. CAD Rebuild Loft Stations & Feature Table", fill=OUTLINE, font=F_SUB)

    headers = "Station u (mm) | Y_mid (mm) | Radial Thick (mm) | Fore-Aft Chord (mm)"
    d.rounded_rectangle([1060, 152, 1740, 495], radius=8, fill=(244, 247, 251), outline=BORDER)
    d.text((1078, 164), headers, fill=DIM_BLUE, font=F_DIM)
    rows = [
        "   -1.1 (Crown)|     0.0    |       25.0        |        34.0",
        "   -6.5        |   ±13.5    |       21.0        |        35.0",
        "  -16.5        |   ±24.5    |       18.4        |        36.4",
        "  -31.0        |   ±34.8    |       17.4        |        37.6",
        "  -61.0 (Mount)|   ±48.4    |       16.6        |        38.0",
        " -105.0        |   ±61.9    |       15.5        |        36.0",
        " -160.0        |   ±73.9    |       14.6        |        33.2",
        " -209.0 (Blend)|   ±81.6    |       14.1        |        30.8",
        " -225.0 (Split)|   ±84.1    |  25.2 (ASA Belt)  |   31.6 (ASA Belt)",
    ]
    for i, r in enumerate(rows):
        d.text((1078, 198 + i * 31), r, fill=OUTLINE, font=F_MONO)

    d.rounded_rectangle([1060, 520, 1740, 1020], radius=8, fill=(244, 247, 251), outline=BORDER)
    d.text((1078, 534), "ALL UNLABELED UPPER-ARCH REBUILD DIMENSIONS:", fill=OUTLINE, font=F_DIM)
    specs_txt = [
        "• Pannier Cross-Tubes (at u = -61.0, Y = ±55.5 mm):",
        "  - Total length: 80.0 mm (W = -40 to +40 mm); Clamping ends: Ø16.0 x 13.2 mm.",
        "  - Central collar: Ø21.6 x 43.0 mm, 51.3-deg taper, R2.8 mm concave root fillet.",
        "  - Solid 55 mm core + 4x coaxial Ø6.4 x 9.0 mm M5 heatset bores (+3.5 mm tip relief).",
        "• Top Wishbone Pivot Bosses (at u = 0.0, Y = ±37.0 mm, W = 0.0):",
        "  - Ø16.0 mm cylinder, Ø21.2 mm root at |Y|=20, R2.5 mm root fillet.",
        "  - 2x coaxial Ø6.4 x 9.0 mm M5 heatset insert blind bores (4.8 mm boss wall).",
        "• Lower Joint Interface (along local leg tangent ~7.4 deg at u = -225.0 mm):",
        "  - Retention lip (s = -8.0..-5.8): 27.4 x 33.8 mm (+1.1 mm proud snap bead).",
        "  - Recessed TPU belt (s = -4.0..0.0): 25.2 x 31.6 mm (~385 mm^2 shoulder).",
        "  - Gothic-Stadium Male Tenon (s = 0..40.0): 12.0 x 24.4 mm (49-deg roof).",
        "  - 2x Ø5.4 mm M5 cross-bolt through-bores at s = 11.5 mm & s = 29.5 mm.",
    ]
    for i, ln in enumerate(specs_txt):
        col = DIM_BLUE if ln.startswith("•") else OUTLINE
        fnt = F_DIM if ln.startswith("•") else F_SMALL
        d.text((1078, 566 + i * 36), ln, fill=col, font=fnt)

    for out_dir in (MOD_IMG_DIR, ART_DIR):
        img.save(out_dir / "mod_blueprint_2_upper_arch.png")


def make_blueprint_3_top_stay():
    W, H = 1800, 1020
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.text((40, 22), "BLUEPRINT 3: REINFORCED A-TRUSS TOP WISHBONE STAY (`carbon_top_stay_asa_strong`)", fill=OUTLINE, font=F_TITLE)
    d.text((40, 58), "Overall Print Bounds: 372.5 x 90.0 x 16.0 mm (~124 g ASA) • 0.0 mm^2 Overhangs (<45 deg) • ~9x Higher Lateral Buckling Resistance", fill=(80, 90, 105), font=F_NOTE)

    # Top Panel: Full Plan View (X = -9.5 to +363.0, Y = -45 to +45)
    d.rounded_rectangle([35, 92, 1765, 620], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((60, 110), "A. Plan View (XY Build Plate — Extruded 16.0 mm in +Z)", fill=OUTLINE, font=F_SUB)

    ox, oy = 185, 365
    sc = 3.65

    def sp(x_mm, y_mm):
        return (ox + x_mm * sc, oy - y_mm * sc)

    outer_pts = [
        sp(-9.5, -4.0), sp(-9.5, 4.0), sp(13.5, 4.0), sp(52.0, 26.5),
        sp(311.0, 41.5), sp(337.0, 45.0), sp(363.0, 45.0), sp(363.0, 37.0),
        sp(337.0, 37.0), sp(311.0, 33.0), sp(188.0, 25.86), sp(188.0, -25.86),
        sp(311.0, -33.0), sp(337.0, -37.0), sp(363.0, -37.0), sp(363.0, -45.0),
        sp(337.0, -45.0), sp(311.0, -41.5), sp(52.0, -26.5), sp(13.5, -4.0),
    ]
    d.polygon(outer_pts, fill=STAY_FILL, outline=OUTLINE)

    front_win = [
        sp(52.0, -10.5), sp(52.0, 10.5), sp(68.0, 18.93),
        sp(178.0, 25.28), sp(178.0, -25.28), sp(68.0, -18.93),
    ]
    d.polygon(front_win, fill=PANEL_BG, outline=OUTLINE)

    # Centerline
    d.line([sp(-20, 0), sp(375, 0)], fill=(175, 185, 198), width=1)

    # Dimension arrows
    # 351.0 mm pivot-to-pivot
    y_d1 = 165
    d.line([sp(0, 4), (sp(0, 0)[0], y_d1 - 8)], fill=DIM_BLUE, width=1)
    d.line([sp(351, 45), (sp(351, 0)[0], y_d1 - 8)], fill=DIM_BLUE, width=1)
    draw_arrow(d, (sp(0, 0)[0], y_d1), (sp(351, 0)[0], y_d1), color=DIM_BLUE)
    pill(d, (sp(175.5, 0)[0], y_d1 - 22), "351.0 mm M5 Pivot-to-Pivot Span (372.5 mm Overall Length)", color=DIM_BLUE)

    # 38.5 mm solid Y-crotch gusset
    draw_arrow(d, sp(13.5, -18), sp(52.0, -18), color=SAFE_GREEN)
    pill(d, (sp(33, 0)[0], sp(0, -32)[1]), "38.5 mm Solid Y-Gusset\n(X = 13.5 to 52.0 mm)", color=SAFE_GREEN, font=F_SMALL)

    # 10.0 mm A-truss crossbar
    pill(d, (sp(183, 0)[0], oy), "10.0 x 16.0 mm\nCrossbar\n(X=178..188, R8)", color=(255, 255, 255), font=F_SMALL, bg=UPPER_FILL)

    # 8.5 mm blade thickness
    pill(d, (sp(250, 37.2)[0], sp(250, 52)[1]), "8.5 x 16.0 mm Blades (2.24x Stiffer)", color=DIM_ORANGE, font=F_SMALL)

    # 90 / 74 mm rear lug spans
    xr_lug = sp(363, 0)[0] + 55
    draw_arrow(d, (xr_lug, sp(363, 45)[1]), (xr_lug, sp(363, -45)[1]), color=DIM_BLUE)
    pill(d, (xr_lug + 85, oy - 28), "90.0 mm Outer\n74.0 mm Inner", color=DIM_BLUE, font=F_SMALL)

    # Front tongue 8.0 mm
    pill(d, (sp(-9.5, 0)[0] - 42, oy - 48), "8.0 mm Clevis\n(Ø5.4 M5 at X=0)", color=LOCK_RED, font=F_SMALL)

    # Bottom Panel: Side Profile & All Rebuild Coordinates
    d.rounded_rectangle([35, 642, 1765, 990], radius=12, fill=PANEL_BG, outline=BORDER, width=2)
    d.text((60, 660), "B. Side Profile, End Bevels & Complete CAD Coordinate Specification", fill=OUTLINE, font=F_SUB)

    specs = [
        "• Blade & Extrusion Height: Constant 16.0 mm (Z = 0.0 to 16.0 mm); Front & Rear M5 hole centers at Z = 8.0 mm.",
        "• Front Seatpost Clevis Tongue: 8.0 mm wide (Y = ±4.0 mm) from X = -9.5 mm to X = +13.5 mm (23.0 mm clamp zone); Ø5.4 mm M5 bore at X = 0.0.",
        "• Front Y-Crotch Gusset & Fillets: Outer flare (13.5, ±4.0) [R18] -> (52.0, ±26.5) [R28]; Inner window apex at (52.0, ±10.5) [R9.5] -> (68.0, ±18.93) [R22].",
        "• Mid-Span A-Truss Crossbar: X = 178.0 to 188.0 mm (10.0 mm wide x 16.0 mm tall), filleted into both 8.5 mm blades with R8.0 mm circular arcs.",
        "• Rear Arch Pivot Lugs: Y = ±37.0 to ±45.0 mm (8.0 mm thick each) from X = 337.0 to 363.0 mm; coaxial Ø5.4 mm M5 bore at X = 351.0 mm.",
        "• Rear Counterbores & End Bevels: Ø9.4 x 1.8 mm outer counterbores (leaves 6.2 mm solid lug web); 3.4 x 3.8 mm (47.7-deg) top/bottom bevels at X = -9.5 & 363.0.",
    ]
    for i, ln in enumerate(specs):
        d.text((65, 702 + i * 44), ln, fill=OUTLINE, font=F_NOTE)

    for out_dir in (MOD_IMG_DIR, ART_DIR):
        img.save(out_dir / "mod_blueprint_3_top_stay_atruss.png")

    # Copy diagram 5 & 6 into `docs/modular_images/` as `mod_blueprint_4` & `mod_blueprint_5`!
    shutil.copyfile(OLD_IMG_DIR / "diagram_5_modular_joint_anatomy.png", MOD_IMG_DIR / "mod_blueprint_4_joint_and_tpu_sleeve.png")
    shutil.copyfile(OLD_IMG_DIR / "diagram_6_bed_fit_and_foot_sizing.png", MOD_IMG_DIR / "mod_blueprint_5_bed_and_foot_sizing.png")
    shutil.copyfile(OLD_IMG_DIR / "diagram_5_modular_joint_anatomy.png", ART_DIR / "mod_blueprint_4_joint_and_tpu_sleeve.png")
    shutil.copyfile(OLD_IMG_DIR / "diagram_6_bed_fit_and_foot_sizing.png", ART_DIR / "mod_blueprint_5_bed_and_foot_sizing.png")


if __name__ == "__main__":
    make_blueprint_1_assembled()
    make_blueprint_2_upper_arch()
    make_blueprint_3_top_stay()
    print("Generated mod_blueprint_1..5 cleanly in docs/modular_images/!")
