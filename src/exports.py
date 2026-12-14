"""Export standing 3D-printable deliverables (STL, 3MF, STEP, GLB) for the active standard
Smooth Yane-Okkake Chevron V-Saddle Scarf ASA + Split Keyed-Bridle Top Stay + OEM-Style Tapered
Slip-On `95A TPU` Bumper Rack (100% `256 x 256 mm` print-bed compatible!):
- `carbon_arch_asa_optb_upper` (ASA Smooth Upper Arch WITH Pannier Mounts, `236.4 x 181.7 x 80.0 mm`)
- `carbon_arch_asa_optb_upper_no_mounts` (ASA Smooth Upper Arch WITHOUT Pannier Mounts, `236.4 x 181.7 x 37.8 mm`)
- `carbon_arch_asa_optb_foot_left` / `_right` (ASA Standard 0 mm -> 418 mm Smooth Lower Feet, `238.9 mm`, V-keel up)
- `carbon_arch_asa_optb_foot_left_tall_p20` / `_right_tall_p20` (ASA Tall +20 mm -> 438 mm Smooth Feet, `258.9 mm`, V-keel up)
- `carbon_arch_asa_optb_foot_left_tall_p40` / `_right_tall_p40` (ASA Tall +40 mm -> 458 mm Smooth Feet, `278.9 mm`, V-keel up)
- `carbon_arch_asa_optb_foot_left_tall_p60` / `_right_tall_p60` (ASA Tall +60 mm -> 478 mm Smooth Feet, `298.9 mm`, V-keel up)
- `carbon_arch_asa_optb_foot_left_tall_p80` / `_right_tall_p80` (ASA Tall +80 mm -> 498 mm Smooth Feet, `318.9 mm`, V-keel up)
- `carbon_arch_tpu_bumper_optb` (Universal OEM-Style Tapered Slip-On 95A TPU Rub Bumper, print x2)
- `carbon_top_stay_split_rear` (Shared ASA Split Top Stay REAR piece, `221.8 x 90.0 x 19.0 mm`, 3-valley smooth 6 mm wave rung, deck down)
- `carbon_top_stay_split_front` / `_p30` / `_p60` / `_p90` (ASA Split Top Stay FRONT pieces for `351 / 381 / 411 / 441 mm` spans, 2-valley smooth 6 mm wave rung, deck down)
- `carbon_top_stay_split_assy` (Assembled 2-Piece Split Top Stay reference, default `351 mm`)
- `carbon_top_stay_asa_strong` (Legacy 1-piece ASA Reinforced A-Truss Top Wishbone Stay for `354 x 370 mm` beds)
- `carbon_rack_assembly_asa_optb` (Complete 7-Piece Assembled Rack WITH Pannier Mounts)
- `carbon_rack_assembly_asa_optb_no_mounts` (Complete 7-Piece Assembled Rack WITHOUT Pannier Mounts)

EZ Easy-to-Print Variant (Support-Free Flat-Back Mountless Arch + Zero-Insert Through-Bolt/Nut Feet + EZ TPU):
- `carbon_arch_asa_ez_upper` (ASA EZ Flat-Back Upper Arch, no mounts, `236.6 x 181.6 x 38.5 mm`, `0 mm^2` overhangs, `5,850 mm^2` flat bed contact)
- `carbon_arch_asa_ez_foot_left` / `_right` (ASA EZ Standard `0 mm` -> `418 mm` Lower Feet, through-bolt/nut, matching flat-back profile)
- `carbon_arch_asa_ez_foot_*_tall_p20/p40/p60/p80` (ASA EZ Tall `+20/+40/+60/+80 mm` Lower Feet)
- `carbon_arch_tpu_bumper_ez_left` / `_right` (Exact-fit EZ `95A TPU` Rub-Bumper Sleeves, `0` supports)
- `carbon_rack_assembly_asa_ez` (Complete 7-Piece EZ Assembled Rack Reference)
"""

from pathlib import Path
from cad import model

from carbon_arch_asa_ez import carbon_arch_asa_ez_upper
from carbon_arch_asa_ez_feet import (
    carbon_arch_asa_ez_foot_left,
    carbon_arch_asa_ez_foot_left_tall_p20,
    carbon_arch_asa_ez_foot_left_tall_p40,
    carbon_arch_asa_ez_foot_left_tall_p60,
    carbon_arch_asa_ez_foot_left_tall_p80,
    carbon_arch_asa_ez_foot_right,
    carbon_arch_asa_ez_foot_right_tall_p20,
    carbon_arch_asa_ez_foot_right_tall_p40,
    carbon_arch_asa_ez_foot_right_tall_p60,
    carbon_arch_asa_ez_foot_right_tall_p80,
)
from carbon_arch_asa_optb import (
    carbon_arch_asa_optb_upper,
    carbon_arch_asa_optb_upper_no_mounts,
)
from carbon_arch_asa_optb_feet import (
    carbon_arch_asa_optb_foot_left,
    carbon_arch_asa_optb_foot_left_tall_p20,
    carbon_arch_asa_optb_foot_left_tall_p40,
    carbon_arch_asa_optb_foot_left_tall_p60,
    carbon_arch_asa_optb_foot_left_tall_p80,
    carbon_arch_asa_optb_foot_right,
    carbon_arch_asa_optb_foot_right_tall_p20,
    carbon_arch_asa_optb_foot_right_tall_p40,
    carbon_arch_asa_optb_foot_right_tall_p60,
    carbon_arch_asa_optb_foot_right_tall_p80,
)
from carbon_arch_tpu_bumper_ez import (
    carbon_arch_tpu_bumper_ez_left,
    carbon_arch_tpu_bumper_ez_right,
)
from carbon_arch_tpu_bumper_optb import carbon_arch_tpu_bumper_optb
from carbon_rack_assembly_asa_ez import carbon_rack_assembly_asa_ez
from carbon_rack_assembly_asa_optb import (
    carbon_rack_assembly_asa_optb,
    carbon_rack_assembly_asa_optb_no_mounts,
)
from carbon_top_stay_asa_split import (
    carbon_top_stay_split_assy,
    carbon_top_stay_split_front,
    carbon_top_stay_split_front_p30,
    carbon_top_stay_split_front_p60,
    carbon_top_stay_split_front_p90,
    carbon_top_stay_split_rear,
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
    ("carbon_arch_asa_optb_foot_left_tall_p40", carbon_arch_asa_optb_foot_left_tall_p40),
    ("carbon_arch_asa_optb_foot_right_tall_p40", carbon_arch_asa_optb_foot_right_tall_p40),
    ("carbon_arch_asa_optb_foot_left_tall_p60", carbon_arch_asa_optb_foot_left_tall_p60),
    ("carbon_arch_asa_optb_foot_right_tall_p60", carbon_arch_asa_optb_foot_right_tall_p60),
    ("carbon_arch_asa_optb_foot_left_tall_p80", carbon_arch_asa_optb_foot_left_tall_p80),
    ("carbon_arch_asa_optb_foot_right_tall_p80", carbon_arch_asa_optb_foot_right_tall_p80),
    ("carbon_arch_tpu_bumper_optb", carbon_arch_tpu_bumper_optb),
    ("carbon_top_stay_split_rear", carbon_top_stay_split_rear),
    ("carbon_top_stay_split_front", carbon_top_stay_split_front),
    ("carbon_top_stay_split_front_p30", carbon_top_stay_split_front_p30),
    ("carbon_top_stay_split_front_p60", carbon_top_stay_split_front_p60),
    ("carbon_top_stay_split_front_p90", carbon_top_stay_split_front_p90),
    ("carbon_top_stay_split_assy", carbon_top_stay_split_assy),
    ("carbon_top_stay_asa_strong", carbon_top_stay_asa_strong),
    ("carbon_rack_assembly_asa_optb", carbon_rack_assembly_asa_optb),
    ("carbon_rack_assembly_asa_optb_no_mounts", carbon_rack_assembly_asa_optb_no_mounts),
    # EZ Easy-to-Print Variant (support-free flat-back mountless arch + through-bolt/nut feet + EZ TPU)
    ("carbon_arch_asa_ez_upper", carbon_arch_asa_ez_upper),
    ("carbon_arch_asa_ez_foot_left", carbon_arch_asa_ez_foot_left),
    ("carbon_arch_asa_ez_foot_right", carbon_arch_asa_ez_foot_right),
    ("carbon_arch_asa_ez_foot_left_tall_p20", carbon_arch_asa_ez_foot_left_tall_p20),
    ("carbon_arch_asa_ez_foot_right_tall_p20", carbon_arch_asa_ez_foot_right_tall_p20),
    ("carbon_arch_asa_ez_foot_left_tall_p40", carbon_arch_asa_ez_foot_left_tall_p40),
    ("carbon_arch_asa_ez_foot_right_tall_p40", carbon_arch_asa_ez_foot_right_tall_p40),
    ("carbon_arch_asa_ez_foot_left_tall_p60", carbon_arch_asa_ez_foot_left_tall_p60),
    ("carbon_arch_asa_ez_foot_right_tall_p60", carbon_arch_asa_ez_foot_right_tall_p60),
    ("carbon_arch_asa_ez_foot_left_tall_p80", carbon_arch_asa_ez_foot_left_tall_p80),
    ("carbon_arch_asa_ez_foot_right_tall_p80", carbon_arch_asa_ez_foot_right_tall_p80),
    ("carbon_arch_tpu_bumper_ez_left", carbon_arch_tpu_bumper_ez_left),
    ("carbon_arch_tpu_bumper_ez_right", carbon_arch_tpu_bumper_ez_right),
    ("carbon_rack_assembly_asa_ez", carbon_rack_assembly_asa_ez),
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
