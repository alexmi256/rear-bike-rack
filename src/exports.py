"""Export standing 3D-printable deliverables (STL, 3MF, STEP, GLB) for the active standard
Smooth Dual-V-Key Stepped Half-Lap ASA + OEM-Style Tapered Slip-On `95A TPU` Bumper Rack:
- `carbon_arch_asa_optb_upper` (ASA Smooth Upper Arch WITH Pannier Mounts, `80.0 mm` Z height)
- `carbon_arch_asa_optb_upper_no_mounts` (ASA Smooth Upper Arch WITHOUT Pannier Mounts, `37.8 mm` Z height)
- `carbon_arch_asa_optb_foot_left` / `_right` (ASA Standard 0 mm -> 418 mm Smooth Lower Feet)
- `carbon_arch_asa_optb_foot_left_tall_p20` / `_right_tall_p20` (ASA Tall +20 mm -> 438 mm Smooth Feet)
- `carbon_arch_tpu_bumper_optb` (Universal OEM-Style Tapered Slip-On 95A TPU Bumper Sleeve, print x2)
- `carbon_top_stay_asa_strong` (ASA Reinforced A-Truss Top Wishbone Stay)
- `carbon_rack_assembly_asa_optb` (Complete 6-Piece Assembled Rack WITH Pannier Mounts)
- `carbon_rack_assembly_asa_optb_no_mounts` (Complete 6-Piece Assembled Rack WITHOUT Pannier Mounts)
"""

from pathlib import Path
from cad import model

from carbon_arch_asa_optb import (
    carbon_arch_asa_optb_upper,
    carbon_arch_asa_optb_upper_no_mounts,
)
from carbon_arch_asa_optb_feet import (
    carbon_arch_asa_optb_foot_left,
    carbon_arch_asa_optb_foot_left_tall_p20,
    carbon_arch_asa_optb_foot_right,
    carbon_arch_asa_optb_foot_right_tall_p20,
)
from carbon_arch_tpu_bumper_optb import carbon_arch_tpu_bumper_optb
from carbon_rack_assembly_asa_optb import (
    carbon_rack_assembly_asa_optb,
    carbon_rack_assembly_asa_optb_no_mounts,
)
from carbon_top_stay_asa_strong import carbon_top_stay_asa_strong

ROOT = Path(__file__).resolve().parent.parent

ACTIVE_STANDARD_MODELS = [
    ("carbon_arch_asa_optb_upper", carbon_arch_asa_optb_upper),
    ("carbon_arch_asa_optb_upper_no_mounts", carbon_arch_asa_optb_upper_no_mounts),
    ("carbon_arch_asa_optb_foot_left", carbon_arch_asa_optb_foot_left),
    ("carbon_arch_asa_optb_foot_right", carbon_arch_asa_optb_foot_right),
    ("carbon_arch_asa_optb_foot_left_tall_p20", carbon_arch_asa_optb_foot_left_tall_p20),
    ("carbon_arch_asa_optb_foot_right_tall_p20", carbon_arch_asa_optb_foot_right_tall_p20),
    ("carbon_arch_tpu_bumper_optb", carbon_arch_tpu_bumper_optb),
    ("carbon_top_stay_asa_strong", carbon_top_stay_asa_strong),
    ("carbon_rack_assembly_asa_optb", carbon_rack_assembly_asa_optb),
    ("carbon_rack_assembly_asa_optb_no_mounts", carbon_rack_assembly_asa_optb_no_mounts),
]

if __name__ == "__main__":
    for name, fn in ACTIVE_STANDARD_MODELS:
        doc = fn()
        model.export(
            doc,
            ROOT / f"STEP/{name}.step",
            ROOT / f"GLB/{name}.glb",
        )
        model.export(
            doc,
            ROOT / f"STL/{name}.stl",
            ROOT / f"3MF/{name}.3mf",
            tolerance=0.02,
            angle=5,
        )
