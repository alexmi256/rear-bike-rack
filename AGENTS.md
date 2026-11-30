# AGENTS.md

Guidance for AI coding and CAD agents working in this repository.

## Project Overview

This repository contains the parametric CAD source, automated geometry checks, CalculiX linear-static FEA studies, engineering guides, and 3D-printable exports (`3MF`, `STL`, `STEP`, `GLB`) for a **Highend Carbon Pannier Rack-compatible direct-mount rear bicycle pannier rack** designed for FDM printing in **ASA** + **95A TPU** on a **`354 × 370 mm`** build plate.

- **Active Standard Build (repo root `STEP/`, `STL/`, `3MF/`, `GLB/`, `FEA/`, `docs/images/`) — Smooth Dual-V-Key Stepped Half-Lap (originally developed as Smooth Option B):** Flush, zero-bulge `13.9 mm` continuous leg split at `U_SPLIT = -225.0 mm` with an interlocking Dual-`45°`-V-Key stepped half-lap (`M5 × 12 mm` bolts, `M5 × 5.7 mm` short inserts behind a `1.45 mm` captive stop wall) and a sleek OEM-style tapered slip-on `95A TPU` bumper sleeve (`carbon_arch_tpu_bumper_optb`). Includes Standard (`0 mm` → `418 mm`) and Tall (`+20 mm` → `438 mm`) feet, with-mounts and no-mounts upper arches, and the reinforced A-truss top wishbone stay (`carbon_top_stay_asa_strong`). Master manual: `MODULAR_ASA_TPU_RACK_GUIDE.md`.
- **Archived Option A (`archive/v3_option_a_mortise_tenon/`):** Former primary build using a recessed Gothic-stadium mortise & tenon joint (`40.0 mm` tenon in `360°` female socket, double-shear `M5 × 22 mm` bolts, `M5 × 8 mm` inserts) with a snap-on `95A TPU` bumper sleeve (`carbon_arch_tpu_bumper`), including `-20 / 0 / +20 mm` feet. Full archived guide: `archive/v3_option_a_mortise_tenon/MODULAR_ASA_TPU_RACK_GUIDE.md`; head-to-head comparison: `archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md`.

> **Physical status**: A test print of the smooth arch and feet has been completed and the Dual-V-Key lap joint fits well (motivating its promotion to the standard model). Full structural ASA prints and on-bike testing have not yet been completed. Active backlog items include smoothing/fixing pannier mount geometry, measuring real bike dropout dimensions, adding short (`-20 mm`) legs for the standard smooth arch, test-printing the seatstay-to-arch hinge joint, and designing the seatpost connection interface.

---

## Toolchain & Commands

**Always use `cad run` (from the `text-to-cad` CLI) instead of bare `python3`** to run CAD, verification, export, or FEA helper scripts. `build123d`, `bd_materials`, `OCP`, and `cad` are installed in the managed `cad` environment, not the system `python3`.

### Geometry, Clearance & Bed-Fit Verification

```bash
# Active Standard Build (Smooth Dual-V-Key Lap): B-rep validity, is_sound, 354x370 bed fit,
# 0 mm^3 overlap across 3 poses (with/without mounts), and 0 / +20 mm foot offset checks
cad run checks/verify_optb.py

# Archived Option A (Mortise & Tenon) regression check
cad run checks/verify_modular.py

# Legacy v1 (1:1 OEM carbon replica) & v2 (1-piece reinforced ASA) regression check
cad run checks/verify_rack.py
```

### Exporting Deliverables

```bash
# Active Standard Build: exports all 10 active models (9 Smooth optb models + top stay)
# to root STEP/, GLB/, STL/, 3MF/
cad run src/exports.py
```

Mesh exports use `tolerance=0.02, angle=5` for `.stl` and `.3mf`.

### Running Individual Models & `cad model` Inspection / DFM / FEA

Running any model script in `src/` registers its `@model` document(s) in the `cad` engine and prints their document IDs:

```bash
cad run src/carbon_arch_asa_optb.py
cad model dfm <DOC_ID>
cad model interference <DOC_ID> --pose level --pose seat_low --pose seat_high
cad model snapshot <DOC_ID>
```

### CalculiX FEA Studies

Structural FEA intentionally **excludes the non-structural `95A TPU` sleeves** and solves only the 4-piece bonded ASA frame (`src/carbon_rack_assembly_asa_optb.py` → `optb_asa_structural_frame`) plus isolated foot and upper-arch joint studies.

```bash
# Summarize active standard FEA results side-by-side with archived Option A
cad run FEA/setup_optb_studies.py summary

# Summarize archived Option A FEA results directly
cad run archive/v3_option_a_mortise_tenon/FEA/setup_modular_studies.py summary
```

When regenerating `study.json` files via `FEA/setup_optb_studies.py {parts|assy}`, first dump face listings from `cad model solve <DOC_ID>` (without `--study`) into the expected `_b_*.txt` scratch files inside `FEA/`, then solve with `cad model solve <DOC_ID> --study <dir>/study.json --out <dir>`. Keep `mesh.size_mm` consistent (`15.1293` assembly, `10.5` upper arch, `6.5` foot) for apples-to-apples comparisons against archived studies.

---

## Repository Layout

| Path | Role |
| :--- | :--- |
| `src/rack_spec.py` | Single source of truth for reverse-engineered Highend Carbon Pannier Rack mounting datums |
| `src/carbon_arch_asa_optb.py` | **Active Standard** smooth upper arch (`with_pannier_mounts=True/False`) and master U-arch solid |
| `src/carbon_arch_asa_optb_feet.py` | **Active Standard** smooth lower feet (`0 / +20 mm`; `-20 mm` short feet not yet exported) |
| `src/carbon_arch_tpu_bumper_optb.py` | **Active Standard** universal OEM-style tapered slip-on `95A TPU` bumper sleeve |
| `src/carbon_rack_assembly_asa_optb.py` | **Active Standard** 6-piece assemblies (`with_mounts` and `no_mounts`) + `optb_asa_structural_frame` (4-part FEA) |
| `src/carbon_top_stay_asa_strong.py` | **Active Standard** reinforced A-truss top wishbone stay (shared with archived v2/v3 builds) |
| `src/exports.py` | Batch exporter for the 10 active standard deliverables to root `STEP/`, `GLB/`, `STL/`, `3MF/` |
| `src/carbon_arch_asa_modular.py`, `src/carbon_arch_asa_modular_feet.py`, `src/carbon_arch_tpu_bumper.py`, `src/carbon_rack_assembly_asa_modular.py` | Archived Option A source modules; **do not delete** — active Smooth `optb` modules import shared `model.param` constants (`MOD_*`, `FOOT_*`, `TPU_CLEARANCE`, `U_SPLIT`) from them |
| `src/carbon_arch.py`, `src/carbon_top_stay.py`, `src/carbon_rack_assembly.py`, `src/carbon_arch_asa_strong.py`, `src/carbon_rack_assembly_asa_strong.py`, `src/carbon_top_stay_drawing.py` | Legacy v1/v2 CAD models & drawing; **do not delete** `carbon_arch_asa_strong.py` because active modules import `STRONG_FOOT_*` and `_aero_section_face` from it |
| `checks/` | Automated B-rep, bed-fit, clearance, and foot-offset verification (`verify_optb.py` active; `verify_modular.py` & `verify_rack.py` archived regression checks) |
| `FEA/` | Active standard Smooth Dual-V-Key CalculiX 2.23 studies (`optb_*`), results, and `setup_optb_studies.py` |
| `docs/images/` | Active standard CAD renders, TPU cutaway views, top-stay blueprint, and CalculiX FEA stress plots |
| `archive/` | Frozen historical builds: `v1_oem_1to1_replica/`, `v2_one_piece_asa_strong/`, `v3_option_a_mortise_tenon/` (exports, FEA, docs, and `OPTION_A_VS_OPTION_B_COMPARISON.md`), `legacy_docs_images/`, and `CAD_EVOLUTION_HISTORY_V1_TO_V3.md` — leave untouched unless asked |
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
- Split datum `U_SPLIT = -225.0 mm` and sculpted `13.4 × 22.6 mm` (`R2.6 mm` perimeter-filleted) dropout shoe.

### 2. Coordinate Systems
- **Arch-frame builders (`*_in_frame`)**: `X` = longitudinal leg axis `u` (crown apex `+11.4`, top pivot `0.0`, split `-225.0`, lower dropout eyelet `-406.6`); `Y` = lateral (`+Y` Left, `-Y` Right); `Z` = fore-aft `w` centered at `0`.
- **Printable `@model` parts**: Shifted to sit flat on `Z >= 0` for FDM slicing (ASA arches/feet/stay flat in XY; `95A TPU` sleeve standing vertically on `Z = 0` with wider top end down).
- **Full assemblies**: Rotate arch-frame parts by `-(90 - ARCH_RAKE_DEG) = -72.5°` about `Y` into bike coordinates (`+X` rear, `+Z` up, `min Z = 0`), mate `carbon_top_stay_asa_strong` at the top pivot with `bd.RevoluteJoint("arch_pivot", ..., angular_range=(-10.0, 45.0))`, and register `mechanism_state` poses `level` (`0°`), `seat_low` (`-10°`), and `seat_high` (`+15°`).

### 3. FDM Design & Hardware Rules
- **Build plate**: `354 × 370 mm`. Verification scripts assert `< 350 × 366 mm` for individual arch/foot/TPU parts; the top stay (`372.5 × 90.0 mm`) prints flat rotated `35°` diagonally.
- **No internal supports**: Keep internal roofs/grooves self-supporting (`>= 45°`, e.g. `45°` V-keys, `51.3°` pannier tapers, `0 mm²` overhang warnings on the TPU sleeve).
- **Universal TPU sleeve**: `carbon_arch_tpu_bumper_optb` must preserve exact `det = +1` rigid-body symmetry so one file prints `2×` and fits both Left and Right legs without mirroring.
- **M5 hardware**: Clearance holes `Ø5.4 mm`; opposing-helical brass heatset insert bores are `Ø6.4 × 16.5 mm` (+ `3.5 mm` relief) for `M5 × 15 mm` (`Ø7.0 mm` OD) inserts on the active Smooth upper arch pivot/panniers (paired with `M5 × 22–25 mm` pivot bolts), and `Ø7.4 × 5.7 mm` behind a `1.45 mm` captive stop wall (`0.25 mm` stepped shoulder) for `M5 × 5.7 mm` (`Ø8.0 mm` OD) short inserts on active Smooth feet (paired with `M5 × 12 mm` lap screws).
- **ASA chemical safety**: In any documentation or build instructions, never recommend liquid anaerobic threadlockers (Loctite 242/243/262) on ASA (causes stress cracking); specify plastic-safe dry-film **Vibra-Tite VC-3**.
- **Materials**: Assign `plastics.asa(process=fdm(layer_height_mm=0.2))` or `plastics.tpu(process=fdm(layer_height_mm=0.2))` via `bd_materials`.

### 4. OCCT / `build123d` Conventions & Gotchas
- **Cross-module parameter coupling**: Active Smooth `optb` modules import `MOD_*` / `FOOT_*` / `TPU_CLEARANCE` `model.param(...)` objects from `carbon_arch_asa_modular.py`, `carbon_arch_asa_modular_feet.py`, and `carbon_arch_tpu_bumper.py`, and also import `STRONG_FOOT_*` from `carbon_arch_asa_strong.py`. Check all importers before renaming constants or helpers.
- **Avoid B-spline mirror inversions**: Generate Left (`+Y`) and Right (`-Y`) from a shared continuous master solid (as done in `build_optb_foot_in_frame`). When using `bd.mirror` or multi-split `BRepAlgoAPI_Fuse`, always clean with `ShapeFix_Shape` and verify both `solid.is_valid` and `cad.build123d.is_sound(solid)`.
- **Memoization**: Keep `@memo` on heavy geometry builder functions (`build_*_in_frame`, `build_tpu_*`, `build_smooth_optb_master_u_arch`) so multi-pose verification and batch exports stay fast.
- **File naming**: Active deliverables retain the `_optb` stem (`carbon_arch_asa_optb_*`, `carbon_arch_tpu_bumper_optb`, `carbon_rack_assembly_asa_optb*`) to match FEA part labels and avoid confusion with archived Option A `_modular_` files in slicers.

---

## Standard Workflow for CAD Changes

1. Edit the relevant parametric module(s) in `src/`.
2. Run `cad run checks/verify_optb.py` (and `cad run checks/verify_modular.py` if shared parameters changed) and confirm:
   - Single valid, sound solid per part (`is_valid`, `is_sound`).
   - Bed-fit bounds pass.
   - `overlap_volume < 0.01 mm³` (`0.00000` nominal) across `level`, `seat_low`, and `seat_high` for both `with_mounts` and `no_mounts`, and shoulder seating gap `< 0.02 mm`.
3. Run `cad model dfm` on modified printable parts to confirm no new FDM errors or overhang regressions.
4. Keep exported files in sync with `src/`: re-run `cad run src/exports.py` after geometry changes, and update docs/tables (`README.md`, `MODULAR_ASA_TPU_RACK_GUIDE.md`) if dimensions, part counts, or variants change. Use standard GitHub Flavored Markdown images/tables in repository `.md` files (never non-standard fenced `carousel` / `<!-- slide -->` blocks).
5. For structural changes, re-run the affected CalculiX FEA studies so `FEA/*/result.json` and stress plots stay accurate.
