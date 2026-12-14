"""EZ Easy-to-Print 7-Piece Modular Rack Assembly (`carbon_rack_assembly_asa_ez.py`).

Combines:
- `carbon_arch_asa_ez_upper` (support-free flat-back mountless upper arch, teardrop pivot bores, through-bolt Chevron scarfs)
- `carbon_arch_asa_ez_foot_left` & `_right` (matching asymmetric EZ lower feet, zero heatset inserts)
- `carbon_arch_tpu_bumper_ez_left` & `_right` (exact-fit tapered slip-on 95A TPU rub bumpers)
- `carbon_top_stay_split_rear` & `carbon_top_stay_split_front` (existing 2-piece support-free split top stay)

Articulates across `level` (`0 deg`), `seat_low` (`-10 deg`), `seat_high` (`+15 deg`), and
`seat_max` (`+45 deg`) to verify zero interference between the EZ crown pivot pedestal and the
rotating top-stay rear lugs across the full mechanical range.
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import mechanism_state

import rack_spec as spec
from carbon_arch_asa_ez import (
    EZ_BED_BEVEL_DEG,
    EZ_BOT_ARC_RATIO,
    build_ez_upper_arch_in_frame,
)
from carbon_arch_asa_ez_feet import build_ez_foot_in_frame
from carbon_arch_asa_modular import MOD_DROPOUT_SPAN
from carbon_arch_asa_modular_feet import FOOT_LENGTH_OFFSET
from carbon_arch_asa_optb import OPTB_CHEVRON_CLEARANCE
from carbon_arch_tpu_bumper_ez import build_tpu_bumper_ez
from carbon_arch_tpu_bumper_optb import get_optb_bumper_plane
from carbon_top_stay_asa_split import (
    SPLIT_CLEARANCE,
    split_stay_layout,
    split_stay_pair,
)


def _build_ez_parts(
    include_tpu: bool = True,
    foot_offset_mm: float = 0.0,
    chevron_clearance_mm: float = 0.15,
    stay_extension_mm: float = 0.0,
    stay_clearance_mm: float | None = None,
    bot_arc_ratio: float = 0.25,
    bevel_deg: float = 48.5,
):
    upper_in_frame = build_ez_upper_arch_in_frame(
        chevron_clearance_mm=chevron_clearance_mm,
        bot_arc_ratio=bot_arc_ratio,
        bevel_deg=bevel_deg,
    )
    foot_l_in_frame = build_ez_foot_in_frame(
        sign_y=1.0,
        foot_length_offset_mm=foot_offset_mm,
        chevron_clearance_mm=chevron_clearance_mm,
        bot_arc_ratio=bot_arc_ratio,
        bevel_deg=bevel_deg,
    )
    foot_r_in_frame = build_ez_foot_in_frame(
        sign_y=-1.0,
        foot_length_offset_mm=foot_offset_mm,
        chevron_clearance_mm=chevron_clearance_mm,
        bot_arc_ratio=bot_arc_ratio,
        bevel_deg=bevel_deg,
    )

    stay_c = float(SPLIT_CLEARANCE) if stay_clearance_mm is None else stay_clearance_mm
    stay_front_raw, stay_rear_raw = split_stay_pair(
        extension_mm=stay_extension_mm,
        clearance_mm=stay_c,
    )
    stay_span = split_stay_layout(stay_extension_mm)["span"]
    rot_y_deg = -(90.0 - spec.ARCH_RAKE_DEG)
    xform = bd.Rot(0.0, rot_y_deg, 0.0)

    upper_c = xform * upper_in_frame
    foot_l_c = xform * foot_l_in_frame
    foot_r_c = xform * foot_r_in_frame

    z_lift = -min(foot_l_c.bounding_box().min.Z, foot_r_c.bounding_box().min.Z)
    lift = bd.Pos(0.0, 0.0, z_lift)

    upper_placed = lift * upper_c
    foot_l_placed = lift * foot_l_c
    foot_r_placed = lift * foot_r_c
    stay_xform = bd.Pos(-stay_span, 0.0, z_lift - spec.STAY_HEIGHT / 2.0)
    stay_front_placed = stay_xform * stay_front_raw
    stay_rear_placed = stay_xform * stay_rear_raw

    for part, lbl, col in [
        (upper_placed, "ez_upper_arch", "#1E2A38"),
        (foot_l_placed, "ez_foot_left", "#2C3E50"),
        (foot_r_placed, "ez_foot_right", "#2C3E50"),
    ]:
        part.label = lbl
        part.material = plastics.asa(process=fdm(layer_height_mm=0.2))
        part.material.pbr = part.material.pbr.override(roughness=0.38)
        part.color = col
    stay_front_placed.label = "top_stay_split_front"
    stay_rear_placed.label = "top_stay_split_rear"

    children = [upper_placed, foot_l_placed, foot_r_placed]

    if include_tpu:
        tpu_l_raw = build_tpu_bumper_ez(
            sign_y=1.0,
            dropout_inner_span=float(MOD_DROPOUT_SPAN),
            bot_arc_ratio=bot_arc_ratio,
            bevel_deg=bevel_deg,
        )
        tpu_r_raw = build_tpu_bumper_ez(
            sign_y=-1.0,
            dropout_inner_span=float(MOD_DROPOUT_SPAN),
            bot_arc_ratio=bot_arc_ratio,
            bevel_deg=bevel_deg,
        )
        pl_tpu_l, _, _ = get_optb_bumper_plane(float(MOD_DROPOUT_SPAN))
        pl_tpu_r = bd.Plane(
            origin=(pl_tpu_l.origin.X, -pl_tpu_l.origin.Y, 0.0),
            x_dir=(pl_tpu_l.x_dir.X, -pl_tpu_l.x_dir.Y, 0.0),
            z_dir=(pl_tpu_l.z_dir.X, -pl_tpu_l.z_dir.Y, 0.0),
        )

        tpu_l_placed = lift * (xform * (pl_tpu_l * tpu_l_raw))
        tpu_r_placed = lift * (xform * (pl_tpu_r * tpu_r_raw))
        for part, lbl in [
            (tpu_l_placed, "tpu_bumper_ez_left"),
            (tpu_r_placed, "tpu_bumper_ez_right"),
        ]:
            part.label = lbl
            part.material = plastics.tpu(process=fdm(layer_height_mm=0.2))
            part.material.pbr = part.material.pbr.override(roughness=0.72)
            part.color = "#141619"
        children.extend([tpu_l_placed, tpu_r_placed])

    children.extend([stay_rear_placed, stay_front_placed])

    pivot_joint = bd.RevoluteJoint(
        "arch_pivot",
        upper_placed,
        axis=bd.Axis((0.0, 0.0, z_lift), (0.0, 1.0, 0.0)),
        angular_range=(-10.0, 45.0),
    )
    bd.RigidJoint("arch_pivot", stay_rear_placed, pivot_joint.location)
    pivot_joint.connect_to(stay_rear_placed.joints["arch_pivot"], angle=0.0)

    splice_loc = bd.Location((-stay_span + split_stay_layout(stay_extension_mm)["x_b"], 0.0, z_lift))
    bd.RigidJoint("stay_splice", stay_rear_placed, splice_loc)
    bd.RigidJoint("stay_splice", stay_front_placed, splice_loc)
    stay_rear_placed.joints["stay_splice"].connect_to(stay_front_placed.joints["stay_splice"])
    return children


@model
def carbon_rack_assembly_asa_ez():
    """EZ 7-Piece Easy-to-Print Modular Rack Assembly (Mountless Flat-Back Arch + Through-Bolt EZ
    Feet + Exact-Fit EZ TPU Bumpers + Split Top Stay).
    """
    assy = bd.Compound(
        children=_build_ez_parts(
            include_tpu=True,
            foot_offset_mm=float(FOOT_LENGTH_OFFSET),
            chevron_clearance_mm=float(OPTB_CHEVRON_CLEARANCE),
            stay_clearance_mm=float(SPLIT_CLEARANCE),
            bot_arc_ratio=float(EZ_BOT_ARC_RATIO),
            bevel_deg=float(EZ_BED_BEVEL_DEG),
        ),
        label="carbon_rack_assembly_asa_ez",
    )
    mechanism_state(assy, "level", arch_pivot=0.0)
    mechanism_state(assy, "seat_low", arch_pivot=-10.0)
    mechanism_state(assy, "seat_high", arch_pivot=15.0)
    mechanism_state(assy, "seat_max", arch_pivot=45.0)
    return assy


if __name__ == "__main__":
    carbon_rack_assembly_asa_ez()
