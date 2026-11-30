# Smooth Modular ASA + 95A TPU Pannier Rack — Engineering, CAD & Build Guide

This standalone manual documents the **active standard build** of the Highend Carbon Pannier Rack-compatible direct-mount rear pannier rack: the **6-Piece Smooth Dual-V-Key Stepped Half-Lap ASA + OEM-Style Tapered Slip-On `95A TPU` Bumper Sleeve System** (`carbon_rack_assembly_asa_optb`, originally developed and test-printed as **Smooth Option B**).

> [!NOTE]
> Earlier design iterations have been archived in [`./archive/`](./archive/) so the root workspace, [`./3MF/`](./3MF/), [`./STL/`](./STL/), [`./STEP/`](./STEP/), [`./GLB/`](./GLB/), [`./docs/images/`](./docs/images/), and [`./FEA/`](./FEA/) directories contain only files pertaining to this active standard build:
> - **v1 (`1:1` OEM Carbon Replica)** & **v2 (1-Piece Reinforced ASA):** [`./archive/v1_oem_1to1_replica/`](./archive/v1_oem_1to1_replica/), [`./archive/v2_one_piece_asa_strong/`](./archive/v2_one_piece_asa_strong/), and [`./archive/CAD_EVOLUTION_HISTORY_V1_TO_V3.md`](./archive/CAD_EVOLUTION_HISTORY_V1_TO_V3.md).
> - **v3 / Option A (Recessed Gothic-Stadium Mortise & Tenon + Snap-On TPU Cuff):** [`./archive/v3_option_a_mortise_tenon/`](./archive/v3_option_a_mortise_tenon/) (complete manual at [`MODULAR_ASA_TPU_RACK_GUIDE.md`](./archive/v3_option_a_mortise_tenon/MODULAR_ASA_TPU_RACK_GUIDE.md) and head-to-head engineering/FEA comparison at [`OPTION_A_VS_OPTION_B_COMPARISON.md`](./archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md)).

---

## 1. System Architecture & Bill of Printable Parts

By cutting an interlocking **`44.3 mm` Dual-`45°`-V-Key stepped half-lap** directly into the smooth continuous **`13.86 × 29.95 mm → 13.49 × 27.75 mm`** arch leg at the authentic OEM lower pannier rub-guard datum (`u = -225.0 mm`), and pairing it with a closed `360°` **OEM-style tapered slip-on `95A TPU` bumper sleeve**, this architecture delivers:
1. **Flush OEM-Smooth Silhouette (`-41.5%` Slimmer Bumper, `~50 g` Lighter Than Option A):** Zero raised ASA bumper bulge and zero retention collars. Bare ASA leg width is `13.9 mm` completely flush; with the `95A TPU` sleeve installed, the outer bumper measures just **`18.7 × 33.9 × 60.0 mm`**.
2. **Fits `354 × 370 mm` Build Plates Flat (`0` Internal Supports):** The entire `Upper Arch` plus both `Left` and `Right` replaceable lower feet fit flat together on a single `354 × 370 mm` ASA plate, preserving continuous `XY` perimeter fiber paths around the crown bend, pannier mounts, V-key half-laps, and dropout shoes.
3. **Self-Retention Tapered `95A TPU` Bumper + Captive Bolt Cover:** Two identical universal `95A TPU` sleeves (`~11.7 g` each, `0` print supports) slide up from the narrower `22.6 mm` dropout shoes and wedge snugly onto the leg's natural `30.3 → 27.3 mm` taper with **zero 3M tape and zero ASA collars**—hiding the lap seam and `M5 × 12 mm` screw heads inside an internal relief channel while wrapping both lap halves in elastic hoop tension.
4. **Frame-Size Modularity (`0 / +20 mm` Swappable Feet):** Swapping between standard `700c` road/gravel (`418 mm` arch) and `+20 mm` Tall `29er` / high-clearance (`438 mm` arch) frames only requires printing a `~56–63 g` pair of lower feet (`-20 mm` Short feet are on the roadmap).

| With Pannier Mounts & OEM TPU Bumpers | Side-Quarter Profile With TPU Bumpers |
| :---: | :---: |
| ![Assembled Smooth Standard Rack — With Pannier Mounts & OEM TPU Bumpers](docs/images/optb_assy_with_tpu_preview.png) | ![Assembled Smooth Standard Rack — Side-Quarter Profile With TPU Bumpers](docs/images/optb_assy_with_tpu_side.png) |

| No-Mounts Variant (Top-Deck / Trunk-Bag Setup) | Bare Flush ASA Arch Without TPU Sleeves |
| :---: | :---: |
| ![Assembled Smooth Standard Rack — No-Mounts Variant (Top-Deck / Trunk-Bag Setup)](docs/images/optb_assy_no_mounts_preview.png) | ![Assembled Smooth Standard Rack — Bare Flush ASA Arch Without TPU Sleeves](docs/images/optb_assy_side.png) |

### Active Printable Deliverables (`./3MF/`, `./STL/`, `./STEP/`, `./GLB/`)

*(Note: Model filenames retain their `_optb` identifier to keep exact provenance with the CAD modules and CalculiX FEA files and prevent accidental part mixing with archived Option A `_modular_` files in slicers.)*

| Component | File Base Name | Material | Qty | Print Bounds (`X × Y × Z`) | Est. Solid Mass |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1A. Smooth Upper Arch (With Mounts)** | `carbon_arch_asa_optb_upper` | **ASA** | `1×` | `279.9 × 191.9 × 80.0 mm` | `~336 g` solid |
| **1B. Smooth Upper Arch (No Mounts)** | `carbon_arch_asa_optb_upper_no_mounts` | **ASA** | Alt `1×` | `279.9 × 191.9 × 37.8 mm` | `~303 g` solid (`-52.7%` Z-height) |
| **2. Standard Left Foot (`0 mm`)** | `carbon_arch_asa_optb_foot_left` | **ASA** | `1×` | `193.1 × 28.2 × 30.0 mm` | `~56 g` solid (`418.0 mm` arch) |
| **3. Standard Right Foot (`0 mm`)** | `carbon_arch_asa_optb_foot_right` | **ASA** | `1×` | `193.1 × 28.2 × 30.0 mm` | `~56 g` solid (`418.0 mm` arch) |
| **4. Universal OEM-Style Bumper Sleeve** | `carbon_arch_tpu_bumper_optb` | **`95A TPU`** | `2×` | `18.7 × 33.9 × 60.0 mm` | `~11.7 g` each (`~23.4 g` pair) |
| **5. A-Truss Top Wishbone Stay** | `carbon_top_stay_asa_strong` | **ASA** | `1×` | `372.5 × 90.0 × 16.0 mm` | `~124 g` solid |
| *Alt: Tall Feet (`+20 mm`)* | `carbon_arch_asa_optb_foot_{left,right}_tall_p20` | **ASA** | Opt. | `213.1 × 28.2 × 30.0 mm` | `~63 g` solid each (`438.0 mm` arch) |
| *Reference Assemblies* | `carbon_rack_assembly_asa_optb[_no_mounts]` | Multi | Ref | `402.1 × 210.8 × 426.0 mm` (`382.0 × 210.8 × 419.6`) | `~596 g` (`~563 g` no-mounts); do not slice directly |

---

## 2. Assembled Bike-Frame Datums & Print-Bed Layout

### Global Assembled Reference Coordinates (`src/rack_spec.py`)
All mounting interfaces preserve `100%` drop-in compatibility with Highend Carbon Pannier Rack direct-mount hardware and standard pannier hooks:
- **Arch Rake Angle (`ARCH_RAKE_DEG`):** `17.5°` tilted forward from vertical (`cos 17.5° = 0.9537`, `sin 17.5° = 0.3007`).
- **Crown-to-Dropout Span (Standard `0 mm` Feet):** `418.0 mm` along the raked arch plane (`u = +11.4 mm` crown apex down to `u = -406.6 mm` lower M5 dropout eyelet; `398.5 mm` vertical height above lower dropout center).
- **Direct-Mount Inner Dropout Spacing (`DROPOUT_INNER_SPAN`):** `184.0 mm` (`Y = ±92.00 mm` flat inner faces; `210.8 mm` outer span across the `13.4 × 22.6 mm` sculpted `R2.6 mm` perimeter-filleted dropout shoes—providing a smooth C2 transition from the aero leg shaft with `17.4 mm`-wide flat clamping faces for `Ø15 mm` DIN 9021 stainless fender washers).
- **Direct-Mount Frame Dropout Holes:** `2× Ø5.4 mm` M5 clearance bores per foot at `u = -406.6 mm` (lower) and `u = -391.6 mm` (upper, `15.0 mm` center-to-center spacing along the leg).
- **Pannier Cross-Tube Datum (`PANNIER_U`):** `u = -61.0 mm` below the top wishbone pivot axis; `111.0 mm` lateral center-to-center spacing (`Y = ±55.50 mm`); `80.0 mm` fore-aft bar length (`w = ±40.0 mm`); `Ø16.0 mm` outer clamping stubs (`15.0 mm` long per end) stepping via `51.3°` self-supporting tapers (`R2.8 mm` concave root fillets) into a `Ø21.6 mm` reinforced central collar.
- **Top Wishbone Stay Datum (`STAY_PIVOT_SPAN`):** `351.0 mm` center-to-center from front seatpost M5 clevis (`8.0 mm` tongue width) to rear arch pivot axis (`74.0 mm` inner / `90.0 mm` outer lug span; `RevoluteJoint` articulation range `-10°` to `+45°`).

### 3-Plate Print Strategy on a `354 × 370 mm` Bed
1. **Plate 1 (ASA — Smooth Arch & Feet Together):** Place `carbon_arch_asa_optb_upper` (or `_no_mounts`, `279.9 × 191.9 mm`) flat on `Z = 0` alongside `carbon_arch_asa_optb_foot_left` and `carbon_arch_asa_optb_foot_right` (`193.1 × 28.2 mm` each). Fits comfortably inside `354 × 370 mm` with zero internal supports.
2. **Plate 2 (ASA — Top Wishbone Stay):** Place `carbon_top_stay_asa_strong` (`372.5 × 90.0 × 16.0 mm`) flat on `Z = 0` **rotated `35°` diagonally** across the `354 × 370 mm` bed (`372.5 cos 35° + 90.0 sin 35° = 356.8 mm < 370 mm`; `372.5 sin 35° + 90.0 cos 35° = 287.4 mm < 354 mm`).
3. **Plate 3 (`95A TPU` — Universal OEM-Style Bumper Sleeves):** Print `2×` `carbon_arch_tpu_bumper_optb` (`18.7 × 33.9 × 60.0 mm`) standing vertically on `Z = 0` with the **wider top end (`s = -7.0 mm`) down on the build plate** (`0 mm²` overhangs under `45°`, `0` supports).

### Swappable Lower Foot Sizing Table (`foot_length_offset_mm`)

| Variant | `foot_length_offset_mm` | Printable Foot Length | Assembled Arch Span (`u`) | Vertical Drop (`Z`) | Target Bike / Tire Clearance |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Standard (`0 mm`)** | `0.0 mm` | `193.1 mm` | `418.0 mm` | `398.5 mm` | OEM Highend Carbon Pannier Rack baseline (`700×35–45c` road & gravel) |
| **Tall (`+20 mm`)** | `+20.0 mm` | `213.1 mm` | `438.0 mm` | `417.7 mm` | `29er` MTB / Bikepacking (`29×2.2–2.4"` high clearance) |

*(A `-20 mm` Short foot variant can also be generated parametrically via `foot_length_offset_mm=-20.0` in [`src/carbon_arch_asa_optb_feet.py`](./src/carbon_arch_asa_optb_feet.py) while keeping `DROPOUT_INNER_SPAN = 184.0 mm` constant; adding dedicated pre-exported `-20 mm` Short foot deliverables is tracked in the `README.md` TODO list.)*

---

## 3. Component Schematics & CAD Specifications

### 3.1 Smooth Upper Arch (`src/carbon_arch_asa_optb.py`)

| Smooth Upper Arch — With Pannier Mounts (`80.0 mm` Z) | Smooth Upper Arch — No-Mounts Variant (`37.8 mm` Z, `-52.7%` Print Height) |
| :---: | :---: |
| ![Smooth Upper Arch — With Pannier Mounts (`80.0 mm` Z)](docs/images/optb_upper_arch_iso.png) | ![Smooth Upper Arch — No-Mounts Variant (`37.8 mm` Z, `-52.7%` Print Height)](docs/images/optb_upper_no_mounts_iso.png) |

> [!TIP]
> **Choosing Between `carbon_arch_asa_optb_upper` vs. `carbon_arch_asa_optb_upper_no_mounts`:**
> Both upper arches share **100% identical** Dual-V-Key outer laps and `Ø16.0 mm` top wishbone pivot bosses—so they interchange freely on the same lower feet, `95A TPU` sleeves, and top stay. If you only run a top trunk/AeroPack bag (or strap drybags directly to the arch legs), `carbon_arch_asa_optb_upper_no_mounts` cuts print Z-height from **`80.0 mm` down to `37.8 mm`**, drastically reduces external build-plate-only support material, and requires `4` fewer `M5` brass heatset inserts (`6×` total for the whole rack instead of `10×`).

- **Continuous Smooth Master U-Arch Spine (`u = -1.1 mm` to `u = -383.6 mm`, split cleanly at `U_SPLIT = -225.0 mm`):**

| Station `u` (mm) | Centerline `±Y` (mm) | Lateral Thickness `th` (mm) | Fore-Aft Chord `ch` (mm) | Section Type |
| :---: | :---: | :---: | :---: | :--- |
| `-1.1` | `0.0` | `25.0` | `34.0` | Smooth aero crown apex |
| `-6.5` | `13.5` | `21.0` | `35.0` | Upper shoulder |
| `-16.5` | `24.5` | `18.4` | `36.4` | Upper blend |
| `-31.0` | `34.8` | `17.4` | `37.6` | Pre-pannier |
| `-61.0` | `48.4` | `16.6` | `38.0` | Pannier mount level (`Y_pan = ±55.5 mm`) |
| `-105.0` | `61.9` | `15.5` | `36.0` | Mid-upper leg |
| `-160.0` | `73.9` | `14.6` | `33.2` | Pre-lap leg |
| `-220.0` | `83.4` | `13.9` | `30.2` | Enters `U_SPLIT = -225.0 mm` Dual-V-Key lap |
| `-280.0` | `90.3` | `13.5` | `27.2` | Lower smooth leg (below `s = 44.3 mm` lap step) |
| `-335.0` | `95.3` | `13.4` | `24.6` | Pre-shoe transition |
| `-383.6` | `98.7` | `13.4` | `22.6` | Sculpted `R2.6 mm` dropout shoe (`|Y_inner| = 92.00 mm`) |

- **Top Wishbone Pivot Bosses (`u = 0, w = 0`):** `74.0 mm` span (`Y = ±37.0 mm`), `Ø16.0 mm` outer boss diameter (`4.8 mm` radial wall around `Ø6.4 × 16.5 mm` M5 heatset insert bore + `Ø5.0 × 3.5 mm` thread relief to `20.0 mm` total depth; `34.0 mm` solid core between left/right bores), flaring via `R2.5 mm` concave root fillets into a `Ø21.2 mm` central crown bar.
- **Reinforced Pannier Cross-Tubes (`u = -61.0 mm, Y = ±55.5 mm`):** `80.0 mm` total fore-aft length (`w = -40.0 .. +40.0 mm`); `Ø16.0 mm` hook-clamping ends (`|w| = 25.0 .. 40.0 mm`) tapering at `51.3°` (`R2.8 mm` fillet) into a `Ø21.6 mm` central sleeve (`|w| ≤ 21.5 mm`) joined to the leg by a `39 → 48 mm` aerodynamic fairing; `4×` blind `Ø6.4 × 16.5 mm` M5 heatset insert bores (`+3.5 mm` `Ø5.0` relief to `20.0 mm`, leaving a solid `40.0 mm` central core so `M5 × 15 mm` inserts bridge past the `14.0 mm` Z-layer root fillet).

### 3.2 A-Truss Top Wishbone Stay (`src/carbon_top_stay_asa_strong.py`)

![A-Truss Top Wishbone Stay Blueprint](docs/images/mod_blueprint_3_top_stay_atruss.png)

![Reinforced Top Wishbone Stay CAD View](docs/images/strong_stay_top.png)

- **Overall Envelope:** `372.5 mm` (`X = -9.5 .. +363.0 mm`) × `90.0 mm` (`Y = ±45.0 mm`) × `16.0 mm` (`Z = 0 .. 16.0 mm`), `0 mm²` overhangs under `45°` (`47.7°` nose/tail end bevels: `3.4 × 3.8 mm`).
- **Front Seatpost Clevis Tongue:** `8.0 mm` wide (`Y = ±4.0 mm` from `X = -9.5` to `+13.5 mm`) with `Ø5.4 mm` M5 transverse bore at `(X = 0, Z = 8.0 mm)` (`9.5 mm` front tip ligament) + `38.5 mm` solid Y-crotch gusset (`X = 13.5 .. 52.0 mm`, `R18 / R28 mm` outer fillets, `R9.5 mm` inner window fillet).
- **Twin Wishbone Blades & Mid-Span A-Truss Bridge:** `8.5 × 16.0 mm` rectangular blades (`2.24×` higher lateral `I_min` than `6.5 mm` carbon blades) tied together at `X = 178.0 .. 188.0 mm` by a `10.0 × 16.0 mm` crossbar (`R8.0 mm` fillets at all 4 window corners, `~9×` higher lateral buckling resistance).
- **Rear Pivot Lugs (`X = 351.0 mm`):** `74.0 mm` inner span (`Y = ±37.0 mm`), `90.0 mm` outer span (`Y = ±45.0 mm`, `8.0 mm` lug width), `Ø5.4 mm` M5 bore with shallow `Ø9.4 × 1.8 mm` outer counterbore leaving a **`6.2 mm` solid clamped lug web** (`12.0 mm` rear tip margin to `X = 363.0 mm`).

### 3.3 Smooth Dual-V-Key Lap Joint, Replaceable Feet & OEM-Style `95A TPU` Bumper Sleeve

| Smooth Standard Left Foot (`0 mm` → `418 mm` arch, Inner Dual-V-Key Lap) | Smooth Tall Left Foot (`+20 mm` → `438 mm` arch) |
| :---: | :---: |
| ![Smooth Standard Left Foot (`0 mm` → `418 mm` arch, Inner Dual-V-Key Lap)](docs/images/optb_foot_left_iso.png) | ![Smooth Tall Left Foot (`+20 mm` → `438 mm` arch)](docs/images/optb_foot_left_tall_p20_iso.png) |

| OEM-Style Tapered Slip-On `95A TPU` Bumper Sleeve (`18.7 × 33.9 × 60.0 mm`) | OEM-Style `95A TPU` Bumper Cutaway Showing Tapered Bore & M5 Screw-Head Channel |
| :---: | :---: |
| ![OEM-Style Tapered Slip-On `95A TPU` Bumper Sleeve (`18.7 × 33.9 × 60.0 mm`)](docs/images/optb_tpu_bumper_iso.png) | ![OEM-Style `95A TPU` Bumper Cutaway Showing Tapered Bore & M5 Screw-Head Channel](docs/images/optb_tpu_bumper_section.png) |

#### Structural Joint Specifications (`s = 0` at `u = -225.0 mm` to `s = 44.3 mm` at `u = -269.0 mm`)
1. **Flush Continuous Leg Cross-Section (Zero Bulge):**
   - Both Upper Arch and Lower Feet are sliced directly from the same continuous C2 master U-arch solid (`build_smooth_optb_master_u_arch`) for both Left (`+Y`) and Right (`-Y`) legs—eliminating mirrored B-spline artifacts and keeping the assembled bare ASA exterior completely smooth (`13.86 × 29.95 mm` tapering to `13.49 × 27.75 mm`).
2. **Upper Arch Outer Lap (`s = 0.0 .. +44.3 mm`):**
   - Retains the outer half (`x_local = +0.52 .. +6.85 mm`, `~6.33 mm` thick) with **twin self-supporting `45°` longitudinal V-grooves** at `Z = ±6.8 mm` (`1.40 mm` key height, `0.22 mm` seam X-clearance / `~0.16 mm` normal flank clearance).
   - Outer face features `2× Ø9.6 mm` shallow M5 screw-head spotfaces (`x_floor = +5.55 mm`, `~1.3 mm` deep) at **`s = 12.0 mm` and `s = 32.0 mm`** (`20.0 mm` c-c spacing), leaving a **`~5.03 mm` solid clamped ASA web** around the `Ø5.4 mm` clearance bores.
3. **Flush Axial Compression Shoulder (`s = 0.0 mm`):**
   - **`207.9 mm²` perpendicular mating shoulder per leg** (`415.8 mm²` total) paired with **`0.40 mm` bottom step relief** at `s = 44.3 mm` so downward cargo compression seats solidly on the flat `s = 0` shoulder without wedging the bottom step.
4. **Lower Foot Inner Lap & Captive-Shoulder Short M5 Inserts (`src/carbon_arch_asa_optb_feet.py`):**
   - Retains the inner `~7.05 mm` half (`x_local = -6.75 .. +0.30 mm`) with twin protruding self-supporting `45°` V-keys (`x_peak = +1.70 mm`) that lock lateral sway, fore-aft shear, and torsion across the lap.
   - **Captive-Shoulder Short M5 Insert Bores (`s = 12.0` & `32.0 mm`):** `2× Ø7.4 × 5.7 mm` bores (for `Ø8.0 mm` OD opposing-helical inserts) entering from the **inner (wheel-facing)** face and stopping behind a **`1.45 mm` solid ASA internal stop wall** (`0.25 mm` stepped shoulder → `1.20 mm` full `Ø5.4 mm` land)—so tightening the outer `M5 × 12 mm` screw pulls the brass insert *into* solid ASA compression over a `27.4 mm²` annular shoulder (`+75%` bearing area and `+31%` spin-out torque resistance vs. `Ø7.0 mm` OD).
5. **Universal OEM-Style Tapered Slip-On `95A TPU` Bumper Sleeve (`src/carbon_arch_tpu_bumper_optb.py`):**
   - Outer dimensions: **`18.71 × 33.87 × 60.00 mm`** (`s = -7.0 .. +53.0 mm`, `9,730 mm³` / `~11.7 g` each), featuring a thicker `2.8 mm` outer pannier rub pad, `1.9 mm` sleek side/inner walls, stealth-beveled `4.5 mm` lead-in/out rims, and an internal `1.4 mm`-deep M5 screw-head relief channel so button-head screws disappear flush inside the sleeve.
   - **Universal Left & Right Fit (`det = +1` symmetry):** Print `2×` of one file standing vertically on `Z = 0` (wider `s = -7.0 mm` top end down). Verified in `cad model dfm` (`TPU_SHORE_95A`, `0.4 mm` nozzle): **`0` errors, `0` warnings, `0 mm²` overhangs under `45°`, `0` supports, `1.20 mm` min wall**.
   - **Verified Assembly Clearance:** `0.00000 mm³` overlap across all 3 poses (`level`, `seat_low`, `seat_high`) for both `with_mounts` and `no_mounts`, with `0.096–0.18 mm` snug taper clearance over the smooth leg.

---

## 4. CalculiX 2.23 FEA Structural Load Ratings & Joint Verification

> [!IMPORTANT]
> **Linear Static FEA Scope & FDM Knockdown Note:** Linear static finite-element analysis (`CalculiX 2.23`, quadratic 10-node `C3D10` tetrahedra) models bulk isotropic elastic behavior (`Asa_GENERIC`: `E = 2,250 MPa` [range `1,900–2,600 MPa`], `ν = 0.375`, density `1.07 g/cm³`, evaluated against the conservative low-end bulk yield limit of **`40.0 MPa`** [range `40–50 MPa`]) on the **bare 4-part load-bearing ASA frame** (conservatively omitting any hoop-stiffening contribution from the `95A TPU` sleeves). It is a comparative structural sizing check, **not** a physical certification: real FDM prints exhibit `~55–65%` Z-interlayer tensile bond strength (`~22–26 MPa` across layers), infill stiffness knockdown, road-shock fatigue, and sustained bolt-clamp creep. Real-world payload ratings below already apply those FDM knockdown factors.

### Summary of All 5 CalculiX 2.23 Studies (`./FEA/optb_*/`)

| Study Folder | Load Case & Boundary Conditions | Mesh (`C3D10` Tets / DOF) | Applied vs. Reaction Force (`N`) | Peak von Mises (Gauss) | Safety Factor (vs. `40 MPa`) | Max Deflection (Plot Scale) | Peak Stress Location |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`optb_vertical_20kg`** | **4-Part ASA Frame:** `20 kg` (`196.2 N`) symmetric panniers + `1g` self-weight; clevis & `4×` dropout M5 bores fixed | `44,778` tets / `250,122` DOF | `[0, 0, -201.81]` / `[0, 0, +201.81]` | **`5.91 MPa`** (`4.85 MPa`) | **`6.77`** (`PASS`) | **`0.212 mm`** (`×160`) | Lower foot dropout-neck / bore edge; upper arch `2.44 MPa` (`SF 16.4`); lap `< 2.5 MPa` |
| **`optb_asymmetric_sway`** | **4-Part ASA Frame:** `10 kg` left bag + `0.3g` lateral sway + `0.5g` hard braking + `1g` gravity | `44,778` tets / `250,122` DOF | `[-51.86, 31.11, -103.71]` / `[+51.86, -31.11, +103.71]` | **`7.83 MPa`** (`8.28 MPa`) | **`5.11`** (`PASS`) | **`1.213 mm`** (`×28`) | Left M5 dropout bore edge; upper arch peak `2.66 MPa` (`SF 15.0`); lap `< 2.7 MPa` |
| **`optb_combined_25kg`** | **4-Part ASA Frame:** `16 kg` panniers (`157.0 N`) + `9 kg` top trunk bag (`88.3 N`) + `1g` gravity (`25 kg` total) | `44,778` tets / `250,122` DOF | `[0, 0, -250.86]` / `[0, 0, +250.86]` | **`13.05 MPa`** (`12.49 MPa`) | **`3.07`** (`PASS`) | **`1.265 mm`** (`×27`) | Top stay front seatpost M5 clevis (`top_stay`); lower foot `7.20 MPa` (`SF 5.55`) |
| **`optb_foot_lap_sway`** | **Isolated Left Foot:** `2×` dropout M5 bores fixed; `-115.0 N` axial + `31.0 N` sway + `25.0 N` braking on lap & `2× M5` bores | `18,386` tets / `97,341` DOF (`4.53 mm` refined) | `[-115.52, 31.00, 24.83]` / `[+115.52, -31.00, -24.83]` | **`15.45 MPa`** (`13.89 MPa`) | **`2.59`** (`PASS`) | **`3.389 mm`** (`×2.9`, unbraced) | Upper M5 frame dropout hole edge (`0` straightened tets; V-key lap `< 5 MPa`!) |
| **`optb_upper_lap_20kg`** | **Isolated Upper Arch (Zero-Shoulder Worst Case):** `20 kg` (`196.2 N`) hung *100% on the `4× Ø5.4 mm` outer lap M5 bores* + top pivot roller | `23,428` tets / `129,774` DOF | `[-190.26, 0, -59.99]` / `[+190.26, 0, +59.99]` | **`2.72 MPa`** (`2.54 MPa`) | **`14.71`** (`PASS`) | **`0.110 mm`** (`×160`) | Upper `Ø5.4 mm` M5 bolt bore in `5.03 mm` outer lap web |

*(For a full side-by-side FEA comparison against archived Option A, see [`archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md`](./archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md).)*

| `20 kg` Symmetric Panniers (`5.91 MPa` peak, `SF = 6.77`, `×160` scale) | `10 kg` Asymmetric Left Bag + `0.3g` Sway + `0.5g` Braking (`7.83 MPa` peak, `SF = 5.11`, `×28` scale) |
| :---: | :---: |
| ![CalculiX FEA — 20 kg Symmetric Panniers (`5.91 MPa` peak, `SF = 6.77`, `×160` scale)](docs/images/fea_optb_vertical_20kg_stress.png) | ![CalculiX FEA — 10 kg Asymmetric Left Bag + 0.3g Sway + 0.5g Braking (`7.83 MPa` peak, `SF = 5.11`, `×28` scale)](docs/images/fea_optb_asymmetric_sway_stress.png) |

| `25 kg` Combined Panniers + Top Bag (`13.05 MPa` peak at Clevis, `SF = 3.07`, `×27` scale) | Isolated Foot Lap & Bolt Check (`15.45 MPa` at Dropout Hole; Lap `< 5 MPa`) |
| :---: | :---: |
| ![CalculiX FEA — 25 kg Combined Panniers + Top Bag (`13.05 MPa` peak at Clevis, `SF = 3.07`, `×27` scale)](docs/images/fea_optb_combined_25kg_stress.png) | ![CalculiX FEA — Isolated Foot Lap & Bolt Check (`15.45 MPa` at Dropout Hole; Lap `< 5 MPa`)](docs/images/fea_optb_foot_lap_sway_stress.png) |

**Isolated Upper Arch Outer Lap Bolt-Bearing Check (`2.72 MPa` peak, `SF = 14.71`):**

![CalculiX FEA — Isolated Upper Arch Outer Lap Bolt-Bearing Check (`2.72 MPa` peak, `SF = 14.71`)](docs/images/fea_optb_upper_lap_20kg_stress.png)

### Key Engineering Takeaways & Safe Real-World Payload Limits
1. **Dropouts & Front Clevis Govern — Not the Lap Joint:** Across all 3 full-frame load cases, the Dual-V-Key half-lap remains below `2.7 MPa`. Even with zero shoulder contact (`optb_upper_lap_20kg`), the `5.03 mm` outer lap web sees just **`2.72 MPa` (`SF = 14.71`)** at `20 kg`.
2. **Safe Real-World FDM ASA Working Payload Ratings** *(accounting for `3–3.5×` pothole impact spikes, FDM Z-layer anisotropy, `55%` gyroid core, `45–55 °C` sun-soaked ASA creep, and `M5 × 12 mm` single-shear lap bolts secured with **Vibra-Tite VC-3** and wrapped by the `95A TPU` bumper sleeves)*:
   - **Paved Road / Commuting / Smooth Gravel:** **`12–15 kg` total** (`6–7.5 kg` per pannier; max **`5 kg`** on top stay deck).
   - **Light Gravel / Mixed Surface:** **`8–10 kg` total** (`4–5 kg` per pannier; max **`3 kg`** on top stay deck).
   - **Inspect First:** After heavy impacts or long rough rides, inspect the **front seatpost M5 clevis tongue**, the **lower M5 frame dropout shoes**, and the **`M5 × 12 mm` lap fastener preload**.

---

## 5. Slicer Settings, Hardware BOM & Step-by-Step Assembly

### 5.1 Recommended Slicer Settings

| Parameter | Structural Frame Parts (**ASA** — Plates 1 & 2) | OEM-Style Bumper Sleeves (**`95A TPU`** — Plate 3) |
| :--- | :--- | :--- |
| **Material** | UV-stabilized **ASA** (dried `4 h @ 65 °C` before printing) | **`95A` Shore A TPU** (dried `4 h @ 55 °C`) |
| **Layer Height / Nozzle** | **`0.20 mm`** (`0.4 mm` or `0.6 mm` nozzle) | **`0.20 mm`** (`0.4 mm` nozzle) |
| **Wall Loops (Perimeters)** | **`6` walls (`2.4 mm` solid shell)** — critical around V-key laps, spotfaces & M5 bores | **`3` walls (`1.2 mm` shell)** |
| **Top / Bottom Solid Layers** | **`6` top / `6` bottom (`1.2 mm`)** | **`4` top / `4` bottom (`0.8 mm`)** |
| **Infill** | **`55%` Gyroid** (or TPMS-FK; `100%` modifier around dropout shoes, laps & wishbone clevis optional) | **`20–25%` Gyroid** (preserves elastomeric cushion compliance) |
| **Temperatures** | Nozzle **`255–265 °C`**, Bed **`100–105 °C`**, Enclosed Chamber **`45–55 °C`** | Nozzle **`220–230 °C`**, Bed **`40–50 °C`** |
| **Part Cooling Fan** | **`0–15%`** (`25%` max on steep overhangs) for maximum Z-interlayer fusion | **`30–50%`** |
| **Supports** | **Build-plate-only Snug/Organic** under the rounded upper-arch underside; **`0` internal supports** inside V-key laps, bores, or top stay (`5 mm` outer brim recommended) | **None (`0` supports!)** — print standing upright on `Z = 0` (wider top end down) |

### 5.2 Complete Fastener & Heatset Insert Hardware BOM

| Qty | Fastener / Insert Specification | Location on Rack |
| :---: | :--- | :--- |
| **`6×`** *(or `2×` for no-mounts)* | **`M5 × 15 mm` (`Ø7.0 mm` OD) Opposing-Helical Knurled Brass Heatset Inserts** | Upper Arch: `2×` top wishbone pivot bosses (`Ø6.4 × 16.5 mm` bores, `+3.5 mm` relief) + `4×` pannier cross-tube ends (`Ø6.4 × 16.5 mm` bores, omitted on `no_mounts`; bridges past the `14–15 mm` Z-layer root) |
| **`4×`** | **`M5 × 5.7 mm` (or `M5 × 5.8 mm`, `Ø8.0 mm` OD) *Short* Opposing-Helical Knurled Brass Heatset Inserts** | Lower Feet (`2×` per foot): inner wheel-facing captive-shoulder bores (`Ø7.4 × 5.7 mm`, backed by `1.45 mm` solid ASA stop wall with `0.25 mm` stepped shoulder) |
| **`4×`** | **`M5 × 12 mm` ISO 7380 Stainless Button-Head (or DIN 7984 Ultra-Low-Head) Screws** | Dual-V-Key Lap Joint (`2×` per foot): enter outer `Ø9.6 mm` spotfaces (`5.03 mm` clamped web), thread into inner short M5 inserts |
| **`2×`** | **`M5 × 22 mm` (or `M5 × 25 mm`) DIN 912 Socket-Head Cap Screws + `M5` Washers** | Top Wishbone Rear Lugs → Upper Arch `Ø16 mm` Pivot Bosses (`6.2 mm` lug web + `~1.0 mm` washer → `14.8–17.8 mm` engagement into `15 mm` insert / `20.0 mm` total bore depth) |
| **`4×`** | **`M5 × 16–20 mm` Stainless Bolts + `4× Ø15 mm` DIN 9021 Wide Fender Washers** | Lower Foot Direct-Mount Dropout Shoes → Bike Frame M5 Rack Eyelets (`2×` per side; wide washers prevent ASA bolt creep!) |
| **`1×`** | **`M5` Seatpost Clamp Clevis Pin / Bolt + `M5` DIN 985 Nyloc Nut** | Front `8.0 mm` Wishbone Tongue → Seatpost Collar Clamp |

> [!CAUTION]
> **NEVER Use Liquid Anaerobic Threadlocker (Loctite 242 / 243 / 262) on ASA!**
> Liquid methacrylate ester threadlockers chemically attack amorphous styrenic plastics (`ASA` and `ABS`), causing rapid environmental stress cracking around bolt holes within days. Use **plastic-safe dry-film Vibra-Tite VC-3 ONLY** (allowed to dry before installation), **nylon-patch bolts**, or **DIN 985 Nyloc nuts** where applicable. On the Smooth Dual-V-Key lap joint, torque the `M5 × 12 mm` screws to **`2.2–2.5 N·m` max** (and `2.5–3.0 N·m` on the pivot and dropout fasteners)—snug without crush-yielding the ASA.

### 5.3 Step-by-Step Assembly & Foot-Swapping Procedure

1. **Install the M5 Brass Heatset Inserts (`265–275 °C`, Vertical Heat-Set Press Recommended):**
   - Press `2×` (or `6×` with pannier mounts) **`M5 × 15 mm` (`Ø7.0 mm` OD)** opposing-helical inserts squarely and flush into the `Ø6.4 × 16.5 mm` top pivot bosses (and pannier cross-tube ends) on `carbon_arch_asa_optb_upper`.
   - Press `2×` **`M5 × 5.7 mm` (`Ø8.0 mm` OD) short** inserts into the **inner (wheel-facing)** `Ø7.4 × 5.7 mm` bores of each Lower Foot until they bottom gently against the `1.45 mm` internal captive stop wall (use a depth stop on your press to avoid heat-softening the stop wall). Let cool completely.
2. **Pre-Slide the Universal OEM-Style `95A TPU` Bumper Sleeves:**
   - Before bolting the feet onto the upper arch, slide one `carbon_arch_tpu_bumper_optb` sleeve **up from the bottom `13.4 × 22.6 mm` dropout shoe** of each Lower Foot—**wider `33.9 mm` end facing UP**, thicker `2.8 mm` outer rub pad & internal screw-head channel facing **OUTWARD** away from the wheel—and park it temporarily on the lower leg shaft.
3. **Interlock & Bolt the Dual-V-Key Stepped Half-Laps:**
   - Mate `optb_foot_left` (`+Y`) and `optb_foot_right` (`-Y`) onto the upper arch's outer laps so the twin `45°` V-keys register cleanly and the `207.9 mm²` `s = 0` compression shoulders seat **`100%` flush**.
   - Install `2× M5 × 12 mm` button-head stainless screws (pre-coated with dried **Vibra-Tite VC-3**) into the outer `Ø9.6 mm` spotfaces on each side and torque evenly to **`2.2–2.5 N·m` max**.
4. **Seat the Tapered `95A TPU` Bumper Sleeves Over the Joint:**
   - Push each `95A TPU` sleeve upward over the bolted lap until it wedges snugly onto the tapered `s = -7.0 .. +53.0 mm` zone—hiding the lap seam, capturing both screw heads cleanly inside the internal relief channel, and wrapping the lap in elastic hoop tension.
5. **Attach the Top Wishbone Stay & Mount to Bike:**
   - Fasten `carbon_top_stay_asa_strong` to the upper arch pivot bosses using `2× M5 × 22 mm` (or `M5 × 25 mm`) socket-head cap screws + `M5` washers (leave slightly rotatable until mounted on the bike).
   - Bolt both lower dropout shoes to your frame's direct-mount M5 eyelets using **`Ø15 mm` DIN 9021 stainless fender washers** against the flat outer ASA shoe faces (`2.5–3.0 N·m`), connect the front wishbone tongue to your seatpost clamp, and torque the rear wishbone pivot bolts to **`2.5–3.0 N·m`**.
6. **Swapping Feet for Another Bike (`< 3 Minutes`):**
   - Simply slide each `95A TPU` sleeve down the lower leg, back out the `2× M5 × 12 mm` screws per side, interlock your Standard (`0 mm`) or Tall (`+20 mm`) ASA feet, retorque with VC-3, and slide the same `95A TPU` sleeves back up over the joints.
