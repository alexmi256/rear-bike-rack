"""Option B Variant — Smooth Zero-Bulge Replaceable Lower Feet with Interlocking Dual-V-Key Stepped Half-Lap
(`carbon_arch_asa_optb_feet.py`).

Cut directly from the EXACT same shared continuous C2 master arch solid (`build_smooth_optb_master_u_arch`)
for BOTH Left (`sign_y = +1.0`) and Right (`sign_y = -1.0`) legs — zero mirrored B-spline UV inversions,
zero raised bumper, zero retention collars, zero step bulge:
- Inner ~7.05 mm half (`x_local = -6.75 .. +0.30 mm`, `s = 0.0 .. 44.3 mm`) with twin protruding
  self-supporting `45-deg` longitudinal V-keys at `Z = +/-6.8 mm` (`x_peak = +1.70 mm`).
- Captive-Shoulder M5 Short Brass Heatset Insert Bores (`2x Ø7.4 x 5.7 mm` for `Ø8.0 mm` OD
  opposing-helical short inserts, entering from the inner face and stopping at `x = -1.15 mm`
  behind a `1.45 mm` solid ASA captive internal stop wall with a `0.25 mm` stepped shoulder).
- Continuous smooth transition directly into the exact same sculpted `13.4 x 22.6 mm` (`R2.6 mm`
  filleted) dropout shoe as Option A so CalculiX FEA isolates ONLY the joint architecture.
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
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
    OPTB_SEAM_X,
    SMOOTH_SHOE_CHORD,
    SMOOTH_SHOE_R,
    SMOOTH_SHOE_THICK,
    SMOOTH_U_SHOE_FLAT,
    build_smooth_optb_master_u_arch,
    get_smooth_optb_spine_and_lap_plane,
    lap_plane_at_s,
    optb_vkey_cutter_pts,
)

OPTB_FOOT_INSERT_DIA = model.param("optb_foot_insert_bore_dia", 7.4, min=6.2, max=8.0, unit="mm")
OPTB_SHORT_INSERT_DEPTH = 5.7   # Fits M5 x 5.7 mm / M5 x 5.8 mm (Ø8.0 mm OD) short opposing-helical inserts


@memo
def build_optb_foot_in_frame(
    sign_y: float = 1.0,
    foot_length_offset_mm: float = 0.0,
    insert_bore_dia: float = 7.4,
    insert_bore_depth: float = OPTB_SHORT_INSERT_DEPTH,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
) -> bd.Part:
    """Build Smooth Zero-Bulge Option B Left (`sign_y=+1`) or Right (`sign_y=-1`) Lower Foot in
    arch-plane coordinates (`Z = 0` mid-plane) without mirroring B-spline surfaces.
    """
    pl_lap_pos, lap_len, _, _, _, _ = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)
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

    # 3. Cut away outer lap half along `s = -4.0 .. lap_len` leaving inner ~7.05 mm lap + twin 45-deg V-keys!
    cut_face_out = bd.make_face(lap_plane_at_s(pl_lap, -4.0) * bd.Polyline(optb_vkey_cutter_pts(False), close=True))
    vkey_cut_out = bd.extrude(cut_face_out, amount=lap_len + 4.0, dir=pl_lap.z_dir)
    foot = foot - vkey_cut_out

    # 4. Cut 2x Captive-Shoulder M5 Short Brass Heatset Insert Bores (`Ø7.4 x 5.7 mm` for `Ø8.0 mm`
    #    OD opposing-helical inserts) from inner face (`x ≈ -6.85 mm`), stopping at `x = -1.15 mm`
    #    behind a `1.45 mm` solid ASA captive stop wall (`0.25 mm` step -> `1.20 mm` full land)!
    r_m5 = m5_clearance_dia / 2.0
    r_ins = insert_bore_dia / 2.0
    x_in_nom = -6.85
    x_ins_end = min(OPTB_SEAM_X - 1.45, x_in_nom + insert_bore_depth)  # -1.15 mm -> 1.45 mm stop wall!

    ins_bolt_pts = [
        (0.0, -12.0),
        (r_ins + 0.5, -12.0),
        (r_ins + 0.5, x_in_nom),
        (r_ins, x_in_nom + 0.5),
        (r_ins, x_ins_end),
        (r_m5, x_ins_end + 0.25),
        (r_m5, 2.0),
        (0.0, 2.0),
    ]
    ins_bolt_cutter = bd.revolve(bd.make_face(bd.Plane.XZ * bd.Polyline(ins_bolt_pts, close=True)), bd.Axis.Z)

    for s_bolt in (OPTB_BOLT_S1, OPTB_BOLT_S2):
        pt_b = pl_lap.origin + pl_lap.z_dir * s_bolt
        pl_bolt = bd.Plane(origin=pt_b, z_dir=pl_lap.x_dir)
        foot = foot - (pl_bolt * ins_bolt_cutter)

    # 5. Cut 2x Ø5.4 mm M5 Direct-Mount Dropout Clearance Holes
    for uh in (u_hole_low, u_hole_high):
        foot = foot - (
            bd.Pos(uh, ym_shoe, 0.0)
            * bd.Rot(90.0, 0.0, 0.0)
            * bd.Cylinder(radius=r_m5, height=SMOOTH_SHOE_THICK + 8.0)
        )

    # Bisect along Z=0 symmetry plane for clean Netgen FEA meshing
    z_pos = bd.split(foot, bisect_by=bd.Plane.XY, keep=bd.Keep.TOP)
    z_neg = bd.split(foot, bisect_by=bd.Plane.XY, keep=bd.Keep.BOTTOM)
    fuser = BRepAlgoAPI_Fuse(z_pos.wrapped, z_neg.wrapped)
    fuser.Build()
    fixer = ShapeFix_Shape(fuser.Shape())
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


def build_optb_foot_pos_y_in_frame(
    foot_length_offset_mm: float = 0.0,
    insert_bore_dia: float = 7.4,
    insert_bore_depth: float = OPTB_SHORT_INSERT_DEPTH,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
) -> bd.Part:
    return build_optb_foot_in_frame(
        sign_y=1.0,
        foot_length_offset_mm=foot_length_offset_mm,
        insert_bore_dia=insert_bore_dia,
        insert_bore_depth=insert_bore_depth,
        m5_clearance_dia=m5_clearance_dia,
        dropout_inner_span=dropout_inner_span,
    )


def _make_printable_optb_foot(offset_mm: float, sign_y: float, label: str) -> bd.Part:
    raw = build_optb_foot_in_frame(
        sign_y=sign_y,
        foot_length_offset_mm=offset_mm,
        insert_bore_dia=OPTB_FOOT_INSERT_DIA,
        insert_bore_depth=OPTB_SHORT_INSERT_DEPTH,
        m5_clearance_dia=FOOT_M5_DIA,
        dropout_inner_span=FOOT_DROPOUT_SPAN,
    )
    bb0 = raw.bounding_box()
    body = bd.Pos(-bb0.center().X, -bb0.center().Y, -bb0.min.Z) * raw
    assert len(body.solids()) == 1
    body.label = label
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#2C3E50"
    return body


@model
def carbon_arch_asa_optb_foot_left():
    """Smooth Option B Standard (0 mm -> 418 mm arch) Left (+Y) Replaceable Lower Foot."""
    return _make_printable_optb_foot(FOOT_LENGTH_OFFSET, 1.0, "carbon_arch_asa_optb_foot_left")


@model
def carbon_arch_asa_optb_foot_right():
    """Smooth Option B Standard (0 mm -> 418 mm arch) Right (-Y) Replaceable Lower Foot."""
    return _make_printable_optb_foot(FOOT_LENGTH_OFFSET, -1.0, "carbon_arch_asa_optb_foot_right")


@model
def carbon_arch_asa_optb_foot_left_tall_p20():
    """Smooth Option B Tall (+20 mm -> 438 mm arch) Left (+Y) Replaceable Lower Foot."""
    return _make_printable_optb_foot(20.0, 1.0, "carbon_arch_asa_optb_foot_left_tall_p20")


@model
def carbon_arch_asa_optb_foot_right_tall_p20():
    """Smooth Option B Tall (+20 mm -> 438 mm arch) Right (-Y) Replaceable Lower Foot."""
    return _make_printable_optb_foot(20.0, -1.0, "carbon_arch_asa_optb_foot_right_tall_p20")


if __name__ == "__main__":
    carbon_arch_asa_optb_foot_left()
    carbon_arch_asa_optb_foot_right()
    carbon_arch_asa_optb_foot_left_tall_p20()
    carbon_arch_asa_optb_foot_right_tall_p20()
