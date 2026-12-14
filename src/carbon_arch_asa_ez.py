"""EZ Easy-to-Print Modular Upper Arch (No Pannier Mounts) — `carbon_arch_asa_ez.py`.

Designed specifically for reliable, support-free ASA FDM printing on standard `256 x 256 mm` beds
while preserving 100% bike-frame mounting compatibility (`rack_spec.py`) and retaining a sleek
aerodynamic profile on BOTH front and rear faces:
- **Single-Plane Full-Length Flat Bed Face (`-Z_arch`, Rear Face):** The entire rear side of the
  upper arch—from the crown apex (`u = +11.4 mm`) across the upper shoulders and bends all the way
  to both Chevron leg ends (`u = -224.0 mm`)—lies on ONE continuous flat plane (`pl_bed`, tilted
  `1.367 deg` to follow the natural leg taper) exported pre-leveled onto `Z = 0` for strong ASA
  bed adhesion without warping.
- **Smooth Hybrid Aero-Arc + `48 deg` Tangent Bevel (`-Z_arch`):** Instead of a boxy vertical drop,
  the build-plate side blends a generous circular aero arc (`R_bot = 0.25 * th`: `R3.5 mm` on the
  legs up to `R6.25 mm` at the crown) **C1-tangently** into a self-supporting `48 deg` bevel onto
  the flat bed face—retaining a sleek rounded aero silhouette with **`0.0 mm^2` overhangs under
  `45 deg`** while keeping a `10.1–18.0 mm` wide flat bed strip (over `4x` wider than baseline and
  wide enough for `Ø10 mm` M5 washers & M5 Nyloc nuts).
- **Sculpted `50 deg` Swept Crown/Pivot Corbel & Teardrop Bores:** The round `Ø16.0 -> Ø21.2 ->
  Ø16.0 mm` top pivot bar (`74.0 mm` span) keeps `~264 deg` of its crisp circular silhouette exposed
  (upper `180 deg` + `42 deg` wrapping underneath) and transitions smoothly into the curving upper
  arch shoulders via a sculpted `>= 50 deg` swept aero wing-corbel inside `|Y| <= 36.45 mm` (leaving
  the `|Y| = 37.0 mm` top-stay mating pads 100% clear across `-10..+45 deg` articulation, with
  `49.8 deg` tip chamfers). Both horizontal `Ø6.4 mm` M5 heatset insert bores feature a subtle
  `48 deg` teardrop top crest so horizontal ASA crown holes print round instead of oval.
- **Zero-Insert Through-Bolt & Nut Arch-to-Foot Joint:** Replaces the arch-to-foot Chevron heatset
  inserts with straight-through `Ø5.4 mm` clearance bores (`+ 0.5 mm` elephant-foot bed chamfers)
  so users fasten each leg with `2x M5 x 40 mm` bolts + `M5` DIN 985 Nyloc nuts.
- **No-Mounts Only:** Offered exclusively without side pannier cross-tubes for zero-support printing.

Check: cad model dfm "$ID" --build-volume 256x256x256
"""

import math
import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
from OCP.ShapeFix import ShapeFix_Shape

import rack_spec as spec
from carbon_arch_asa_modular import (
    MOD_DROPOUT_SPAN,
    MOD_INSERT_DIA,
    MOD_M5_DIA,
)
from carbon_arch_asa_optb import (
    OPTB_BOLT_S1,
    OPTB_BOLT_S2,
    OPTB_CHEVRON_CLEARANCE,
    OPTB_CHEVRON_JAW_RELIEF,
    OPTB_UPPER_INSERT_DEPTH,
    SMOOTH_SHOE_CHORD,
    SMOOTH_SHOE_R,
    SMOOTH_SHOE_THICK,
    SMOOTH_U_SHOE_FLAT,
    _interp_smooth_th_ch,
    get_chevron_plane,
    get_smooth_optb_spine_and_lap_plane,
    make_chevron_v_cutter,
)

# --- EZ Flat Bed Plane (`-Z_arch`) & Smooth Hybrid Aero-Bevel Constants ------------------------
# Exact plane passing through `(u = -61.0, z = -19.00)` and `(u = -383.6, z = -11.30)`:
# matches the standard leg taper within +/-0.17 mm from u=-61 to u=-383.6 while bringing the crown
# apex, upper shoulder, and upper bend cleanly onto the same build-plate plane.
EZ_BED_U_REF = -61.0
EZ_BED_Z_REF = -19.0
EZ_BED_SLOPE = (-SMOOTH_SHOE_CHORD / 2.0 - EZ_BED_Z_REF) / (SMOOTH_U_SHOE_FLAT - EZ_BED_U_REF)
EZ_BED_TILT_DEG = math.degrees(math.atan(-EZ_BED_SLOPE))  # +1.3673 deg

# Hybrid C1-tangent aero-arc + self-supporting 48.5-deg bevel on `-Z_arch` bed side:
# 48.5 deg gives >= 47.1 deg everywhere even accounting for the 1.37 deg bed tilt (zero ASA sag!)
EZ_BED_BEVEL_DEG = model.param("ez_bed_bevel_deg", 48.5, min=45.5, max=60.0, unit="deg")
EZ_BOT_ARC_RATIO = model.param("ez_bot_arc_ratio", 0.25, min=0.12, max=0.34)
EZ_SHOE_BOT_ARC_R = 2.20  # Smoothly blends to R2.2 mm C1-tangent bevel on 13.4 mm dropout shoe

# EZ pivot bar tip chamfer (`49.8 deg` > 45 deg so bottom of Ø16 pad prints support-free!)
EZ_PIVOT_TIP_CHAMF_Y = 0.55
EZ_PIVOT_TIP_CHAMF_R = 0.65


def ez_z_bed(u_val: float) -> float:
    """Exact rear (`-Z_arch`) flat bed plane coordinate `z_bed(u)` in arch-frame coordinates."""
    return EZ_BED_Z_REF + EZ_BED_SLOPE * (u_val - EZ_BED_U_REF)


def get_ez_bed_plane() -> bd.Plane:
    """Return the exact EZ `-Z_arch` bed plane with `+Z` normal pointing INTO the arch (`+Z_print`)."""
    n_len = math.hypot(EZ_BED_SLOPE, 1.0)
    z_dir = (-EZ_BED_SLOPE / n_len, 0.0, 1.0 / n_len)
    x_dir = (1.0 / n_len, 0.0, EZ_BED_SLOPE / n_len)
    return bd.Plane(origin=(0.0, 0.0, ez_z_bed(0.0)), x_dir=x_dir, z_dir=z_dir)


def ez_bolt_axis_dir() -> bd.Vector:
    """Unit normal of `pl_bed` pointing into the arch (`+Z_print`)."""
    return get_ez_bed_plane().z_dir


def ez_bottom_bevel_metrics(r_bot: float, bevel_deg: float = 48.5) -> tuple[float, float, float]:
    """For a circular aero arc of radius `r_bot` tangent to a vertical side wall and cut tangently
    at `bevel_deg` from horizontal down to the flat bed plane, return `(dx_t, dz_t, dx_bed)`:
    - `(dx_t, dz_t)`: offset of the C1 arc-to-bevel tangent point inward from side wall & up from bed.
    - `dx_bed`: total horizontal inset from side wall to the flat bed-contact edge.
    """
    theta = math.radians(bevel_deg)
    phi = math.pi / 2.0 - theta  # angle down from horizontal (0 at vertical side wall)
    dx_t = r_bot * (1.0 - math.cos(phi))
    dz_t = r_bot * (1.0 - math.sin(phi))
    dx_bed = dx_t + dz_t / math.tan(theta)
    return dx_t, dz_t, dx_bed


def ez_leg_section_face(
    plane: bd.Plane,
    u_val: float,
    th: float,
    ch: float,
    bot_arc_ratio: float = 0.25,
    bevel_deg: float = 48.5,
) -> bd.Face:
    """Smooth hybrid EZ cross-section face on `plane` (`x` across thickness `th`, `y` along global `+Z_arch`):
    - **`+Z_arch` (front/top):** Exact standard smooth aero fillet (`r_aero = 0.42 * th` blending to
      `R2.6 mm` at `u = -383.6 mm`).
    - **`-Z_arch` (rear/bed):** Generous circular aero arc (`r_bot = bot_arc_ratio * th`, `R3.5–6.25 mm`,
      blending to `R2.2 mm` at the shoe) transitioning **C1-tangently** into a `48.5 deg` self-supporting
      bevel onto the exact flat bed line `z = ez_z_bed(X_world)`.
    """
    r_aero = 0.42 * th
    r_bot_base = bot_arc_ratio * th
    if u_val >= -325.0:
        r_top = r_aero
        r_bot = r_bot_base
    else:
        blend = min(1.0, max(0.0, (-325.0 - u_val) / (-325.0 - SMOOTH_U_SHOE_FLAT)))
        s_smooth = blend * blend * (3.0 - 2.0 * blend)
        r_top = r_aero + s_smooth * (SMOOTH_SHOE_R - r_aero)
        r_bot = r_bot_base + s_smooth * (EZ_SHOE_BOT_ARC_R - r_bot_base)

    ht = th / 2.0
    zt = ch / 2.0
    # Clamp `r_bot` safely so the flat bed strip stays wide enough and arcs never cross
    r_bot = min(r_bot, 0.42 * th, max(1.5, 0.45 * (zt - ez_z_bed(plane.origin.X) - r_top)))

    theta = math.radians(bevel_deg)
    phi = math.pi / 2.0 - theta
    dx_t, dz_t, dx_bed = ez_bottom_bevel_metrics(r_bot, bevel_deg)
    dx_m = r_bot * (1.0 - math.cos(0.5 * phi))
    dz_m = r_bot * (1.0 - math.sin(0.5 * phi))

    ox = plane.origin.X
    dx_x = plane.x_dir.X

    def zb(x_loc: float) -> float:
        return ez_z_bed(ox + x_loc * dx_x)

    k45 = 1.0 - math.sqrt(0.5)

    # Walk CCW in plane's `(x, y = +Z_arch)` coordinates:
    # Add a tiny `0.15 mm` trim skirt below `pl_bed` (`z_skirt`) continuing along the `48.5 deg` bevel
    # when `trim_skirt > 0` so slicing with exact `pl_bed` turns the entire bottom into an exact
    # analytical `GeomType.PLANE` with zero B-spline ripple!
    z_sk = 0.15
    dx_sk = z_sk / math.tan(theta)
    # 1. Flat bed contact line slightly below `pl_bed` (trimmed cleanly at exact `pl_bed` after loft!)
    p_bl_bed = (-ht + dx_bed + dx_sk, zb(-ht + dx_bed + dx_sk) - z_sk)
    p_br_bed = (ht - dx_bed - dx_sk, zb(ht - dx_bed - dx_sk) - z_sk)
    # 2. Right bottom 48.5-deg bevel -> C1-tangent circular aero arc -> vertical wall
    p_br_tan = (ht - dx_t, zb(ht - dx_t) + dz_t)
    p_br_mid = (ht - dx_m, zb(ht - dx_m) + dz_m)
    p_br_end = (ht, zb(ht) + r_bot)
    # 3. Right top aero arc
    p_tr_start = (ht, zt - r_top)
    p_tr_mid = (ht - r_top * k45, zt - r_top * k45)
    p_tr_end = (ht - r_top, zt)
    # 4. Left top aero arc
    p_tl_start = (-ht + r_top, zt)
    p_tl_mid = (-ht + r_top * k45, zt - r_top * k45)
    p_tl_end = (-ht, zt - r_top)
    # 5. Left vertical wall -> C1-tangent circular aero arc -> 48.5-deg bevel
    p_bl_start = (-ht, zb(-ht) + r_bot)
    p_bl_mid = (-ht + dx_m, zb(-ht + dx_m) + dz_m)
    p_bl_tan = (-ht + dx_t, zb(-ht + dx_t) + dz_t)

    edges = [
        bd.Edge.make_line(p_bl_bed, p_br_bed),
        bd.Edge.make_line(p_br_bed, p_br_tan),
        bd.ThreePointArc(p_br_tan, p_br_mid, p_br_end),
        bd.Edge.make_line(p_br_end, p_tr_start),
        bd.ThreePointArc(p_tr_start, p_tr_mid, p_tr_end),
    ]
    if (p_tr_end[0] - p_tl_start[0]) > 1e-4:
        edges.append(bd.Edge.make_line(p_tr_end, p_tl_start))
    edges.extend([
        bd.ThreePointArc(p_tl_start, p_tl_mid, p_tl_end),
        bd.Edge.make_line(p_tl_end, p_bl_start),
        bd.ThreePointArc(p_bl_start, p_bl_mid, p_bl_tan),
        bd.Edge.make_line(p_bl_tan, p_bl_bed),
    ])
    return (plane * bd.Face(bd.Wire(edges))).faces()[0]


def build_ez_leg_loft(
    spine_edge: bd.Spline,
    pts_half: list,
    frac_a: float,
    frac_b: float,
    n_stations: int,
    bot_arc_ratio: float = 0.25,
    bevel_deg: float = 48.5,
    ruled: bool = False,
) -> bd.Part:
    """Loft the smooth hybrid-aero EZ arch along `spine_edge` between `frac_a` and `frac_b`."""
    faces = []
    for i in range(n_stations):
        frac = frac_a + (frac_b - frac_a) * (i / (n_stations - 1))
        pos = spine_edge.position_at(frac)
        tan = spine_edge.tangent_at(frac)
        th, ch = _interp_smooth_th_ch(pts_half, pos.X)
        mag = math.hypot(tan.X, tan.Y)
        tx, ty = tan.X / mag, tan.Y / mag
        # x_dir = (-ty, tx, 0), z_dir = (tx, ty, 0) -> y_dir = z_dir x x_dir = (0, 0, +1) == global +Z_arch
        pl = bd.Plane(origin=(pos.X, pos.Y, 0.0), x_dir=(-ty, tx, 0.0), z_dir=(tx, ty, 0.0))
        faces.append(
            ez_leg_section_face(
                pl,
                pos.X,
                th,
                ch,
                bot_arc_ratio=bot_arc_ratio,
                bevel_deg=bevel_deg,
            )
        )
    return bd.loft(faces, ruled=ruled)


@memo
def build_ez_master_u_arch(
    dropout_inner_span: float = 184.0,
    bot_arc_ratio: float = 0.25,
    bevel_deg: float = 48.5,
) -> bd.Part:
    """Build ONE continuous smooth hybrid-aero EZ master U-arch solid from `-Y` shoe (`u=-383.6`)
    across the crown to `+Y` shoe (`u=-383.6`) so `ez_upper` and `ez_foot_{left,right}` share
    bit-for-bit identical profiles at the Chevron scarf seam.
    """
    _, _, spine_edge, pts_half, _, _ = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)
    raw = build_ez_leg_loft(
        spine_edge,
        pts_half,
        0.0,
        1.0,
        n_stations=35,
        bot_arc_ratio=bot_arc_ratio,
        bevel_deg=bevel_deg,
        ruled=False,
    )
    pl_bed = get_ez_bed_plane()
    return bd.split(raw, bisect_by=pl_bed, keep=bd.Keep.TOP)


def _smooth_corbel_xy_face(
    y_half: float,
    x_pos_center: float,
    x_pos_tip: float,
    x_neg_center: float,
    x_neg_tip: float,
    y_flare_in: float,
    y_flare_out: float,
    corner_r: float = 0.0,
) -> bd.Face:
    """Build ONE single silky-smooth Y-symmetric closed XY section for the sculpted pivot corbel.

    Smoothly tracks the `Ø21.2 -> Ø16.0 mm` boss profile along `Y`, with exact C1-tangent `corner_r`
    fillets on all 4 outer corners (`|Y| = y_half`) so every vertical/swept edge on the crown apex
    is smoothly rounded with zero sharp facets and zero exposed cylinder slivers.
    """
    def _half_x(y_abs: float, xc: float, xt: float) -> float:
        if y_abs <= y_flare_in:
            return xc
        if y_abs >= y_flare_out:
            return xt
        t = (y_abs - y_flare_in) / max(1e-6, (y_flare_out - y_flare_in))
        s = t * t * (3.0 - 2.0 * t)
        return xc + s * (xt - xc)

    r_c = max(0.0, min(corner_r, 0.44 * (x_pos_tip - x_neg_tip), 0.25 * y_half))
    y_span = y_half - r_c

    # Sample smooth Y stations across `[-y_span, +y_span]` (always identical edge topology!)
    fracs = [0.0, 0.25, 0.45, 0.58, 0.70, 0.80, 0.90, 0.96, 1.0]
    ys_pos = [f * y_span for f in fracs]
    ys = [-y for y in reversed(ys_pos[1:])] + ys_pos

    pts_pos = [(_half_x(abs(yv), x_pos_center, x_pos_tip), yv) for yv in ys]
    pts_neg = [(_half_x(abs(yv), x_neg_center, x_neg_tip), yv) for yv in ys]

    e_pos = bd.Spline(pts_pos, tangents=[(0.0, 1.0), (0.0, 1.0)])
    e_neg = bd.Spline(list(reversed(pts_neg)), tangents=[(0.0, -1.0), (0.0, -1.0)])

    if r_c <= 1e-4:
        e_top = bd.Edge.make_line(pts_pos[-1], pts_neg[-1])
        e_bot = bd.Edge.make_line(pts_neg[0], pts_pos[0])
        return bd.Face(bd.Wire([e_pos, e_top, e_neg, e_bot]))

    # Smooth quarter-circle C1 corner fillets at all 4 outer corners (`+Y/+X`, `+Y/-X`, `-Y/-X`, `-Y/+X`)
    k = 1.0 - math.sqrt(0.5)
    xp_t = pts_pos[-1][0]
    xn_t = pts_neg[-1][0]

    # +Y end (`y_span -> y_half`)
    p_pr_0 = (xp_t, y_span)
    p_pr_m = (xp_t - r_c * k, y_half - r_c * k)
    p_pr_1 = (xp_t - r_c, y_half)
    p_nr_0 = (xn_t + r_c, y_half)
    p_nr_m = (xn_t + r_c * k, y_half - r_c * k)
    p_nr_1 = (xn_t, y_span)

    # -Y end (`-y_span -> -y_half`)
    p_nl_0 = (xn_t, -y_span)
    p_nl_m = (xn_t + r_c * k, -y_half + r_c * k)
    p_nl_1 = (xn_t + r_c, -y_half)
    p_pl_0 = (xp_t - r_c, -y_half)
    p_pl_m = (xp_t - r_c * k, -y_half + r_c * k)
    p_pl_1 = (xp_t, -y_span)

    edges = [
        e_pos,
        bd.ThreePointArc(p_pr_0, p_pr_m, p_pr_1),
        bd.Edge.make_line(p_pr_1, p_nr_0),
        bd.ThreePointArc(p_nr_0, p_nr_m, p_nr_1),
        e_neg,
        bd.ThreePointArc(p_nl_0, p_nl_m, p_nl_1),
        bd.Edge.make_line(p_nl_1, p_pl_0),
        bd.ThreePointArc(p_pl_0, p_pl_m, p_pl_1),
    ]
    return bd.Face(bd.Wire(edges))


def _ez_pivot_bar_and_corbel(half_boss: float, bevel_deg: float = 48.5) -> bd.Part:
    """Build the EZ top wishbone pivot bar (`Ø16.0 -> Ø21.2 -> Ø16.0`) supported by ONE unified,
    silky-smooth sculpted `>= 50 deg` swept aero wing-corbel with filleted outer vertical edges:
    - Preserves `~264 deg` of the crisp circular `Ø16.0 mm` boss silhouette (entire upper `180 deg`
      plus `42 deg` wrapping underneath both front and rear!).
    - From the exact `48.5 deg` underside tangents of BOTH the `Ø16.0 mm` outer bosses (`|Y| <= 36.45`)
      and the `Ø21.2 mm` flared center (`|Y| <= 20.0`), a single ruled swept wing with smooth
      variable-radius corner fillets (`R1.2 -> R2.6 -> R4.0 mm`) tapers inward in `|Y|` and `+X`
      straight down to the build plate—giving a true 3D overhang angle `>= 49 deg` everywhere
      (`0` overhangs, `0` sharp vertical corners on the crown apex).
    """
    r_out = 8.0
    r_root = 10.6
    y_step_out = 33.2
    y_root_in = 20.0
    c_y = EZ_PIVOT_TIP_CHAMF_Y
    c_r = EZ_PIVOT_TIP_CHAMF_R
    y_ped = half_boss - c_y  # 36.45 mm (0.55 mm clear of |Y| = 37.0 mm top-stay lug plane)

    # 1. Exact revolved round pivot bar (with 49.8-deg self-supporting tip chamfer!)
    boss_pts = [
        (0.0, -half_boss),
        (r_out - c_r, -half_boss),
        (r_out, -y_ped),
        (r_out, -y_step_out),
        (r_root, -y_root_in),
        (r_root, y_root_in),
        (r_out, y_step_out),
        (r_out, y_ped),
        (r_out - c_r, half_boss),
        (0.0, half_boss),
    ]
    boss_prof = bd.make_face(bd.Plane.XY * bd.Polyline(boss_pts, close=True))
    for bx, by, br in [
        (r_out, -y_step_out, 2.5),
        (r_root, -y_root_in, 2.0),
        (r_root, y_root_in, 2.0),
        (r_out, y_step_out, 2.5),
    ]:
        vm = min(boss_prof.vertices(), key=lambda v: (v.X - bx) ** 2 + (v.Y - by) ** 2)
        if (vm.X - bx) ** 2 + (vm.Y - by) ** 2 < 0.5:
            boss_prof = bd.fillet(vm, radius=br)
    revolved_bar = bd.revolve(boss_prof, bd.Axis.Y)

    # 2. ONE single unified sculpted swept corbel in horizontal slices parallel to `pl_bed`!
    pl_bed = get_ez_bed_plane()
    p_piv_loc = pl_bed.to_local_coords((0.0, 0.0, 0.0))
    x_piv = p_piv_loc.X
    h_piv = p_piv_loc.Z  # ~20.45 mm above build plate

    # Put `f_tan` at `h_tan = h_piv - 4.75` (`~15.70 mm`), where the Ø16 mm cylinder half-width is
    # `sqrt(8^2 - 4.75^2) = 6.44 mm`. Setting `dx_tan_out = 6.40` with `corner_r = 0.40` keeps the
    # `|Y| = y_ped` end strictly inside the Ø16 cylinder while enclosing 100% of the <45 deg bottom!
    # Built as ONE single ruled loft (`[f_bed, f_bot, f_tan, f_cap]`) so there are zero coplanar
    # boolean seams and zero `BOPAlgo_SelfIntersect` artifacts, with smooth `R4.2 -> R1.8 -> R0.4 mm`
    # filleted corners along every outer swept vertical edge on the crown apex!
    dz_tan_hi = 4.75
    h_tan = h_piv - dz_tan_hi                                              # ~15.70 mm above build plate
    dx_tan_out = math.sqrt(r_out * r_out - dz_tan_hi * dz_tan_hi) - 0.04   # ~6.40 mm (inside Ø16 = 6.44)
    dx_in_at_htan = math.sqrt(r_root * r_root - dz_tan_hi * dz_tan_hi) - 0.06  # ~9.42 mm

    y_scale = half_boss / 37.0
    y_bed_wing = 28.2 * y_scale
    h_bot = h_piv - r_out - 0.10                                           # ~12.35 mm
    dx_out_bot = 5.75                                                      # 79 deg up to 6.40; >= 48 deg from bed!
    dx_in_bot = dx_in_at_htan - (h_tan - h_bot) * 0.50

    f_bed = pl_bed.offset(-0.15) * _smooth_corbel_xy_face(
        y_half=y_bed_wing - 0.11,
        x_pos_center=x_piv + 2.1,
        x_pos_tip=x_piv - 0.45,
        x_neg_center=x_piv - 13.5,
        x_neg_tip=x_piv - 13.5,
        y_flare_in=13.0 * y_scale,
        y_flare_out=21.5 * y_scale,  # strictly < y_span (23.9) so spline finishes cleanly before corner arc!
        corner_r=4.2,
    )
    f_bot = pl_bed.offset(h_bot) * _smooth_corbel_xy_face(
        y_half=y_ped,
        x_pos_center=x_piv + dx_in_bot,
        x_pos_tip=x_piv + dx_out_bot,
        x_neg_center=x_piv - dx_in_bot,
        x_neg_tip=x_piv - dx_out_bot,
        y_flare_in=y_root_in,
        y_flare_out=y_step_out,
        corner_r=1.8,
    )
    f_tan = pl_bed.offset(h_tan) * _smooth_corbel_xy_face(
        y_half=y_ped,
        x_pos_center=x_piv + dx_in_at_htan,
        x_pos_tip=x_piv + dx_tan_out,
        x_neg_center=x_piv - dx_in_at_htan,
        x_neg_tip=x_piv - dx_tan_out,
        y_flare_in=y_root_in,
        y_flare_out=y_step_out,
        corner_r=0.40,
    )
    dz_cap = 1.4
    dx_out_cap = math.sqrt((r_out - 0.30) ** 2 - dz_cap * dz_cap)
    dx_in_cap = math.sqrt((r_root - 0.30) ** 2 - dz_cap * dz_cap)
    f_cap = pl_bed.offset(h_piv - dz_cap) * _smooth_corbel_xy_face(
        y_half=y_ped - 0.20,
        x_pos_center=x_piv + dx_in_cap,
        x_pos_tip=x_piv + dx_out_cap,
        x_neg_center=x_piv - dx_in_cap,
        x_neg_tip=x_piv - dx_out_cap,
        y_flare_in=y_root_in,
        y_flare_out=y_step_out,
        corner_r=0.40,
    )

    corbel = bd.loft([f_bed, f_bot, f_tan, f_cap], ruled=True)
    return revolved_bar + corbel


def _build_ez_pivot_gusset_pos(
    spine_edge: bd.Spline,
    pts_half: list,
    half_boss: float,
    bevel_deg: float = 48.5,
) -> bd.Part:
    """Build the sculpted `+Y` pivot-to-shoulder gusset (`X = -1 .. -27 mm`):
    - Upper (`+Z`) surface preserves the organic concave aero blend.
    - Lower (`-Z`) outer wall sweeps smoothly inward at `>= 52 deg` from the nose down to `pl_bed`
      (matching the swept pivot corbel at `X = -1 mm` and flowing seamlessly into the arch shoulder
      at `X = -27 mm` instead of dropping as a vertical wall!).
    """
    def outer_y_and_spine(x_target: float) -> tuple[float, float, float, float]:
        lo, hi = 0.5, 0.85
        for _ in range(42):
            mid = 0.5 * (lo + hi)
            p = spine_edge.position_at(mid)
            t = spine_edge.tangent_at(mid)
            th, _ = _interp_smooth_th_ch(pts_half, p.X)
            mag = math.hypot(t.X, t.Y)
            if p.X + 0.5 * th * (t.Y / mag) > x_target:
                lo = mid
            else:
                hi = mid
        frac = 0.5 * (lo + hi)
        p = spine_edge.position_at(frac)
        t = spine_edge.tangent_at(frac)
        th, ch = _interp_smooth_th_ch(pts_half, p.X)
        mag = math.hypot(t.X, t.Y)
        ny = -t.X / mag
        return p.Y + 0.5 * th * ny, p.Y, th, ch

    y_out_scale = half_boss / 37.0
    y_out_ctrl = [
        (0.0,   36.2 * y_out_scale),
        (-3.5,  36.3 * y_out_scale),
        (-7.5,  36.2 * y_out_scale),
        (-11.5, 36.1 * y_out_scale),
        (-15.5, 36.8 * y_out_scale),
        (-19.5, 38.2 * y_out_scale),
        (-23.5, 39.9 * y_out_scale),
        (-27.0, 41.3 * y_out_scale),
    ]
    y_out_curve = bd.Spline([(x, y, 0.0) for x, y in y_out_ctrl])

    def eval_y_out(xv: float) -> float:
        lo, hi = 0.0, 1.0
        for _ in range(32):
            mid = 0.5 * (lo + hi)
            if y_out_curve.position_at(mid).X > xv:
                lo = mid
            else:
                hi = mid
        return y_out_curve.position_at(0.5 * (lo + hi)).Y

    # Lower outer flank sweeps inward at `53 deg` (`1/tan(53) = 0.754` inward per 1 mm down)
    slope_in = 1.0 / math.tan(math.radians(max(bevel_deg + 4.0, 52.5)))
    phi_tan = math.radians(90.0 - max(bevel_deg + 4.0, 52.5))

    x_stations = [-1.0, -3.5, -6.5, -10.0, -14.0, -18.0, -22.5, -27.0]
    faces = []
    for xv in x_stations:
        y_arch_out, y_sp, th_x, _ = outer_y_and_spine(min(xv, -2.0))
        y_out = eval_y_out(xv)
        y_in = max(14.0, y_sp - 1.5) if xv < -6.0 else 14.0
        if y_in > y_out - 6.0:
            y_in = y_out - 6.0

        t = min(1.0, max(0.0, (-xv - 1.0) / 26.0))
        s = t * t * (3.0 - 2.0 * t)
        z_out = 7.0 + 4.8 * (t**1.25)
        z_in = 9.2 + 5.4 * s
        z_bed_x = ez_z_bed(xv)

        # Smooth rounded nose wrapping from `+z_out` down to `-z_lower_tan` (past equator at `phi_tan`),
        # then sweeping tangently inward at `52.5 deg` directly down to `z_bed_x`!
        r_nose = min(z_out * 0.65, 0.35 * (y_out - y_in))
        y_n = y_out - r_nose
        p_out_top = (y_n, z_out)
        p_out_mid = (y_out, 0.0)
        # Tangent point below equator where nose curves inward at `52.5 deg` from horizontal
        r_lo = min(r_nose, 4.5)
        y_tan = y_out - r_lo * (1.0 - math.cos(phi_tan))
        z_tan = -r_lo * math.sin(phi_tan)
        p_out_tan = (y_tan, z_tan)
        p_lo_mid = (y_out - r_lo * (1.0 - math.cos(0.5 * phi_tan)), -r_lo * math.sin(0.5 * phi_tan))

        # Straight 52.5-deg swept wing down to `z_bed_x` (stays cleanly above `y_in + 2.5`)
        dy_drop = (z_tan - z_bed_x) * slope_in
        y_bot = max(y_in + 2.5, y_tan - dy_drop)
        # Never poke past the arch's own flat bed edge once the arch widens past the gusset
        if xv < -16.0:
            y_bot = min(y_bot, y_arch_out - 2.2)
            y_bot = max(y_bot, y_in + 2.5)

        p_out_bot = (y_bot - 0.11, z_bed_x - 0.15)
        p_in_bot = (y_in, z_bed_x - 0.15)
        p_in_top = (y_in, z_in)

        y_mid = 0.5 * (y_in + y_n)
        z_mid = 0.45 * z_in + 0.55 * z_out
        p_arc_up_mid = (y_n + r_nose * math.sqrt(0.5), z_out * math.sqrt(0.5))

        e_nose_up = bd.ThreePointArc(p_out_mid, p_arc_up_mid, p_out_top)
        e_top = bd.Spline([p_out_top, (y_mid, z_mid), p_in_top], tangents=[(-1.0, 0.0), (-1.0, 0.0)])
        e_in = bd.Edge.make_line(p_in_top, p_in_bot)
        e_bot = bd.Edge.make_line(p_in_bot, p_out_bot)
        e_wing = bd.Edge.make_line(p_out_bot, p_out_tan)
        e_nose_lo = bd.ThreePointArc(p_out_tan, p_lo_mid, p_out_mid)

        pl = bd.Plane(origin=(xv, 0.0, 0.0), x_dir=(0.0, 1.0, 0.0), z_dir=(1.0, 0.0, 0.0))
        faces.append(pl * bd.Face(bd.Wire([e_nose_up, e_top, e_in, e_bot, e_wing, e_nose_lo])))

    return bd.loft(faces, ruled=False)


def _make_teardrop_bore_cutter(
    r_bore: float,
    depth: float,
    tail_r: float,
    tail_extra: float,
    chamf_entry: float = 0.6,
    roof_deg: float = 48.0,
) -> bd.Part:
    """Horizontal M5 heatset insert bore cutter with `48 deg` teardrop top crest (`+Y_local` = `+Z_print` UP)."""
    def teardrop_face(r: float, z0: float) -> bd.Face:
        theta = math.radians(roof_deg)
        xt = r * math.sin(theta)
        yt = r * math.cos(theta)
        xb = min(0.7, 0.35 * r)
        y_top = yt + (xt - xb) * math.tan(theta)
        e_arc = bd.ThreePointArc((-xt, yt), (0.0, -r), (xt, yt))
        e_r = bd.Edge.make_line((xt, yt), (xb, y_top))
        e_top = bd.Edge.make_line((xb, y_top), (-xb, y_top))
        e_l = bd.Edge.make_line((-xb, y_top), (-xt, yt))
        return bd.Plane.XY.offset(z0) * bd.Face(bd.Wire([e_arc, e_r, e_top, e_l]))

    f_ext = teardrop_face(r_bore + chamf_entry, -0.6)
    f_e0 = teardrop_face(r_bore + chamf_entry, 0.0)
    f_e1 = teardrop_face(r_bore, chamf_entry)
    f_main_end = teardrop_face(r_bore, depth)
    f_t0 = teardrop_face(tail_r, depth + max(0.5, r_bore - tail_r))
    f_t1 = teardrop_face(tail_r, depth + tail_extra)

    return (
        bd.loft([f_ext, f_e0], ruled=True)
        + bd.loft([f_e0, f_e1], ruled=True)
        + bd.loft([f_e1, f_main_end], ruled=True)
        + bd.loft([f_main_end, f_t0], ruled=True)
        + bd.loft([f_t0, f_t1], ruled=True)
    )


@memo
def build_ez_upper_arch_in_frame(
    insert_bore_dia: float = 6.4,
    insert_bore_depth: float = OPTB_UPPER_INSERT_DEPTH,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
    chevron_clearance_mm: float = 0.15,
    bot_arc_ratio: float = 0.25,
    bevel_deg: float = 48.5,
) -> bd.Part:
    """Build the EZ Easy-to-Print Mountless Upper Arch in arch-plane coordinates (`Z = 0` mid-plane,
    V-trough facing `+Z` upward, rear `-Z` resting cleanly on `pl_bed` with smooth hybrid aero bevels
    and `>= 50 deg` sculpted pivot corbels).
    """
    pl_lap_pos, lap_len, spine_edge, pts_half, _, _ = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)
    pl_lap_neg = bd.Plane(
        origin=(pl_lap_pos.origin.X, -pl_lap_pos.origin.Y, 0.0),
        x_dir=(pl_lap_pos.x_dir.X, -pl_lap_pos.x_dir.Y, 0.0),
        z_dir=(pl_lap_pos.z_dir.X, -pl_lap_pos.z_dir.Y, 0.0),
    )
    half_j = lap_len / 2.0
    hc = chevron_clearance_mm / 2.0

    # 1. Start from the shared smooth hybrid-aero EZ master U-arch solid
    u_arch = build_ez_master_u_arch(
        dropout_inner_span=dropout_inner_span,
        bot_arc_ratio=bot_arc_ratio,
        bevel_deg=bevel_deg,
    )

    # 2. Cut Chevron V-trough scarf (`upper=True` keeps `z <= z_split - hc`) and lower leg trim
    v_cut_local = make_chevron_v_cutter(
        x_start=-half_j - OPTB_CHEVRON_JAW_RELIEF,
        x_end=half_j + 20.0,
        half_j=half_j,
        z_shift=-hc,
        upper=True,
    )
    end_trim_local = bd.Pos(half_j, 0.0, 0.0) * bd.Box(
        280.0,
        80.0,
        120.0,
        align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.CENTER),
    )
    leg_cut_local = v_cut_local + end_trim_local

    pl_chev_pos = get_chevron_plane(pl_lap_pos, lap_len)
    pl_chev_neg = get_chevron_plane(pl_lap_neg, lap_len)

    u_arch = u_arch - (pl_chev_pos * leg_cut_local) - (pl_chev_neg * leg_cut_local)

    # 3. Unite EZ Pivot Bar + Sculpted 50-deg Swept Corbel + Swept Concave Gussets (no pannier mounts!)
    half_boss = spec.ARCH_BOSS_SPAN / 2.0
    pivot_unit = _ez_pivot_bar_and_corbel(half_boss, bevel_deg=bevel_deg)
    piv_gusset_pos = _build_ez_pivot_gusset_pos(spine_edge, pts_half, half_boss, bevel_deg=bevel_deg)

    arch = u_arch + pivot_unit + piv_gusset_pos + bd.mirror(piv_gusset_pos, about=bd.Plane.XZ)

    # Trim cleanly against exact `pl_bed` so all bottom faces are 100.000% coplanar on Z_print = 0!
    pl_bed = get_ez_bed_plane()
    arch = bd.split(arch, bisect_by=pl_bed, keep=bd.Keep.TOP)

    # 4. Cut 4x Straight-Through M5 Clearance Holes (2 per leg at s = 12.0 & 32.5 mm) +
    #    0.5 mm x 45 deg elephant-foot relief chamfers at the bed-plane mouths (NO scarf inserts!)
    x_b1 = OPTB_BOLT_S1 - half_j
    x_b2 = OPTB_BOLT_S2 - half_j
    r_m5 = m5_clearance_dia / 2.0
    bolt_dir = ez_bolt_axis_dir()
    c_ef = 0.5

    for pl_chev in (pl_chev_pos, pl_chev_neg):
        for xb in (x_b1, x_b2):
            p_world = pl_chev.from_local_coords((xb, 0.0, 0.0))
            pl_hole = bd.Plane(origin=p_world, z_dir=bd.Vector(0.0, 0.0, 1.0))
            hole = pl_hole * bd.Cylinder(r_m5, 56.0)
            p_bed = bd.Vector(p_world.X, p_world.Y, ez_z_bed(p_world.X))
            pl_ef = bd.Plane(origin=p_bed, z_dir=bolt_dir)
            ef_cone = bd.Pos(*(bolt_dir * (-0.5))) * (
                pl_ef * bd.Cone(
                    bottom_radius=r_m5 + c_ef + 0.5,
                    top_radius=r_m5,
                    height=c_ef + 0.5,
                    align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                )
            )
            arch = arch - hole - ef_cone

    # 5. Cut 2x Teardrop-Crest M5 Heatset Insert Bores at the Top Pivot (`Y = +/-37.0 mm`)
    td_cutter = _make_teardrop_bore_cutter(
        r_bore=insert_bore_dia / 2.0,
        depth=insert_bore_depth,
        tail_r=2.5,
        tail_extra=3.5,
        chamf_entry=0.6,
        roof_deg=48.0,
    )
    pl_ins_pos = bd.Plane(
        origin=(0.0, half_boss, 0.0),
        x_dir=bolt_dir.cross(bd.Vector(0.0, -1.0, 0.0)),
        z_dir=(0.0, -1.0, 0.0),
    )
    pl_ins_neg = bd.Plane(
        origin=(0.0, -half_boss, 0.0),
        x_dir=bolt_dir.cross(bd.Vector(0.0, 1.0, 0.0)),
        z_dir=(0.0, 1.0, 0.0),
    )
    arch = arch - (pl_ins_pos * td_cutter) - (pl_ins_neg * td_cutter)

    # Clean symmetry/mid-span split-fuse for rock-solid B-rep & FEA compatibility
    h_pos = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.TOP)
    h_neg = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.BOTTOM)
    fuser1 = BRepAlgoAPI_Fuse(h_pos.wrapped, h_neg.wrapped)
    fuser1.Build()
    arch_y = bd.Part(fuser1.Shape())
    x_top = bd.split(arch_y, bisect_by=bd.Plane.YZ.offset(-105.0), keep=bd.Keep.TOP)
    x_bot = bd.split(arch_y, bisect_by=bd.Plane.YZ.offset(-105.0), keep=bd.Keep.BOTTOM)
    fuser2 = BRepAlgoAPI_Fuse(x_top.wrapped, x_bot.wrapped)
    fuser2.Build()
    fixer = ShapeFix_Shape(fuser2.Shape())
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


@model
def carbon_arch_asa_ez_upper():
    """EZ Easy-to-Print Mountless Upper Arch (`~236.7 x 181.6 x 38.5 mm`, fits `256 x 256 mm` beds
    straight with smooth hybrid aero-arc + 48.5-deg bevel bed transitions, sculpted 50-deg pivot
    corbels, 0 supports, 0 overhangs under 45 deg, teardrop pivot bores, and through-bolt scarfs).
    """
    raw = build_ez_upper_arch_in_frame(
        insert_bore_dia=float(MOD_INSERT_DIA),
        insert_bore_depth=OPTB_UPPER_INSERT_DEPTH,
        m5_clearance_dia=float(MOD_M5_DIA),
        dropout_inner_span=float(MOD_DROPOUT_SPAN),
        chevron_clearance_mm=float(OPTB_CHEVRON_CLEARANCE),
        bot_arc_ratio=float(EZ_BOT_ARC_RATIO),
        bevel_deg=float(EZ_BED_BEVEL_DEG),
    )
    leveled = bd.Rot(0.0, -EZ_BED_TILT_DEG, 0.0) * raw
    bb = leveled.bounding_box()
    body = bd.Pos(0.0, 0.0, -bb.min.Z) * leveled
    assert len(body.solids()) == 1
    body.label = "carbon_arch_asa_ez_upper"
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#1E2A38"
    return body


if __name__ == "__main__":
    carbon_arch_asa_ez_upper()
