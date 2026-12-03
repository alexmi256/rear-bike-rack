# Lightweight Modular Bike Pannier Rack

## Foreword

After buying a somewhat similar bike rack online and finding out that it is 3D printed I wanted to know if I would have been better off trying to make my own. 

This project came about due to the timing of multiple things lineing up just right

* text-to-cad ai

* reverse engineering

* larger bed 3D printer

* adaptive infills such as TPMS-FK

## Project Status

The active standard model now uses the **Yane-Okkake Chevron V-Saddle Scarf joint** (selected from the multi-axis joint study in `3d-joint/` for near-isotropic X/Y bending strength) moved higher on the arch (`u = -180.0 .. -224.0 mm`) so **both the Upper Arch (`236.4 × 181.7 mm`) and Standard Lower Feet (`238.9 × 34.9 mm`) print flat on standard `256 × 256 mm` printer beds** with zero joint overhangs (the earlier mortise-and-tenon Option A remains archived in [`./archive/v3_option_a_mortise_tenon/`](./archive/v3_option_a_mortise_tenon/)).

Full structural ASA prints and on-bike load testing have not been completed yet. The goal is to print it in ASA filament (or PETG) and see how it holds up. Assembly needs M5 brass heatset inserts (`4× M5 × 5.8 mm` short inserts at the Chevron scarf joints, plus `2×` or `6× M5 × 15 mm` inserts at the top pivot and pannier bosses) and M5 stainless bolts (`2× M5 × 25 mm` and `2× M5 × 20 mm` for the Chevron scarf joints, plus pivot/dropout hardware).

The simplest build to start with is the smooth arch without pannier mounts (`carbon_arch_asa_optb_upper_no_mounts`).

At this point there is also no way to connect the seat stay part to the bike seat. I also worry about the connection of the top stay to the arch.

### TODO:

- [x] Print arch parts in PLA and do joint test fitting *(Initial Dual-V-Key test print motivated upgrading to the multi-axis Yane-Okkake Chevron V-Saddle Scarf joint + `256 × 256 mm` arch split)*

- [x] Fix the odd "spikes" around the pannier mounts

- [x] Measure my bike for actual dropout dimensions

- [ ] Make the short (`-20 mm`) legs variant for the standard smooth arch

- [ ] Print partial seatstay and partial arch in PLA to test hinge/joint connection

- [x] Test out variation that smoothes/fillets the pannier mounts, there is no need for their harsh angular design as is.

## Workspace

This workspace is organized around the **standard active build**: the **6-Piece Smooth Modular ASA (Yane-Okkake Chevron V-Saddle Scarf) + OEM-Style Tapered Slip-On `95A TPU` Rub-Bumper Rack** (`carbon_rack_assembly_asa_optb`), featuring a flush continuous leg split at `u = -180.0 .. -224.0 mm` (`14.37 × 32.20 mm → 13.87 × 30.00 mm`) so the **Upper Arch and Standard Lower Feet print on standard `256 × 256 mm` beds** with zero joint overhangs, while the universal `95A TPU` rub bumper seats cleanly below the joint in its authentic OEM zone (`u = -228 .. -288 mm`).

👉 **Full Engineering, Dimensions, Print Settings, Assembly & FEA Manual:**

- **[MODULAR_ASA_TPU_RACK_GUIDE.md](./MODULAR_ASA_TPU_RACK_GUIDE.md)** — Complete standalone specification, CAD renders, CalculiX 2.23 FEA load ratings, slicer profiles, hardware BOM, and assembly instructions for the active standard Smooth Chevron build.

---

## Workspace Directory Guide

| Folder / File                                                        | Contents                                                                                                                                                                                                                                                                                                                                          |
|:-------------------------------------------------------------------- |:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[MODULAR_ASA_TPU_RACK_GUIDE.md](./MODULAR_ASA_TPU_RACK_GUIDE.md)** | Standalone master guide for the active standard Smooth Chevron V-Saddle Scarf ASA + OEM-Style `95A TPU` Rub-Bumper rack                                                                                                                                                                                                                           |
| **[3MF/](./3MF/)**                                                   | Slicer-ready `.3mf` print files for all active standard Smooth ASA parts (with/without mounts, Standard `0 mm` & Tall `+20 mm` feet), OEM-style `95A TPU` rub bumper, and shared A-Truss top stay                                                                                                                                                 |
| **[STL/](./STL/)**                                                   | High-resolution `.stl` mesh exports (`0.02 mm` chordal tolerance, `5°` angular tolerance)                                                                                                                                                                                                                                                         |
| **[STEP/](./STEP/)**                                                 | Exact B-Rep `.step` CAD solids for inspection, remixing, or CNC/CMM reference                                                                                                                                                                                                                                                                     |
| **[GLB/](./GLB/)**                                                   | Shaded PBR `.glb` 3D preview models                                                                                                                                                                                                                                                                                                               |
| **[docs/images/](./docs/images/)**                                   | CAD renders, top stay blueprint, and CalculiX FEA stress plots for the active standard Smooth Chevron build                                                                                                                                                                                                                                       |
| **[FEA/](./FEA/)**                                                   | CalculiX 2.23 linear static FEA study definitions (`study.json`), solver outputs (`result.json`, `.vtu`, `.glb`), contour plots, and `setup_optb_studies.py` for the active Smooth Chevron rack                                                                                                                                                   |
| **[src/](./src/)**                                                   | Parametric `build123d` Python CAD source files (`carbon_arch_asa_optb.py`, `carbon_arch_asa_optb_feet.py`, `carbon_arch_tpu_bumper_optb.py`, `carbon_top_stay_asa_strong.py`, `carbon_rack_assembly_asa_optb.py`, `exports.py`, plus shared/archived source modules)                                                                              |
| **[checks/](./checks/)**                                             | Automated geometry, clearance (`0.000 mm³` interference), `256 × 256 mm` bed-fit, and swappable-foot verification scripts (`verify_optb.py` for active standard; `verify_modular.py` & `verify_rack.py` for archived regression checks)                                                                                                           |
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
| `carbon_top_stay_asa_strong`           | **ASA**       | `1×`     | `372.5 × 90.0 × 16.0 mm`     | Reinforced A-Truss wishbone top stay (`8.5 × 16.0 mm` blades + `10 × 16 mm` mid-span bridge; place diagonally at `35°` on `354 × 370 mm` bed)                                       |
| `carbon_arch_asa_optb_foot_*_tall_p20` | **ASA**       | Opt.     | `258.9 × 34.9 × 31.0 mm`     | Optional `+20.0 mm` Tall (`438.0 mm` arch) Left/Right smooth feet (fits `256 × 256 mm` bed diagonally: `191.7 × 191.4 mm` @ `40°`)                                                    |
| `carbon_arch_asa_optb_foot_*_tall_p40` | **ASA**       | Opt.     | `278.9 × 34.9 × 31.0 mm`     | Optional `+40.0 mm` Tall (`458.0 mm` arch) Left/Right smooth feet (fits `256 × 256 mm` bed diagonally: `205.6 × 205.6 mm` @ `41°`)                                                    |
| `carbon_arch_asa_optb_foot_*_tall_p60` | **ASA**       | Opt.     | `298.9 × 34.9 × 31.0 mm`     | Optional `+60.0 mm` Tall (`478.0 mm` arch) Left/Right smooth feet (fits `256 × 256 mm` bed diagonally: `219.8 × 219.7 mm` @ `41°`)                                                    |
| `carbon_arch_asa_optb_foot_*_tall_p80` | **ASA**       | Opt.     | `318.9 × 34.9 × 31.0 mm`     | Optional `+80.0 mm` Tall (`498.0 mm` arch) Left/Right smooth feet (fits `256 × 256 mm` bed diagonally: `233.8 × 233.9 mm` @ `41°`)                                                    |
