"""Reinforced ASA variant - Bottom Arch piece (`carbon_arch_asa_strong`).

Incorporates all 4 arch-side structural upgrades over the 1:1 carbon-geometry replica while
keeping every bike-frame and pannier mounting datum 100% drop-in compatible:
1. Solid flush outer dropout feet (removes the 3.0 mm rectangular bolt pocket & its 90-deg notch;
   ready for wide Ø15 mm DIN 9021 stainless fender washers to prevent ASA bolt creep).
2. Outward-thickened lower leg & dropout foot taper (13.0 x 22.0 mm at foot vs 10.5 x 18.0 mm,
   growing strictly outward so the 184.0 mm inner frame dropout spacing stays untouched).
3. R2.8 mm tangent concave root fillets + 51.3-deg self-supporting taper on the Ø21.6 -> Ø16.0 mm
   pannier cross-tubes + wider leg fairing (cuts Z-layer stress concentration with 0 print supports).
4. Flush Ø16.0 mm top wishbone bosses (4.8 mm wall around Ø6.4 mm M5 heatset inserts) with
   R2.5 mm concave root fillets into the tapered crown collar.

Check: cad model dfm "$ID"
"""

import math
import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo

import rack_spec as spec

STRONG_INSERT_BORE_DIA = model.param("strong_insert_bore_dia", 6.4, min=5.8, max=7.5, unit="mm")
STRONG_INSERT_BORE_DEPTH = model.param("strong_insert_bore_depth", 9.0, min=6.0, max=14.0, unit="mm")
STRONG_ARCH_M5_DIA = model.param("strong_arch_m5_clearance_dia", 5.4, min=5.0, max=6.2, unit="mm")
STRONG_DROPOUT_SPAN = model.param("strong_dropout_inner_span", 184.0, min=160.0, max=210.0, unit="mm")
STRONG_PANNIER_DIA = model.param("strong_pannier_tube_dia", 16.0, min=12.0, max=20.0, unit="mm")

STRONG_FOOT_THICK = 13.0  # +2.5 mm thicker outward than 10.5 mm carbon baseline
STRONG_FOOT_CHORD = 22.0  # +4.0 mm wider fore-aft than 18.0 mm carbon baseline
STRONG_TIP_RADIUS = 11.0  # Semicircular bottom nose matching 22.0 mm chord


def _aero_section_face(plane: bd.Plane, radial_thick: float, chord_w: float) -> bd.Face:
    """Create a G1-smooth stadium face on `plane` (local X = in-plane normal, local Y = fore-aft)."""
    s2d = bd.SlotOverall(chord_w, radial_thick, rotation=90)
    return (plane * s2d).faces()[0]


def _arch_half_profile_strong(half_dropout_inner: float):
    """Monotonic half-arch profile keeping narrow OEM upper crown clearance (|Y_outer| < 34.5 mm
    above u = -20 mm) while holding a beefier 13.0 x 22.0 mm lower leg & dropout foot taper
    (grown strictly outward so Y_inner at the foot remains exact `half_dropout_inner = 92.0 mm`).
    """
    sy_end = half_dropout_inner / 92.0
    base = [
        (-1.1,   0.0,   25.0, 34.0),
        (-6.5,   13.5,  21.0, 35.0),
        (-16.5,  24.5,  18.4, 36.4),
        (-31.0,  34.8,  17.4, 37.6),
        (-61.0,  48.4,  16.6, 38.0),
        (-105.0, 61.9,  15.5, 36.0),
        (-160.0, 73.9,  14.6, 33.2),
        (-220.0, 83.4,  13.9, 30.2),
        (-280.0, 90.3,  13.4, 27.2),
        (-335.0, 95.2,  13.1, 24.4),
        (-384.0, 98.5,  STRONG_FOOT_THICK, STRONG_FOOT_CHORD),
    ]
    out = []
    for u, ym, th, ch in base:
        if abs(half_dropout_inner - 92.0) < 1e-6:
            sy = 1.0
        else:
            t = min(1.0, max(0.0, (-u - 20.0) / 364.0))
            sy = 1.0 + (sy_end - 1.0) * t
        out.append((u, ym * sy, th, ch))
    return out


@memo
def build_carbon_arch_asa_strong_in_frame(
    with_pannier_mounts: bool = True,
    insert_bore_dia: float = 6.4,
    insert_bore_depth: float = 9.0,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
    pannier_tube_dia: float = 16.0,
) -> bd.Part:
    """Build the Reinforced ASA Arch in arch-plane coordinates (X=u, Y=lateral, Z=w)."""
    half_drop = dropout_inner_span / 2.0
    pts_half = _arch_half_profile_strong(half_drop)
    foot_thick = STRONG_FOOT_THICK
    foot_chord = STRONG_FOOT_CHORD

    # 1. Single continuous C2 U-arch spline clamped to vertical foot tangents at both ends
    full_pts = [(u, -y, th, ch) for u, y, th, ch in reversed(pts_half[1:])] + pts_half
    spine_edge = bd.Spline(
        [(u, y, 0.0) for u, y, _, _ in full_pts],
        tangents=[(1.0, 0.0, 0.0), (-1.0, 0.0, 0.0)],
    )

    def _interp_th_ch(u_val: float):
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

    n_stations = 25
    u_arch_faces = []
    for i in range(n_stations):
        frac = i / (n_stations - 1)
        pos = spine_edge.position_at(frac)
        tan = spine_edge.tangent_at(frac)
        th, ch = _interp_th_ch(pos.X)
        tx, ty = tan.X, tan.Y
        mag = math.hypot(tx, ty)
        tx, ty = tx / mag, ty / mag
        pl = bd.Plane(origin=(pos.X, pos.Y, 0.0), x_dir=(ty, -tx, 0.0), z_dir=(tx, ty, 0.0))
        u_arch_faces.append(_aero_section_face(pl, th, ch))

    u_arch = bd.loft(u_arch_faces, ruled=False)

    # 2. Solid 13.0 x 22.0 mm Direct-Mount Dropout Feet (flush outer face — no 3 mm notch pocket!)
    u_foot_join = -382.0
    u_hole_low = spec.DROPOUT_LOWER_HOLE_U   # -406.6 mm
    u_hole_high = spec.DROPOUT_UPPER_HOLE_U  # -391.6 mm
    r_tip = STRONG_TIP_RADIUS                # 11.0 mm

    rect_len = u_foot_join - u_hole_low
    foot_box = bd.Pos(
        (u_foot_join + u_hole_low) / 2.0,
        half_drop + foot_thick / 2.0,
        0.0,
    ) * bd.Box(rect_len, foot_thick, foot_chord)
    foot_tip = (
        bd.Pos(u_hole_low, half_drop + foot_thick / 2.0, 0.0)
        * bd.Rot(90.0, 0.0, 0.0)
        * bd.Cylinder(radius=r_tip, height=foot_thick)
    )
    side_pos = foot_box + foot_tip

    # 3. Reinforced Pannier Cross-Tubes: Ø21.6 mm central collar + 51.3-deg self-supporting taper
    #    + R2.8 mm concave root fillets into Ø16.0 mm clamping stubs + wider leg fairing
    sy_pan = 1.0 if abs(dropout_inner_span - 184.0) < 1e-6 else (
        1.0 + (half_drop / 92.0 - 1.0) * ((-spec.PANNIER_U - 20.0) / 364.0)
    )
    y_pan = (spec.PANNIER_SPAN / 2.0) * sy_pan  # exact 55.5 mm
    half_len_pan = spec.PANNIER_LEN / 2.0        # 40.0 mm

    if with_pannier_mounts:
        r_end = pannier_tube_dia / 2.0           # 8.0 mm (Ø16.0 mm)
        r_slv = max(r_end + 2.8, 10.8)           # 10.8 mm (Ø21.6 mm reinforced central collar)
        half_slv = 21.5                          # 43.0 mm central collar
        step_dz = 1.25 * (r_slv - r_end)         # 3.5 mm -> 51.3-deg slope (>=45 deg self-supporting!)
        chamf_end = 0.8

        pts_tube = [
            (0.0, -half_len_pan),
            (r_end - chamf_end, -half_len_pan),
            (r_end, -half_len_pan + chamf_end),
            (r_end, -half_slv - step_dz),
            (r_slv, -half_slv),
            (r_slv, half_slv),
            (r_end, half_slv + step_dz),
            (r_end, half_len_pan - chamf_end),
            (r_end - chamf_end, half_len_pan),
            (0.0, half_len_pan),
        ]
        tube_face = bd.make_face(bd.Plane.XZ * bd.Polyline(pts_tube, close=True))
        # Fillet the 4 step transition vertices in 2D before revolving (eliminates Z-layer notch!)
        tube_fillets = [
            (r_end, -half_slv - step_dz, 2.8),
            (r_slv, -half_slv, 2.0),
            (r_slv, half_slv, 2.0),
            (r_end, half_slv + step_dz, 2.8),
        ]
        for fx, fz, fr in tube_fillets:
            vm = min(tube_face.vertices(), key=lambda v: (v.X - fx) ** 2 + (v.Z - fz) ** 2)
            if (vm.X - fx) ** 2 + (vm.Z - fz) ** 2 < 0.5:
                tube_face = bd.fillet(vm, radius=fr)

        boss_solid = bd.Pos(spec.PANNIER_U, y_pan, 0.0) * bd.revolve(tube_face, bd.Axis.Z)

        # Wider structural fairing tucked cleanly inside the cylindrical boss collar at Y = y_pan
        # (avoids coincident-radius tangency skimming!) and flaring generously into the leg center
        fairing_plane_out = bd.Plane(origin=(spec.PANNIER_U, y_pan, 0.0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
        fairing_plane_in = bd.Plane(origin=(spec.PANNIER_U, pts_half[4][1] - 1.0, 0.0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
        f_out = (fairing_plane_out * bd.SlotOverall(39.0, 2.0 * r_slv - 1.2, rotation=90)).faces()[0]
        f_in = (fairing_plane_in * bd.SlotOverall(48.0, 2.0 * r_slv + 3.2, rotation=90)).faces()[0]
        boss_fairing = bd.loft([f_out, f_in], ruled=True)
        side_pos = side_pos + boss_solid + boss_fairing

        def _spine_at_u_pos(u_target: float):
            lo, hi = 0.5, 1.0
            for _ in range(32):
                mid = 0.5 * (lo + hi)
                if spine_edge.position_at(mid).X > u_target:
                    lo = mid
                else:
                    hi = mid
            frac_m = 0.5 * (lo + hi)
            p = spine_edge.position_at(frac_m)
            t = spine_edge.tangent_at(frac_m)
            th_m, ch_m = _interp_th_ch(p.X)
            mag = math.hypot(t.X, t.Y)
            pl_m = bd.Plane(origin=(p.X, p.Y, 0.0), x_dir=(t.Y / mag, -t.X / mag, 0.0), z_dir=(t.X / mag, t.Y / mag, 0.0))
            return pl_m, th_m, ch_m

        bumper_specs = [
            (-228.0, -0.6),
            (-235.0, spec.BUMPER_OFFSET),
            (-281.0, spec.BUMPER_OFFSET),
            (-288.0, -0.6),
        ]
        bumper_faces = []
        for ub, off in bumper_specs:
            pl_b, tb, cb = _spine_at_u_pos(ub)
            bumper_faces.append(_aero_section_face(pl_b, tb + 2.0 * off, cb + 2.0 * off))
        side_pos = side_pos + bd.loft(bumper_faces, ruled=True)

    # 4. Reinforced Ø16.0 mm Top Pivot Bosses (4.8 mm wall around Ø6.4 M5 insert) + R2.5 root fillets
    half_boss = spec.ARCH_BOSS_SPAN / 2.0  # 37.0 mm
    r_boss_outer = 8.0                     # Ø16.0 mm (up from Ø15.2 mm; flush with 16 mm stay lugs)
    r_boss_root = 10.6                     # Ø21.2 mm root collar
    y_step_out = 33.2
    y_root_in = 20.0
    c_tip = 0.6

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

    pivot_bar = bd.revolve(boss_prof, bd.Axis.Y)

    arch = u_arch + pivot_bar + side_pos + bd.mirror(side_pos, about=bd.Plane.XZ)

    # 5. Cut exact 184.0 mm inner dropout trim, M5 clearance holes (NO outer pocket!), & 6x M5 insert bores
    arch = arch - (bd.Pos(-404.0, 0.0, 0.0) * bd.Box(44.0, dropout_inner_span, 34.0))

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
        for uh in (u_hole_low, u_hole_high):
            arch = arch - (
                bd.Pos(uh, sign_y * (half_drop + foot_thick / 2.0), 0.0)
                * bd.Rot(90.0, 0.0, 0.0)
                * bd.Cylinder(radius=m5_clearance_dia / 2.0, height=foot_thick + 8.0)
            )
        rot_x = 90.0 if sign_y > 0 else -90.0
        arch = arch - (bd.Pos(0.0, sign_y * half_boss, 0.0) * bd.Rot(rot_x, 0.0, 0.0) * ins_cutter)

        if with_pannier_mounts:
            arch = arch - (bd.Pos(spec.PANNIER_U, sign_y * y_pan, -half_len_pan) * ins_cutter)
            arch = arch - (bd.Pos(spec.PANNIER_U, sign_y * y_pan, half_len_pan) * bd.Rot(180.0, 0.0, 0.0) * ins_cutter)

    # Split 180-deg horseshoe B-spline faces at Y=0 symmetry plane for Netgen/CalculiX FEA compatibility
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
    from OCP.ShapeFix import ShapeFix_Shape
    h_pos = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.TOP)
    h_neg = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.BOTTOM)
    fuser = BRepAlgoAPI_Fuse(h_pos.wrapped, h2 := h_neg.wrapped)
    fuser.Build()
    fixer = ShapeFix_Shape(fuser.Shape())
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


@model
def carbon_arch_asa_strong():
    """Reinforced ASA Bottom Arch with all 4 arch structural upgrades."""
    body = build_carbon_arch_asa_strong_in_frame(
        with_pannier_mounts=True,
        insert_bore_dia=STRONG_INSERT_BORE_DIA,
        insert_bore_depth=STRONG_INSERT_BORE_DEPTH,
        m5_clearance_dia=STRONG_ARCH_M5_DIA,
        dropout_inner_span=STRONG_DROPOUT_SPAN,
        pannier_tube_dia=STRONG_PANNIER_DIA,
    )
    z_min = body.bounding_box().min.Z
    body = bd.Pos(0.0, 0.0, -z_min) * body

    assert len(body.solids()) == 1, f"Expected 1 connected solid, got {len(body.solids())}"
    bb = body.bounding_box()
    assert abs(bb.size.Z - spec.PANNIER_LEN) < 0.2, f"Expected Z height ~80 mm, got {bb.size.Z:.2f}"

    body.label = "carbon_arch_asa_strong"
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#1E2A38"
    return body


if __name__ == "__main__":
    carbon_arch_asa_strong()
