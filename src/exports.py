"""Export standing 3D-printable deliverables (STL, 3MF, STEP, GLB) for the active
Modular Split-at-Bumper ASA + Universal `95A TPU` Bumper Sleeve Rack System:
- `carbon_arch_asa_modular_upper` (ASA Upper Arch WITH Pannier Mounts, `80.0 mm` Z height)
- `carbon_arch_asa_modular_upper_no_mounts` (ASA Upper Arch WITHOUT Pannier Mounts, `38.0 mm` Z height!)
- `carbon_arch_asa_modular_foot_left` / `_right` (ASA Standard 0 mm -> 418 mm Lower Feet)
- `carbon_arch_asa_modular_foot_left_short_m20` / `_right_short_m20` (ASA Short -20 mm -> 398 mm Feet)
- `carbon_arch_asa_modular_foot_left_tall_p20` / `_right_tall_p20` (ASA Tall +20 mm -> 438 mm Feet)
- `carbon_arch_tpu_bumper` (Universal 95A TPU Snap-Fit Bumper Sleeve, print x2)
- `carbon_top_stay_asa_strong` (ASA Reinforced A-Truss Top Wishbone Stay)
- `carbon_rack_assembly_asa_modular` (Complete 6-Piece Assembled Rack WITH Pannier Mounts)
- `carbon_rack_assembly_asa_modular_no_mounts` (Complete 6-Piece Assembled Rack WITHOUT Pannier Mounts)
"""

from pathlib import Path
from cad import model

from carbon_arch_asa_modular import (
    carbon_arch_asa_modular_upper,
    carbon_arch_asa_modular_upper_no_mounts,
)
from carbon_arch_asa_modular_feet import (
    carbon_arch_asa_modular_foot_left,
    carbon_arch_asa_modular_foot_left_short,
    carbon_arch_asa_modular_foot_left_tall,
    carbon_arch_asa_modular_foot_right,
    carbon_arch_asa_modular_foot_right_short,
    carbon_arch_asa_modular_foot_right_tall,
)
from carbon_arch_tpu_bumper import carbon_arch_tpu_bumper
from carbon_rack_assembly_asa_modular import (
    carbon_rack_assembly_asa_modular,
    carbon_rack_assembly_asa_modular_no_mounts,
)
from carbon_top_stay_asa_strong import carbon_top_stay_asa_strong

ROOT = Path(__file__).resolve().parent.parent

ACTIVE_MODULAR_MODELS = [
    ("carbon_arch_asa_modular_upper", carbon_arch_asa_modular_upper),
    ("carbon_arch_asa_modular_upper_no_mounts", carbon_arch_asa_modular_upper_no_mounts),
    ("carbon_arch_asa_modular_foot_left", carbon_arch_asa_modular_foot_left),
    ("carbon_arch_asa_modular_foot_right", carbon_arch_asa_modular_foot_right),
    ("carbon_arch_asa_modular_foot_left_short_m20", carbon_arch_asa_modular_foot_left_short),
    ("carbon_arch_asa_modular_foot_right_short_m20", carbon_arch_asa_modular_foot_right_short),
    ("carbon_arch_asa_modular_foot_left_tall_p20", carbon_arch_asa_modular_foot_left_tall),
    ("carbon_arch_asa_modular_foot_right_tall_p20", carbon_arch_asa_modular_foot_right_tall),
    ("carbon_arch_tpu_bumper", carbon_arch_tpu_bumper),
    ("carbon_top_stay_asa_strong", carbon_top_stay_asa_strong),
    ("carbon_rack_assembly_asa_modular", carbon_rack_assembly_asa_modular),
    ("carbon_rack_assembly_asa_modular_no_mounts", carbon_rack_assembly_asa_modular_no_mounts),
]

if __name__ == "__main__":
    for name, fn in ACTIVE_MODULAR_MODELS:
        model.export(
            fn(),
            ROOT / f"STEP/{name}.step",
            ROOT / f"GLB/{name}.glb",
        )
        model.export(
            fn(),
            ROOT / f"STL/{name}.stl",
            ROOT / f"3MF/{name}.3mf",
            tolerance=0.02,
            angle=5,
        )
