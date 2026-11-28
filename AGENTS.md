# AGENTS.md

Guidance for AI coding and CAD agents working in this repository.

## Project Overview

This repository contains the parametric CAD source, automated geometry checks, CalculiX linear-static FEA studies, engineering guides, and 3D-printable exports (`3MF`, `STL`, `STEP`, `GLB`) for a **Highend Carbon Pannier Rack-compatible direct-mount rear bicycle pannier rack** designed for FDM printing in **ASA** + **95A TPU** on a **`354 × 370 mm`** build plate.

Two modular split-at-bumper variants (`U_SPLIT = -225.0 mm`) are actively maintained and share the same crown, pannier mounts, dropout datums, and reinforced A-truss top wishbone stay (`carbon_top_stay_asa_strong`):

1. **Option A (Primary Active Build — repo root `STEP/`, `STL/`, `3MF/`, `GLB/`, `FEA/`)**: Recessed Gothic-stadium mortise & tenon joint (`40.0 mm` tenon in `360°` female socket, double-shear `M5 × 22 mm` bolts, `M5 × 8 mm` inserts) with a snap-on `95A TPU` bumper sleeve (`carbon_arch_tpu_bumper`). Includes Short (`-20 mm`), Standard (`0 mm`), and Tall (`+20 mm`) swappable feet, plus with-mounts and no-mounts upper arches. Master manual: `MODULAR_ASA_TPU_RACK_GUIDE.md`.
2. **Smooth Option B (`option_b_v_step_lap/`)**: Flush, zero-bulge `13.9 mm` continuous leg with an interlocking Dual-`45°`-V-Key stepped half-lap (`M5 × 12 mm` bolts, `M5 × 5.7 mm` short inserts) and a sleek tapered slip-on `95A TPU` bumper sleeve (`carbon_arch_tpu_bumper_optb`). Includes Standard (`0 mm`) and Tall (`+20 mm`) feet plus with-mounts and no-mounts upper arches. Comparison guide: `option_b_v_step_lap/OPTION_A_VS_OPTION_B_COMPARISON.md`.

> **Physical status**: As noted in `README.md`, the rack has not yet been printed or physically verified. Active backlog items include PLA joint/hinge test prints, smoothing/fixing pannier mount geometry, measuring real bike dropout dimensions, adding short (`-20 mm`) legs for Option B, and designing the seatpost connection interface.

---

## Toolchain & Commands

**Always use `cad run` (from the `text-to-cad` CLI) instead of bare `python3`** to run CAD, verification, export, or FEA helper scripts. `build123d`, `bd_materials`, `OCP`, and `cad` are installed in the managed `cad` environment, not the system `python3`.

### Geometry, Clearance & Bed-Fit Verification

```bash
# Option A: B-rep validity, is_sound, 354x370 bed fit, 0 mm^3 overlap across 3 poses
# (with/without mounts), and -20 / 0 / +20 mm foot offset checks
cad run checks/verify_modular.py

# Option B: B-rep validity, is_sound, bed fit, 0 mm^3 overlap across 3 poses
# (with/without mounts), AND re-exports all 9 Option B deliverables into option_b_v_step_lap/
cad run option_b_v_step_lap/setup_optb_and_export.py verify

# Legacy v1 (1:1 OEM carbon replica) & v2 (1-piece reinforced ASA) regression check
cad run checks/verify_rack.py
```

### Exporting Deliverables

```bash
# Option A: exports all 12 active models to root STEP/, GLB/, STL/, 3MF/
cad run src/exports.py

# Option B: verifies and exports all 9 models to option_b_v_step_lap/{STEP,GLB,STL,3MF}/
cad run option_b_v_step_lap/setup_optb_and_export.py verify
```

Mesh exports use `tolerance=0.02, angle=5` for `.stl` and `.3mf`.

### Running Individual Models & `cad model` Inspection / DFM / FEA

Running any model script in `src/` registers its `@model` document(s) in the `cad` engine and prints their document IDs:

```bash
cad run src/carbon_arch_asa_modular.py
cad model dfm <DOC_ID>
cad model interference <DOC_ID> --pose level --pose seat_low --pose seat_high
cad model snapshot <DOC_ID>
```

### CalculiX FEA Studies

Structural FEA intentionally **excludes the non-structural `95A TPU` sleeves** and solves only the 4-piece bonded ASA frame (`FEA/modular_structural_assy.py` → `modular_asa_structural_frame`, or `src/carbon_rack_assembly_asa_optb.py` → `optb_asa_structural_frame`) plus isolated foot and upper-arch joint studies.

```bash
# Summarize existing FEA result.json outputs
cad run FEA/setup_modular_studies.py summary
cad run option_b_v_step_lap/setup_optb_and_export.py summary
```

When regenerating `study.json` files via `setup_modular_studies.py {parts|assy}` or `setup_optb_and_export.py {parts|assy}`, first dump face listings from `cad model solve <DOC_ID>` (without `--study`) into the expected `_m_*.txt` / `_b_*.txt` scratch files inside the respective `FEA/` directory, then solve with `cad model solve <DOC_ID> --study <dir>/study.json --out <dir>`. Keep `mesh.size_mm` consistent (`15.1293` assembly, `10.5` upper arch, `6.5` foot) for apples-to-apples comparisons between Option A and Option B.

---

## Repository Layout

| Path | Role |
| :--- | :--- |
| `src/rack_spec.py` | Single source of truth for reverse-engineered Highend Carbon Pannier Rack mounting datums |
| `src/carbon_arch_asa_modular.py` | **Option A** upper arch (`with_pannier_mounts=True/False`) and split-plane helpers |
| `src/carbon_arch_asa_modular_feet.py` | **Option A** replaceable lower feet (`-20 / 0 / +20 mm`) |
| `src/carbon_arch_tpu_bumper.py` | **Option A** universal snap-fit `95A TPU` bumper sleeve |
| `src/carbon_rack_assembly_asa_modular.py` | **Option A** 6-piece assemblies (`with_mounts` and `no_mounts`) |
| `src/carbon_arch_asa_optb.py` | **Option B** smooth upper arch (`with_pannier_mounts=True/False`) and master U-arch solid |
| `src/carbon_arch_asa_optb_feet.py` | **Option B** smooth lower feet (`0 / +20 mm`; `-20 mm` short feet not yet added) |
| `src/carbon_arch_tpu_bumper_optb.py` | **Option B** universal tapered slip-on `95A TPU` bumper sleeve |
| `src/carbon_rack_assembly_asa_optb.py` | **Option B** 6-piece assemblies + `optb_asa_structural_frame` (4-part FEA) |
| `src/carbon_top_stay_asa_strong.py` | **Shared** reinforced A-truss top wishbone stay (used by both Option A & Option B) |
| `src/exports.py` | Batch exporter for Option A deliverables to root `STEP/`, `GLB/`, `STL/`, `3MF/` |
| `src/carbon_arch.py`, `src/carbon_top_stay.py`, `src/carbon_rack_assembly.py`, `src/carbon_arch_asa_strong.py`, `src/carbon_rack_assembly_asa_strong.py`, `src/carbon_top_stay_drawing.py` | Legacy v1/v2 CAD models & drawing; **do not delete** `carbon_arch_asa_strong.py` because active modules import `STRONG_FOOT_*` and `_aero_section_face` from it |
| `checks/` | Automated B-rep, bed-fit, clearance, and foot-offset verification (`verify_modular.py`, `verify_rack.py`) |
| `FEA/` | Option A CalculiX 2.23 studies, results, and `setup_modular_studies.py` |
| `option_b_v_step_lap/` | Option B exports (`STEP/`, `STL/`, `3MF/`, `GLB/`), `FEA/`, `images/`, `setup_optb_and_export.py`, and comparison doc |
| `docs/` | Modular blueprint images (`docs/modular_images/`) and PIL diagram generators (`make_modular_*.py`) |
| `archive/` | Frozen v1/v2 historical builds and `CAD_EVOLUTION_HISTORY_V1_TO_V3.md` — leave untouched unless asked |
| `split_images/`, `useful_images/` | Gitignored reference schematics and photos of OEM racks/bumpers (do not commit) |

---

## Key Engineering & CAD Invariants

### 1. Mounting Datums (`src/rack_spec.py`)
Do not alter these bike/pannier interface datums unless explicitly requested:
- `ARCH_RAKE_DEG = 17.5°` forward rake from vertical.
- `ARCH_BOSS_SPAN = 74.0 mm` inner / `STAY_OUTER_SPAN = 90.0 mm` outer top pivot span.
- `PANNIER_U = -61.0 mm`, `PANNIER_SPAN = 111.0 mm` (`Y = ±55.5 mm`), `PANNIER_LEN = 80.0 mm`, `PANNIER_END_DIA = 16.0 mm`.
- `DROPOUT_INNER_SPAN = 184.0 mm` (`|Y_inner| = 92.00 mm` flat inner faces), lower M5 hole at `u = -406.6 mm` (`418.0 mm` standard crown-to-eyelet), upper M5 hole at `u = -391.6 mm` (`15.0 mm` c-c).
- `STAY_PIVOT_SPAN = 351.0 mm`, `STAY_HEIGHT = 16.0 mm`, `STAY_FRONT_TONGUE_THICK = 8.0 mm`.
- Both modular options share `U_SPLIT = -225.0 mm` and the sculpted `13.4 × 22.6 mm` (`R2.6 mm` perimeter-filleted) dropout shoe.

### 2. Coordinate Systems
- **Arch-frame builders (`*_in_frame`)**: `X` = longitudinal leg axis `u` (crown apex `+11.4`, top pivot `0.0`, split `-225.0`, lower dropout eyelet `-406.6`); `Y` = lateral (`+Y` Left, `-Y` Right); `Z` = fore-aft `w` centered at `0`.
- **Printable `@model` parts**: Shifted to sit flat on `Z >= 0` for FDM slicing (ASA arches/feet/stay flat in XY; `95A TPU` sleeves standing vertically on `Z = 0`).
- **Full assemblies**: Rotate arch-frame parts by `-(90 - ARCH_RAKE_DEG) = -72.5°` about `Y` into bike coordinates (`+X` rear, `+Z` up, `min Z = 0`), mate `carbon_top_stay_asa_strong` at the top pivot with `bd.RevoluteJoint("arch_pivot", ..., angular_range=(-10.0, 45.0))`, and register `mechanism_state` poses `level` (`0°`), `seat_low` (`-10°`), and `seat_high` (`+15°`).

### 3. FDM Design & Hardware Rules
- **Build plate**: `354 × 370 mm`. Verification scripts assert `< 350 × 366 mm` for individual arch/foot parts; the top stay (`372.5 × 90.0 mm`) prints flat rotated `35°` diagonally.
- **No internal supports**: Keep internal roofs/grooves self-supporting (`>= 45°`, e.g. Gothic-stadium arch, `45°` V-keys, `51.3°` pannier tapers, `0 mm²` overhang warnings on TPU sleeves).
- **Universal TPU sleeves**: Both `carbon_arch_tpu_bumper` and `carbon_arch_tpu_bumper_optb` must preserve exact `det = +1` rigid-body symmetry so one file prints `2×` and fits both Left and Right legs without mirroring.
- **M5 hardware**: Clearance holes `Ø5.4 mm`; brass heatset insert bores `Ø6.4 mm` (`9.0 mm` depth on upper arch/panniers, `7.8 mm` on Option A feet, `5.7 mm` short inserts on Option B feet with `1.45 mm` captive stop wall).
- **ASA chemical safety**: In any documentation or build instructions, never recommend liquid anaerobic threadlockers (Loctite 242/243/262) on ASA (causes stress cracking); specify plastic-safe dry-film **Vibra-Tite VC-3**.
- **Materials**: Assign `plastics.asa(process=fdm(layer_height_mm=0.2))` or `plastics.tpu(process=fdm(layer_height_mm=0.2))` via `bd_materials`.

### 4. OCCT / `build123d` Conventions & Gotchas
- **Cross-module parameter coupling**: Option B modules import `MOD_*` / `FOOT_*` `model.param(...)` objects from Option A modules (`carbon_arch_asa_modular.py`, `carbon_arch_asa_modular_feet.py`), and both options import `STRONG_FOOT_*` / `_aero_section_face` from `carbon_arch_asa_strong.py`. Check all importers before renaming constants or helpers.
- **Avoid B-spline mirror inversions**: Prefer generating Left (`+Y`) and Right (`-Y`) from a shared continuous master solid (as done in Option B `build_optb_foot_in_frame`). When using `bd.mirror` or multi-split `BRepAlgoAPI_Fuse`, always clean with `ShapeFix_Shape` and verify both `solid.is_valid` and `cad.build123d.is_sound(solid)`.
- **Memoization**: Keep `@memo` on heavy geometry builder functions (`build_*_in_frame`, `build_tpu_*`, `build_smooth_optb_master_u_arch`) so multi-pose verification and batch exports stay fast.
- **Diagram scripts**: `docs/make_modular_guide_diagrams.py` contains hardcoded absolute paths (`ART_DIR`, `MOD_IMG_DIR`, `OLD_IMG_DIR`); update those paths before running it.

---

## Standard Workflow for CAD Changes

1. Edit the relevant parametric module(s) in `src/`.
2. Run the corresponding verification script (`cad run checks/verify_modular.py` and/or `cad run option_b_v_step_lap/setup_optb_and_export.py verify`) and confirm:
   - Single valid, sound solid per part (`is_valid`, `is_sound`).
   - Bed-fit bounds pass.
   - `overlap_volume < 0.01 mm³` (`0.00000` nominal) across `level`, `seat_low`, and `seat_high` for both `with_mounts` and `no_mounts`, and shoulder seating gap `< 0.02 mm`.
3. Run `cad model dfm` on modified printable parts to confirm no new FDM errors or overhang regressions.
4. Keep exported files in sync with `src/`: re-run `cad run src/exports.py` (Option A) and/or `cad run option_b_v_step_lap/setup_optb_and_export.py verify` (Option B) after geometry changes, and update docs/tables (`README.md`, `MODULAR_ASA_TPU_RACK_GUIDE.md`, `option_b_v_step_lap/OPTION_A_VS_OPTION_B_COMPARISON.md`) if dimensions, part counts, or variants change.
5. For structural changes, re-run the affected CalculiX FEA studies so `FEA/*/result.json` and stress plots stay accurate.
