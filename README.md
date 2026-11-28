# Tailfin-Compatible Modular ASA + 95A TPU Pannier Rack

## Foreword

After buying a somewhat similar bike rack online and finding out that it is 3D printed I wanted to know if I would have been better off trying to make my own. 

This project came about due to the timing of multiple things lineing up just right

* text-to-cad ai

* reverse engineering

* larger bed 3D printer

* adaptive infills such as TPMS-FK

## Project Status

This model or design has not been printed or verified in real life so far.

The goal is to print it in ASA filament (or PETG) and see how it holds up. Assembly will need M5 heatset inserts and bolts.

The simplest design is the Option B design without mounts which is what I will try first.

At this point there is also no way to connect to seat stay part to the bike seat. I also worry about the connection of the heat stay to the arch.

### TODO:

- [ ] Print arch parts in PLA and do joint test fitting

- [ ] Fix the odd "spikes" around the pannier mounts

- [ ] Measure my bike for actual dropout dimensions

- [ ] Make the short legs variant for Option B

- [ ] Print partial seatstay and partial arch in PLA to test hinge/joint connection

- [ ] Test out variation that smoothes/fillets the pannier mounts, there is no need for their harsh angular design as is.

## Workspace

This workspace is organized around the **latest active build**: the **6-Piece Modular Split-at-Bumper Reinforced ASA + Universal `95A TPU` Bumper Sleeve Rack** (`carbon_rack_assembly_asa_modular`), engineered to print with zero internal support material on a **`354 × 370 mm`** build plate.

👉 **Full Engineering, Dimensions, Print Settings, Assembly & FEA Manual:**

- **[MODULAR_ASA_TPU_RACK_GUIDE.md](./MODULAR_ASA_TPU_RACK_GUIDE.md)** — Complete standalone specification, dimensioned blueprints, CAD cutaway views, CalculiX 2.23 FEA load ratings, slicer profiles, hardware BOM, and assembly instructions.

---

## Workspace Directory Guide

| Folder / File                                                        | Contents                                                                                                                                                                                                                                                                                                                                                                |
|:-------------------------------------------------------------------- |:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[MODULAR_ASA_TPU_RACK_GUIDE.md](./MODULAR_ASA_TPU_RACK_GUIDE.md)** | Standalone master guide for the Modular Split-at-Bumper ASA + `95A TPU` Sleeve rack                                                                                                                                                                                                                                                                                     |
| **[3MF/](./3MF/)**                                                   | Slicer-ready `.3mf` print files for all active modular ASA parts, `-20 / 0 / +20 mm` feet, and `95A TPU` bumper sleeve                                                                                                                                                                                                                                                  |
| **[STL/](./STL/)**                                                   | High-resolution `.stl` mesh exports (`0.02 mm` chordal tolerance, `5°` angular tolerance)                                                                                                                                                                                                                                                                               |
| **[STEP/](./STEP/)**                                                 | Exact B-Rep `.step` CAD solids for inspection, remixing, or CNC/CMM reference                                                                                                                                                                                                                                                                                           |
| **[GLB/](./GLB/)**                                                   | Shaded PBR `.glb` 3D preview models                                                                                                                                                                                                                                                                                                                                     |
| **[docs/modular_images/](./docs/modular_images/)**                   | Dedicated orthographic blueprints, joint cross-sections, CAD renders, and CalculiX FEA stress plots                                                                                                                                                                                                                                                                     |
| **[FEA/](./FEA/)**                                                   | CalculiX 2.23 linear static FEA study definitions (`study.json`), solver outputs (`result.json`, `.vtu`, `.glb`), and contour plots for the modular rack and bolted joint                                                                                                                                                                                               |
| **[src/](./src/)**                                                   | Parametric `build123d` Python CAD source files (`carbon_arch_asa_modular.py`, `carbon_arch_asa_modular_feet.py`, `carbon_arch_tpu_bumper.py`, `carbon_top_stay_asa_strong.py`, `carbon_rack_assembly_asa_modular.py`, `exports.py`)                                                                                                                                     |
| **[checks/](./checks/)**                                             | Automated geometry, clearance (`0.000 mm³` interference), bed-fit, and swappable-foot verification scripts (`verify_modular.py`)                                                                                                                                                                                                                                        |
| **[option_b_v_step_lap/](./option_b_v_step_lap/)**                   | Complete **Smooth Option B** alternative kit (flush `13.9 mm` Dual-V-Key lap arch with & without pannier mounts, Standard `418 mm` & Tall `+20 mm` `438 mm` feet, OEM-style `18.7 × 33.9 × 60 mm` slip-on `95A TPU` bumper sleeve, 5 CalculiX 2.23 FEA studies, and **[OPTION_A_VS_OPTION_B_COMPARISON.md](./option_b_v_step_lap/OPTION_A_VS_OPTION_B_COMPARISON.md)**) |
| **[archive/](./archive/)**                                           | Archived earlier iterations (`v1_oem_1to1_replica/`, `v2_one_piece_asa_strong/`, and `CAD_EVOLUTION_HISTORY_V1_TO_V3.md`)                                                                                                                                                                                                                                               |

---

## Active Printable Files (`3MF/` & `STL/`)

| Part File Base Name                        | Material      | Qty      | Print Envelope (`X × Y × Z`) | Role                                                                                                                                                                                                     |
|:------------------------------------------ |:-------------:|:--------:|:----------------------------:|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `carbon_arch_asa_modular_upper`            | **ASA**       | `1×`     | `276.7 × 190.2 × 80.0 mm`    | Reinforced upper arch **WITH** `Ø21.6 → Ø16.0 mm` pannier cross-tubes (`4× M5` inserts), `40.0 mm` male tenons, & `Ø16.0 mm` top pivot bosses (`2× M5` inserts)                                          |
| `carbon_arch_asa_modular_upper_no_mounts`  | **ASA**       | Alt `1×` | `276.7 × 190.2 × 37.9 mm`    | Sleek low-profile upper arch **WITHOUT** pannier cross-tubes (`-52.7%` Z-height, `~84%` less external bed support; for top-deck / trunk-bag setups; uses `100%` identical feet, TPU sleeves & top stay!) |
| `carbon_arch_asa_modular_foot_left`        | **ASA**       | `1×`     | `194.2 × 36.6 × 33.8 mm`     | Standard (`0 mm` offset → `418.0 mm` arch height) Left (`+Y`) sculpted lower leg & `R2.6 mm` filleted dropout shoe (`2× M5` captive-shoulder inserts)                                                    |
| `carbon_arch_asa_modular_foot_right`       | **ASA**       | `1×`     | `194.2 × 36.6 × 33.8 mm`     | Standard (`0 mm` offset → `418.0 mm` arch height) Right (`-Y`) sculpted lower leg & `R2.6 mm` filleted dropout shoe (`2× M5` captive-shoulder inserts)                                                   |
| `carbon_arch_tpu_bumper`                   | **`95A TPU`** | `2×`     | `32.0 × 38.4 × 58.0 mm`      | Universal top/bottom & fore/aft symmetric snap-fit elastomer rub-guard sleeve (fits both Left and Right legs; `0` supports)                                                                              |
| `carbon_top_stay_asa_strong`               | **ASA**       | `1×`     | `372.5 × 90.0 × 16.0 mm`     | Reinforced A-Truss wishbone top stay (`8.5 × 16.0 mm` blades + `10 × 16 mm` mid-span bridge; place diagonally at `35°` on `354 × 370 mm` bed)                                                            |
| `carbon_arch_asa_modular_foot_*_short_m20` | **ASA**       | Opt.     | `174.2 × 36.6 × 33.8 mm`     | Optional `-20.0 mm` Short (`398.0 mm` arch height) Left/Right sculpted feet for compact / 650b frames                                                                                                    |
| `carbon_arch_asa_modular_foot_*_tall_p20`  | **ASA**       | Opt.     | `214.2 × 36.6 × 33.8 mm`     | Optional `+20.0 mm` Tall (`438.0 mm` arch height) Left/Right sculpted feet for high-clearance 29er / gravel frames                                                                                       |
