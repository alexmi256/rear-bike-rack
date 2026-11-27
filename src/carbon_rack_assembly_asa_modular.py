"""Full 6-Piece Modular Reinforced ASA + `95A TPU` Bumper Pannier Rack Assembly.

Assembles:
1. `modular_upper_arch` (ASA Strong, `276 x 194 x 80 mm` — fits `354 x 370 mm` bed flat!)
2. `modular_foot_left` (ASA Strong, Replaceable Lower Foot)
3. `modular_foot_right` (ASA Strong, Replaceable Lower Foot)
4. `tpu_bumper_left` (`95A TPU` Universal Snap-On Bumper Sleeve over Left Joint)
5. `tpu_bumper_right` (`95A TPU` Universal Snap-On Bumper Sleeve rotated onto Right Joint!)
6. `carbon_top_stay_asa_strong` (ASA Strong A-Truss Top Wishbone Stay)
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import mechanism_state
from OCP.ShapeFix import ShapeFix_Shape

import rack_spec as spec
from carbon_arch_asa_modular import (
    MOD_DROPOUT_SPAN,
    build_modular_upper_arch_in_frame,
    get_split_plane_pos_y,
    plane_at_s,
)
from carbon_arch_asa_modular_feet import FOOT_LENGTH_OFFSET, build_modular_foot_pos_y_in_frame
from carbon_arch_tpu_bumper import TPU_SLEEVE_LEN, build_tpu_bumper_sleeve
from carbon_top_stay_asa_strong import STRONG_STAY_SPAN, carbon_top_stay_asa_strong


@model
def carbon_rack_assembly_asa_modular():
    """Full 6-piece Modular ASA + Removable TPU Bumper Rack in bike-mounted coordinates."""
    upper_in_frame = build_modular_upper_arch_in_frame()
    foot_l_in_frame = build_modular_foot_pos_y_in_frame(foot_length_offset_mm=FOOT_LENGTH_OFFSET)
    foot_r_raw = bd.mirror(foot_l_in_frame, about=bd.Plane.XZ)
    fixer = ShapeFix_Shape(foot_r_raw.wrapped)
    fixer.Perform()
    foot_r_in_frame = bd.Part(fixer.Shape()).solids()[0]

    # Place the EXACT SAME universal 95A TPU sleeve onto BOTH +Y and -Y joints using pure rigid motion!
    # Sleeve local `z = 0 .. 58.0` maps to `s = -9.0 .. +49.0` (centered at `s = +20.0 mm`).
    tpu_raw = build_tpu_bumper_sleeve()
    pl_split_l, _, _ = get_split_plane_pos_y(MOD_DROPOUT_SPAN)
    pl_tpu_l = plane_at_s(pl_split_l, -9.0)
    tpu_l_in_frame = pl_tpu_l * tpu_raw

    # On -Y (Right) leg: outward `x_dir` is `(x_L.X, -x_L.Y, 0)` and upward `-z_dir` (`s = +49 -> -9`)
    # gives a right-handed basis (`det = +1`) because `tpu_raw` is top-to-bottom symmetric!
    pl_end_l = plane_at_s(pl_split_l, -9.0 + TPU_SLEEVE_LEN)
    pl_tpu_r = bd.Plane(
        origin=(pl_end_l.origin.X, -pl_end_l.origin.Y, 0.0),
        x_dir=(pl_split_l.x_dir.X, -pl_split_l.x_dir.Y, 0.0),
        z_dir=(-pl_split_l.z_dir.X, pl_split_l.z_dir.Y, 0.0),
    )
    tpu_r_in_frame = pl_tpu_r * tpu_raw

    stay_raw = carbon_top_stay_asa_strong().shape

    rot_y_deg = -(90.0 - spec.ARCH_RAKE_DEG)   # -72.5 deg
    xform = bd.Rot(0.0, rot_y_deg, 0.0)

    upper_c = xform * upper_in_frame
    foot_l_c = xform * foot_l_in_frame
    foot_r_c = xform * foot_r_in_frame
    tpu_l_c = xform * tpu_l_in_frame
    tpu_r_c = xform * tpu_r_in_frame

    z_lift = -min(foot_l_c.bounding_box().min.Z, foot_r_c.bounding_box().min.Z)
    lift = bd.Pos(0.0, 0.0, z_lift)

    upper_placed = lift * upper_c
    foot_l_placed = lift * foot_l_c
    foot_r_placed = lift * foot_r_c
    tpu_l_placed = lift * tpu_l_c
    tpu_r_placed = lift * tpu_r_c
    stay_placed = bd.Pos(-STRONG_STAY_SPAN, 0.0, z_lift - spec.STAY_HEIGHT / 2.0) * stay_raw

    for part, lbl, col in [
        (upper_placed, "modular_upper_arch", "#1E2A38"),
        (foot_l_placed, "modular_foot_left", "#2C3E50"),
        (foot_r_placed, "modular_foot_right", "#2C3E50"),
    ]:
        part.label = lbl
        part.material = plastics.asa(process=fdm(layer_height_mm=0.2))
        part.material.pbr = part.material.pbr.override(roughness=0.38)
        part.color = col

    for part, lbl in [(tpu_l_placed, "tpu_bumper_left"), (tpu_r_placed, "tpu_bumper_right")]:
        part.label = lbl
        part.material = plastics.tpu(process=fdm(layer_height_mm=0.2))
        part.material.pbr = part.material.pbr.override(roughness=0.72)
        part.color = "#141619"

    stay_placed.label = "carbon_top_stay_asa_strong"

    pivot_joint = bd.RevoluteJoint(
        "arch_pivot",
        upper_placed,
        axis=bd.Axis((0.0, 0.0, z_lift), (0.0, 1.0, 0.0)),
        angular_range=(-10.0, 45.0),
    )
    bd.RigidJoint("arch_pivot", stay_placed, pivot_joint.location)
    pivot_joint.connect_to(stay_placed.joints["arch_pivot"], angle=0.0)

    assy = bd.Compound(
        children=[
            upper_placed,
            foot_l_placed,
            foot_r_placed,
            tpu_l_placed,
            tpu_r_placed,
            stay_placed,
        ],
        label="carbon_rack_assembly_asa_modular",
    )
    mechanism_state(assy, "level", arch_pivot=0.0)
    mechanism_state(assy, "seat_low", arch_pivot=-10.0)
    mechanism_state(assy, "seat_high", arch_pivot=15.0)
    return assy


if __name__ == "__main__":
    carbon_rack_assembly_asa_modular()
