"""Active Standard Smooth Modular Arch — Yane-Okkake Chevron V-Saddle Scarf Joint
(`carbon_arch_asa_optb.py`).

Split higher on the smooth continuous arch leg (`OPTB_U_START = -180.0 mm` to `OPTB_U_END = -224.0 mm`,
`44.5 mm` scarf across the thicker `14.37 x 32.20 mm -> 13.87 x 30.00 mm` section) so BOTH the Upper
Arch (`~235.4 x 181.8 mm`) and Standard Lower Feet (`~235.6 mm`) print comfortably flat on a standard
`256 x 256 mm` printer bed while delivering near-isotropic multi-axis bending strength:
- Forward-tapered oblique scarf (`~74-76%` root depth retention on both halves) with a continuous
  self-centering V-trough / V-keel (`V_SLOPE = 0.6`, `z_split = -(7.8/half_j)*s_loc + 0.6*|t| - 2.10`)
  that locks lateral bending, fore-aft shear, and torsion while keeping both inner and outer leg sides
  100% smooth and flush.
- Counter-opposed M5 bolts entering along the fore-aft crowns (`M5 x 25 mm` from `+Z` through the
  foot into the upper arch root at `s = 12.0 mm`, and `M5 x 20 mm` from `-Z` through the upper arch
  into the foot root at `s = 32.5 mm`) clamp into `17-21 mm`-deep solid ASA roots housing short
  `M5 x 5.8 mm` (`Ø6.4 mm` bore) heatset inserts.
- Upper Arch V-trough faces `+Z` upward (zero joint overhangs); Lower Feet print flipped `180 deg`
  so their V-keel also faces `+Z` upward (zero joint overhangs).
- Compatible with `carbon_top_stay_asa_strong`, `carbon_arch_asa_optb_feet`, and the OEM-zone
  slip-on `95A TPU` rub bumper (`u = -228 .. -288 mm`, cleanly below the joint).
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
    MOD_PANNIER_DIA,
)
from carbon_arch_asa_strong import STRONG_FOOT_CHORD, STRONG_FOOT_THICK

# Yane-Okkake Chevron V-Saddle Scarf Joint Geometry (sized for 256 x 256 mm print beds!)
OPTB_U_START = -180.0           # Upper scarf jaw (`s = 0.0 mm`, `14.37 x 32.20 mm` section)
OPTB_U_END = -224.0             # Lower scarf jaw (`s = 44.48 mm`, `13.87 x 30.00 mm` section)
OPTB_CHEVRON_V_SLOPE = 0.60     # Continuous V-trough / V-keel slope (`0.6*|t|`, ~31 deg from XY)
OPTB_CHEVRON_SCARF_DZ = 7.80    # Oblique scarf half-drop (`+/-7.8 mm` over `+/-half_j` -> ~75% roots)
OPTB_CHEVRON_Z_OFF = -2.10      # Vertical V-apex offset centering `0.6*|t|` (`0..4.2 mm`) about Z=0
OPTB_CHEVRON_TCAMBER = 0.12     # Mean spine camber across `u = -180 .. -224` so V-apex tracks spine
OPTB_CHEVRON_CLEARANCE = model.param("optb_chevron_clearance", 0.15, min=0.0, max=0.4, unit="mm")
OPTB_CHEVRON_JAW_RELIEF = 0.25  # Axial relief at both end jaws (`ago`) so V-saddle clamps 100% tight
OPTB_BOLT_S1 = 12.0             # Upper bolt (`M5 x 25`, +Z crown of Foot -> Insert 1 in Upper Arch)
OPTB_BOLT_S2 = 32.5             # Lower bolt (`M5 x 20`, -Z crown of Upper Arch -> Insert 2 in Foot)
OPTB_UPPER_INSERT_DEPTH = 16.5  # Fits M5 x 15 mm (Ø7.0 mm OD) inserts on pivot & pannier bosses

SMOOTH_SHOE_THICK = STRONG_FOOT_THICK + 0.4   # 13.4 mm (exact match to sculpted dropout shoe)
SMOOTH_SHOE_CHORD = STRONG_FOOT_CHORD + 0.6   # 22.6 mm
SMOOTH_SHOE_R = 2.6
SMOOTH_U_SHOE_FLAT = -383.6


def _smooth_half_profile(half_dropout_inner: float):
    """Smooth continuous half-arch profile from crown (`u = -1.1`) directly to the sculpted
    `13.4 x 22.6 mm` dropout shoe (`u = -383.6`, `Y_inner = half_dropout_inner = 92.00 mm`).
    """
    sy_end = half_dropout_inner / 92.0
    ym_shoe = half_dropout_inner + SMOOTH_SHOE_THICK / 2.0  # 98.70 mm
    base = [
        (-1.1,   0.0,    25.0, 34.0),
        (-6.5,   13.5,   21.0, 35.0),
        (-16.5,  24.5,   18.4, 36.4),
        (-31.0,  34.8,   17.4, 37.6),
        (-61.0,  48.4,   16.6, 38.0),
        (-105.0, 61.9,   15.5, 36.0),
        (-160.0, 73.9,   14.6, 33.2),
        (-220.0, 83.4,   13.9, 30.2),
        (-280.0, 90.3,   13.5, 27.2),
        (-335.0, 95.3,   13.4, 24.6),
        (SMOOTH_U_SHOE_FLAT, 98.7, SMOOTH_SHOE_THICK, SMOOTH_SHOE_CHORD),
    ]
    out = []
    for u, ym, th, ch in base:
        if abs(u - SMOOTH_U_SHOE_FLAT) < 1e-6:
            out.append((u, ym_shoe, th, ch))
        else:
            sy = 1.0 if abs(half_dropout_inner - 92.0) < 1e-6 else (
                1.0 + (sy_end - 1.0) * min(1.0, max(0.0, (-u - 20.0) / 364.0))
            )
            out.append((u, ym * sy, th, ch))
    return out


def _interp_smooth_th_ch(pts_half, u_val: float) -> tuple[float, float]:
    if u_val >= pts_half[0][0]:
        return pts_half[0][2], pts_half[0][3]
    if u_val <= pts_half[-1][0]:
        return pts_half[-1][2], pts_half[-1][3]
    for k in range(len(pts_half) - 1):
        u0, _, t0, c0 = pts_half[k]
        u1, _, t1, c1 = pts_half[k + 1]
        if u1 <= u_val <= u0:
            w = (u0 - u_val) / (u0 - u1)
            return t0 + w * (t1 - t0), c0 + w * (c1 - c0)
    return pts_half[-1][2], pts_half[-1][3]


def _smooth_leg_section_face(plane: bd.Plane, u_val: float, th: float, ch: float) -> bd.Face:
    """Smooth aero leg section above `u = -325 mm` (`r = 0.42*th` -> clean ~2.2 mm flat nose so
    the `x = +0.30/+0.52` lap seam sits >= 0.55 mm away from fillet tangent edges with zero slivers),
    easing cleanly into the `R2.6 mm` dropout shoe at `u = -383.6 mm`.
    """
    r_aero = 0.42 * th
    if u_val >= -325.0:
        r_i = r_aero
    else:
        blend = min(1.0, max(0.0, (-325.0 - u_val) / (-325.0 - SMOOTH_U_SHOE_FLAT)))
        s_smooth = blend * blend * (3.0 - 2.0 * blend)
        r_i = r_aero + s_smooth * (SMOOTH_SHOE_R - r_aero)
    return (plane * bd.RectangleRounded(th, ch, radius=r_i)).faces()[0]


def get_smooth_optb_spine_and_lap_plane(
    dropout_inner_span: float = 184.0,
) -> tuple[bd.Plane, float, bd.Spline, list, float, float]:
    """Return chord-aligned lap plane `pl_lap` (`s=0` at `U=-225`, `s=lap_len` at `U=-269`),
    exact `lap_len`, full arch `spine_edge`, `pts_half`, and spine fractions `(frac_start, frac_end)`
    on the `+Y` leg.
    """
    pts_half = _smooth_half_profile(dropout_inner_span / 2.0)
    full_pts = [(u, -y, th, ch) for u, y, th, ch in reversed(pts_half[1:])] + pts_half
    spine_edge = bd.Spline(
        [(u, y, 0.0) for u, y, _, _ in full_pts],
        tangents=[(1.0, 0.0, 0.0), (-1.0, 0.0, 0.0)],
    )

    def _find_frac(u_target: float) -> float:
        lo, hi = 0.5, 1.0
        for _ in range(42):
            mid = 0.5 * (lo + hi)
            if spine_edge.position_at(mid).X > u_target:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    f0 = _find_frac(OPTB_U_START)
    f1 = _find_frac(OPTB_U_END)
    p0 = spine_edge.position_at(f0)
    p1 = spine_edge.position_at(f1)
    chord = p1 - p0
    lap_len = chord.length
    z_lap = chord.normalized()
    x_lap = bd.Vector(z_lap.Y, -z_lap.X, 0.0)
    pl_lap = bd.Plane(origin=(p0.X, p0.Y, 0.0), x_dir=x_lap, z_dir=z_lap)
    return pl_lap, lap_len, spine_edge, pts_half, f0, f1


def lap_plane_at_s(pl_lap: bd.Plane, s_mm: float) -> bd.Plane:
    return bd.Plane(
        origin=pl_lap.origin + pl_lap.z_dir * s_mm,
        x_dir=pl_lap.x_dir,
        z_dir=pl_lap.z_dir,
    )


def build_smooth_optb_leg_loft(
    spine_edge: bd.Spline,
    pts_half: list,
    frac_a: float,
    frac_b: float,
    n_stations: int,
    ruled: bool = True,
) -> bd.Part:
    """Loft a smooth continuous leg slice along `spine_edge` between `frac_a` and `frac_b`."""
    faces = []
    for i in range(n_stations):
        frac = frac_a + (frac_b - frac_a) * (i / (n_stations - 1))
        pos = spine_edge.position_at(frac)
        tan = spine_edge.tangent_at(frac)
        th, ch = _interp_smooth_th_ch(pts_half, pos.X)
        mag = math.hypot(tan.X, tan.Y)
        tx, ty = tan.X / mag, tan.Y / mag
        pl = bd.Plane(origin=(pos.X, pos.Y, 0.0), x_dir=(ty, -tx, 0.0), z_dir=(tx, ty, 0.0))
        faces.append(_smooth_leg_section_face(pl, pos.X, th, ch))
    return bd.loft(faces, ruled=ruled)


@memo
def build_smooth_optb_master_u_arch(dropout_inner_span: float = 184.0) -> bd.Part:
    """Build ONE single continuous smooth C2 master U-arch solid from `-Y` shoe flat (`u = -383.6`)
    across the crown to `+Y` shoe flat (`u = -383.6`) so slicing `optb_upper_arch` and `optb_foot_left`
    from this exact same master body guarantees bit-for-bit identical outer curves at `s = 0.0 mm`
    (zero step mismatch and zero OCCT/Netgen gluing slivers!).
    """
    _, _, spine_edge, pts_half, _, _ = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)
    return build_smooth_optb_leg_loft(spine_edge, pts_half, 0.0, 1.0, n_stations=27, ruled=False)


def get_chevron_plane(pl_lap: bd.Plane, lap_len: float) -> bd.Plane:
    """Return local Chevron V-Saddle Scarf frame centered on the curved leg spine at mid-scarf:
    - Local +X: downward along the leg (`s_loc in [-half_j, +half_j]`)
    - Local +Y: across leg thickness (centered on curved spine via `OPTB_CHEVRON_TCAMBER`)
    - Local +Z: ALWAYS global `+Z` on both Left (+Y) and Right (-Y) legs!
    """
    origin = (
        pl_lap.origin
        + pl_lap.z_dir * (lap_len / 2.0)
        + pl_lap.x_dir * OPTB_CHEVRON_TCAMBER
    )
    return bd.Plane(origin=origin, x_dir=pl_lap.z_dir, z_dir=(0.0, 0.0, 1.0))


def chevron_z_split(x_loc: float, y_loc: float, half_j: float) -> float:
    """Analytical Yane-Okkake Chevron V-Saddle split height `z(x_loc, y_loc)` in local chevron coords."""
    return -(OPTB_CHEVRON_SCARF_DZ / half_j) * x_loc + OPTB_CHEVRON_V_SLOPE * abs(y_loc) + OPTB_CHEVRON_Z_OFF


def make_chevron_v_cutter(
    x_start: float,
    x_end: float,
    half_j: float,
    z_shift: float,
    upper: bool,
) -> bd.Part:
    """Build exact analytical planar V-polyhedron in local chevron coords spanning `[x_start, x_end]`
    above (`upper=True`, cuts Upper Arch) or below (`upper=False`, cuts Lower Foot) `z_split + z_shift`.
    """
    slope_x = -(OPTB_CHEVRON_SCARF_DZ / half_j)
    plane_pos = bd.Plane(
        origin=(0.0, 0.0, OPTB_CHEVRON_Z_OFF + z_shift),
        z_dir=(-slope_x, -OPTB_CHEVRON_V_SLOPE, 1.0),
    )
    z_align = bd.Align.MIN if upper else bd.Align.MAX
    slab_pos = plane_pos * bd.Box(
        220.0,
        220.0,
        120.0,
        align=(bd.Align.CENTER, bd.Align.CENTER, z_align),
    )
    clip_pos_y = bd.Pos(x_start, 0.0, -60.0) * bd.Box(
        x_end - x_start,
        35.0,
        120.0,
        align=(bd.Align.MIN, bd.Align.MIN, bd.Align.MIN),
    )
    wedge_pos = slab_pos & clip_pos_y
    wedge_neg = bd.mirror(wedge_pos, about=bd.Plane.XZ)
    return wedge_pos + wedge_neg


def chevron_crown_pad_z(pl_lap: bd.Plane, pts_half: list, s_bolt: float, pad_x: float = 9.6) -> float:
    """Return crown washer pad |Z| flat height, `+0.05 mm` proud of the uphill pad edge."""
    p_up = pl_lap.origin + pl_lap.z_dir * max(0.0, s_bolt - pad_x / 2.0)
    _, ch_up = _interp_smooth_th_ch(pts_half, p_up.X)
    return ch_up / 2.0 + 0.05


def make_chevron_crown_pad(
    x_pos: float,
    z_pad: float,
    top: bool = True,
    pad_w: float = 9.6,
    pad_x: float = 9.6,
) -> bd.Part:
    """Create a print-safe flat M5 washer seat tangent to the curved leg crown with 50-deg axial ramps."""
    ramp_h = 3.6
    dx_ramp = ramp_h / 1.2  # 50.2 deg ramp angle -> zero FDM overhang warnings
    z_inner = z_pad - ramp_h
    pts = [
        (-pad_x / 2.0 - dx_ramp, z_inner),
        (pad_x / 2.0 + dx_ramp, z_inner),
        (pad_x / 2.0, z_pad),
        (-pad_x / 2.0, z_pad),
    ]
    poly = bd.Plane.XZ * bd.Polygon(*pts, align=None)
    pad = bd.extrude(poly, amount=pad_w / 2.0, both=True)
    if not top:
        pad = bd.Rot(180.0, 0.0, 0.0) * pad
    return bd.Pos(x_pos, 0.0, 0.0) * pad


def make_chevron_insert_cutter(
    x_pos: float,
    z_split_val: float,
    inward_sign_z: float,
    insert_bore_dia: float,
    m5_clearance_dia: float,
    hole_depth: float,
    tail_depth: float,
    relief_start_offset: float,
    relief_total_h: float,
) -> bd.Part:
    """Build subtraction tool for an M5 x 5.8 mm heatset insert + flat V-saddle anti-mushroom relief."""
    r_ins = insert_bore_dia / 2.0
    r_rel = max(3.75, r_ins + 0.55)
    r_tail = m5_clearance_dia / 2.0
    pl_in = bd.Plane(origin=(x_pos, 0.0, z_split_val), z_dir=(0.0, 0.0, inward_sign_z))

    main_cyl = (pl_in * bd.Pos(0.0, 0.0, -0.5)) * bd.Cylinder(
        r_ins,
        hole_depth + 0.5,
        align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
    )
    tail_cyl = (pl_in * bd.Pos(0.0, 0.0, hole_depth - 0.2)) * bd.Cylinder(
        r_tail,
        tail_depth + 0.2,
        align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
    )
    relief_cyl = (pl_in * bd.Pos(0.0, 0.0, relief_start_offset)) * bd.Cylinder(
        r_rel,
        relief_total_h,
        align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
    )
    return main_cyl + tail_cyl + relief_cyl


def _spine_info_at_x(spine_edge: bd.Spline, pts_half: list, x_target: float):
    """Return `(pos, (tx, ty), (nx, ny), th, ch)` on the `+Y` leg at spine coordinate `X == x_target`."""
    lo, hi = 0.5, 0.90
    for _ in range(42):
        mid = 0.5 * (lo + hi)
        if spine_edge.position_at(mid).X > x_target:
            lo = mid
        else:
            hi = mid
    frac = 0.5 * (lo + hi)
    p = spine_edge.position_at(frac)
    t = spine_edge.tangent_at(frac)
    th, ch = _interp_smooth_th_ch(pts_half, p.X)
    mag = math.hypot(t.X, t.Y)
    tx, ty = t.X / mag, t.Y / mag
    nx, ny = ty, -tx  # Outward normal (+X, +Y) on +Y leg
    return p, (tx, ty), (nx, ny), th, ch


def _build_revolved_pivot_bar(half_boss: float) -> bd.Part:
    """Build the precision revolved `Ø16.0 -> Ø21.2 -> Ø16.0` top wishbone pivot barrel."""
    r_boss_outer, r_boss_root, y_step_out, y_root_in, c_tip = 8.0, 10.6, 33.2, 20.0, 0.6
    boss_pts = [
        (0.0, -half_boss),
        (r_boss_outer - c_tip, -half_boss),
        (r_boss_outer, -half_boss + c_tip),
        (r_boss_outer, -y_step_out),
        (r_boss_root, -y_root_in),
        (r_boss_root, y_root_in),
        (r_boss_outer, y_step_out),
        (r_boss_outer, half_boss - c_tip),
        (r_boss_outer - c_tip, half_boss),
        (0.0, half_boss),
    ]
    boss_prof = bd.make_face(bd.Plane.XY * bd.Polyline(boss_pts, close=True))
    for bx, by, br in [
        (r_boss_outer, -y_step_out, 2.5),
        (r_boss_root, -y_root_in, 2.0),
        (r_boss_root, y_root_in, 2.0),
        (r_boss_outer, y_step_out, 2.5),
    ]:
        vm = min(boss_prof.vertices(), key=lambda v: (v.X - bx) ** 2 + (v.Y - by) ** 2)
        if (vm.X - bx) ** 2 + (vm.Y - by) ** 2 < 0.5:
            boss_prof = bd.fillet(vm, radius=br)
    return bd.revolve(boss_prof, bd.Axis.Y)


def _build_pivot_gusset_pos(spine_edge: bd.Spline, pts_half: list, half_boss: float) -> bd.Part:
    """Build a sculpted, organic concave lower gusset (`X <= 0`, `+Y` side) that completely fills
    the underside air gap beneath the overhanging top pivot cylinder and blends smoothly into the
    curving arch shoulder, while leaving the upper half (`X > 0`) and the crisp round `Ø16.0 mm`
    stay mating shoulder (`|Y| = half_boss`) completely untouched.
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

    # Outer Y silhouette stays just behind the 0.6 mm tip chamfer near the pivot (`Y <= 36.0 mm`)
    # so the round Ø16.0 stay mating pad stays 100% clear across -10..+45 deg, then sweeps
    # organically into the arch outer wall below the stay lug.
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

    x_stations = [-1.0, -3.5, -6.5, -10.0, -14.0, -18.0, -22.5, -27.0]
    faces = []
    for xv in x_stations:
        _, y_sp, _, _ = outer_y_and_spine(min(xv, -2.0))
        y_out = eval_y_out(xv)
        y_in = max(14.0, y_sp - 1.5) if xv < -6.0 else 14.0
        if y_in > y_out - 6.0:
            y_in = y_out - 6.0

        t = min(1.0, max(0.0, (-xv - 1.0) / 26.0))
        s = t * t * (3.0 - 2.0 * t)
        z_out = 7.0 + 4.8 * (t**1.25)
        z_in = 9.2 + 5.4 * s

        r_nose = min(z_out * 0.65, 0.35 * (y_out - y_in))
        y_n = y_out - r_nose
        p_out_top = (y_n, z_out)
        p_out_mid = (y_out, 0.0)
        p_out_bot = (y_n, -z_out)
        p_in_top = (y_in, z_in)
        p_in_bot = (y_in, -z_in)

        y_mid = 0.5 * (y_in + y_n)
        z_mid = 0.45 * z_in + 0.55 * z_out

        e_nose = bd.ThreePointArc(p_out_bot, p_out_mid, p_out_top)
        e_top = bd.Spline([p_out_top, (y_mid, z_mid), p_in_top], tangents=[(-1.0, 0.0), (-1.0, 0.0)])
        e_in = bd.Edge.make_line(p_in_top, p_in_bot)
        e_bot = bd.Spline([p_in_bot, (y_mid, -z_mid), p_out_bot], tangents=[(1.0, 0.0), (1.0, 0.0)])

        pl = bd.Plane(origin=(xv, 0.0, 0.0), x_dir=(0.0, 1.0, 0.0), z_dir=(1.0, 0.0, 0.0))
        faces.append(pl * bd.Face(bd.Wire([e_nose, e_top, e_in, e_bot])))

    return bd.loft(faces, ruled=False)


def _build_unified_pannier_boss_pos(
    spine_edge: bd.Spline,
    pts_half: list,
    y_pan: float,
    pannier_tube_dia: float,
) -> bd.Part:
    """Build ONE unified `+Y` pannier mount boss with organic aerodynamic upper & lower blends:
    - Outer clamping stubs (`|Z| = 19.2..40.0 mm`): exact revolved `Ø21.6 -> Ø16.0 mm` profile with
      `51.3-deg` self-supporting taper and `R2.8 / R2.0 mm` fillets (100% standard pannier fit).
    - Central sleeve (`|Z| <= 19.2 mm`): smooth `Z`-lofted aerodynamic fairing sweeping tangentially
      from the `Ø21.6 mm` sleeve into the arch leg on BOTH upper (`+X`) and lower (`-X`) sides,
      using a continuous smooth dome taper in `Z` so there are zero harsh lines or shoulder ridges.
    """
    u_pan = spec.PANNIER_U
    half_len_pan = spec.PANNIER_LEN / 2.0
    r_end = pannier_tube_dia / 2.0
    r_slv = max(r_end + 2.8, 10.8)
    half_slv = 21.5
    step_dz = 1.25 * (r_slv - r_end)
    chamf_end = 0.8
    z_join = 19.2

    def make_end_stub(sign_z: float) -> bd.Part:
        # Start the exact `r_slv` cylinder at `z_join - 1.2` (where the fairing is safely wider)
        # with an inner cone buried inside `center_loft` so zero 0.00 mm^2 slivers can form at `z_join`.
        pts = [
            (0.0, z_join - 3.0),
            (r_slv - 2.5, z_join - 3.0),
            (r_slv, z_join - 1.2),
            (r_slv, half_slv),
            (r_end, half_slv + step_dz),
            (r_end, half_len_pan - chamf_end),
            (r_end - chamf_end, half_len_pan),
            (0.0, half_len_pan),
        ]
        if sign_z < 0:
            pts = [(x, -z) for x, z in reversed(pts)]
        f = bd.make_face(bd.Plane.XZ * bd.Polyline(pts, close=True))
        for fx, fz, fr in [
            (r_slv, sign_z * half_slv, 2.0),
            (r_end, sign_z * (half_slv + step_dz), 2.8),
        ]:
            vm = min(f.vertices(), key=lambda v: (v.X - fx) ** 2 + (v.Z - fz) ** 2)
            if (vm.X - fx) ** 2 + (vm.Z - fz) ** 2 < 0.5:
                f = bd.fillet(vm, radius=fr)
        return bd.Pos(u_pan, y_pan, 0.0) * bd.revolve(f, bd.Axis.Z)

    def arch_pts_at_x_z(x_val: float, z_abs: float):
        p, (tx, ty), (nx, ny), th, ch = _spine_info_at_x(spine_edge, pts_half, x_val)
        r_aero = 0.42 * th
        z_flat = ch / 2.0 - r_aero
        if z_abs <= z_flat:
            inset = 0.0
        elif z_abs < ch / 2.0 - 0.15:
            dz = z_abs - z_flat
            inset = r_aero - math.sqrt(max(0.0, r_aero * r_aero - dz * dz))
        else:
            inset = r_aero
        eff_out = max(0.0, 0.5 * th - inset - 1.5)
        p_out = (p.X + eff_out * nx, p.Y + eff_out * ny)
        p_in = (p.X + (eff_out - 5.0) * nx, p.Y + (eff_out - 5.0) * ny)
        return p_out, p_in, (tx, ty)

    def cyl_pt(phi: float) -> tuple[float, float]:
        return (u_pan + r_slv * math.sin(phi), y_pan + r_slv * math.cos(phi))

    def cyl_tan_dec(phi: float) -> bd.Vector:
        return bd.Vector(-math.cos(phi), math.sin(phi), 0.0).normalized()

    phi_up = math.radians(32.0)
    phi_dn = math.radians(-34.0)
    phi_in_dn = math.radians(-135.0)
    phi_in_up = math.radians(145.0)

    c_up = cyl_pt(phi_up)
    c_out = cyl_pt(0.0)
    c_dn = cyl_pt(phi_dn)
    c_in_dn = cyl_pt(phi_in_dn)
    c_in = cyl_pt(math.pi)
    c_in_up = cyl_pt(phi_in_up)

    # Keep upper anchor inside the arch outer skin (matching the lower side!) so the upper fairing
    # tapers as a single smooth convex dome in side view with zero pinch/horn dips!
    phi_up_o = math.radians(104.0)
    c_up_o = cyl_pt(phi_up_o)
    c_up_i = cyl_pt(math.radians(124.0))
    c_dn_o = cyl_pt(math.radians(-80.0))
    c_dn_i = cyl_pt(math.radians(-110.0))
    c_up_q = cyl_pt(math.radians(68.0))
    c_dn_q = cyl_pt(math.radians(-57.0))

    def lerp2(a: tuple[float, float], b: tuple[float, float], s: float) -> tuple[float, float]:
        return (a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1]))

    def make_central_xy_face(z_val: float) -> bd.Face:
        z_abs = abs(z_val)
        u_z = min(1.0, z_abs / z_join)
        s_z = (1.0 - u_z * u_z) ** 1.5
        # Above `z_join - 0.6`, tuck cleanly inside `make_end_stub`'s exact `r_slv` cylinder
        # so the loft terminates strictly inside the revolved stub with zero grazing slivers.
        r_loc = r_slv - (0.35 * (z_abs - (z_join - 0.6)) if z_abs > (z_join - 0.6) else 0.0)

        def loc_cyl_pt(phi: float) -> tuple[float, float]:
            return (u_pan + r_loc * math.sin(phi), y_pan + r_loc * math.cos(phi))

        lc_up = loc_cyl_pt(phi_up)
        lc_out = loc_cyl_pt(0.0)
        lc_dn = loc_cyl_pt(phi_dn)
        lc_in_dn = loc_cyl_pt(phi_in_dn)
        lc_in = loc_cyl_pt(math.pi)
        lc_in_up = loc_cyl_pt(phi_in_up)
        lc_up_o = loc_cyl_pt(phi_up_o)
        lc_up_i = loc_cyl_pt(math.radians(124.0))
        lc_dn_o = loc_cyl_pt(math.radians(-80.0))
        lc_dn_i = loc_cyl_pt(math.radians(-110.0))
        lc_up_q = loc_cyl_pt(math.radians(68.0))
        lc_dn_q = loc_cyl_pt(math.radians(-57.0))

        a_up_o, a_up_i, t_up_arch = arch_pts_at_x_z(-37.5, min(z_abs, z_join))
        a_dn_o, a_dn_i, t_dn_arch = arch_pts_at_x_z(-87.5, min(z_abs, z_join))

        p_up_o = lerp2(lc_up_o, a_up_o, s_z)
        p_up_i = lerp2(lc_up_i, a_up_i, s_z)
        p_dn_o = lerp2(lc_dn_o, a_dn_o, s_z)
        p_dn_i = lerp2(lc_dn_i, a_dn_i, s_z)

        m_up = (0.5 * (a_up_o[0] + lc_up[0]), 0.5 * (a_up_o[1] + lc_up[1]) - 1.3)
        m_dn = (0.5 * (a_dn_o[0] + lc_dn[0]), 0.5 * (a_dn_o[1] + lc_dn[1]) - 1.3)
        p_up_q = lerp2(lc_up_q, m_up, s_z)
        p_dn_q = lerp2(lc_dn_q, m_dn, s_z)

        td_circ = cyl_tan_dec(math.radians(-80.0))
        td_arch = bd.Vector(t_dn_arch[0], t_dn_arch[1], 0.0).normalized()
        t_dn_o = (td_circ * (1.0 - s_z) + td_arch * s_z).normalized()

        tu_circ = cyl_tan_dec(phi_up_o)
        tu_arch = bd.Vector(t_up_arch[0], t_up_arch[1], 0.0).normalized()
        t_up_o = (tu_circ * (1.0 - s_z) + tu_arch * s_z).normalized()

        e_outer = bd.ThreePointArc(lc_up, lc_out, lc_dn)
        e_dn_out = bd.Spline([lc_dn, p_dn_q, p_dn_o], tangents=[cyl_tan_dec(phi_dn), t_dn_o])
        e_dn_cap = bd.Spline([p_dn_o, p_dn_i, lc_in_dn])
        e_inner = bd.ThreePointArc(lc_in_dn, lc_in, lc_in_up)
        e_up_cap = bd.Spline([lc_in_up, p_up_i, p_up_o])
        e_up_out = bd.Spline([p_up_o, p_up_q, lc_up], tangents=[t_up_o, cyl_tan_dec(phi_up)])

        return bd.Plane.XY.offset(z_val) * bd.Face(bd.Wire([e_outer, e_dn_out, e_dn_cap, e_inner, e_up_cap, e_up_out]))

    z_stations = [-(z_join + 1.0), -z_join, -17.4, -15.0, -12.0, -8.5, -4.5, 0.0, 4.5, 8.5, 12.0, 15.0, 17.4, z_join, z_join + 1.0]
    center_loft = bd.loft([make_central_xy_face(zv) for zv in z_stations], ruled=False)
    return center_loft + make_end_stub(+1.0) + make_end_stub(-1.0)


@memo
def build_optb_upper_arch_in_frame(
    with_pannier_mounts: bool = True,
    insert_bore_dia: float = 6.4,
    insert_bore_depth: float = OPTB_UPPER_INSERT_DEPTH,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
    pannier_tube_dia: float = 16.0,
    chevron_clearance_mm: float = 0.15,
) -> bd.Part:
    """Build Active Standard Smooth Upper Arch with Yane-Okkake Chevron V-Saddle Scarf
    in arch-plane coordinates (`Z = 0` mid-plane, V-trough facing `+Z` upward).
    """
    pl_lap_pos, lap_len, spine_edge, pts_half, f0, f1 = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)
    pl_lap_neg = bd.Plane(
        origin=(pl_lap_pos.origin.X, -pl_lap_pos.origin.Y, 0.0),
        x_dir=(pl_lap_pos.x_dir.X, -pl_lap_pos.x_dir.Y, 0.0),
        z_dir=(pl_lap_pos.z_dir.X, -pl_lap_pos.z_dir.Y, 0.0),
    )
    half_drop = dropout_inner_span / 2.0
    half_j = lap_len / 2.0
    hc = chevron_clearance_mm / 2.0

    # 1. Slice directly from the shared continuous smooth C2 master U-arch (bit-for-bit identical
    #    outer silhouette with `optb_foot_left` / `_right`!).
    u_arch = build_smooth_optb_master_u_arch(dropout_inner_span)

    # Local Chevron V-trough cutter (`upper=True` keeps `z <= z_split - hc`) + lower leg trim at `x = +half_j`
    x_b1 = OPTB_BOLT_S1 - half_j
    x_b2 = OPTB_BOLT_S2 - half_j
    z_pad_b2 = chevron_crown_pad_z(pl_lap_pos, pts_half, OPTB_BOLT_S2)
    z_a_b1 = chevron_z_split(x_b1, 0.0, half_j) - hc
    z_a_b2 = chevron_z_split(x_b2, 0.0, half_j) - hc

    pad_b2_local = make_chevron_crown_pad(x_b2, z_pad_b2, top=False)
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

    ins1_cut_local = make_chevron_insert_cutter(
        x_pos=x_b1,
        z_split_val=z_a_b1,
        inward_sign_z=-1.0,
        insert_bore_dia=insert_bore_dia,
        m5_clearance_dia=m5_clearance_dia,
        hole_depth=8.8,
        tail_depth=3.5,
        relief_start_offset=-4.5,
        relief_total_h=6.1,  # Flattens V-trough floor to `z_a_b1 - 1.6 mm`
    )
    b2_hole_local = bd.Pos(x_b2, 0.0, -z_pad_b2 - 1.0) * bd.Cylinder(
        m5_clearance_dia / 2.0,
        (z_a_b2 - (-z_pad_b2)) + 5.5,
        align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
    )
    chev_holes_local = ins1_cut_local + b2_hole_local

    pl_chev_pos = get_chevron_plane(pl_lap_pos, lap_len)
    pl_chev_neg = get_chevron_plane(pl_lap_neg, lap_len)

    u_arch = u_arch + (pl_chev_pos * pad_b2_local) + (pl_chev_neg * pad_b2_local)
    u_arch = u_arch - (pl_chev_pos * leg_cut_local) - (pl_chev_neg * leg_cut_local)

    # 2. Reinforced Pannier Cross-Tubes with Organic Aerodynamic Upper/Lower Blends
    sy_pan = 1.0 if abs(dropout_inner_span - 184.0) < 1e-6 else (
        1.0 + (half_drop / 92.0 - 1.0) * ((-spec.PANNIER_U - 20.0) / 364.0)
    )
    y_pan = (spec.PANNIER_SPAN / 2.0) * sy_pan
    half_len_pan = spec.PANNIER_LEN / 2.0

    side_pos = None
    if with_pannier_mounts:
        side_pos = _build_unified_pannier_boss_pos(spine_edge, pts_half, y_pan, pannier_tube_dia)

    # 3. Reinforced Ø16.0 mm Top Pivot Bosses with Organic Lower-Side Gusset Blend
    half_boss = spec.ARCH_BOSS_SPAN / 2.0
    pivot_bar = _build_revolved_pivot_bar(half_boss)
    piv_gusset_pos = _build_pivot_gusset_pos(spine_edge, pts_half, half_boss)

    arch = u_arch + pivot_bar + piv_gusset_pos + bd.mirror(piv_gusset_pos, about=bd.Plane.XZ)
    if side_pos is not None:
        arch = arch + side_pos + bd.mirror(side_pos, about=bd.Plane.XZ)

    # 4. Cut Chevron Scarf M5 Insert 1 Pockets (`s = 12.0 mm`, +Z V-trough -> -Z) &
    #    Bolt 2 Clearance Holes (`s = 32.5 mm`, -Z crown pad -> V-trough) on both legs
    arch = arch - (pl_chev_pos * chev_holes_local) - (pl_chev_neg * chev_holes_local)

    # 5. Cut 6x M5 Heatset Insert Bores (2x Top Pivot + 4x Pannier Bars)
    r_ins = insert_bore_dia / 2.0
    chamf_ins = 0.6
    ins_pts = [
        (0.0, -0.5),
        (r_ins + chamf_ins, -0.5),
        (r_ins + chamf_ins, 0.0),
        (r_ins, chamf_ins),
        (r_ins, insert_bore_depth),
        (2.5, insert_bore_depth + max(0.4, r_ins - 2.5)),
        (2.5, insert_bore_depth + 3.5),
        (0.0, insert_bore_depth + 3.5),
    ]
    ins_cutter = bd.revolve(bd.make_face(bd.Plane.XZ * bd.Polyline(ins_pts, close=True)), bd.Axis.Z)

    for sign_y in (-1.0, 1.0):
        rot_x = 90.0 if sign_y > 0 else -90.0
        arch = arch - (bd.Pos(0.0, sign_y * half_boss, 0.0) * bd.Rot(rot_x, 0.0, 0.0) * ins_cutter)
        if with_pannier_mounts:
            arch = arch - (bd.Pos(spec.PANNIER_U, sign_y * y_pan, -half_len_pan) * ins_cutter)
            arch = arch - (bd.Pos(spec.PANNIER_U, sign_y * y_pan, half_len_pan) * bd.Rot(180.0, 0.0, 0.0) * ins_cutter)

    # Bisect along symmetry plane (Y=0) and upper mid-span (X=-105, clear of Chevron scarf) for clean FEA meshing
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
def carbon_arch_asa_optb_upper():
    """Smooth Printable Upper Arch with Yane-Okkake Chevron V-Saddle Scarf (`~235.4 x 181.8 x 80.0 mm`,
    fits `256 x 256 mm` print beds flat with zero joint overhangs).
    """
    body = build_optb_upper_arch_in_frame(
        with_pannier_mounts=True,
        insert_bore_dia=float(MOD_INSERT_DIA),
        insert_bore_depth=OPTB_UPPER_INSERT_DEPTH,
        m5_clearance_dia=float(MOD_M5_DIA),
        dropout_inner_span=float(MOD_DROPOUT_SPAN),
        pannier_tube_dia=float(MOD_PANNIER_DIA),
        chevron_clearance_mm=float(OPTB_CHEVRON_CLEARANCE),
    )
    z_min = body.bounding_box().min.Z
    body = bd.Pos(0.0, 0.0, -z_min) * body
    assert len(body.solids()) == 1
    body.label = "carbon_arch_asa_optb_upper"
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#1E2A38"
    return body


@model
def carbon_arch_asa_optb_upper_no_mounts():
    """Smooth Upper Arch WITHOUT Pannier Mounts (`~235.4 x 181.8 x 38.0 mm`, `-52.5%` Z-height,
    fits `256 x 256 mm` print beds flat; uses identical Chevron feet, TPU bumpers & top stay).
    """
    body = build_optb_upper_arch_in_frame(
        with_pannier_mounts=False,
        insert_bore_dia=float(MOD_INSERT_DIA),
        insert_bore_depth=OPTB_UPPER_INSERT_DEPTH,
        m5_clearance_dia=float(MOD_M5_DIA),
        dropout_inner_span=float(MOD_DROPOUT_SPAN),
        pannier_tube_dia=float(MOD_PANNIER_DIA),
        chevron_clearance_mm=float(OPTB_CHEVRON_CLEARANCE),
    )
    z_min = body.bounding_box().min.Z
    body = bd.Pos(0.0, 0.0, -z_min) * body
    assert len(body.solids()) == 1
    body.label = "carbon_arch_asa_optb_upper_no_mounts"
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#1E2A38"
    return body


if __name__ == "__main__":
    carbon_arch_asa_optb_upper()
    carbon_arch_asa_optb_upper_no_mounts()
