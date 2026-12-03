"""Active Standard Smooth Replaceable Lower Feet — Yane-Okkake Chevron V-Saddle Scarf Joint
(`carbon_arch_asa_optb_feet.py`).

Cut directly from the EXACT same shared continuous C2 master arch solid (`build_smooth_optb_master_u_arch`)
for BOTH Left (`sign_y = +1.0`) and Right (`sign_y = -1.0`) legs — zero mirrored B-spline UV inversions,
zero raised bumper, zero retention collars, zero step bulge:
- Mating V-keel forward-tapered scarf (`s = 0.0 .. 44.48 mm`, `u = -180.0 .. -224.0 mm`, retaining `~76%`
  of full leg height at the lower root) with continuous `0.6*|t|` self-centering V-keel.
- Deep-root M5 x 5.8 mm (`Ø6.4 mm` bore, `Ø7.5 mm` flattened V-keel entrance relief) heatset insert pocket
  at `s = 32.5 mm` (`~21 mm` solid ASA root!) + `+Z` tangent crown bolt pad & `Ø5.4 mm` clearance hole at
  `s = 12.0 mm` (`M5 x 25 mm` bolt).
- Printable `@model` feet are flipped `180 deg` around X so the V-keel faces `+Z` upward (zero joint
  overhangs on the print bed!). Standard (`0 mm`) feet measure `~235.6 mm` (fits `256 x 256 mm` bed straight).
- Continuous smooth transition directly into the sculpted `13.4 x 22.6 mm` (`R2.6 mm` filleted) dropout shoe.
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo
from OCP.ShapeFix import ShapeFix_Shape

import rack_spec as spec
from carbon_arch_asa_modular_feet import (
    FOOT_DROPOUT_SPAN,
    FOOT_LENGTH_OFFSET,
    FOOT_M5_DIA,
)
from carbon_arch_asa_optb import (
    OPTB_BOLT_S1,
    OPTB_BOLT_S2,
    OPTB_CHEVRON_CLEARANCE,
    OPTB_CHEVRON_JAW_RELIEF,
    SMOOTH_SHOE_CHORD,
    SMOOTH_SHOE_R,
    SMOOTH_SHOE_THICK,
    SMOOTH_U_SHOE_FLAT,
    build_smooth_optb_master_u_arch,
    chevron_crown_pad_z,
    chevron_z_split,
    get_chevron_plane,
    get_smooth_optb_spine_and_lap_plane,
    make_chevron_crown_pad,
    make_chevron_insert_cutter,
    make_chevron_v_cutter,
)

OPTB_FOOT_INSERT_DIA = model.param("optb_foot_insert_bore_dia", 6.4, min=5.8, max=7.6, unit="mm")
OPTB_SHORT_INSERT_DEPTH = 5.8   # Fits M5 x 5.8 mm (Ruthex / CNC Kitchen) short heatset inserts


@memo
def build_optb_foot_in_frame(
    sign_y: float = 1.0,
    foot_length_offset_mm: float = 0.0,
    insert_bore_dia: float = 6.4,
    insert_bore_depth: float = OPTB_SHORT_INSERT_DEPTH,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
    chevron_clearance_mm: float = 0.15,
) -> bd.Part:
    """Build Active Standard Smooth Left (`sign_y=+1`) or Right (`sign_y=-1`) Lower Foot in
    arch-plane coordinates (`Z = 0` mid-plane, V-keel facing `-Z` downward to seat into Upper Arch)
    without mirroring B-spline surfaces.
    """
    pl_lap_pos, lap_len, _, pts_half, _, _ = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)
    if sign_y >= 0.0:
        pl_lap = pl_lap_pos
        half_plane = bd.Plane(origin=(0.0, 0.0, 0.0), z_dir=(0.0, 1.0, 0.0))
    else:
        pl_lap = bd.Plane(
            origin=(pl_lap_pos.origin.X, -pl_lap_pos.origin.Y, 0.0),
            x_dir=(pl_lap_pos.x_dir.X, -pl_lap_pos.x_dir.Y, 0.0),
            z_dir=(pl_lap_pos.z_dir.X, -pl_lap_pos.z_dir.Y, 0.0),
        )
        half_plane = bd.Plane(origin=(0.0, 0.0, 0.0), z_dir=(0.0, -1.0, 0.0))

    half_drop = dropout_inner_span / 2.0
    ym_shoe = sign_y * (half_drop + SMOOTH_SHOE_THICK / 2.0)  # +/-98.70 mm -> exact |Y_inner| = 92.00 mm
    half_j = lap_len / 2.0
    hc = chevron_clearance_mm / 2.0

    u_hole_low = spec.DROPOUT_LOWER_HOLE_U - foot_length_offset_mm
    u_hole_high = spec.DROPOUT_UPPER_HOLE_U - foot_length_offset_mm

    # 1. Slice directly from the shared C2 master U-arch solid (`+Y` or `-Y` directly, no mirror!)
    master_side = bd.split(
        build_smooth_optb_master_u_arch(dropout_inner_span),
        bisect_by=half_plane,
        keep=bd.Keep.TOP,
    )
    smooth_leg = bd.split(master_side, bisect_by=pl_lap, keep=bd.Keep.TOP)

    # 2. Identical sculpted `13.4 x 22.6 mm` (`R2.6 mm`) dropout shoe + 180-deg toroidal nose
    pl_shoe_top = bd.Plane(
        origin=(SMOOTH_U_SHOE_FLAT, ym_shoe, 0.0),
        x_dir=(0.0, 1.0, 0.0),
        z_dir=(-1.0, 0.0, 0.0),
    )
    f_shoe_top = (pl_shoe_top * bd.RectangleRounded(SMOOTH_SHOE_THICK, SMOOTH_SHOE_CHORD, radius=SMOOTH_SHOE_R)).faces()[0]
    shoe_len = SMOOTH_U_SHOE_FLAT - u_hole_low
    shoe_rect = bd.extrude(f_shoe_top, amount=shoe_len)
    f_shoe_low = f_shoe_top.moved(bd.Location((-shoe_len, 0.0, 0.0)))
    f_shoe_low_half = bd.split(f_shoe_low, bisect_by=bd.Plane.XY, keep=bd.Keep.TOP)
    shoe_tip = bd.revolve(
        f_shoe_low_half,
        axis=bd.Axis((u_hole_low, 0.0, 0.0), (0.0, -1.0, 0.0)),
        revolution_arc=180.0,
    )

    foot = smooth_leg + shoe_rect + shoe_tip

    # 3. Add +Z crown washer pad at Bolt 1 (`s = 12.0 mm`) & cut Chevron V-keel (`upper=False` keeps `z >= z_split + hc`)
    pl_chev = get_chevron_plane(pl_lap, lap_len)
    x_b1 = OPTB_BOLT_S1 - half_j
    x_b2 = OPTB_BOLT_S2 - half_j
    z_pad_b1 = chevron_crown_pad_z(pl_lap_pos, pts_half, OPTB_BOLT_S1)
    z_b_b1 = chevron_z_split(x_b1, 0.0, half_j) + hc
    z_b_b2 = chevron_z_split(x_b2, 0.0, half_j) + hc

    pad_b1 = pl_chev * make_chevron_crown_pad(x_b1, z_pad_b1, top=True)
    v_cut_lower = pl_chev * make_chevron_v_cutter(
        x_start=-half_j - 10.0,
        x_end=half_j + OPTB_CHEVRON_JAW_RELIEF,
        half_j=half_j,
        z_shift=+hc,
        upper=False,
    )
    foot = (foot + pad_b1) - v_cut_lower

    # 4. Cut Bolt 1 Ø5.4 mm clearance hole (`+Z` pad -> V-keel) & Insert 2 pocket (`-Z` V-keel -> +Z root)
    r_m5 = m5_clearance_dia / 2.0
    b1_hole = pl_chev * (
        bd.Pos(x_b1, 0.0, z_b_b1 - 4.5)
        * bd.Cylinder(
            r_m5,
            (z_pad_b1 - z_b_b1) + 5.5,
            align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
        )
    )
    ins2_cut = pl_chev * make_chevron_insert_cutter(
        x_pos=x_b2,
        z_split_val=z_b_b2,
        inward_sign_z=+1.0,
        insert_bore_dia=insert_bore_dia,
        m5_clearance_dia=m5_clearance_dia,
        hole_depth=max(9.8, insert_bore_depth + 4.0),
        tail_depth=3.5,
        relief_start_offset=-3.5,
        relief_total_h=6.2,  # Flattens V-keel ridge to `z_b_b2 + 2.7 mm` for 360-deg insert wall
    )
    foot = foot - b1_hole - ins2_cut

    # 5. Cut 2x Ø5.4 mm M5 Direct-Mount Dropout Clearance Holes
    for uh in (u_hole_low, u_hole_high):
        foot = foot - (
            bd.Pos(uh, ym_shoe, 0.0)
            * bd.Rot(90.0, 0.0, 0.0)
            * bd.Cylinder(radius=r_m5, height=SMOOTH_SHOE_THICK + 8.0)
        )

    fixer = ShapeFix_Shape(foot.wrapped)
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


def build_optb_foot_pos_y_in_frame(
    foot_length_offset_mm: float = 0.0,
    insert_bore_dia: float = 6.4,
    insert_bore_depth: float = OPTB_SHORT_INSERT_DEPTH,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
    chevron_clearance_mm: float = 0.15,
) -> bd.Part:
    return build_optb_foot_in_frame(
        sign_y=1.0,
        foot_length_offset_mm=foot_length_offset_mm,
        insert_bore_dia=insert_bore_dia,
        insert_bore_depth=insert_bore_depth,
        m5_clearance_dia=m5_clearance_dia,
        dropout_inner_span=dropout_inner_span,
        chevron_clearance_mm=chevron_clearance_mm,
    )


def _make_printable_optb_foot(offset_mm: float, sign_y: float, label: str) -> bd.Part:
    raw = build_optb_foot_in_frame(
        sign_y=sign_y,
        foot_length_offset_mm=offset_mm,
        insert_bore_dia=float(OPTB_FOOT_INSERT_DIA),
        insert_bore_depth=OPTB_SHORT_INSERT_DEPTH,
        m5_clearance_dia=float(FOOT_M5_DIA),
        dropout_inner_span=float(FOOT_DROPOUT_SPAN),
        chevron_clearance_mm=float(OPTB_CHEVRON_CLEARANCE),
    )
    # Flip 180 deg around X so the Chevron V-keel points +Z upward (zero joint overhangs on print bed!)
    flipped = bd.Rot(180.0, 0.0, 0.0) * raw
    bb0 = flipped.bounding_box()
    body = bd.Pos(-bb0.center().X, -bb0.center().Y, -bb0.min.Z) * flipped
    assert len(body.solids()) == 1
    body.label = label
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#2C3E50"
    return body


@model
def carbon_arch_asa_optb_foot_left():
    """Smooth Standard (0 mm -> 418 mm arch) Left (+Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~235.6 mm long, fits 256 x 256 mm bed straight).
    """
    return _make_printable_optb_foot(float(FOOT_LENGTH_OFFSET), 1.0, "carbon_arch_asa_optb_foot_left")


@model
def carbon_arch_asa_optb_foot_right():
    """Smooth Standard (0 mm -> 418 mm arch) Right (-Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~235.6 mm long, fits 256 x 256 mm bed straight).
    """
    return _make_printable_optb_foot(float(FOOT_LENGTH_OFFSET), -1.0, "carbon_arch_asa_optb_foot_right")


@model
def carbon_arch_asa_optb_foot_left_tall_p20():
    """Smooth Tall (+20 mm -> 438 mm arch) Left (+Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~255.6 mm long, fits 256 x 256 mm bed diagonally).
    """
    return _make_printable_optb_foot(20.0, 1.0, "carbon_arch_asa_optb_foot_left_tall_p20")


@model
def carbon_arch_asa_optb_foot_right_tall_p20():
    """Smooth Tall (+20 mm -> 438 mm arch) Right (-Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~258.9 mm long, fits 256 x 256 mm bed diagonally).
    """
    return _make_printable_optb_foot(20.0, -1.0, "carbon_arch_asa_optb_foot_right_tall_p20")


@model
def carbon_arch_asa_optb_foot_left_tall_p40():
    """Smooth Tall (+40 mm -> 458 mm arch) Left (+Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~278.9 mm long, fits 256 x 256 mm bed @ ~41 deg).
    """
    return _make_printable_optb_foot(40.0, 1.0, "carbon_arch_asa_optb_foot_left_tall_p40")


@model
def carbon_arch_asa_optb_foot_right_tall_p40():
    """Smooth Tall (+40 mm -> 458 mm arch) Right (-Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~278.9 mm long, fits 256 x 256 mm bed @ ~41 deg).
    """
    return _make_printable_optb_foot(40.0, -1.0, "carbon_arch_asa_optb_foot_right_tall_p40")


@model
def carbon_arch_asa_optb_foot_left_tall_p60():
    """Smooth Tall (+60 mm -> 478 mm arch) Left (+Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~298.9 mm long, fits 256 x 256 mm bed @ ~41 deg).
    """
    return _make_printable_optb_foot(60.0, 1.0, "carbon_arch_asa_optb_foot_left_tall_p60")


@model
def carbon_arch_asa_optb_foot_right_tall_p60():
    """Smooth Tall (+60 mm -> 478 mm arch) Right (-Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~298.9 mm long, fits 256 x 256 mm bed @ ~41 deg).
    """
    return _make_printable_optb_foot(60.0, -1.0, "carbon_arch_asa_optb_foot_right_tall_p60")


@model
def carbon_arch_asa_optb_foot_left_tall_p80():
    """Smooth Tall (+80 mm -> 498 mm arch) Left (+Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~318.9 mm long, fits 256 x 256 mm bed @ ~41 deg).
    """
    return _make_printable_optb_foot(80.0, 1.0, "carbon_arch_asa_optb_foot_left_tall_p80")


@model
def carbon_arch_asa_optb_foot_right_tall_p80():
    """Smooth Tall (+80 mm -> 498 mm arch) Right (-Y) Replaceable Lower Foot (Chevron V-Keel Scarf,
    printed flipped 180 deg so V-keel faces +Z upward; ~318.9 mm long, fits 256 x 256 mm bed @ ~41 deg).
    """
    return _make_printable_optb_foot(80.0, -1.0, "carbon_arch_asa_optb_foot_right_tall_p80")


if __name__ == "__main__":
    carbon_arch_asa_optb_foot_left()
    carbon_arch_asa_optb_foot_right()
    carbon_arch_asa_optb_foot_left_tall_p20()
    carbon_arch_asa_optb_foot_right_tall_p20()
    carbon_arch_asa_optb_foot_left_tall_p40()
    carbon_arch_asa_optb_foot_right_tall_p40()
    carbon_arch_asa_optb_foot_left_tall_p60()
    carbon_arch_asa_optb_foot_right_tall_p60()
    carbon_arch_asa_optb_foot_left_tall_p80()
    carbon_arch_asa_optb_foot_right_tall_p80()
