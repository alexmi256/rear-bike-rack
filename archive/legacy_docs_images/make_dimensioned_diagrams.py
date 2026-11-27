"""Generate 4 high-resolution technical blueprint & ASA redesign diagrams (PNG)."""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ART_DIR = Path("/home/alex/.gemini/antigravity/brain/da22fc7a-b146-4289-bc6a-5bada72034c3")
DOC_IMG_DIR = Path("/home/alex/Downloads/Pannier/docs/images")
TMP_DIR = Path("/home/alex/Downloads/Pannier/tmp")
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


F_TITLE = get_font(28, bold=True)
F_SUB = get_font(20, bold=True)
F_DIM = get_font(17, bold=True)
F_NOTE = get_font(15, bold=False)
F_SMALL = get_font(13, bold=False)

BG = (250, 251, 253)
GRID = (232, 236, 242)
PART_FILL = (52, 58, 68)
PART_LIGHT = (82, 92, 106)
PART_OUTLINE = (22, 26, 32)
HIDDEN_COL = (120, 132, 148)
AXIS_COL = (30, 120, 200)
DIM_BLUE = (15, 92, 186)
DIM_ORANGE = (204, 82, 0)
LOCK_RED = (205, 36, 48)
SAFE_GREEN = (22, 138, 72)
SAFE_GREEN_FILL = (212, 244, 224)
LOCK_RED_FILL = (253, 222, 225)


def draw_arrow(draw: ImageDraw.ImageDraw, p1, p2, color=DIM_BLUE, width=2, head=10, both=True):
    draw.line([p1, p2], fill=color, width=width)
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy)
    if L < 1e-3:
        return
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    # Arrowhead at p2
    a2 = [p2, (p2[0] - ux * head + px * head * 0.42, p2[1] - uy * head + py * head * 0.42),
          (p2[0] - ux * head - px * head * 0.42, p2[1] - uy * head - py * head * 0.42)]
    draw.polygon(a2, fill=color)
    if both:
        a1 = [p1, (p1[0] + ux * head + px * head * 0.42, p1[1] + uy * head + py * head * 0.42),
              (p1[0] + ux * head - px * head * 0.42, p1[1] + uy * head - py * head * 0.42)]
        draw.polygon(a1, fill=color)


def draw_pill_label(draw: ImageDraw.ImageDraw, center, text, color=DIM_BLUE, font=F_DIM, bg=(255, 255, 255)):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x0 = center[0] - tw / 2 - 6
    y0 = center[1] - th / 2 - 4
    x1 = center[0] + tw / 2 + 6
    y1 = center[1] + th / 2 + 4
    draw.rounded_rectangle([x0, y0, x1, y1], radius=5, fill=bg, outline=color, width=1)
    draw.text((center[0] - tw / 2 - bbox[0], center[1] - th / 2 - bbox[1]), text, fill=color, font=font)


def draw_dashed_line(draw: ImageDraw.ImageDraw, p1, p2, color=HIDDEN_COL, width=2, dash=8, gap=6):
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy)
    if L < 1e-3:
        return
    ux, uy = dx / L, dy / L
    s = 0.0
    while s < L:
        e = min(L, s + dash)
        draw.line([(p1[0] + ux * s, p1[1] + uy * s), (p1[0] + ux * e, p1[1] + uy * e)], fill=color, width=width)
        s += dash + gap


def save_both(im: Image.Image, filename: str):
    im.save(ART_DIR / filename)
    im.save(DOC_IMG_DIR / filename)
    print(f"Saved {filename} ({im.size[0]}x{im.size[1]})")


# ==============================================================================
# DIAGRAM 1: ASSEMBLED MASTER DATUMS & ANGLES (SIDE + REAR VIEWS)
# ==============================================================================
def make_diagram_1():
    W, H = 1900, 1120
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)

    # Header bar
    d.rectangle([0, 0, W, 68], fill=(28, 34, 44))
    d.text((28, 18), "1. ASSEMBLED RACK MASTER DATUMS & DERIVED ANGLES (SIDE & REAR VIEWS)", fill=(255, 255, 255), font=F_TITLE)

    # ---- LEFT PANEL: SIDE VIEW (X = bike fore-aft, Z = vertical) ----
    # Scale: 1.85 px/mm. Pivot at (px0, py0) = (930, 260)
    sc = 1.85
    px0, py0 = 930, 260
    rake = math.radians(17.5)
    sin_r, cos_r = math.sin(rake), math.cos(rake)

    def side_pt(x_mm, z_mm):
        # x_mm: 0 at rear pivot, negative forward; z_mm: 0 at rear pivot, negative downward
        return (px0 + x_mm * sc, py0 - z_mm * sc)

    def leg_frame_pt(u_mm, w_mm):
        # u_mm along leg (+up-rear, -down-front), w_mm perp (+forward-up, -rear-down)
        x_mm = u_mm * sin_r - w_mm * cos_r
        z_mm = u_mm * cos_r + w_mm * sin_r
        return side_pt(x_mm, z_mm)

    d.text((50, 88), "SIDE ORTHOGRAPHIC DATUM LAYOUT", fill=(28, 34, 44), font=F_SUB)

    # Draw arch leg silhouette in side view
    u_vals = [11.4, 0.0, -38.0, -145.0, -228.0, -235.0, -281.0, -288.0, -380.0, -406.6, -415.6]
    ch_vals = [32.0, 34.5, 37.8, 33.0, 28.0, 30.6, 27.9, 24.7, 19.0, 18.0, 12.0]
    front_pts = [leg_frame_pt(u, ch / 2) for u, ch in zip(u_vals, ch_vals)]
    rear_pts = [leg_frame_pt(u, -ch / 2) for u, ch in reversed(list(zip(u_vals, ch_vals)))]
    d.polygon(front_pts + rear_pts, fill=PART_FILL, outline=PART_OUTLINE)

    # Draw Ø16x80 pannier cross-tube at u = -61.0
    p_pan_f1 = leg_frame_pt(-61.0 + 8.0, 40.0)
    p_pan_f2 = leg_frame_pt(-61.0 - 8.0, 40.0)
    p_pan_r2 = leg_frame_pt(-61.0 - 8.0, -40.0)
    p_pan_r1 = leg_frame_pt(-61.0 + 8.0, -40.0)
    d.polygon([p_pan_f1, p_pan_f2, p_pan_r2, p_pan_r1], fill=PART_LIGHT, outline=PART_OUTLINE)
    # Central Ø20.6 sleeve
    d.polygon([leg_frame_pt(-61.0 + 10.3, 23.0), leg_frame_pt(-61.0 - 10.3, 23.0),
               leg_frame_pt(-61.0 - 10.3, -23.0), leg_frame_pt(-61.0 + 10.3, -23.0)], fill=PART_FILL, outline=PART_OUTLINE)

    # Draw Top Wishbone Stay in side view: X = [-359..+11], Z = [-8..+8] around pivot
    stay_poly = [
        side_pt(-359.0, 4.2), side_pt(-355.6, 8.0), side_pt(7.6, 8.0), side_pt(11.0, 4.2),
        side_pt(11.0, -4.2), side_pt(7.6, -8.0), side_pt(-355.6, -8.0), side_pt(-359.0, -4.2)
    ]
    d.polygon(stay_poly, fill=(68, 76, 90), outline=PART_OUTLINE)

    # Draw M5 hole circles (front clevis, rear pivot, upper & lower dropout holes)
    for pt_h, r_mm in [(side_pt(-351.0, 0.0), 2.7), (side_pt(0.0, 0.0), 2.7),
                       (leg_frame_pt(-391.6, 0.0), 2.7), (leg_frame_pt(-406.6, 0.0), 2.7)]:
        rp = r_mm * sc
        d.ellipse([pt_h[0] - rp, pt_h[1] - rp, pt_h[0] + rp, pt_h[1] + rp], fill=BG, outline=(255, 255, 255), width=2)

    # Centerlines
    draw_dashed_line(d, side_pt(-380, 0), side_pt(45, 0), color=AXIS_COL, width=2)
    draw_dashed_line(d, leg_frame_pt(30, 0), leg_frame_pt(-435, 0), color=AXIS_COL, width=2)
    draw_dashed_line(d, (px0, py0 - 40), (px0, py0 + 760), color=HIDDEN_COL, width=2)

    # Dimensions on Side View:
    # 1. 351.0 mm pivot-to-pivot (derived!) & 362.0 mm front pivot to rear tip (schematic)
    xf = side_pt(-351.0, 0)[0]
    xr_piv = px0
    xr_tip = side_pt(11.0, 0)[0]
    xf_nose = side_pt(-359.0, 0)[0]
    d.line([(xf, py0 - 15), (xf, 145)], fill=DIM_ORANGE, width=1)
    d.line([(xr_piv, py0 - 25), (xr_piv, 185)], fill=DIM_ORANGE, width=1)
    d.line([(xr_tip, py0 - 15), (xr_tip, 145)], fill=DIM_BLUE, width=1)
    draw_arrow(d, (xf, 188), (xr_piv, 188), color=DIM_ORANGE)
    draw_pill_label(d, ((xf + xr_piv) / 2, 188), "351.0 mm (Derived Pivot-to-Pivot)", color=DIM_ORANGE)
    draw_arrow(d, (xf, 148), (xr_tip, 148), color=DIM_BLUE)
    draw_pill_label(d, ((xf + xr_tip) / 2, 148), "362.0 mm (Front Hole to Rear Tip, +11.0 mm Tail)", color=DIM_BLUE)

    # Stay height 16.0 mm
    draw_arrow(d, (540, py0 - 8 * sc), (540, py0 + 8 * sc), color=DIM_ORANGE, head=6)
    draw_pill_label(d, (540, py0 - 34), "Stay Height: 16.0 mm", color=DIM_ORANGE, font=F_SMALL)
    draw_pill_label(d, (235, py0 + 42), "Front Nose: 8.0 mm ahead of M5 hole", color=DIM_ORANGE, font=F_SMALL)

    # Rake angle 17.5 deg & Vertical / Horizontal Dropout Offsets!
    p_drop = leg_frame_pt(-406.6, 0.0)
    d.line([(p_drop[0] - 160, p_drop[1]), (px0 + 30, p_drop[1])], fill=DIM_ORANGE, width=1)
    d.line([(p_drop[0], p_drop[1]), (p_drop[0], py0 + 620)], fill=DIM_ORANGE, width=1)
    # Vertical drop 387.8 mm
    vx = 530
    d.line([(xf + 60, py0), (vx + 15, py0)], fill=DIM_ORANGE, width=1)
    d.line([(vx - 15, p_drop[1]), (p_drop[0], p_drop[1])], fill=DIM_ORANGE, width=1)
    draw_arrow(d, (vx, py0), (vx, p_drop[1]), color=DIM_ORANGE)
    draw_pill_label(d, (vx - 115, (py0 + p_drop[1]) / 2), "Vertical Drop: 387.8 mm", color=DIM_ORANGE)

    # Horizontal axle setback 122.2 mm
    hy = p_drop[1] + 55
    d.line([(px0, p_drop[1]), (px0, hy + 10)], fill=DIM_ORANGE, width=1)
    d.line([(p_drop[0], p_drop[1]), (p_drop[0], hy + 10)], fill=DIM_ORANGE, width=1)
    draw_arrow(d, (p_drop[0], hy), (px0, hy), color=DIM_ORANGE)
    draw_pill_label(d, ((p_drop[0] + px0) / 2, hy + 26), "Forward Axle Offset: 122.2 mm", color=DIM_ORANGE)

    # Rake angle callout arc near (px0, py0 + 220)
    d.arc([px0 - 240, py0 - 240, px0 + 240, py0 + 240], start=90, end=107.5, fill=DIM_ORANGE, width=3)
    draw_pill_label(d, (px0 - 52, py0 + 265), "17.5° Rake", color=DIM_ORANGE)
    draw_pill_label(d, (px0 - 150, py0 + 78), "72.5° Included", color=DIM_ORANGE, font=F_SMALL)

    # Inclined leg dimensions (parallel to leg on the right!)
    off_perp = -85.0  # mm rearward in W
    p_top_c = leg_frame_pt(11.4, off_perp)
    p_piv_c = leg_frame_pt(0.0, off_perp + 32.0)
    p_pan_c = leg_frame_pt(-61.0, off_perp + 32.0)
    p_low_c = leg_frame_pt(-406.6, off_perp)
    d.line([leg_frame_pt(11.4, -17), p_top_c], fill=DIM_BLUE, width=1)
    d.line([leg_frame_pt(-406.6, -9), p_low_c], fill=DIM_BLUE, width=1)
    draw_arrow(d, p_top_c, p_low_c, color=DIM_BLUE)
    draw_pill_label(d, ((p_top_c[0] + p_low_c[0]) / 2 + 78, (p_top_c[1] + p_low_c[1]) / 2), "418.0 mm (Crown Top to M5 Eyelet)", color=DIM_BLUE)

    d.line([leg_frame_pt(0.0, -18), p_piv_c], fill=DIM_ORANGE, width=1)
    d.line([leg_frame_pt(-61.0, -40), p_pan_c], fill=DIM_ORANGE, width=1)
    draw_arrow(d, p_piv_c, p_pan_c, color=DIM_ORANGE)
    draw_pill_label(d, ((p_piv_c[0] + p_pan_c[0]) / 2 + 82, (p_piv_c[1] + p_pan_c[1]) / 2 - 6), "u = -61.0 mm", color=DIM_ORANGE, font=F_SMALL)

    # 80 mm x Ø16 mm callout on pannier cross-tube
    p80_a = leg_frame_pt(-38.0, 40.0)
    p80_b = leg_frame_pt(-38.0, -40.0)
    draw_arrow(d, p80_a, p80_b, color=DIM_BLUE)
    draw_pill_label(d, ((p80_a[0] + p80_b[0]) / 2 - 48, (p80_a[1] + p80_b[1]) / 2 - 22), "80.0 mm (Ø16 Ends / Ø20.6 Hub)", color=DIM_BLUE, font=F_SMALL)

    # ---- RIGHT PANEL: REAR/FRONT SYMMETRY VIEW ----
    d.line([(1210, 80), (1210, H - 30)], fill=(210, 216, 226), width=2)
    d.text((1245, 88), "REAR / FRONT WIDTH & CLEARANCE DATUMS", fill=(28, 34, 44), font=F_SUB)

    rx0, ry0 = 1555, 225
    def rear_pt(y_mm, z_mm):
        return (rx0 + y_mm * sc, ry0 - z_mm * sc)

    # Draw arch silhouette in Rear View (projected vertically by z = u * cos(17.5°))
    half_curve = [
        (0.0, 10.9, -13.0),
        (18.0, 7.5, -18.0),
        (34.2, 4.0, -28.0),
        (45.5, -28.0, -45.0),
        (55.5, -58.2, -58.2),
        (72.6, -138.3, -138.3),
        (87.2, -249.9, -249.9),
        (97.25, -362.4, -362.4),
        (97.25, -396.5, -396.5),
    ]
    half_th = [12.5, 11.0, 9.8, 8.4, 7.8, 6.75, 5.9, 5.25, 5.25]
    outer_r = [rear_pt(0.0, 10.9)] + [rear_pt(ym + th, zm) for (ym, zm, _), th in zip(half_curve[1:], half_th[1:])]
    inner_r = [rear_pt(ym - th, zi) for (ym, _, zi), th in reversed(list(zip(half_curve[1:], half_th[1:])))] + [rear_pt(0.0, -13.0)]
    outer_l = [rear_pt(-(ym + th), zm) for (ym, zm, _), th in reversed(list(zip(half_curve[1:], half_th[1:])))]
    inner_l = [rear_pt(-(ym - th), zi) for (ym, _, zi), th in zip(half_curve[1:], half_th[1:])]
    d.polygon(outer_r + inner_r + inner_l + outer_l, fill=PART_FILL, outline=PART_OUTLINE)

    # Top pivot bosses (74 mm) + Stay rear lugs (74..90 mm)
    d.rectangle([rear_pt(-37.0, 7.6), rear_pt(37.0, -7.6)], fill=PART_LIGHT, outline=PART_OUTLINE)
    d.rectangle([rear_pt(-45.0, 8.0), rear_pt(-37.0, -8.0)], fill=(68, 76, 90), outline=PART_OUTLINE)
    d.rectangle([rear_pt(37.0, 8.0), rear_pt(45.0, -8.0)], fill=(68, 76, 90), outline=PART_OUTLINE)

    # Pannier cross-tube circles at (+/-55.5, -58.2)
    for sgn in (-1, 1):
        pc = rear_pt(sgn * 55.5, -58.2)
        d.ellipse([pc[0] - 10.3 * sc, pc[1] - 10.3 * sc, pc[0] + 10.3 * sc, pc[1] + 10.3 * sc], fill=PART_LIGHT, outline=PART_OUTLINE, width=2)
        d.ellipse([pc[0] - 8.0 * sc, pc[1] - 8.0 * sc, pc[0] + 8.0 * sc, pc[1] + 8.0 * sc], fill=PART_FILL, outline=(220, 225, 235), width=2)
        d.ellipse([pc[0] - 4.7 * sc, pc[1] - 4.7 * sc, pc[0] + 4.7 * sc, pc[1] + 4.7 * sc], fill=BG, outline=PART_OUTLINE, width=1)

    draw_dashed_line(d, (rx0, 130), (rx0, H - 50), color=AXIS_COL, width=2)

    # Rear View Dimensions:
    # 90 mm outer stay & 74 mm inner boss span
    d.line([rear_pt(-45, 8), (rear_pt(-45, 8)[0], 132)], fill=DIM_BLUE, width=1)
    d.line([rear_pt(45, 8), (rear_pt(45, 8)[0], 132)], fill=DIM_BLUE, width=1)
    draw_arrow(d, (rear_pt(-45, 0)[0], 136), (rear_pt(45, 0)[0], 136), color=DIM_BLUE)
    draw_pill_label(d, (rx0, 136), "90.0 mm Outer Stay Span", color=DIM_BLUE)

    d.line([rear_pt(-37, 8), (rear_pt(-37, 8)[0], 174)], fill=DIM_ORANGE, width=1)
    d.line([rear_pt(37, 8), (rear_pt(37, 8)[0], 174)], fill=DIM_ORANGE, width=1)
    draw_arrow(d, (rear_pt(-37, 0)[0], 178), (rear_pt(37, 0)[0], 178), color=DIM_ORANGE)
    draw_pill_label(d, (rx0, 178), "74.0 mm Arch Boss Span (Derived)", color=DIM_ORANGE, font=F_SMALL)

    # 111 mm pannier span
    yp_pan = rear_pt(0, -58.2)[1]
    draw_arrow(d, (rear_pt(-55.5, 0)[0], yp_pan), (rear_pt(55.5, 0)[0], yp_pan), color=DIM_BLUE)
    draw_pill_label(d, (rx0, yp_pan + 28), "111.0 mm Pannier Tube Centers", color=DIM_BLUE, font=F_SMALL)

    # Inner tire clearance width at mid-tire (u=-145 => 131.7 mm inner!)
    yp_tire = rear_pt(0, -138.3)[1]
    draw_arrow(d, (rear_pt(-65.85, 0)[0], yp_tire), (rear_pt(65.85, 0)[0], yp_tire), color=SAFE_GREEN)
    draw_pill_label(d, (rx0, yp_tire), "131.7 mm Tire Clearance @ u=-145", color=SAFE_GREEN, font=F_SMALL)

    # 184 mm inner dropout & 205 mm outer dropout
    yp_bot = rear_pt(0, -396.5)[1]
    d.line([rear_pt(-92.0, -396.5), (rear_pt(-92.0, 0)[0], yp_bot + 38)], fill=DIM_BLUE, width=1)
    d.line([rear_pt(92.0, -396.5), (rear_pt(92.0, 0)[0], yp_bot + 38)], fill=DIM_BLUE, width=1)
    draw_arrow(d, (rear_pt(-92.0, 0)[0], yp_bot + 34), (rear_pt(92.0, 0)[0], yp_bot + 34), color=DIM_BLUE)
    draw_pill_label(d, (rx0, yp_bot + 34), "184.0 mm Direct-Mount Inner Face", color=DIM_BLUE)

    d.line([rear_pt(-102.5, -396.5), (rear_pt(-102.5, 0)[0], yp_bot + 78)], fill=DIM_ORANGE, width=1)
    d.line([rear_pt(102.5, -396.5), (rear_pt(102.5, 0)[0], yp_bot + 78)], fill=DIM_ORANGE, width=1)
    draw_arrow(d, (rear_pt(-102.5, 0)[0], yp_bot + 74), (rear_pt(102.5, 0)[0], yp_bot + 74), color=DIM_ORANGE)
    draw_pill_label(d, (rx0, yp_bot + 74), "205.0 mm Outer Foot Span (2 x 10.5 mm Feet)", color=DIM_ORANGE, font=F_SMALL)

    # Legend footer
    d.rectangle([28, H - 52, W - 28, H - 14], fill=(238, 242, 248), outline=(200, 208, 220))
    d.text((48, H - 42), "LEGEND:   [BLUE] = Dimensions Given on OEM Schematics     |     [ORANGE] = Reverse-Engineered Unlabeled Dimensions (4.8923 px/mm)", fill=(35, 42, 52), font=F_NOTE)

    save_both(im, "diagram_1_assembled_datums.png")


# ==============================================================================
# DIAGRAM 2: PIECE 1 — BOTTOM ARCH TRUE-PLANE LOFT STATIONS & FEATURE DETAILS
# ==============================================================================
def make_diagram_2():
    W, H = 1900, 1180
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)

    d.rectangle([0, 0, W, 68], fill=(28, 34, 44))
    d.text((28, 18), "2. PIECE 1 (BOTTOM ARCH) — TRUE ARCH-PLANE LOFT TABLE & INTERFACE DETAILS", fill=(255, 255, 255), font=F_TITLE)

    # Left half: True Arch Plane (Y horizontal, U vertical!) at scale 2.05 px/mm
    sc = 2.05
    ax0, ay0 = 460, 165  # (Y=0, U=0)

    def uv_pt(y_mm, u_mm):
        return (ax0 + y_mm * sc, ay0 - u_mm * sc)

    d.text((38, 86), "TRUE ARCH-PLANE (U-Y) LOFT STATIONS", fill=(28, 34, 44), font=F_SUB)

    # Draw coordinate grid lines
    for u_g in [0, -61, -145, -228, -262, -288, -380, -406.6]:
        yg = uv_pt(0, u_g)[1]
        draw_dashed_line(d, (70, yg), (860, yg), color=GRID, width=1, dash=5, gap=4)

    stations = [
        (0.0,   -1.1,  25.0, 34.0, "S0 Crown Apex: u=-1.1 (Top +11.4 / Bot -13.6), 25.0x34.0"),
        (24.5,  -16.5, 18.4, 36.4, "S1 Upper Crown: (Y=±24.5, u=-16.5), 18.4x36.4 (Clears Stay!)"),
        (34.8,  -31.0, 17.2, 37.5, "S2 Shoulder: (Y=±34.8, u=-31.0), 17.2x37.5 (Single Smooth Loft)"),
        (48.2,  -61.0, 16.2, 38.0, "S3 Pannier Level: (Y=±48.2, u=-61.0), 16.2x38.0 (Boss @ ±55.5)"),
        (73.2, -160.0, 13.5, 32.2, "S4 Upper-Mid: (Y=±73.2, u=-160.0), 13.5x32.2"),
        (83.5, -228.0, 12.3, 28.1, "Bumper Top: u=-228.0 (+1.4 mm all around)"),
        (89.2, -280.0, 11.5, 25.0, "S5 Lower-Mid: (Y=±89.2, u=-280.0), Base 11.5x25.0"),
        (90.0, -288.0, 11.4, 24.5, "Bumper End: u=-288.0 (60.0 mm bumper length)"),
        (97.25,-384.0, 10.5, 18.0, "S6 Foot Neck: (Y=±97.25, u=-384.0), 10.5x18.0 (Vertical Tangent)"),
    ]

    # Draw Arch polygon in U-Y plane
    r_out = [uv_pt(0, 11.4)] + [uv_pt(y + th / 2, u) for y, u, th, _, _ in stations[1:]] + [uv_pt(102.5, -415.6), uv_pt(92.0, -415.6)]
    r_in = [uv_pt(92.0, -384.0)] + [uv_pt(y - th / 2, u) for y, u, th, _, _ in reversed(stations[1:])] + [uv_pt(0, -13.6)]
    l_in = [uv_pt(-(y - th / 2), u) for y, u, th, _, _ in stations[1:]] + [uv_pt(-92.0, -384.0), uv_pt(-92.0, -415.6), uv_pt(-102.5, -415.6)]
    l_out = [uv_pt(-(y + th / 2), u) for y, u, th, _, _ in reversed(stations[1:])]
    d.polygon(r_out + r_in + l_in + l_out, fill=PART_FILL, outline=PART_OUTLINE)

    # Highlight bumper sleeves
    for sgn in (-1, 1):
        b_poly = [uv_pt(sgn * (84.1 - 7.5), -228), uv_pt(sgn * (84.1 + 7.5), -228),
                  uv_pt(sgn * (89.8 + 7.2), -288), uv_pt(sgn * (89.8 - 7.2), -288)]
        d.polygon(b_poly, fill=PART_LIGHT, outline=PART_OUTLINE)

    # Top pivot bosses
    d.rectangle([uv_pt(-37.0, 7.6), uv_pt(37.0, -7.6)], fill=PART_LIGHT, outline=PART_OUTLINE)
    draw_dashed_line(d, (ax0, 115), (ax0, H - 70), color=AXIS_COL, width=2)
    draw_dashed_line(d, (200, ay0), (720, ay0), color=AXIS_COL, width=2)

    # Plot red dots & leader callouts on +Y stations
    for idx, (ym, um, th, ch, lbl) in enumerate(stations):
        pt = uv_pt(ym, um)
        d.ellipse([pt[0] - 5, pt[1] - 5, pt[0] + 5, pt[1] + 5], fill=DIM_ORANGE, outline=(255, 255, 255), width=2)
        lx = 695
        ly = 148 + idx * 92
        d.line([pt, (pt[0] + 35, ly), (lx - 6, ly)], fill=DIM_ORANGE, width=2)
        d.rounded_rectangle([lx, ly - 16, lx + 470, ly + 16], radius=4, fill=(255, 255, 255), outline=DIM_ORANGE, width=1)
        d.text((lx + 8, ly - 10), lbl, fill=(25, 30, 38), font=F_SMALL)

    # ---- RIGHT COLUMN: 3 ZOOMED CROSS-SECTION DETAILS ----
    rx_box = 1195
    # Detail A: Top Pivot Boss & M5 Heatset Insert Bore
    d.rounded_rectangle([rx_box, 85, W - 28, 415], radius=8, fill=(255, 255, 255), outline=(185, 195, 210), width=2)
    d.text((rx_box + 18, 98), "DETAIL A: TOP PIVOT BOSS & M5 HEATSET BORE (+Y END)", fill=(28, 34, 44), font=F_SUB)
    # Draw boss half-section at 9 px/mm around Y = 22..38 mm
    bx0, by0, bsc = rx_box + 80, 265, 9.5
    def bp(y_mm, r_mm):
        return (bx0 + (y_mm - 20.0) * bsc, by0 - r_mm * bsc)

    boss_sec = [
        bp(20, 14.0), bp(30.7, 14.0), bp(34.2, 10.5), bp(34.2, 9.4), bp(36.0, 7.6), bp(36.4, 7.6), bp(37.0, 7.0),
        bp(37.0, -7.0), bp(36.4, -7.6), bp(36.0, -7.6), bp(34.2, -9.4), bp(34.2, -10.5), bp(30.7, -14.0), bp(20, -14.0)
    ]
    d.polygon(boss_sec, fill=PART_LIGHT, outline=PART_OUTLINE)
    # Subtract M5 heatset bore (Y=37.0 inward 9.0 mm at R=3.2 + 3.5 mm tip relief at R=2.5)
    bore_sec = [
        bp(37.0, 3.8), bp(36.4, 3.2), bp(28.0, 3.2), bp(27.3, 2.5), bp(24.5, 2.5),
        bp(24.5, -2.5), bp(27.3, -2.5), bp(28.0, -3.2), bp(36.4, -3.2), bp(37.0, -3.8)
    ]
    d.polygon(bore_sec, fill=(255, 240, 222), outline=DIM_ORANGE)
    draw_dashed_line(d, bp(19, 0), bp(42, 0), color=AXIS_COL, width=2)
    draw_pill_label(d, (rx_box + 455, 165), "Boss OD: Ø15.2 mm (Tapers to Ø20.4 @ Y=20)", color=DIM_ORANGE, font=F_SMALL)
    draw_pill_label(d, (rx_box + 455, 205), "Narrow Crown (|Y|<=33.7) Clears Stay Naturally", color=SAFE_GREEN, font=F_SMALL)
    draw_pill_label(d, (rx_box + 455, 265), "M5 Heatset Bore: Ø6.4 x 9.0 mm Deep", color=LOCK_RED, font=F_SMALL)
    draw_pill_label(d, (rx_box + 455, 305), "+ Ø5.0 x 3.5 mm Bolt Tip Relief (Total 12.5)", color=DIM_BLUE, font=F_SMALL)
    draw_pill_label(d, (rx_box + 455, 355), "Flat Clamping Shoulder: Y = ±37.0 (74.0 Span)", color=SAFE_GREEN, font=F_SMALL)

    # Detail B: Pannier Cross-Tube Section
    d.rounded_rectangle([rx_box, 435, W - 28, 760], radius=8, fill=(255, 255, 255), outline=(185, 195, 210), width=2)
    d.text((rx_box + 18, 448), "DETAIL B: PANNIER CROSS-TUBE & STADIUM LEG SECTION", fill=(28, 34, 44), font=F_SUB)
    tx0, ty0, tsc = rx_box + 225, 610, 4.4
    def tp(w_mm, r_mm):
        return (tx0 + w_mm * tsc, ty0 - r_mm * tsc)

    tube_poly = [
        tp(-40, 8.0), tp(-25.3, 8.0), tp(-23.0, 10.3), tp(23.0, 10.3), tp(25.3, 8.0), tp(40, 8.0),
        tp(40, -8.0), tp(25.3, -8.0), tp(23.0, -10.3), tp(-23.0, -10.3), tp(-25.3, -8.0), tp(-40, -8.0)
    ]
    d.polygon(tube_poly, fill=PART_FILL, outline=PART_OUTLINE)
    # Show coaxial M5 heatset blind bores (Ø6.4 x 9.0 + Ø5.0 x 3.5 relief = 12.5 mm) at both ±40 ends, solid 55 mm core!
    for sgn_w in (-1, 1):
        w_face = sgn_w * 40.0
        w_ins = sgn_w * 31.0
        w_rel = sgn_w * 27.5
        d.rectangle([tp(min(w_face, w_ins), 3.2), tp(max(w_face, w_ins), -3.2)], fill=(255, 240, 222), outline=LOCK_RED)
        d.rectangle([tp(min(w_ins, w_rel), 2.5), tp(max(w_ins, w_rel), -2.5)], fill=(255, 240, 222), outline=DIM_ORANGE)
    draw_dashed_line(d, tp(-45, 0), tp(45, 0), color=AXIS_COL, width=2)
    draw_arrow(d, tp(-40, 15), tp(40, 15), color=DIM_BLUE)
    draw_pill_label(d, tp(0, 21), "80.0 mm Overall (Solid 55 mm Center Core!)", color=DIM_BLUE, font=F_SMALL)
    draw_arrow(d, tp(-23, -15), tp(23, -15), color=DIM_ORANGE)
    draw_pill_label(d, tp(0, -22), "46.0 mm x Ø20.6 Hub (14.7 mm Ø16 Ends)", color=DIM_ORANGE, font=F_SMALL)
    draw_pill_label(d, (rx_box + 535, 555), "Clamping Ends: Ø16.0 mm", color=LOCK_RED, font=F_SMALL)
    draw_pill_label(d, (rx_box + 535, 600), "Both Ends: Ø6.4 x 9.0 M5", color=LOCK_RED, font=F_SMALL)
    draw_pill_label(d, (rx_box + 535, 645), "Heatset Insert Bores", color=LOCK_RED, font=F_SMALL)
    draw_pill_label(d, (rx_box + 535, 680), "(+ Ø5.0 x 3.5 Tip Relief)", color=SAFE_GREEN, font=F_SMALL)

    # Detail C: Bottom Direct-Mount Dropout Foot
    d.rounded_rectangle([rx_box, 780, W - 28, H - 24], radius=8, fill=(255, 255, 255), outline=(185, 195, 210), width=2)
    d.text((rx_box + 18, 793), "DETAIL C: DIRECT-MOUNT DROPOUT FOOT (Y = ±92..±102.5)", fill=(28, 34, 44), font=F_SUB)
    fx0, fy0, fsc = rx_box + 150, 965, 5.8
    # Side view of foot (W horizontal [-9..+9], U vertical [-384..-415.6])
    d.rounded_rectangle([fx0 - 9 * fsc, fy0 - 22.6 * fsc, fx0 + 9 * fsc, fy0 + 9 * fsc], radius=int(9 * fsc), fill=PART_FILL, outline=PART_OUTLINE)
    d.rounded_rectangle([fx0 - 5.3 * fsc, fy0 - 20.1 * fsc, fx0 + 5.3 * fsc, fy0 + 9 * fsc], radius=int(5.3 * fsc), fill=PART_LIGHT, outline=DIM_ORANGE)
    for du_h in (-15.0, 0.0):
        yc = fy0 + du_h * fsc
        d.ellipse([fx0 - 2.7 * fsc, yc - 2.7 * fsc, fx0 + 2.7 * fsc, yc + 2.7 * fsc], fill=BG, outline=(255, 255, 255), width=2)
    draw_pill_label(d, (rx_box + 465, 855), "Foot Width x Thick: 18.0 x 10.5 mm", color=DIM_ORANGE, font=F_SMALL)
    draw_pill_label(d, (rx_box + 465, 895), "Outer Counterbore Slot: 10.6 W x 3.0 Deep", color=DIM_ORANGE, font=F_SMALL)
    draw_pill_label(d, (rx_box + 465, 935), "Remaining Clamping Web: 7.5 mm", color=SAFE_GREEN, font=F_SMALL)
    draw_pill_label(d, (rx_box + 465, 975), "2x Ø5.4 M5 Holes @ 15.0 mm Pitch", color=LOCK_RED, font=F_SMALL)
    draw_pill_label(d, (rx_box + 465, 1015), "(Lower = u=-406.6 Frame Eyelet, R9.0 Tip)", color=DIM_BLUE, font=F_SMALL)

    save_both(im, "diagram_2_bottom_arch_blueprint.png")


# ==============================================================================
# DIAGRAM 3: PIECE 2 — TOP WISHBONE STAY COMPLETE VERTEX & FILLET BLUEPRINT
# ==============================================================================
def make_diagram_3():
    W, H = 1900, 980
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)

    d.rectangle([0, 0, W, 68], fill=(28, 34, 44))
    d.text((28, 18), "3. PIECE 2 (TOP WISHBONE STAY) — PLANFORM VERTICES, FILLETS & LUG DETAILS", fill=(255, 255, 255), font=F_TITLE)

    # Planform View (X horizontal [-8..362], Y vertical [-45..+45]) at scale 3.7 px/mm!
    sc = 3.7
    sx0, sy0 = 215, 455

    def sp(x_mm, y_mm):
        return (sx0 + x_mm * sc, sy0 - y_mm * sc)

    d.text((40, 88), "TOP PLANFORM (X-Y) — EXACT SKELETON VERTICES & FILLET RADII", fill=(28, 34, 44), font=F_SUB)

    poly_mm = [
        (-8.0, -4.0), (-8.0, 4.0), (24.0, 4.0), (52.0, 26.0), (311.0, 41.15), (337.0, 45.0), (362.0, 45.0),
        (362.0, 37.0), (337.0, 37.0), (311.0, 34.65), (54.0, 19.5), (36.0, 10.0),
        (36.0, -10.0), (54.0, -19.5), (311.0, -34.65), (337.0, -37.0), (362.0, -37.0),
        (362.0, -45.0), (337.0, -45.0), (311.0, -41.15), (52.0, -26.0), (24.0, -4.0)
    ]
    d.polygon([sp(x, y) for x, y in poly_mm], fill=PART_FILL, outline=PART_OUTLINE)
    draw_dashed_line(d, sp(-22, 0), sp(380, 0), color=AXIS_COL, width=2)
    draw_dashed_line(d, sp(0, -22), sp(0, 22), color=LOCK_RED, width=2)
    draw_dashed_line(d, sp(351.0, -56), sp(351.0, 56), color=LOCK_RED, width=2)

    # Show counterbores on rear lugs (X=351, |Y|=42.2..45.0, R=4.7) & M5 holes (R=2.7)
    for sgn in (-1, 1):
        y_out = sgn * 45.0
        y_in = sgn * 37.0
        y_cb = sgn * 42.2
        d.rectangle([sp(351 - 2.7, max(y_out, y_in)), sp(351 + 2.7, min(y_out, y_in))], fill=(255, 240, 222), outline=DIM_ORANGE)
        d.rectangle([sp(351 - 4.7, max(y_out, y_cb)), sp(351 + 4.7, min(y_out, y_cb))], fill=(253, 222, 225), outline=LOCK_RED)
    d.rectangle([sp(-2.7, 4.0), sp(2.7, -4.0)], fill=(255, 240, 222), outline=DIM_ORANGE)

    # Key X-station dimensions above view
    for x_st, y_line, txt, col in [
        (351.0, 184, "351.0 mm Pivot-to-Pivot Span (Derived)", DIM_ORANGE),
        (362.0, 144, "362.0 mm Front Hole to Rear Tip (Total Length = 370.0 mm w/ -8.0 Nose)", DIM_BLUE),
    ]:
        d.line([sp(0, 10), (sp(0, 0)[0], y_line - 6)], fill=col, width=1)
        d.line([sp(x_st, 45), (sp(x_st, 0)[0], y_line - 6)], fill=col, width=1)
        draw_arrow(d, (sp(0, 0)[0], y_line), (sp(x_st, 0)[0], y_line), color=col)
        draw_pill_label(d, ((sp(0, 0)[0] + sp(x_st, 0)[0]) / 2, y_line), txt, color=col)

    # Vertex & Fillet Callouts on Planform
    callouts = [
        ((-8.0, 4.0), (145, 255), "Front Tongue: X=[-8..24], W=8.0 mm\nØ5.4 M5 Hole @ X=0, Z=8.0"),
        ((24.0, 4.0), (355, 232), "Neck Bend (24.0, ±4.0), R22"),
        ((36.0, 0.0), (415, 455), "Inner Y-Crotch @ X=36.0 (2x R9.5 Arc)"),
        ((52.0, 26.0), (605, 242), "Fork Shoulder: Outer (52, ±26) R28\nInner (54, ±19.5) R24 -> 6.5 mm Arm"),
        ((180.0, 33.5), (945, 252), "Tapered Blade: 6.5 W x 16.0 H mm\n1.93° Half-Angle (X=52 -> 311)"),
        ((311.0, 41.15), (1265, 232), "Rear Jog Start (311, ±34.65..±41.15) R24"),
        ((337.0, 45.0), (1430, 650), "Parallel Rear Lugs: X=[337..362]\nInner ±37.0 (74) / Outer ±45.0 (90)\nLug Thickness = 8.0 mm, R20 Blend"),
    ]
    for (vx, vy), lpos, txt in callouts:
        vp = sp(vx, vy)
        d.ellipse([vp[0] - 5, vp[1] - 5, vp[0] + 5, vp[1] + 5], fill=DIM_ORANGE, outline=(255, 255, 255), width=2)
        d.line([vp, lpos], fill=DIM_ORANGE, width=2)
        draw_pill_label(d, lpos, txt, color=DIM_ORANGE, font=F_SMALL)

    # Right Span Arrows (74 mm & 90 mm)
    xr1, xr2 = 1650, 1765
    d.line([sp(362, 37), (xr1 + 8, sp(362, 37)[1])], fill=SAFE_GREEN, width=1)
    d.line([sp(362, -37), (xr1 + 8, sp(362, -37)[1])], fill=SAFE_GREEN, width=1)
    draw_arrow(d, (xr1, sp(362, 37)[1]), (xr1, sp(362, -37)[1]), color=SAFE_GREEN)
    draw_pill_label(d, (xr1, sy0 - 28), "74.0 mm\nInner Clevis", color=SAFE_GREEN, font=F_SMALL)

    d.line([sp(362, 45), (xr2 + 8, sp(362, 45)[1])], fill=DIM_BLUE, width=1)
    d.line([sp(362, -45), (xr2 + 8, sp(362, -45)[1])], fill=DIM_BLUE, width=1)
    draw_arrow(d, (xr2, sp(362, 45)[1]), (xr2, sp(362, -45)[1]), color=DIM_BLUE)
    draw_pill_label(d, (xr2 + 45, sy0 + 35), "90.0 mm\nOuter Span", color=DIM_BLUE, font=F_SMALL)

    # ---- BOTTOM PANEL: SIDE ELEVATION (X-Z) & COUNTERBORE DETAIL ----
    d.line([(35, 705), (W - 35, 705)], fill=(210, 216, 226), width=2)
    d.text((40, 720), "SIDE ELEVATION (X-Z) — PRINT BED Z = 0, UNIFORM 16.0 mm HEIGHT & 47.7° END BEVELS", fill=(28, 34, 44), font=F_SUB)

    zy0 = 860
    def zp(x_mm, z_mm):
        return (sx0 + x_mm * sc, zy0 - z_mm * sc)

    side_stay = [
        zp(-8.0, 3.8), zp(-4.6, 0.0), zp(358.6, 0.0), zp(362.0, 3.8),
        zp(362.0, 12.2), zp(358.6, 16.0), zp(-4.6, 16.0), zp(-8.0, 12.2)
    ]
    d.polygon(side_stay, fill=PART_LIGHT, outline=PART_OUTLINE)
    for xh in (0.0, 351.0):
        hc = zp(xh, 8.0)
        d.ellipse([hc[0] - 2.7 * sc, hc[1] - 2.7 * sc, hc[0] + 2.7 * sc, hc[1] + 2.7 * sc], fill=BG, outline=(255, 255, 255), width=2)
    hc_cb = zp(351.0, 8.0)
    d.ellipse([hc_cb[0] - 4.7 * sc, hc_cb[1] - 4.7 * sc, hc_cb[0] + 4.7 * sc, hc_cb[1] + 4.7 * sc], outline=LOCK_RED, width=2)

    draw_dashed_line(d, (90, zy0), (1680, zy0), color=SAFE_GREEN, width=2)
    draw_pill_label(d, (460, zy0 + 26), "Flat Print Bed Plane Z = 0.0 mm (Zero Supports Needed!)", color=SAFE_GREEN, font=F_SMALL)
    draw_pill_label(d, (980, zy0 - 32), "Uniform Blade Depth: Z = 16.0 mm | End Chamfers: 3.4 x 3.8 mm (47.7° from horizontal)", color=DIM_ORANGE, font=F_SMALL)
    draw_pill_label(d, (1630, 825), "Rear Counterbore:\nØ9.4 x 2.8 Deep (45° Seat)\n+ Ø5.4 M5 Thru", color=LOCK_RED, font=F_SMALL)

    save_both(im, "diagram_3_top_stay_blueprint.png")


# ==============================================================================
# DIAGRAM 4: ASA vs CARBON FIBER STRUCTURAL BEEF-UP & LOCKED DATUM ZONES
# ==============================================================================
def make_diagram_4():
    W, H = 1900, 960
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)

    d.rectangle([0, 0, W, 68], fill=(28, 34, 44))
    d.text((28, 18), "4. REDESIGNING FOR FDM ASA — LOCKED MATING DATUMS vs. SAFE REINFORCEMENT ZONES", fill=(255, 255, 255), font=F_TITLE)

    # Panel 1: Arch Leg Cross-Section (OEM Carbon 13.5x33 vs ASA Beefed-Up 19x46)
    d.rounded_rectangle([35, 92, 625, H - 35], radius=10, fill=(255, 255, 255), outline=(185, 195, 210), width=2)
    d.text((55, 110), "A. ARCH LEG SECTION (MID-LEG u=-145)", fill=(28, 34, 44), font=F_SUB)
    cx1, cy1, sc1 = 330, 440, 8.2

    # ASA expanded stadium (19 x 46 mm, shifted +2.75 mm outward in Y away from tire!)
    d.rounded_rectangle([cx1 - (6.75) * sc1, cy1 - 23 * sc1, cx1 + (12.25) * sc1, cy1 + 23 * sc1],
                        radius=int(9.5 * sc1), fill=SAFE_GREEN_FILL, outline=SAFE_GREEN, width=3)
    # OEM Carbon stadium (13.5 x 33 mm centered at cx1, cy1)
    d.rounded_rectangle([cx1 - 6.75 * sc1, cy1 - 16.5 * sc1, cx1 + 6.75 * sc1, cy1 + 16.5 * sc1],
                        radius=int(6.75 * sc1), fill=PART_FILL, outline=PART_OUTLINE, width=2)
    # Tire side lock line on left (-Y inner side)
    d.line([(cx1 - 6.75 * sc1, cy1 - 26 * sc1), (cx1 - 6.75 * sc1, cy1 + 26 * sc1)], fill=LOCK_RED, width=4)
    draw_pill_label(d, (cx1 - 120, cy1), "TIRE SIDE\n(Keep Inner\nClearance!)", color=LOCK_RED, font=F_SMALL)
    draw_pill_label(d, (cx1 + 145, cy1), "Grow Outward\n+5.5 mm", color=SAFE_GREEN, font=F_SMALL)
    draw_pill_label(d, (cx1 + 20, cy1 - 215), "Grow Fore/Aft +6.5 mm each way", color=SAFE_GREEN, font=F_SMALL)
    d.text((58, 705), "• OEM Carbon Section: 13.5 x 33.0 mm\n• Recommended ASA:  19.0 x 46.0 mm\n  (+5.5 mm outward, ±6.5 mm fore-aft)\n• Fore-aft Bending Stiffness I_xx: +280% (3.8x)\n• Lateral Bending Stiffness I_yy:  +290% (3.9x)\n• Print w/ 6-8 perimeters (2.4-3.2 mm shell)\n  + 40-50% gyroid infill in ASA!", fill=(30, 36, 44), font=F_NOTE)

    # Panel 2: Top Wishbone Blade Section (OEM 6.5x16 vs ASA 11x22 or Flanged I-Beam)
    d.rounded_rectangle([655, 92, 1245, H - 35], radius=10, fill=(255, 255, 255), outline=(185, 195, 210), width=2)
    d.text((675, 110), "B. TOP STAY BLADE SECTION (X=55..305)", fill=(28, 34, 44), font=F_SUB)
    cx2, cy2, sc2 = 950, 430, 12.0

    # ASA expanded blade (11.0 W x 22.0 H, growing inward/outward & downward/upward)
    d.rounded_rectangle([cx2 - 5.5 * sc2, cy2 - 11.0 * sc2, cx2 + 5.5 * sc2, cy2 + 11.0 * sc2],
                        radius=18, fill=SAFE_GREEN_FILL, outline=SAFE_GREEN, width=3)
    # OEM 6.5 x 16.0 mm rectangle
    d.rectangle([cx2 - 3.25 * sc2, cy2 - 8.0 * sc2, cx2 + 3.25 * sc2, cy2 + 8.0 * sc2],
                fill=PART_FILL, outline=PART_OUTLINE, width=2)
    draw_pill_label(d, (cx2, cy2 - 165), "Grow Height: 16 -> 22-24 mm (+Z / -Z)", color=SAFE_GREEN, font=F_SMALL)
    draw_pill_label(d, (cx2, cy2 + 165), "Grow Width: 6.5 -> 10-12 mm (Inward/Outward)", color=SAFE_GREEN, font=F_SMALL)
    d.text((678, 705), "• OEM Carbon Blade: 6.5 x 16.0 mm\n• Recommended ASA: 11.0 x 22.0 mm\n  (taper back to 8.0 x 16.0 only at rear lugs!)\n• Vertical Bending I_yy: +340% (4.4x stiffer)\n• Lateral Buckling I_zz: +725% (8.2x stiffer!)\n• Add a 12 mm thick bridge crossbar across\n  the wishbone at X=180 mm to stop splaying!", fill=(30, 36, 44), font=F_NOTE)

    # Panel 3: Critical Hardware & Composite Pin Tricks for ASA
    d.rounded_rectangle([1275, 92, W - 35, H - 35], radius=10, fill=(255, 255, 255), outline=(185, 195, 210), width=2)
    d.text((1295, 110), "C. LOCKED DATUMS & METAL-CORE TRICKS", fill=(28, 34, 44), font=F_SUB)

    d.rounded_rectangle([1300, 155, W - 60, 455], radius=8, fill=LOCK_RED_FILL, outline=LOCK_RED, width=2)
    d.text((1318, 168), "DO NOT CHANGE (BIKE / BAG MATING):", fill=LOCK_RED, font=F_DIM)
    d.text((1318, 202), "1. 184.0 mm Inner Dropout Span (Y = ±92.0)\n2. Ø16.0 mm Pannier Clamping Stubs (14.7 L)\n   & 111.0 mm Lateral Spacing (Y = ±55.5)\n3. 74.0 mm Top Boss Span / 90.0 mm Outer\n4. 351.0 mm Stay Pivot-to-Pivot Span\n5. 418.0 mm Crown-to-Eyelet Length & 17.5°\n6. Ø6.4 mm Insert Bores / Ø5.4 mm M5 Thru", fill=(45, 20, 24), font=F_NOTE)

    d.rounded_rectangle([1300, 480, W - 60, H - 60], radius=8, fill=SAFE_GREEN_FILL, outline=SAFE_GREEN, width=2)
    d.text((1318, 495), "HIGH-STRENGTH ASA UPGRADES:", fill=SAFE_GREEN, font=F_DIM)
    d.text((1318, 530), "1. Pannier Cross-Tube Core:\n   Bore to Ø10.2 mm & epoxy an 80 mm long\n   Ø10 mm Alu or CF tube inside the Ø16 boss!\n   Eliminates layer-shear failure under bags.\n2. Dropout Clamping Web:\n   Thicken outer foot from 10.5 -> 14.0 mm\n   (web 7.5 -> 11.0 mm; uses M5x20mm bolt).\n3. Top Boss Thru-Rod:\n   Drill Ø5.2 thru entire 74 mm crown & run\n   one continuous M5 threaded rod + locknuts!\n4. Slicer Shrinkage:\n   Scale X & Y by 100.5% - 100.6% for ASA.", fill=(18, 48, 28), font=F_NOTE)

    save_both(im, "diagram_4_asa_structural_redesign.png")


if __name__ == "__main__":
    make_diagram_1()
    make_diagram_2()
    make_diagram_3()
    make_diagram_4()
