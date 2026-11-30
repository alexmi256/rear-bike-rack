# Lightweight Modular Bike Pannier Rack

## Foreword

After buying a somewhat similar bike rack online and finding out that it is 3D printed I wanted to know if I would have been better off trying to make my own. 

This project came about due to the timing of multiple things lineing up just right

* text-to-cad ai

* reverse engineering

* larger bed 3D printer

* adaptive infills such as TPMS-FK

## Project Status

A test print of the smooth arch and feet (formerly **Option B**) has been completed and the Dual-V-Key lap joint fits well, so this smooth design is now the **standard active model** in the workspace (the earlier mortise-and-tenon Option A has been archived in [`./archive/v3_option_a_mortise_tenon/`](./archive/v3_option_a_mortise_tenon/)).

Full structural ASA prints and on-bike load testing have not been completed yet. The goal is to print it in ASA filament (or PETG) and see how it holds up. Assembly needs M5 heatset inserts (`M5 × 5.7 mm` short inserts at the smooth lap joint, `M5 × 8 mm` inserts at the pivot/pannier bosses) and M5 bolts.

The simplest build to start with is the smooth arch without pannier mounts (`carbon_arch_asa_optb_upper_no_mounts`).

At this point there is also no way to connect the seat stay part to the bike seat. I also worry about the connection of the top stay to the arch.

### TODO:

- [x] Print arch parts in PLA and do joint test fitting *(Smooth Dual-V-Key arch & feet test-printed with good fit — promoted to standard model)*

- [ ] Fix the odd "spikes" around the pannier mounts

- [ ] Measure my bike for actual dropout dimensions

- [ ] Make the short (`-20 mm`) legs variant for the standard smooth arch

- [ ] Print partial seatstay and partial arch in PLA to test hinge/joint connection

- [ ] Test out variation that smoothes/fillets the pannier mounts, there is no need for their harsh angular design as is.

## Workspace

This workspace is organized around the **standard active build**: the **6-Piece Smooth Modular Split-at-Bumper ASA + OEM-Style Tapered Slip-On `95A TPU` Bumper Sleeve Rack** (`carbon_rack_assembly_asa_optb`, originally developed as Smooth Option B), featuring a flush `13.9 mm` continuous leg with an interlocking Dual-`45°`-V-Key stepped half-lap and engineered to print with zero internal support material on a **`354 × 370 mm`** build plate.

👉 **Full Engineering, Dimensions, Print Settings, Assembly & FEA Manual:**

- **[MODULAR_ASA_TPU_RACK_GUIDE.md](./MODULAR_ASA_TPU_RACK_GUIDE.md)** — Complete standalone specification, CAD renders, CalculiX 2.23 FEA load ratings, slicer profiles, hardware BOM, and assembly instructions for the active standard Smooth build.

---

## Workspace Directory Guide

| Folder / File                                                        | Contents                                                                                                                                                                                                                                                                                                                                            |
|:-------------------------------------------------------------------- |:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[MODULAR_ASA_TPU_RACK_GUIDE.md](./MODULAR_ASA_TPU_RACK_GUIDE.md)** | Standalone master guide for the active standard Smooth Dual-V-Key Lap ASA + OEM-Style `95A TPU` Sleeve rack                                                                                                                                                                                                                                         |
| **[3MF/](./3MF/)**                                                   | Slicer-ready `.3mf` print files for all active standard Smooth ASA parts (with/without mounts, Standard `0 mm` & Tall `+20 mm` feet), OEM-style `95A TPU` bumper sleeve, and shared A-Truss top stay                                                                                                                                                |
| **[STL/](./STL/)**                                                   | High-resolution `.stl` mesh exports (`0.02 mm` chordal tolerance, `5°` angular tolerance)                                                                                                                                                                                                                                                           |
| **[STEP/](./STEP/)**                                                 | Exact B-Rep `.step` CAD solids for inspection, remixing, or CNC/CMM reference                                                                                                                                                                                                                                                                       |
| **[GLB/](./GLB/)**                                                   | Shaded PBR `.glb` 3D preview models                                                                                                                                                                                                                                                                                                                 |
| **[docs/images/](./docs/images/)**                                   | CAD renders, TPU cutaway views, top stay blueprint, and CalculiX FEA stress plots for the active standard Smooth build                                                                                                                                                                                                                              |
| **[FEA/](./FEA/)**                                                   | CalculiX 2.23 linear static FEA study definitions (`study.json`), solver outputs (`result.json`, `.vtu`, `.glb`), contour plots, and `setup_optb_studies.py` for the active Smooth rack                                                                                                                                                             |
| **[src/](./src/)**                                                   | Parametric `build123d` Python CAD source files (`carbon_arch_asa_optb.py`, `carbon_arch_asa_optb_feet.py`, `carbon_arch_tpu_bumper_optb.py`, `carbon_top_stay_asa_strong.py`, `carbon_rack_assembly_asa_optb.py`, `exports.py`, plus shared/archived source modules)                                                                                  |
| **[checks/](./checks/)**                                             | Automated geometry, clearance (`0.000 mm³` interference), bed-fit, and swappable-foot verification scripts (`verify_optb.py` for active standard; `verify_modular.py` & `verify_rack.py` for archived regression checks)                                                                                                                               |
| **[archive/](./archive/)**                                           | Archived earlier iterations: **`v3_option_a_mortise_tenon/`** (former Option A mortise-and-tenon kit, full guide, FEA, and **[OPTION_A_VS_OPTION_B_COMPARISON.md](./archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md)**), **`v2_one_piece_asa_strong/`**, **`v1_oem_1to1_replica/`**, and `CAD_EVOLUTION_HISTORY_V1_TO_V3.md` |

---

## Active Printable Files (`3MF/` & `STL/`)

| Part File Base Name                      | Material      | Qty      | Print Envelope (`X × Y × Z`) | Role                                                                                                                                                                                                       |
|:---------------------------------------- |:-------------:|:--------:|:----------------------------:|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `carbon_arch_asa_optb_upper`             | **ASA**       | `1×`     | `279.9 × 191.9 × 80.0 mm`    | Smooth upper arch **WITH** `Ø21.6 → Ø16.0 mm` pannier cross-tubes (`4× M5` inserts), flush Dual-V-Key outer laps, & `Ø16.0 mm` top pivot bosses (`2× M5` inserts)                                          |
| `carbon_arch_asa_optb_upper_no_mounts`   | **ASA**       | Alt `1×` | `279.9 × 191.9 × 37.8 mm`    | Sleek low-profile smooth upper arch **WITHOUT** pannier cross-tubes (`-52.7%` Z-height; for top-deck / trunk-bag setups; uses `100%` identical feet, TPU sleeves & top stay)                               |
| `carbon_arch_asa_optb_foot_left`         | **ASA**       | `1×`     | `193.1 × 28.2 × 30.0 mm`     | Standard (`0 mm` offset → `418.0 mm` arch height) Left (`+Y`) smooth lower leg & `R2.6 mm` filleted dropout shoe (`2× M5 × 5.7 mm` short captive-shoulder inserts)                                         |
| `carbon_arch_asa_optb_foot_right`        | **ASA**       | `1×`     | `193.1 × 28.2 × 30.0 mm`     | Standard (`0 mm` offset → `418.0 mm` arch height) Right (`-Y`) smooth lower leg & `R2.6 mm` filleted dropout shoe (`2× M5 × 5.7 mm` short captive-shoulder inserts)                                        |
| `carbon_arch_tpu_bumper_optb`            | **`95A TPU`** | `2×`     | `18.7 × 33.9 × 60.0 mm`      | Universal OEM-style tapered slip-on elastomer rub-guard sleeve (fits both Left and Right legs; `0` supports; print wider top end down on `Z = 0`)                                                          |
| `carbon_top_stay_asa_strong`             | **ASA**       | `1×`     | `372.5 × 90.0 × 16.0 mm`     | Reinforced A-Truss wishbone top stay (`8.5 × 16.0 mm` blades + `10 × 16 mm` mid-span bridge; place diagonally at `35°` on `354 × 370 mm` bed)                                                              |
| `carbon_arch_asa_optb_foot_*_tall_p20`   | **ASA**       | Opt.     | `213.1 × 28.2 × 30.0 mm`     | Optional `+20.0 mm` Tall (`438.0 mm` arch height) Left/Right smooth feet for high-clearance 29er / gravel frames                                                                                           |
