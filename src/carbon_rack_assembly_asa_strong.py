"""Assembled 2-piece Reinforced ASA Pannier Rack (`carbon_rack_assembly_asa_strong`).

Mates `carbon_arch_asa_strong` (17.5-deg forward rake) and `carbon_top_stay_asa_strong`
onto the 74 mm / 90 mm top pivot bosses with a RevoluteJoint (`arch_pivot`).
"""

import build123d as bd
from cad import model
from cad.build123d import mechanism_state

import rack_spec as spec
from carbon_arch_asa_strong import carbon_arch_asa_strong
from carbon_top_stay_asa_strong import STRONG_STAY_SPAN, carbon_top_stay_asa_strong


@model
def carbon_rack_assembly_asa_strong():
    """Full 2-piece Reinforced ASA Rack assembly in bike-mounted coordinates (+X rear, +Z up)."""
    arch_raw = carbon_arch_asa_strong().shape
    stay_raw = carbon_top_stay_asa_strong().shape

    z_arch_pivot_in_part = spec.PANNIER_LEN / 2.0           # 40.0 mm
    rot_y_deg = -(90.0 - spec.ARCH_RAKE_DEG)                # -72.5 deg

    arch_centered = bd.Rot(0.0, rot_y_deg, 0.0) * bd.Pos(0.0, 0.0, -z_arch_pivot_in_part) * arch_raw
    z_lift = -arch_centered.bounding_box().min.Z

    arch_placed = bd.Pos(0.0, 0.0, z_lift) * arch_centered
    stay_placed = bd.Pos(-STRONG_STAY_SPAN, 0.0, z_lift - spec.STAY_HEIGHT / 2.0) * stay_raw

    arch_placed.label = "carbon_arch_asa_strong"
    stay_placed.label = "carbon_top_stay_asa_strong"

    pivot_joint = bd.RevoluteJoint(
        "arch_pivot",
        arch_placed,
        axis=bd.Axis((0.0, 0.0, z_lift), (0.0, 1.0, 0.0)),
        angular_range=(-10.0, 45.0),
    )
    bd.RigidJoint("arch_pivot", stay_placed, pivot_joint.location)
    pivot_joint.connect_to(stay_placed.joints["arch_pivot"], angle=0.0)

    assy = bd.Compound(children=[arch_placed, stay_placed], label="carbon_rack_assembly_asa_strong")
    mechanism_state(assy, "level", arch_pivot=0.0)
    mechanism_state(assy, "seat_low", arch_pivot=-10.0)
    mechanism_state(assy, "seat_high", arch_pivot=15.0)
    return assy


if __name__ == "__main__":
    carbon_rack_assembly_asa_strong()
