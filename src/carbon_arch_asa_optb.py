"""Option B Variant — Smooth Zero-Bulge Modular Arch with Interlocking Dual-V-Key Stepped Half-Lap
(`carbon_arch_asa_optb.py`).

Unlike Option A (which builds a recessed ASA bumper belt + retention collars), Smooth Option B keeps
the arch leg 100% flush and smooth (`13.86 x 29.95 mm` tapering cleanly to `13.49 x 27.75 mm` across
the `44.3 mm` joint at `U_SPLIT = -225.0 mm`), matching the sleek OEM carbon arch silhouette so an
optional slip-on bumper sleeve can later slide right over the smooth leg without dictating the arch
shape:
- Upper Arch retains the outer half (`x_local = +0.52 .. +6.85 mm`, `~6.33 mm` thick, `5.03 mm` net
  clamped web under `Ø9.6 x 1.3 mm` shallow M5 spotfaces at `s = 12.0` & `32.0 mm`, `20.0 mm` c-c)
  with twin self-supporting `45-deg` longitudinal V-grooves at `Z = +/-6.8 mm` and a flush `~195 mm^2`
  perpendicular axial compression shoulder at `s = 0.0 mm`.
- Compatible with `carbon_top_stay_asa_strong` and `carbon_arch_asa_optb_feet`.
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
    U_SPLIT,
)
from carbon_arch_asa_strong import STRONG_FOOT_CHORD, STRONG_FOOT_THICK

# Smooth Option B Lap Geometry (cut directly into the smooth ~13.7 x 28.9 mm continuous arch leg!)
OPTB_U_START = U_SPLIT          # -225.0 mm (`s = 0.0 mm` top axial compression shoulder)
OPTB_U_END = -269.0             # `s = 44.30 mm` bottom step back to full leg section
OPTB_SEAM_X = 0.30              # Inner foot half = ~7.05 mm (`5.7 mm` M5 short insert + `1.45 mm` stop wall)
OPTB_VKEY_H = 1.40              # 1.40 mm tall 45-deg twin longitudinal V-keys (`x_peak = +1.70 mm`)
OPTB_CLEARANCE = 0.22           # 0.22 mm seam X-clearance (`~0.16 mm` normal on 45-deg flanks)
OPTB_TIP_RELIEF = 0.40          # 0.40 mm axial relief at bottom step so s = 0 shoulder seats 100% tight
OPTB_BOLT_S1 = 12.0             # 1st M5 cross-bolt along lap
OPTB_BOLT_S2 = 32.0             # 2nd M5 cross-bolt along lap (`20.0 mm` c-c spacing)
OPTB_SPOTFACE_X = 5.55          # Flat outer spotface floor (`~1.3 mm` deep -> `~5.03 mm` clamped ASA web!)
OPTB_UPPER_INSERT_DEPTH = 16.5  # Fits M5 x 15 mm (Ø7.0 mm OD) opposing-helical inserts (+3.5 mm relief = 20 mm)

SMOOTH_SHOE_THICK = STRONG_FOOT_THICK + 0.4   # 13.4 mm (exact match to Option A sculpted dropout shoe)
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


def optb_vkey_cutter_pts(keep_outer: bool, clearance_mm: float = OPTB_CLEARANCE) -> list[tuple[float, float]]:
    """Return 2D polygon on `pl_lap` that cuts AWAY the mating half across the Dual-45-deg V-key seam.

    - `keep_outer=True` (Upper Arch): cuts away inner half (`x <= seam + clearance`), leaving outer
      ~6.33 mm half with twin recessed 45-deg V-grooves at `y = +/-6.8 mm`.
    - `keep_outer=False` (Lower Foot): cuts away outer half (`x >= seam`), leaving inner ~7.05 mm half
      with twin protruding 45-deg V-keys at `y = +/-6.8 mm` (`1.40 mm` tall, `x_peak = +1.70 mm`).
    """
    c = clearance_mm if keep_outer else 0.0
    x0 = OPTB_SEAM_X + c
    xp = OPTB_SEAM_X + OPTB_VKEY_H + c
    dy = clearance_mm if keep_outer else 0.0
    # Exact 45-deg flanks (`dx = 1.40 mm`, `dy = 1.40 mm`), inner toe at |y| = 5.20 mm (clear of Ø9.6 spotface!)
    seam = [
        (x0, -22.0),
        (x0, -8.4 - dy),
        (xp, -7.0 - dy),
        (xp, -6.6 + dy),
        (x0, -5.2 + dy),
        (x0, 5.2 - dy),
        (xp, 6.6 - dy),
        (xp, 7.0 + dy),
        (x0, 8.4 + dy),
        (x0, 22.0),
    ]
    if keep_outer:
        return seam + [(-22.0, 22.0), (-22.0, -22.0)]
    return seam + [(22.0, 22.0), (22.0, -22.0)]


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
        pts = [
            (0.0, z_join - 1.0),
            (r_slv - 2.0, z_join - 1.0),
            (r_slv - 2.0, z_join),
            (r_slv, z_join),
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

        a_up_o, a_up_i, t_up_arch = arch_pts_at_x_z(-37.5, z_abs)
        a_dn_o, a_dn_i, t_dn_arch = arch_pts_at_x_z(-87.5, z_abs)

        p_up_o = lerp2(c_up_o, a_up_o, s_z)
        p_up_i = lerp2(c_up_i, a_up_i, s_z)
        p_dn_o = lerp2(c_dn_o, a_dn_o, s_z)
        p_dn_i = lerp2(c_dn_i, a_dn_i, s_z)

        m_up = (0.5 * (a_up_o[0] + c_up[0]), 0.5 * (a_up_o[1] + c_up[1]) - 1.3)
        m_dn = (0.5 * (a_dn_o[0] + c_dn[0]), 0.5 * (a_dn_o[1] + c_dn[1]) - 1.3)
        p_up_q = lerp2(c_up_q, m_up, s_z)
        p_dn_q = lerp2(c_dn_q, m_dn, s_z)

        td_circ = cyl_tan_dec(math.radians(-80.0))
        td_arch = bd.Vector(t_dn_arch[0], t_dn_arch[1], 0.0).normalized()
        t_dn_o = (td_circ * (1.0 - s_z) + td_arch * s_z).normalized()

        tu_circ = cyl_tan_dec(phi_up_o)
        tu_arch = bd.Vector(t_up_arch[0], t_up_arch[1], 0.0).normalized()
        t_up_o = (tu_circ * (1.0 - s_z) + tu_arch * s_z).normalized()

        e_outer = bd.ThreePointArc(c_up, c_out, c_dn)
        e_dn_out = bd.Spline([c_dn, p_dn_q, p_dn_o], tangents=[cyl_tan_dec(phi_dn), t_dn_o])
        e_dn_cap = bd.Spline([p_dn_o, p_dn_i, c_in_dn])
        e_inner = bd.ThreePointArc(c_in_dn, c_in, c_in_up)
        e_up_cap = bd.Spline([c_in_up, p_up_i, p_up_o])
        e_up_out = bd.Spline([p_up_o, p_up_q, c_up], tangents=[t_up_o, cyl_tan_dec(phi_up)])

        return bd.Plane.XY.offset(z_val) * bd.Face(bd.Wire([e_outer, e_dn_out, e_dn_cap, e_inner, e_up_cap, e_up_out]))

    z_stations = [-z_join, -17.4, -15.0, -12.0, -8.5, -4.5, 0.0, 4.5, 8.5, 12.0, 15.0, 17.4, z_join]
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
) -> bd.Part:
    """Build Smooth Zero-Bulge Option B Upper Arch in arch-plane coordinates (`Z = 0` mid-plane)."""
    pl_lap_pos, lap_len, spine_edge, pts_half, f0, f1 = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)
    half_drop = dropout_inner_span / 2.0

    # 1. Slice directly from the shared continuous smooth C2 master U-arch (bit-for-bit identical
    #    outer perimeter at `s = 0.0 mm` with `optb_foot_left` / `_right`!).
    u_arch = build_smooth_optb_master_u_arch(dropout_inner_span)

    # Trim both legs cleanly at `s = lap_len - OPTB_TIP_RELIEF` (0.40 mm axial relief at bottom step)
    # and cut away the inner half along `s = 0.0 .. lap_len + 16.0` across the Dual-45-deg V-key seam!
    cut_face_in = bd.make_face(pl_lap_pos * bd.Polyline(optb_vkey_cutter_pts(True), close=True))
    vkey_cut_pos = bd.extrude(cut_face_in, amount=lap_len + 20.0, dir=pl_lap_pos.z_dir)
    end_trim_pos = lap_plane_at_s(pl_lap_pos, lap_len - OPTB_TIP_RELIEF) * bd.Pos(0.0, 0.0, 100.0) * bd.Box(80.0, 80.0, 200.0)

    leg_cut_pos = vkey_cut_pos + end_trim_pos
    u_arch = u_arch - leg_cut_pos - bd.mirror(leg_cut_pos, about=bd.Plane.XZ)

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

    # 4. Cut 2x Ø5.4 mm M5 Lap Cross-Bolt Bores + Ø9.6 x 1.3 mm Shallow Outer Spotfaces per leg
    r_m5 = m5_clearance_dia / 2.0
    r_spot = 4.8
    lap_bolt_pts = [
        (0.0, -2.0),
        (r_m5, -2.0),
        (r_m5, OPTB_SPOTFACE_X),
        (r_spot, OPTB_SPOTFACE_X),
        (r_spot, 12.0),
        (0.0, 12.0),
    ]
    lap_bolt_cutter = bd.revolve(bd.make_face(bd.Plane.XZ * bd.Polyline(lap_bolt_pts, close=True)), bd.Axis.Z)

    bolts_pos = None
    for s_bolt in (OPTB_BOLT_S1, OPTB_BOLT_S2):
        pt_b = pl_lap_pos.origin + pl_lap_pos.z_dir * s_bolt
        pl_bolt = bd.Plane(origin=pt_b, z_dir=pl_lap_pos.x_dir)
        cb = pl_bolt * lap_bolt_cutter
        bolts_pos = cb if bolts_pos is None else (bolts_pos + cb)
    arch = arch - bolts_pos - bd.mirror(bolts_pos, about=bd.Plane.XZ)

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

    # Bisect along symmetry planes (Y=0, Z=0) and mid-span (X=-105) for clean Netgen FEA quadrature
    h_pos = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.TOP)
    h_neg = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.BOTTOM)
    fuser1 = BRepAlgoAPI_Fuse(h_pos.wrapped, h_neg.wrapped)
    fuser1.Build()
    arch_yz = bd.Part(fuser1.Shape())
    z_pos = bd.split(arch_yz, bisect_by=bd.Plane.XY, keep=bd.Keep.TOP)
    z_neg = bd.split(arch_yz, bisect_by=bd.Plane.XY, keep=bd.Keep.BOTTOM)
    fuser2 = BRepAlgoAPI_Fuse(z_pos.wrapped, z_neg.wrapped)
    fuser2.Build()
    arch_xyz = bd.Part(fuser2.Shape())
    x_top = bd.split(arch_xyz, bisect_by=bd.Plane.YZ.offset(-105.0), keep=bd.Keep.TOP)
    x_bot = bd.split(arch_xyz, bisect_by=bd.Plane.YZ.offset(-105.0), keep=bd.Keep.BOTTOM)
    fuser3 = BRepAlgoAPI_Fuse(x_top.wrapped, x_bot.wrapped)
    fuser3.Build()
    fixer = ShapeFix_Shape(fuser3.Shape())
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


@model
def carbon_arch_asa_optb_upper():
    """Smooth Zero-Bulge Option B Printable Upper Arch (`~279.9 x 191.9 x 80.0 mm`, Dual-V-Key Lap)."""
    body = build_optb_upper_arch_in_frame(
        with_pannier_mounts=True,
        insert_bore_dia=MOD_INSERT_DIA,
        insert_bore_depth=OPTB_UPPER_INSERT_DEPTH,
        m5_clearance_dia=MOD_M5_DIA,
        dropout_inner_span=MOD_DROPOUT_SPAN,
        pannier_tube_dia=MOD_PANNIER_DIA,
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
    """Smooth Zero-Bulge Option B Upper Arch WITHOUT Pannier Mounts (`~279.9 x 191.9 x 38.0 mm`,
    `-52.5%` Z-height, sleek top-deck / trunk-bag setup; uses identical feet, TPU bumpers & top stay).
    """
    body = build_optb_upper_arch_in_frame(
        with_pannier_mounts=False,
        insert_bore_dia=MOD_INSERT_DIA,
        insert_bore_depth=OPTB_UPPER_INSERT_DEPTH,
        m5_clearance_dia=MOD_M5_DIA,
        dropout_inner_span=MOD_DROPOUT_SPAN,
        pannier_tube_dia=MOD_PANNIER_DIA,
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
