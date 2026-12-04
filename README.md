# Lightweight Modular Bike Pannier Rack

## Foreword

After buying a somewhat similar bike rack online and finding out that it is 3D printed I wanted to know if I would have been better off trying to make my own. 

This project came about due to the timing of multiple things lineing up just right

* text-to-cad ai

* reverse engineering

* larger bed 3D printer

* adaptive infills such as TPMS-FK

## Project Status

The active standard model is now **100% printable on standard `256 × 256 mm` printer beds** (Bambu Lab X1C/P1S/A1, Prusa Core One/MK4) with zero joint overhangs:
- **Arch & Lower Feet:** Uses the **Yane-Okkake Chevron V-Saddle Scarf joint** (selected from the multi-axis joint study in `3d-joint/` for near-isotropic X/Y bending strength) split at `u = -180.0 .. -224.0 mm` so both the Upper Arch (`236.4 × 181.7 mm`) and Standard Lower Feet (`238.9 × 34.9 mm`) print flat on `256 × 256 mm` beds (plus `+20/+40/+60/+80 mm` tall feet diagonally).
- **Two-Piece Split Top Wishbone Stay (`+0 / +30 / +60 / +90 mm`):** Splits the top stay into a shared Rear piece (`221.8 × 90.0 mm`) and length-variable Front piece (`188.3–278.4 × 67.7 mm`) joined by a full-depth **`46.4°` Trapezoidal Keyed Twin-Rail Bridle joint** (`4× M5 × 16 mm` flush lateral bolts + `4× M5 × 5.8 mm` short heatset inserts). Includes **3 cargo cross-beams** (front rung, middle joint beam, rear rung) for multi-position bungee tie-downs, a crisp flat cargo top (`0.8 mm × 45°` chamfer), and aggressively filleted aero undersides (`R3.2 mm` outer / `R4.2 mm` interior windows).

Full structural ASA prints and on-bike load testing have not been completed yet. The goal is to print it in ASA filament (or PETG) and see how it holds up. Assembly needs M5 brass heatset inserts (`8× M5 × 5.8 mm` short inserts: `4×` at the arch Chevron scarfs + `4×` at the split top stay bridle joint, plus `2×` or `6× M5 × 15 mm` inserts at the top pivot and pannier bosses) and M5 stainless bolts (`2× M5 × 25 mm` and `2× M5 × 20 mm` for the arch scarfs, `4× M5 × 16 mm` for the split top stay, plus pivot/dropout hardware).

The simplest build to start with is the smooth arch without pannier mounts (`carbon_arch_asa_optb_upper_no_mounts`).

At this point there is also no way to connect the seat stay part to the bike seat. I also worry about the connection of the top stay to the arch.

### TODO:

- [x] Print arch parts in PLA and do joint test fitting *(Initial Dual-V-Key test print motivated upgrading to the multi-axis Yane-Okkake Chevron V-Saddle Scarf joint + `256 × 256 mm` arch split)*

- [x] Fix the odd "spikes" around the pannier mounts

- [x] Measure my bike for actual dropout dimensions

- [x] Split top stay for `256 × 256 mm` beds with 3 cargo cross-beams, `+0/+30/+60/+90 mm` size variants, and rounded underside fillets

- [ ] Make the short (`-20 mm`) legs variant for the standard smooth arch

- [ ] Print partial seatstay and partial arch in PLA to test hinge/joint connection

- [x] Test out variation that smoothes/fillets the pannier mounts, there is no need for their harsh angular design as is.

## Workspace

This workspace is organized around the **standard active build**: the **7-Piece Smooth Modular ASA (Yane-Okkake Chevron V-Saddle Arch + Keyed-Bridle Split Top Stay) + OEM-Style Tapered Slip-On `95A TPU` Rub-Bumper Rack** (`carbon_rack_assembly_asa_optb`), featuring `100%` `256 × 256 mm` print-bed compatibility with zero joint overhangs, 3 top-stay cargo cross-beams (`+0/+30/+60/+90 mm` stay lengths), swappable `0 / +20 / +40 / +60 / +80 mm` lower feet, and universal `95A TPU` rub bumpers seated cleanly below the arch joint (`u = -228 .. -288 mm`).

👉 **Full Engineering, Dimensions, Print Settings, Assembly & FEA Manual:**

- **[MODULAR_ASA_TPU_RACK_GUIDE.md](./MODULAR_ASA_TPU_RACK_GUIDE.md)** — Complete standalone specification, CAD renders, CalculiX 2.23 FEA load ratings, slicer profiles, hardware BOM, and assembly instructions for the active standard Smooth Chevron + Split Top Stay build.

---

## Workspace Directory Guide

| Folder / File                                                        | Contents                                                                                                                                                                                                                                                                                                                                          |
|:-------------------------------------------------------------------- |:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[MODULAR_ASA_TPU_RACK_GUIDE.md](./MODULAR_ASA_TPU_RACK_GUIDE.md)** | Standalone master guide for the active standard Smooth Chevron + Split Top Stay ASA + OEM-Style `95A TPU` Rub-Bumper rack                                                                                                                                                                                                                         |
| **[3MF/](./3MF/)**                                                   | Slicer-ready `.3mf` print files for all active standard Smooth ASA parts (with/without mounts, `0/+20/+40/+60/+80 mm` feet, 2-piece split top stay in `+0/+30/+60/+90 mm`), OEM-style `95A TPU` rub bumper, and legacy 1-piece top stay                                                                                                            |
| **[STL/](./STL/)**                                                   | High-resolution `.stl` mesh exports (`0.02 mm` chordal tolerance, `5°` angular tolerance)                                                                                                                                                                                                                                                         |
| **[STEP/](./STEP/)**                                                 | Exact B-Rep `.step` CAD solids for inspection, remixing, or CNC/CMM reference                                                                                                                                                                                                                                                                     |
| **[GLB/](./GLB/)**                                                   | Shaded PBR `.glb` 3D preview models                                                                                                                                                                                                                                                                                                               |
| **[docs/images/](./docs/images/)**                                   | CAD renders, exploded split-stay views, top stay blueprint, and CalculiX FEA stress plots for the active standard build                                                                                                                                                                                                                           |
| **[FEA/](./FEA/)**                                                   | CalculiX 2.23 linear static FEA study definitions (`study.json`), solver outputs (`result.json`, `.vtu`, `.glb`), contour plots, and `setup_optb_studies.py` for the 5-part frame, isolated arch/foot joints, and isolated default/`+90 mm` split top stays                                                                                          |
| **[src/](./src/)**                                                   | Parametric `build123d` Python CAD source files (`carbon_arch_asa_optb.py`, `carbon_arch_asa_optb_feet.py`, `carbon_arch_tpu_bumper_optb.py`, `carbon_top_stay_asa_split.py`, `carbon_top_stay_asa_strong.py`, `carbon_rack_assembly_asa_optb.py`, `exports.py`, plus shared/archived source modules)                                                |
| **[checks/](./checks/)**                                             | Automated geometry, clearance (`0.000 mm³` interference), `256 × 256 mm` bed-fit, and swappable foot/stay verification scripts (`verify_optb.py` for active standard; `verify_modular.py` & `verify_rack.py` for archived regression checks)                                                                                                       |
| **[archive/](./archive/)**                                           | Archived earlier iterations: **`v3_option_a_mortise_tenon/`** (former Option A mortise-and-tenon kit, full guide, FEA, and **[OPTION_A_VS_OPTION_B_COMPARISON.md](./archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md)**), **`v2_one_piece_asa_strong/`**, **`v1_oem_1to1_replica/`**, and `CAD_EVOLUTION_HISTORY_V1_TO_V3.md` |

---

## Active Printable Files (`3MF/` & `STL/`)

| Part File Base Name                    | Material      | Qty      | Print Envelope (`X × Y × Z`) | Role                                                                                                                                                                                |
|:-------------------------------------- |:-------------:|:--------:|:----------------------------:|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `carbon_arch_asa_optb_upper`           | **ASA**       | `1×`     | `236.4 × 181.7 × 80.0 mm`    | Smooth upper arch **WITH** `Ø21.6 → Ø16.0 mm` pannier cross-tubes (`4× M5` inserts), Chevron V-trough scarfs (`2× M5 × 5.8` inserts, `+Z` up), & `Ø16.0 mm` top pivot bosses (fits `256 × 256 mm` bed!) |
| `carbon_arch_asa_optb_upper_no_mounts` | **ASA**       | Alt `1×` | `236.4 × 181.7 × 37.8 mm`    | Sleek low-profile smooth upper arch **WITHOUT** pannier cross-tubes (`-52.7%` Z-height; fits `256 × 256 mm` bed; uses `100%` identical feet, TPU sleeves & top stay)               |
| `carbon_arch_asa_optb_foot_left`       | **ASA**       | `1×`     | `238.9 × 34.9 × 31.0 mm`     | Standard (`0 mm` offset → `418.0 mm` arch height) Left (`+Y`) smooth lower leg & `R2.6 mm` filleted dropout shoe (Chevron V-keel facing `+Z` up; fits `256 × 256 mm` bed straight) |
| `carbon_arch_asa_optb_foot_right`      | **ASA**       | `1×`     | `238.9 × 34.9 × 31.0 mm`     | Standard (`0 mm` offset → `418.0 mm` arch height) Right (`-Y`) smooth lower leg & `R2.6 mm` filleted dropout shoe (Chevron V-keel facing `+Z` up; fits `256 × 256 mm` bed straight)|
| `carbon_arch_tpu_bumper_optb`          | **`95A TPU`** | `2×`     | `18.7 × 33.4 × 60.0 mm`      | Universal OEM-style tapered slip-on elastomer rub-guard sleeve (seats at `u = -228 .. -288 mm` below the joint; `0` supports; print wider top end down on `Z = 0`)                 |
| `carbon_top_stay_split_rear`           | **ASA**       | `1×`     | `221.8 × 90.0 × 16.0 mm`     | **Shared** Split Top Stay Rear piece (`46.4°` grooved tenon with `4× M5 × 5.8` inserts + rear cross-beam + arch pivot lugs; deck down, `0` supports; fits `256 × 256` straight!)   |
| `carbon_top_stay_split_front`          | **ASA**       | `1×`     | `188.3 × 67.7 × 16.0 mm`     | **Default (`351 mm` span)** Split Top Stay Front piece (front cross-beam + keyed U-yoke with `4×` flush `M5 × 16` bores; deck down, `0` supports; fits `256 × 256` straight!)      |
| `carbon_top_stay_split_front_p30`      | **ASA**       | Opt.     | `218.3 × 67.7 × 16.0 mm`     | Optional **`+30 mm`** (`381 mm` span) Front Split Top Stay piece (fits `256 × 256 mm` bed straight; pairs with shared `carbon_top_stay_split_rear`)                                 |
| `carbon_top_stay_split_front_p60`      | **ASA**       | Opt.     | `248.3 × 67.7 × 16.0 mm`     | Optional **`+60 mm`** (`411 mm` span) Front Split Top Stay piece (fits `256 × 256 mm` bed straight or `~204 mm` diag; pairs with shared `carbon_top_stay_split_rear`)              |
| `carbon_top_stay_split_front_p90`      | **ASA**       | Opt.     | `278.4 × 67.7 × 16.0 mm`     | Optional **`+90 mm`** (`441 mm` span) Front Split Top Stay piece (fits `256 × 256 mm` bed diagonally: `226.5 mm` @ `44°`; pairs with shared `carbon_top_stay_split_rear`)          |
| `carbon_top_stay_asa_strong`           | **ASA**       | Legacy   | `372.5 × 90.0 × 16.0 mm`     | Legacy 1-piece Reinforced A-Truss wishbone top stay (for large `354 × 370 mm` beds at `35°` diagonal; single mid-span crossbar)                                                    |
| `carbon_arch_asa_optb_foot_*_tall_p20` | **ASA**       | Opt.     | `258.9 × 34.9 × 31.0 mm`     | Optional `+20.0 mm` Tall (`438.0 mm` arch) Left/Right smooth feet (fits `256 × 256 mm` bed diagonally: `191.7 × 191.4 mm` @ `40°`)                                                 |
| `carbon_arch_asa_optb_foot_*_tall_p40` | **ASA**       | Opt.     | `278.9 × 34.9 × 31.0 mm`     | Optional `+40.0 mm` Tall (`458.0 mm` arch) Left/Right smooth feet (fits `256 × 256 mm` bed diagonally: `205.6 × 205.6 mm` @ `41°`)                                                 |
| `carbon_arch_asa_optb_foot_*_tall_p60` | **ASA**       | Opt.     | `298.9 × 34.9 × 31.0 mm`     | Optional `+60.0 mm` Tall (`478.0 mm` arch) Left/Right smooth feet (fits `256 × 256 mm` bed diagonally: `219.8 × 219.7 mm` @ `41°`)                                                 |
| `carbon_arch_asa_optb_foot_*_tall_p80` | **ASA**       | Opt.     | `318.9 × 34.9 × 31.0 mm`     | Optional `+80.0 mm` Tall (`498.0 mm` arch) Left/Right smooth feet (fits `256 × 256 mm` bed diagonally: `233.8 × 233.9 mm` @ `41°`)                                                 |
