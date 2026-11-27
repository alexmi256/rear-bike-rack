"""Carbon bike pannier rack - Bottom Arch piece (with pannier mounts & M5 heatset bores).

Modelled in its horizontal FDM printing orientation (+Z = fore-aft W axis, resting at Z = 0,
X = leg-plane longitudinal axis, Y = lateral left/right):
- Low-degree smooth cubic lofts (5-section crown arch + 4-section single-span cubic legs)
  eliminate spline oscillation while keeping monocoque curvature continuous.
- Sculpted 45-deg cheek reliefs around the Ø15.2 mm top pivot bosses (74 mm span) give the
  wishbone top stay full +/-25 deg pivot clearance with zero interference.
- Ø16 x 80 mm hollow pannier cross-tubes (111 mm span) print vertically along Z.
- Bottom direct-mount dropout feet (184 mm inner span) have M5 clearance holes & recesses.

Check: cad model dfm "$ID"
"""

import math
import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model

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


def _make_arch_plane(u: float, y: float, du: float, dy: float) -> bd.Plane:
    """Construct twist-free normal plane along U-arch tangent (du, dy) moving -Y -> 0 -> +Y."""
    mag = math.hypot(du, dy)
    tx, ty = du / mag, dy / mag
    return bd.Plane(origin=(u, y, 0.0), x_dir=(ty, -tx, 0.0), z_dir=(tx, ty, 0.0))


def build_carbon_arch_in_frame(
    with_pannier_mounts: bool = True,
    insert_bore_dia: float = 6.4,
    insert_bore_depth: float = 9.0,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
    pannier_tube_dia: float = 16.0,
) -> bd.Part:
    """Build the Carbon Arch in arch-plane coordinates:
    X = u (0 at top pivot axis, +11.4 at crown top, -406.6 at lower M5 dropout hole),
    Y = lateral (+/-37.0 at top bosses, +/-55.5 at pannier tubes, +/-92.0 inner dropout faces),
    Z = w (fore-aft perpendicular to arch plane, +/-40.0 across pannier tubes).
    """
    half_drop = dropout_inner_span / 2.0
    sy_end = half_drop / 92.0

    def _sy(u_val: float) -> float:
        if abs(dropout_inner_span - 184.0) < 1e-6:
            return 1.0
        t = min(1.0, max(0.0, (-u_val - 20.0) / 360.0))
        return 1.0 + (sy_end - 1.0) * t

    # 1a. Smooth 5-section Crown Arch spanning Y = -45.5 -> 0 -> +45.5 (u = -38 -> -1.1 -> -38)
    # Tangent at (u=-38.0, y=45.5) matches exact upper slope of leg (-2.25, +1.0)
    crown_half = [
        # (u, y, du, dy, radial_thick, chord_w)
        (-1.1,  0.0,   0.0,   1.0,  25.0, 34.0),
        (-10.5, 24.0, -0.82,  1.0,  20.0, 36.0),
        (-38.0, 45.5 * _sy(-38.0), -2.05, 1.0, 16.8, 37.8),
    ]
    crown_pts = [
        (u, -y, -du, dy, th, ch) for u, y, du, dy, th, ch in reversed(crown_half[1:])
    ] + crown_half
    crown_faces = [_aero_section_face(_make_arch_plane(u, y, du, dy), th, ch) for u, y, du, dy, th, ch in crown_pts]
    crown_arch = bd.loft(crown_faces, ruled=False)

    # 1b. Single-span 4-section cubic Bezier Leg (+Y side), overlapping crown from u=-28 to -38
    # Only 4 evenly spaced sections => pure cubic span, 0 interior knots, 0 Runge overshoot!
    leg_stations = [
        # (u, y_base, du, dy, radial_thick, chord_w)
        (-28.0,  39.8,  -1.80, 1.0,  17.6, 37.4),
        (-145.0, 72.6,  -5.80, 1.0,  13.5, 33.0),
        (-262.0, 87.2,  -9.50, 1.0,  11.8, 26.2),
        (-380.0, 97.25, -13.5, 1.0,  10.5, 19.0),
    ]
    leg_faces_pos = [
        _aero_section_face(_make_arch_plane(u, y * _sy(u), du, dy), th, ch)
        for u, y, du, dy, th, ch in leg_stations
    ]
    leg_pos = bd.loft(leg_faces_pos, ruled=False)

    # 2. Bottom Direct-Mount Dropout Foot (+Y side) blending from u = -374 to -415.6 mm
    foot_thick = spec.DROPOUT_FOOT_THICK     # 10.5 mm (Y = +92.0 to +102.5 mm)
    foot_chord = spec.DROPOUT_FOOT_CHORD     # 18.0 mm
    u_foot_blend_top = -374.0
    u_foot_neck = -384.0
    u_hole_low = spec.DROPOUT_LOWER_HOLE_U   # -406.6 mm (418.0 mm from crown top +11.4 mm)
    u_hole_high = spec.DROPOUT_UPPER_HOLE_U  # -391.6 mm
    r_tip = spec.DROPOUT_TIP_RADIUS          # 9.0 mm

    pl_b0 = bd.Plane(origin=(u_foot_blend_top, (96.8 * _sy(u_foot_blend_top)), 0.0), x_dir=(0, 1, 0), z_dir=(-1, 0, 0))
    pl_b1 = bd.Plane(origin=(u_foot_neck, half_drop + foot_thick / 2.0, 0.0), x_dir=(0, 1, 0), z_dir=(-1, 0, 0))
    foot_collar = bd.loft(
        [_aero_section_face(pl_b0, 10.6, 19.3), _aero_section_face(pl_b1, foot_thick, foot_chord)],
        ruled=True,
    )
    rect_len = u_foot_neck - u_hole_low
    foot_box = bd.Pos(
        (u_foot_neck + u_hole_low) / 2.0,
        half_drop + foot_thick / 2.0,
        0.0,
    ) * bd.Box(rect_len, foot_thick, foot_chord)
    foot_tip = (
        bd.Pos(u_hole_low, half_drop + foot_thick / 2.0, 0.0)
        * bd.Rot(90.0, 0.0, 0.0)
        * bd.Cylinder(radius=r_tip, height=foot_thick)
    )
    side_pos = leg_pos + foot_collar + foot_box + foot_tip

    # 3. Pannier features (+Y side): Ø16x80 hollow cross-tube + lower leg protective bumper sleeve
    if with_pannier_mounts:
        y_pan = (spec.PANNIER_SPAN / 2.0) * _sy(spec.PANNIER_U)  # exact 55.5 mm at 184 mm dropout
        r_end = pannier_tube_dia / 2.0
        r_slv = max(r_end + 2.0, spec.PANNIER_SLEEVE_DIA / 2.0)
        half_len = spec.PANNIER_LEN / 2.0          # 40.0 mm
        half_slv = spec.PANNIER_SLEEVE_LEN / 2.0   # 23.0 mm
        step_dz = r_slv - r_end                    # 2.3 mm (45-deg step)
        chamf_end = 0.8
        bore_rad = min(spec.PANNIER_BORE_DIA / 2.0, r_end - 2.5)
        chamf_bore = 0.5

        pts_tube = [
            (bore_rad + chamf_bore, -half_len),
            (r_end - chamf_end, -half_len),
            (r_end, -half_len + chamf_end),
            (r_end, -half_slv - step_dz),
            (r_slv, -half_slv),
            (r_slv, half_slv),
            (r_end, half_slv + step_dz),
            (r_end, half_len - chamf_end),
            (r_end - chamf_end, half_len),
            (bore_rad + chamf_bore, half_len),
            (bore_rad, half_len - chamf_bore),
            (bore_rad, -half_len + chamf_bore),
        ]
        tube_face = bd.make_face(bd.Plane.XZ * bd.Polyline(pts_tube, close=True))
        boss_hollow = bd.Pos(spec.PANNIER_U, y_pan, 0.0) * bd.revolve(tube_face, bd.Axis.Z)
        side_pos = side_pos + boss_hollow

        # Lower leg protective bumper sleeve (u = -228 to -288 mm) lofted with ruled=True
        bumper_rows = [
            (-228.0, 83.7, -8.5, 1.0, 12.2 - 0.8, 28.2 - 0.8),
            (-235.0, 84.5, -8.8, 1.0, 12.1 + 2.0 * spec.BUMPER_OFFSET, 27.8 + 2.0 * spec.BUMPER_OFFSET),
            (-281.0, 89.1, -10.2, 1.0, 11.5 + 2.0 * spec.BUMPER_OFFSET, 25.1 + 2.0 * spec.BUMPER_OFFSET),
            (-288.0, 89.8, -10.5, 1.0, 11.4 - 0.8, 24.7 - 0.8),
        ]
        bumper_faces = [
            _aero_section_face(_make_arch_plane(ub, yb * _sy(ub), dub, dyb), tb, cb)
            for ub, yb, dub, dyb, tb, cb in bumper_rows
        ]
        side_pos = side_pos + bd.loft(bumper_faces, ruled=True)

    arch_raw = crown_arch + side_pos + bd.mirror(side_pos, about=bd.Plane.XZ)

    # 4. Concentric revolved circular pivot-seat relief around Axis.Y at (u = 0, w = 0)
    #    Clears the 16 mm x 22 mm Top Stay rear lug (corner radius ~13.6 mm) with a smooth
    #    conical pocket (R = 14.8 mm at |Y| = 33.8 mm, 45-deg flare outward) so there is
    #    no boxy step across the leg shoulder, matching the molded OEM pivot recess!
    r_seat_in = 24.5
    r_seat_out = 28.0
    y_seat = 34.2
    seat_pts = [
        (0.0, y_seat),
        (r_seat_in, y_seat),
        (r_seat_out, y_seat + (r_seat_out - r_seat_in)),
        (r_seat_out, 55.0),
        (0.0, 55.0),
    ]
    seat_cut_pos = bd.revolve(bd.make_face(bd.Plane.XY * bd.Polyline(seat_pts, close=True)), bd.Axis.Y)
    arch_relieved = arch_raw - seat_cut_pos - bd.mirror(seat_cut_pos, about=bd.Plane.XZ)

    # Fuse the horizontal 74.0 mm (Y = +/-37.0 mm) stepped top pivot bosses onto the relieved crown
    half_boss = spec.ARCH_BOSS_SPAN / 2.0  # 37.0 mm
    r_boss_outer = 7.6                     # Ø15.2 mm mating cylinder
    r_boss_root = 9.4                      # Ø18.8 mm root shoulder at |Y| <= 34.2 mm
    y_step = 34.2
    step_dy = r_boss_root - r_boss_outer   # 1.8 mm 45-deg shoulder step (ends at |Y| = 35.6 < 37.0)
    c_tip = 0.6

    boss_pts = [
        (0.0, -half_boss),
        (r_boss_outer - c_tip, -half_boss),
        (r_boss_outer, -half_boss + c_tip),
        (r_boss_outer, -y_step - step_dy),
        (r_boss_root, -y_step),
        (r_boss_root, y_step),
        (r_boss_outer, y_step + step_dy),
        (r_boss_outer, half_boss - c_tip),
        (r_boss_outer - c_tip, half_boss),
        (0.0, half_boss),
    ]
    boss_prof = bd.make_face(bd.Plane.XY * bd.Polyline(boss_pts, close=True))
    pivot_bar = bd.revolve(boss_prof, bd.Axis.Y)
    arch = arch_relieved + pivot_bar

    # 5. Cut inner dropout trim, outer dropout counterbore slots & M5 holes, and top M5 heatset bores
    arch = arch - (bd.Pos(-402.0, 0.0, 0.0) * bd.Box(38.0, dropout_inner_span, 30.0))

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

    return arch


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
