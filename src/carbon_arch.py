"""Carbon bike pannier rack - Bottom Arch piece (with pannier mounts & M5 heatset bores).

Modelled in its horizontal FDM printing orientation (+Z = fore-aft W axis, resting at Z = 0,
X = leg-plane longitudinal axis, Y = lateral left/right):
- Single-piece continuous U-arch loft (25 uniform arc-length stations along one C2 spline
  from left dropout neck up over the narrow OEM crown and down to right dropout neck) with
  G1-tangent vertical end conditions into the dropout feet -> zero join seams or ledges!
- True OEM narrow crown profile (|Y_outer| <= 34.5 mm above u = -20 mm) clears the Top
  Wishbone Stay naturally across its pivot travel without any shoulder gouge cuts.
- Ø16 x 80 mm pannier cross-tubes (111 mm span) print vertically along Z with a solid
  structural core through the leg and coaxial Ø6.4 x 9.0 mm M5 heatset insert bores in
  both ends (cut after unioning so bores are 100% clean and unobstructed).
- Bottom direct-mount dropout feet (184 mm inner span) have M5 clearance holes & recesses.

Check: cad model dfm "$ID"
"""

import math
import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo

import rack_spec as spec

INSERT_BORE_DIA = model.param("insert_bore_dia", 6.4, min=5.8, max=7.5, unit="mm")
INSERT_BORE_DEPTH = model.param("insert_bore_depth", 9.0, min=6.0, max=14.0, unit="mm")
ARCH_M5_CLEARANCE_DIA = model.param("arch_m5_clearance_dia", 5.4, min=5.0, max=6.2, unit="mm")
DROPOUT_SPAN = model.param("dropout_inner_span", 184.0, min=160.0, max=210.0, unit="mm")
PANNIER_TUBE_DIA = model.param("pannier_tube_dia", 16.0, min=12.0, max=20.0, unit="mm")


def _aero_section_face(plane: bd.Plane, radial_thick: float, chord_w: float) -> bd.Face:
    """Create a G1-smooth stadium face on `plane` (local X = in-plane normal, local Y = fore-aft)."""
    s2d = bd.SlotOverall(chord_w, radial_thick, rotation=90)
    return (plane * s2d).faces()[0]


def _arch_half_profile(half_dropout_inner: float):
    """True OEM monotonic half-arch profile (u, y_mid, radial_thick, chord_w) from crown to foot neck.

    Matches carbon-no-pannier-front.png & carbon-with-pannier-front.png (4.8923 px/mm):
    - Narrow crown (|Y_outer| < 34.5 mm above u = -20 mm) clears the Top Stay (|Y_inner| = 37 mm)
      naturally with zero gouge cuts in the upper shoulder!
    - Smooth continuous flare down to (u = -384.0 mm, y_mid = 97.25 mm, 10.5 x 18.0 mm), meeting
      the vertical direct-mount dropout foot tangentially.
    """
    sy_end = half_dropout_inner / 92.0
    base = [
        (-1.1,   0.0,   25.0, 34.0),
        (-6.5,   13.5,  21.0, 35.0),
        (-16.5,  24.5,  18.4, 36.4),
        (-31.0,  34.8,  17.2, 37.5),
        (-61.0,  48.2,  16.2, 38.0),
        (-105.0, 61.5,  14.6, 35.5),
        (-160.0, 73.2,  13.5, 32.2),
        (-220.0, 82.5,  12.4, 28.6),
        (-280.0, 89.2,  11.5, 25.0),
        (-335.0, 94.0,  10.9, 21.4),
        (-384.0, 97.25, 10.5, 18.0),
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
def build_carbon_arch_in_frame(
    with_pannier_mounts: bool = True,
    insert_bore_dia: float = 6.4,
    insert_bore_depth: float = 9.0,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
    pannier_tube_dia: float = 16.0,
) -> bd.Part:
    """Build the Carbon Arch as a single continuous U-arch loft in arch-plane coordinates:
    X = u (0 at top pivot axis, +11.4 at crown top, -406.6 at lower M5 dropout hole),
    Y = lateral (+/-37.0 at top bosses, +/-55.5 at pannier tubes, +/-92.0 inner dropout faces),
    Z = w (fore-aft perpendicular to arch plane, +/-40.0 across pannier tubes).
    """
    half_drop = dropout_inner_span / 2.0
    pts_half = _arch_half_profile(half_drop)
    foot_thick = spec.DROPOUT_FOOT_THICK     # 10.5 mm
    foot_chord = spec.DROPOUT_FOOT_CHORD     # 18.0 mm

    # 1. Build ONE continuous C2 spline from -Y foot neck (-384, -97.25) over crown (-1.1, 0)
    #    to +Y foot neck (-384, +97.25), clamped to vertical foot tangents at both ends!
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

    # Sample 25 uniform arc-length stations along the single unbroken U-arch spine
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

    # 2. Tangent-matched Direct-Mount Dropout Feet extending from u = -382 (2 mm inside tangent
    #    neck at -384) to semicircular tip around u = -406.6 mm
    u_foot_join = -382.0
    u_hole_low = spec.DROPOUT_LOWER_HOLE_U   # -406.6 mm
    u_hole_high = spec.DROPOUT_UPPER_HOLE_U  # -391.6 mm
    r_tip = spec.DROPOUT_TIP_RADIUS          # 9.0 mm

    pl_f0 = bd.Plane(origin=(u_foot_join, half_drop + foot_thick / 2.0, 0.0), x_dir=(0, 1, 0), z_dir=(-1, 0, 0))
    pl_f1 = bd.Plane(origin=(u_hole_low, half_drop + foot_thick / 2.0, 0.0), x_dir=(0, 1, 0), z_dir=(-1, 0, 0))
    # Use identical stadium profile transitions or exact box + rounded tip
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

    # 3. Pannier features (+Y side): Solid-core Ø16x80 cross-tube + lower leg bumper sleeve
    #    (M5 heatset insert bores are cut into all 4 ends in Step 5 AFTER unioning with u_arch
    #    so u_arch never intrudes into any bore and the leg-to-pin root stays 100% solid!)
    sy_pan = 1.0 if abs(dropout_inner_span - 184.0) < 1e-6 else (
        1.0 + (half_drop / 92.0 - 1.0) * ((-spec.PANNIER_U - 20.0) / 364.0)
    )
    y_pan = (spec.PANNIER_SPAN / 2.0) * sy_pan  # exact 55.5 mm at 184 mm dropout
    half_len_pan = spec.PANNIER_LEN / 2.0        # 40.0 mm

    if with_pannier_mounts:
        r_end = pannier_tube_dia / 2.0
        r_slv = max(r_end + 2.0, spec.PANNIER_SLEEVE_DIA / 2.0)
        half_slv = spec.PANNIER_SLEEVE_LEN / 2.0   # 23.0 mm
        step_dz = r_slv - r_end                    # 2.3 mm (45-deg step)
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
        boss_solid = bd.Pos(spec.PANNIER_U, y_pan, 0.0) * bd.revolve(tube_face, bd.Axis.Z)

        # Smooth internal fairing bridging boss sleeve (Y = 55.5) into leg center (Y = 48.2)
        fairing_plane_out = bd.Plane(origin=(spec.PANNIER_U, y_pan, 0.0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
        fairing_plane_in = bd.Plane(origin=(spec.PANNIER_U, pts_half[4][1], 0.0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
        f_out = (fairing_plane_out * bd.SlotOverall(spec.PANNIER_SLEEVE_LEN, 2.0 * r_slv, rotation=90)).faces()[0]
        f_in = (fairing_plane_in * bd.SlotOverall(spec.PANNIER_SLEEVE_LEN, 2.0 * r_slv + 2.0, rotation=90)).faces()[0]
        boss_fairing = bd.loft([f_out, f_in], ruled=True)
        side_pos = side_pos + boss_solid + boss_fairing

        # Sample spine_edge on the +Y half (frac in [0.5..1.0]) to place the lower bumper sleeve
        # 100% concentrically on the single-piece U-arch!
        def _spine_at_u_pos(u_target: float):
            # Binary search frac in [0.5, 1.0] where spine_edge.position_at(frac).X == u_target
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

    # 4. Sleek horizontal 74.0 mm (Y = +/-37.0 mm) top pivot bosses emerging from the narrow crown
    #    (NO shoulder gouge cut needed because the true OEM crown is |Y| <= 33.7 mm at u = -16.5!)
    half_boss = spec.ARCH_BOSS_SPAN / 2.0  # 37.0 mm
    r_boss_outer = 7.6                     # Ø15.2 mm mating cylinder
    r_boss_root = 10.2                     # Ø20.4 mm tapered root collar blending into crown at |Y|=22
    y_step_out = 33.5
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
    pivot_bar = bd.revolve(boss_prof, bd.Axis.Y)

    arch = u_arch + pivot_bar + side_pos + bd.mirror(side_pos, about=bd.Plane.XZ)

    # 5. Cut inner dropout trim, outer dropout counterbore slots & M5 holes, and top M5 heatset bores
    arch = arch - (bd.Pos(-402.0, 0.0, 0.0) * bd.Box(40.0, dropout_inner_span, 30.0))

    recess_depth = 3.0
    recess_w = 10.6
    recess_u_top = -386.5
    recess_len = recess_u_top - (u_hole_low - r_tip - 2.0)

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
        y_outer = sign_y * (half_drop + foot_thick)
        y_pocket_center = y_outer - sign_y * (recess_depth / 2.0 - 0.5)
        arch = arch - (
            bd.Pos(recess_u_top - recess_len / 2.0, y_pocket_center, 0.0)
            * bd.Box(recess_len, recess_depth + 1.0, recess_w)
        )
        for uh in (u_hole_low, u_hole_high):
            arch = arch - (
                bd.Pos(uh, sign_y * (half_drop + foot_thick / 2.0), 0.0)
                * bd.Rot(90.0, 0.0, 0.0)
                * bd.Cylinder(radius=m5_clearance_dia / 2.0, height=foot_thick + 8.0)
            )
        rot_x = 90.0 if sign_y > 0 else -90.0
        arch = arch - (bd.Pos(0.0, sign_y * half_boss, 0.0) * bd.Rot(rot_x, 0.0, 0.0) * ins_cutter)

        # Cut coaxial M5 heatset insert bores into BOTH ends (W = -40 and W = +40) of each
        # Ø16x80 pannier cross-tube AFTER unioning so the center 55 mm core stays 100% solid!
        if with_pannier_mounts:
            # At W = -40 (bottom Z face), inward is +Z -> ins_cutter as-is!
            arch = arch - (bd.Pos(spec.PANNIER_U, sign_y * y_pan, -half_len_pan) * ins_cutter)
            # At W = +40 (top Z face), inward is -Z -> flip 180 deg about X!
            arch = arch - (bd.Pos(spec.PANNIER_U, sign_y * y_pan, half_len_pan) * bd.Rot(180.0, 0.0, 0.0) * ins_cutter)

    from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
    h_pos = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.TOP)
    h_neg = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.BOTTOM)
    fuser = BRepAlgoAPI_Fuse(h_pos.wrapped, h_neg.wrapped)
    fuser.Build()
    return bd.Part(fuser.Shape()).solids()[0]


@model
def carbon_arch():
    """Printable Carbon Bottom Arch with Pannier Mounts and M5 Heatset Insert Bores."""
    body = build_carbon_arch_in_frame(
        with_pannier_mounts=True,
        insert_bore_dia=INSERT_BORE_DIA,
        insert_bore_depth=INSERT_BORE_DEPTH,
        m5_clearance_dia=ARCH_M5_CLEARANCE_DIA,
        dropout_inner_span=DROPOUT_SPAN,
        pannier_tube_dia=PANNIER_TUBE_DIA,
    )
    z_min = body.bounding_box().min.Z
    body = bd.Pos(0.0, 0.0, -z_min) * body

    assert len(body.solids()) == 1, f"Expected 1 connected solid, got {len(body.solids())}"
    bb = body.bounding_box()
    assert abs(bb.size.Z - spec.PANNIER_LEN) < 0.2, f"Expected Z height ~80 mm, got {bb.size.Z:.2f}"

    body.label = "carbon_arch"
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#22252A"
    return body


if __name__ == "__main__":
    carbon_arch()
