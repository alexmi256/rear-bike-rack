"""Modular Replaceable Lower Feet (`carbon_arch_asa_modular_feet.py`) — Recessed for Snap-On
`95A TPU` Bumper Sleeve (`U_SPLIT = -225.0 mm`, authentic OEM bumper height!).

Features:
- Recessed ASA Structural Cuff Belt (`s = 0 .. +44.0 mm`) bounded below by a `+1.1 mm` rounded
  retention collar (`s = +45.8 .. +48.0 mm`) that locks the removable `95A TPU` bumper sleeve
  directly over the seam and completely hides + traps both M5 cross-bolts!
- `40.8 mm`-deep Female Gothic-Stadium Socket (`0.20 mm`/side slip clearance, `0 mm^3` internal
  print supports) + `2x M5 x 22-25 mm` double-shear bolts threading into captive-shoulder
  `Ø6.4 x 7.8 mm` M5 brass heatset insert bores (`1.4 mm` solid internal stop wall!).
- Parameterized by `foot_length_offset_mm` (`-20 mm` Short, `0 mm` Standard, `+20 mm` Tall).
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
    BELT_X_IN,
    BELT_X_OUT,
    BOLT_S1,
    BOLT_S2,
    LIP_DELTA,
    SOCKET_DEPTH,
    _gothic_stadium_face,
    belt_section_face,
    get_split_plane_pos_y,
    plane_at_s,
)
from carbon_arch_asa_strong import (
    STRONG_FOOT_CHORD,
    STRONG_FOOT_THICK,
    STRONG_TIP_RADIUS,
    _aero_section_face,
)

FOOT_LENGTH_OFFSET = model.param("foot_length_offset_mm", 0.0, min=-35.0, max=45.0, unit="mm")
FOOT_SLIP_CLEARANCE = model.param("foot_slip_clearance_mm", 0.20, min=0.05, max=0.40, unit="mm")
FOOT_INSERT_DIA = model.param("foot_insert_bore_dia", 6.4, min=5.8, max=7.5, unit="mm")
FOOT_INSERT_DEPTH = model.param("foot_insert_bore_depth", 7.8, min=6.5, max=8.5, unit="mm")
FOOT_M5_DIA = model.param("foot_m5_clearance_dia", 5.4, min=5.0, max=6.2, unit="mm")
FOOT_DROPOUT_SPAN = model.param("foot_dropout_inner_span", 184.0, min=160.0, max=210.0, unit="mm")


@memo
def build_modular_foot_pos_y_in_frame(
    foot_length_offset_mm: float = 0.0,
    slip_clearance_mm: float = 0.20,
    insert_bore_dia: float = 6.4,
    insert_bore_depth: float = 7.8,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
) -> bd.Part:
    """Build the +Y (Left) Replaceable Lower Foot in arch-plane coordinates (`Z = 0` mid-plane)."""
    pl_split, _, _ = get_split_plane_pos_y(dropout_inner_span)
    half_drop = dropout_inner_span / 2.0
    foot_thick = STRONG_FOOT_THICK   # 13.0 mm
    foot_chord = STRONG_FOOT_CHORD   # 22.0 mm
    r_tip = STRONG_TIP_RADIUS        # 11.0 mm

    u_neck = -384.0 - foot_length_offset_mm
    u_foot_join = -382.0 - foot_length_offset_mm
    u_hole_low = spec.DROPOUT_LOWER_HOLE_U - foot_length_offset_mm
    u_hole_high = spec.DROPOUT_UPPER_HOLE_U - foot_length_offset_mm

    # 1. Recessed ASA Cuff Belt (`s = 0..44.0`) + Lower Retention Collar (`s = 45.8..48.0`)
    cuff_solid = (
        bd.loft([belt_section_face(plane_at_s(pl_split, 0.0), 0.0), belt_section_face(plane_at_s(pl_split, 44.0), 0.0)], ruled=True)
        + bd.loft([belt_section_face(plane_at_s(pl_split, 44.0), 0.0), belt_section_face(plane_at_s(pl_split, 45.8), LIP_DELTA)], ruled=True)
        + bd.loft([belt_section_face(plane_at_s(pl_split, 45.8), LIP_DELTA), belt_section_face(plane_at_s(pl_split, 48.0), LIP_DELTA)], ruled=True)
    )

    # 2. Smooth C1/C2 lower leg starting buried inside solid cuff (`s = 43.0 mm`, 2.2 mm below the
    #    40.8 mm socket floor!) down to `u_neck` (`-384 - offset`), with matching-topology collar taper
    pl_leg_start = plane_at_s(pl_split, 43.0)
    pl_cuff_end = plane_at_s(pl_split, 48.0)
    p_start = pl_leg_start.origin
    t_start = pl_leg_start.z_dir
    y_end = half_drop + foot_thick / 2.0
    p_end = bd.Vector(u_neck, y_end, 0.0)
    t_end = bd.Vector(-1.0, 0.0, 0.0)

    p_mid = bd.Vector(
        0.52 * p_start.X + 0.48 * p_end.X,
        p_start.Y + 0.60 * (p_end.Y - p_start.Y),
        0.0,
    )
    leg_spine = bd.Spline([p_start, p_mid, p_end], tangents=[t_start, t_end])

    pl_taper_end = bd.Plane(
        origin=leg_spine.position_at(0.18),
        x_dir=(leg_spine.tangent_at(0.18).Y, -leg_spine.tangent_at(0.18).X, 0.0),
        z_dir=leg_spine.tangent_at(0.18),
    )
    cuff_taper = bd.loft(
        [
            belt_section_face(pl_cuff_end, LIP_DELTA),
            _gothic_stadium_face(pl_taper_end, -5.0, 5.0, 7.2, 11.4, apex_half_w=2.1, corner_r=3.0),
        ],
        ruled=True,
    )

    n_leg = 11
    leg_faces = []
    for i in range(n_leg):
        frac = i / (n_leg - 1)
        pos = leg_spine.position_at(frac)
        tan = leg_spine.tangent_at(frac)
        mag = math.hypot(tan.X, tan.Y)
        tx, ty = tan.X / mag, tan.Y / mag
        pl = bd.Plane(origin=(pos.X, pos.Y, 0.0), x_dir=(ty, -tx, 0.0), z_dir=(tx, ty, 0.0))
        th_i = 13.5 + frac * ((foot_thick - 1.0) - 13.5)
        ch_i = 26.8 + frac * ((foot_chord - 1.0) - 26.8)
        leg_faces.append(_aero_section_face(pl, th_i, ch_i))

    lower_leg = bd.loft(leg_faces, ruled=False)

    # 3. Solid 13.0 x 22.6 mm Direct-Mount Dropout Shoe (`184.0 mm` inner spacing; cleanly envelopes
    #    the 12.0 x 21.0 mm tucked lower_leg end with zero Y-coincident grazing slivers!)
    u_foot_join = -380.0 - foot_length_offset_mm
    shoe_chord = foot_chord + 0.6
    r_shoe = shoe_chord / 2.0
    rect_len = u_foot_join - u_hole_low
    foot_box = bd.Pos(
        (u_foot_join + u_hole_low) / 2.0,
        half_drop + foot_thick / 2.0,
        0.0,
    ) * bd.Box(rect_len, foot_thick, shoe_chord)
    foot_tip = (
        bd.Pos(u_hole_low, half_drop + foot_thick / 2.0, 0.0)
        * bd.Rot(90.0, 0.0, 0.0)
        * bd.Cylinder(radius=r_shoe, height=foot_thick)
    )

    foot = cuff_solid + cuff_taper + lower_leg + foot_box + foot_tip
    foot = foot - (
        bd.Pos(u_hole_low + 2.6, 0.0, 0.0)
        * bd.Box(rect_len + 2.0 * r_tip + 10.0, dropout_inner_span, 34.0)
    )

    # 4. Subtract 40.8 mm Female Gothic-Stadium Socket (`12.4 x 24.8 mm` pure prismatic extrusion —
    #    100% analytical planes & cylinders; male tenon's 1.6 mm tip taper provides self-guiding entry!)
    c = slip_clearance_mm
    sock_face = _gothic_stadium_face(
        plane_at_s(pl_split, -1.0),
        -6.0 - c,
        6.0 + c,
        6.8 + c,
        12.2 + c,
        apex_half_w=1.3,
        corner_r=1.8,
    )
    sock_body = bd.extrude(sock_face, amount=SOCKET_DEPTH + 1.0)
    foot = foot - sock_body

    # 5. Cut 2x Double-Shear Captive-Shoulder M5 Cross-Bolt + Heatset Insert Bores (housed 100%
    #    flush inside the Recessed Belt so the 95A TPU sleeve slides cleanly over both bolt heads!)
    r_m5 = m5_clearance_dia / 2.0
    r_ins = insert_bore_dia / 2.0
    r_spot = 4.8                     # Ø9.6 mm recessed screw-head pocket (`2.8 mm` deep so low-profile/button head sits flush!)
    x_in_face = BELT_X_IN            # -15.4 mm
    x_spot_floor = BELT_X_OUT - 2.6  # +7.2 mm (leaves 7.2 - 6.2 = 1.0.. wait: keep 2.2 mm clamping web -> +9.8 - 1.6 = +8.2 mm!)
    x_spot_floor = BELT_X_OUT - 1.6  # +8.2 mm (`2.0 mm` solid clamping web; M5 button-head is 2.7 mm tall -> 1.1 mm proud into soft TPU or flush!)
    x_ins_end = min(-6.0 - c - 1.4, x_in_face + insert_bore_depth)  # >= 1.4 mm solid captive stop wall!

    bolt_pts = [
        (0.0, x_in_face - 2.0),
        (r_ins + 0.6, x_in_face - 2.0),
        (r_ins + 0.6, x_in_face),
        (r_ins, x_in_face + 0.6),
        (r_ins, x_ins_end),
        (r_m5, x_ins_end + max(0.35, r_ins - r_m5)),
        (r_m5, x_spot_floor),
        (r_spot, x_spot_floor),
        (r_spot, BELT_X_OUT + 2.5),
        (0.0, BELT_X_OUT + 2.5),
    ]
    bolt_cutter_local = bd.revolve(bd.make_face(bd.Plane.XZ * bd.Polyline(bolt_pts, close=True)), bd.Axis.Z)

    for s_bolt in (BOLT_S1, BOLT_S2):
        pt_b = pl_split.origin + pl_split.z_dir * s_bolt
        pl_bolt = bd.Plane(origin=pt_b, z_dir=pl_split.x_dir)
        foot = foot - (pl_bolt * bolt_cutter_local)

    # 6. Cut 2x Ø5.4 mm M5 Direct-Mount Dropout Clearance Holes
    for uh in (u_hole_low, u_hole_high):
        foot = foot - (
            bd.Pos(uh, half_drop + foot_thick / 2.0, 0.0)
            * bd.Rot(90.0, 0.0, 0.0)
            * bd.Cylinder(radius=r_m5, height=foot_thick + 8.0)
        )

    # Bisect along Z=0 fore-aft symmetry plane so every B-spline patch < 90 deg for Netgen FEA
    z_pos = bd.split(foot, bisect_by=bd.Plane.XY, keep=bd.Keep.TOP)
    z_neg = bd.split(foot, bisect_by=bd.Plane.XY, keep=bd.Keep.BOTTOM)
    fuser = BRepAlgoAPI_Fuse(z_pos.wrapped, z_neg.wrapped)
    fuser.Build()
    fixer = ShapeFix_Shape(fuser.Shape())
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


def _make_printable_foot(offset_mm: float, mirror_y: bool, label: str) -> bd.Part:
    raw = build_modular_foot_pos_y_in_frame(
        foot_length_offset_mm=offset_mm,
        slip_clearance_mm=FOOT_SLIP_CLEARANCE,
        insert_bore_dia=FOOT_INSERT_DIA,
        insert_bore_depth=FOOT_INSERT_DEPTH,
        m5_clearance_dia=FOOT_M5_DIA,
        dropout_inner_span=FOOT_DROPOUT_SPAN,
    )
    if mirror_y:
        raw = bd.mirror(raw, about=bd.Plane.XZ)
        fixer = ShapeFix_Shape(raw.wrapped)
        fixer.Perform()
        raw = bd.Part(fixer.Shape()).solids()[0]

    bb0 = raw.bounding_box()
    body = bd.Pos(-bb0.center().X, -bb0.center().Y, -bb0.min.Z) * raw
    assert len(body.solids()) == 1, f"Expected 1 solid, got {len(body.solids())}"
    body.label = label
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#2C3E50"
    return body


@model
def carbon_arch_asa_modular_foot_left():
    """Standard (0 mm -> 418 mm arch) Printable Left (+Y) Replaceable Lower Foot."""
    return _make_printable_foot(FOOT_LENGTH_OFFSET, False, "carbon_arch_asa_modular_foot_left")


@model
def carbon_arch_asa_modular_foot_right():
    """Standard (0 mm -> 418 mm arch) Printable Right (-Y) Replaceable Lower Foot."""
    return _make_printable_foot(FOOT_LENGTH_OFFSET, True, "carbon_arch_asa_modular_foot_right")


@model
def carbon_arch_asa_modular_foot_left_short():
    """Short (-20 mm -> 398 mm arch) Printable Left (+Y) Lower Foot for 650b / compact frames."""
    return _make_printable_foot(-20.0, False, "carbon_arch_asa_modular_foot_left_short")


@model
def carbon_arch_asa_modular_foot_right_short():
    """Short (-20 mm -> 398 mm arch) Printable Right (-Y) Lower Foot for 650b / compact frames."""
    return _make_printable_foot(-20.0, True, "carbon_arch_asa_modular_foot_right_short")


@model
def carbon_arch_asa_modular_foot_left_tall():
    """Tall (+20 mm -> 438 mm arch) Printable Left (+Y) Lower Foot for 29er / MTB frames."""
    return _make_printable_foot(20.0, False, "carbon_arch_asa_modular_foot_left_tall")


@model
def carbon_arch_asa_modular_foot_right_tall():
    """Tall (+20 mm -> 438 mm arch) Printable Right (-Y) Lower Foot for 29er / MTB frames."""
    return _make_printable_foot(20.0, True, "carbon_arch_asa_modular_foot_right_tall")


if __name__ == "__main__":
    carbon_arch_asa_modular_foot_left()
    carbon_arch_asa_modular_foot_right()
