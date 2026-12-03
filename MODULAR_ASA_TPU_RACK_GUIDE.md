# Smooth Modular ASA + 95A TPU Pannier Rack — Engineering, CAD & Build Guide

This standalone manual documents the **active standard build** of the Highend Carbon Pannier Rack-compatible direct-mount rear pannier rack: the **6-Piece Smooth Yane-Okkake Chevron V-Saddle Scarf ASA + OEM-Style Tapered Slip-On `95A TPU` Rub-Bumper System** (`carbon_rack_assembly_asa_optb`).

> [!NOTE]
> Earlier design iterations have been archived in [`./archive/`](./archive/) so the root workspace, [`./3MF/`](./3MF/), [`./STL/`](./STL/), [`./STEP/`](./STEP/), [`./GLB/`](./GLB/), [`./docs/images/`](./docs/images/), and [`./FEA/`](./FEA/) directories contain only files pertaining to this active standard build:
> - **v1 (`1:1` OEM Carbon Replica)** & **v2 (1-Piece Reinforced ASA):** [`./archive/v1_oem_1to1_replica/`](./archive/v1_oem_1to1_replica/), [`./archive/v2_one_piece_asa_strong/`](./archive/v2_one_piece_asa_strong/), and [`./archive/CAD_EVOLUTION_HISTORY_V1_TO_V3.md`](./archive/CAD_EVOLUTION_HISTORY_V1_TO_V3.md).
> - **v3 / Option A (Recessed Gothic-Stadium Mortise & Tenon + Snap-On TPU Cuff):** [`./archive/v3_option_a_mortise_tenon/`](./archive/v3_option_a_mortise_tenon/) (complete manual at [`MODULAR_ASA_TPU_RACK_GUIDE.md`](./archive/v3_option_a_mortise_tenon/MODULAR_ASA_TPU_RACK_GUIDE.md) and head-to-head engineering/FEA comparison at [`OPTION_A_VS_OPTION_B_COMPARISON.md`](./archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md)).

---

## 1. System Architecture & Bill of Printable Parts

By cutting an interlocking **`44.5 mm` Yane-Okkake Chevron V-Saddle Scarf** directly into the thicker upper-mid smooth arch leg (`u = -180.0 .. -224.0 mm`, `14.37 × 32.20 mm → 13.87 × 30.00 mm`), and seating the closed `360°` **OEM-style tapered slip-on `95A TPU` rub bumper** cleanly below it in its authentic OEM lower-hook zone (`u = -228.0 .. -288.0 mm`), this architecture delivers:
1. **Near-Isotropic X/Y Bending Strength & `837.1 mm²` Contact Area per Leg:** Unlike lateral half-laps that split the narrow `14 mm` leg thickness in half, the forward-tapered oblique Chevron scarf retains **`~74–76%` of full leg height at both roots** while its continuous `0.6|t|` V-trough / V-keel locks lateral sway, fore-aft shear, and torsion across **`837.1 mm²` of bonded V-saddle contact per leg (`1,674.2 mm²` total)**—keeping both inner wheel-facing and outer pannier-facing leg sides `100%` smooth and flush.
2. **Arch & Standard Feet Fit Standard `256 × 256 mm` Printer Beds (`0` Joint Overhangs):** Moving the split up to `u = -180 .. -224 mm` shrinks the Upper Arch to **`236.4 × 181.7 mm`** and balances Standard (`0 mm`) Lower Feet at **`238.9 × 34.9 mm`**—both fit straight on `256 × 256 mm` beds (Bambu Lab X1C/P1S/A1, Prusa Core One/MK4) with `~17–20 mm` margin for ASA brims! Upper Arch V-troughs face `+Z` upward and printable Lower Feet are flipped `180°` around `X` so their V-keels also face `+Z` upward (`0` supports on mating faces).
3. **Deep-Root Counter-Opposed M5 Clamping:** Two opposing M5 bolts per leg (`M5 × 25 mm` from `+Z` forward crown and `M5 × 20 mm` from `-Z` rear crown, seated on low-profile `50°`-ramped tangent washer pads) thread into `M5 × 5.8 mm` brass heatset inserts buried inside **`17–21 mm` deep solid ASA roots** (`≥ 3.8 mm` solid wall on both sides of the `Ø6.4 mm` insert bore).
4. **Independent OEM-Zone `95A TPU` Rub Bumper & Frame-Size Modularity (`0 / +20 mm` Feet):** Two universal `95A TPU` sleeves (`~12.0 g` each, `0` supports, full unbroken `2.8 mm` outer rub pad) slide up from the narrower `22.6 mm` dropout shoes and self-wedge at `u = -228 .. -288 mm` (`4.0 mm` below the Chevron joint, allowing joint bolt inspection/retorquing without removing the bumpers). Swapping between standard `700c` (`418 mm`) and `+20 mm` Tall `29er` (`438 mm`) frames only requires printing a `~74–81 g` pair of lower feet.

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
| **1A. Smooth Upper Arch (With Mounts)** | `carbon_arch_asa_optb_upper` | **ASA** | `1×` | `236.4 × 181.7 × 80.0 mm` | `~302 g` solid (`256 × 256` bed!) |
| **1B. Smooth Upper Arch (No Mounts)** | `carbon_arch_asa_optb_upper_no_mounts` | **ASA** | Alt `1×` | `236.4 × 181.7 × 37.8 mm` | `~267 g` solid (`-52.7%` Z-height) |
| **2. Standard Left Foot (`0 mm`)** | `carbon_arch_asa_optb_foot_left` | **ASA** | `1×` | `238.9 × 34.9 × 31.0 mm` | `~74 g` solid (`418.0 mm` arch; V-keel up) |
| **3. Standard Right Foot (`0 mm`)** | `carbon_arch_asa_optb_foot_right` | **ASA** | `1×` | `238.9 × 34.9 × 31.0 mm` | `~74 g` solid (`418.0 mm` arch; V-keel up) |
| **4. Universal OEM-Style Rub Bumper** | `carbon_arch_tpu_bumper_optb` | **`95A TPU`** | `2×` | `18.7 × 33.4 × 60.0 mm` | `~12.0 g` each (`~24.0 g` pair) |
| **5. A-Truss Top Wishbone Stay** | `carbon_top_stay_asa_strong` | **ASA** | `1×` | `372.5 × 90.0 × 16.0 mm` | `~124 g` solid |
| *Alt: Tall Feet (`+20 mm`)* | `carbon_arch_asa_optb_foot_{left,right}_tall_p20` | **ASA** | Opt. | `258.9 × 34.9 × 31.0 mm` | `~81 g` solid each (`438.0 mm`; `191.7 mm` diag @ `40°`) |
| *Alt: Tall Feet (`+40 mm`)* | `carbon_arch_asa_optb_foot_{left,right}_tall_p40` | **ASA** | Opt. | `278.9 × 34.9 × 31.0 mm` | `~87 g` solid each (`458.0 mm`; `205.6 mm` diag @ `41°`) |
| *Alt: Tall Feet (`+60 mm`)* | `carbon_arch_asa_optb_foot_{left,right}_tall_p60` | **ASA** | Opt. | `298.9 × 34.9 × 31.0 mm` | `~93 g` solid each (`478.0 mm`; `219.8 mm` diag @ `41°`) |
| *Alt: Tall Feet (`+80 mm`)* | `carbon_arch_asa_optb_foot_{left,right}_tall_p80` | **ASA** | Opt. | `318.9 × 34.9 × 31.0 mm` | `~100 g` solid each (`498.0 mm`; `233.9 mm` diag @ `41°`) |
| *Reference Assemblies* | `carbon_rack_assembly_asa_optb[_no_mounts]` | Multi | Ref | `402.1 × 210.8 × 426.0 mm` (`382.0 × 210.8 × 419.6`) | `~598 g` (`~563 g` no-mounts); do not slice directly |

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

### Print-Bed Strategy (`256 × 256 mm` Arch & Feet; `354 × 370 mm` for Top Stay)
1. **Plate 1A (ASA — Upper Arch on `256 × 256 mm` Bed):** Place `carbon_arch_asa_optb_upper` (or `_no_mounts`, **`236.4 × 181.7 mm`**) flat on `Z = 0` with its **Chevron V-troughs facing `+Z` upward** (`0` supports on mating V-trough faces; build-plate-only support under the rounded underside).
2. **Plate 1B (ASA — Lower Feet on `256 × 256 mm` Bed):** Place `carbon_arch_asa_optb_foot_left` and `carbon_arch_asa_optb_foot_right` (**`238.9 × 34.9 mm`** each, pre-flipped `180°` so their **Chevron V-keels face `+Z` upward**) side-by-side straight on a `256 × 256 mm` bed (on a `354 × 370 mm` bed, both feet fit right next to the Upper Arch on a single plate). Optional `+20 mm` Tall feet (`258.9 × 34.9 mm`) fit on a `256 × 256 mm` bed rotated `~15°` diagonally.
3. **Plate 2 (ASA — Top Wishbone Stay):** Place `carbon_top_stay_asa_strong` (`372.5 × 90.0 × 16.0 mm`) flat on `Z = 0` **rotated `35°` diagonally** across a `354 × 370 mm` bed (`372.5 cos 35° + 90.0 sin 35° = 356.8 mm < 370 mm`; `372.5 sin 35° + 90.0 cos 35° = 287.4 mm < 354 mm`).
4. **Plate 3 (`95A TPU` — Universal OEM-Style Rub Bumpers):** Print `2×` `carbon_arch_tpu_bumper_optb` (`18.7 × 33.4 × 60.0 mm`) standing vertically on `Z = 0` with the **wider top end (`u = -228.0 mm`) down on the build plate** (`0 mm²` overhangs under `45°`, `0` supports).

### Swappable Lower Foot Sizing Table (`foot_length_offset_mm`)

| Variant | `foot_length_offset_mm` | Printable Foot Length | Assembled Arch Span (`u`) | Vertical Drop (`Z`) | Target Bike / Tire Clearance & `256 × 256` Fit |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Standard (`0 mm`)** | `0.0 mm` | `238.9 mm` | `418.0 mm` | `398.5 mm` | OEM baseline (`700×35–45c` road & gravel; fits `256 × 256` straight) |
| **Tall (`+20 mm`)** | `+20.0 mm` | `258.9 mm` | `438.0 mm` | `417.7 mm` | `29er` MTB / high-clearance gravel (`191.7 mm` diag @ `40°`) |
| **Tall (`+40 mm`)** | `+40.0 mm` | `278.9 mm` | `458.0 mm` | `436.8 mm` | High-mount / fat-tire / low-dropout frames (`205.6 mm` diag @ `41°`) |
| **Tall (`+60 mm`)** | `+60.0 mm` | `298.9 mm` | `478.0 mm` | `455.9 mm` | Extra-tall clearance / lower axle-mount frames (`219.8 mm` diag @ `41°`) |
| **Tall (`+80 mm`)** | `+80.0 mm` | `318.9 mm` | `498.0 mm` | `475.0 mm` | Max-clearance tall frames (`233.9 mm` diag @ `41°`, `22 mm` brim margin on `256`) |

*(A `-20 mm` Short foot variant can also be generated parametrically via `foot_length_offset_mm=-20.0` in [`src/carbon_arch_asa_optb_feet.py`](./src/carbon_arch_asa_optb_feet.py) while keeping `DROPOUT_INNER_SPAN = 184.0 mm` constant; adding dedicated pre-exported `-20 mm` Short foot deliverables is tracked in the `README.md` TODO list.)*

---

## 3. Component Schematics & CAD Specifications

### 3.1 Smooth Upper Arch (`src/carbon_arch_asa_optb.py`)

| Smooth Upper Arch — With Pannier Mounts (`80.0 mm` Z) | Smooth Upper Arch — No-Mounts Variant (`37.8 mm` Z, `-52.7%` Print Height) |
| :---: | :---: |
| ![Smooth Upper Arch — With Pannier Mounts (`80.0 mm` Z)](docs/images/optb_upper_arch_iso.png) | ![Smooth Upper Arch — No-Mounts Variant (`37.8 mm` Z, `-52.7%` Print Height)](docs/images/optb_upper_no_mounts_iso.png) |

> [!TIP]
> **Choosing Between `carbon_arch_asa_optb_upper` vs. `carbon_arch_asa_optb_upper_no_mounts`:**
> Both upper arches share **100% identical** Yane-Okkake Chevron V-trough scarfs and `Ø16.0 mm` top wishbone pivot bosses—so they interchange freely on the same lower feet, `95A TPU` rub bumpers, and top stay. If you only run a top trunk/AeroPack bag (or strap drybags directly to the arch legs), `carbon_arch_asa_optb_upper_no_mounts` cuts print Z-height from **`80.0 mm` down to `37.8 mm`**, drastically reduces external build-plate-only support material, and requires `4` fewer `M5 × 15 mm` brass heatset inserts (`6×` total for the whole rack instead of `10×`).

- **Continuous Smooth Master U-Arch Spine (`u = -1.1 mm` to `u = -383.6 mm`, split cleanly across `u = -180.0 .. -224.0 mm`):**

| Station `u` (mm) | Centerline `±Y` (mm) | Lateral Thickness `th` (mm) | Fore-Aft Chord `ch` (mm) | Section Type |
| :---: | :---: | :---: | :---: | :--- |
| `-1.1` | `0.0` | `25.0` | `34.0` | Smooth aero crown apex |
| `-6.5` | `13.5` | `21.0` | `35.0` | Upper shoulder |
| `-16.5` | `24.5` | `18.4` | `36.4` | Upper blend |
| `-31.0` | `34.8` | `17.4` | `37.6` | Pre-pannier |
| `-61.0` | `48.4` | `16.6` | `38.0` | Pannier mount level (`Y_pan = ±55.5 mm`) |
| `-105.0` | `61.9` | `15.5` | `36.0` | Mid-upper leg |
| `-160.0` | `73.9` | `14.6` | `33.2` | Pre-scarf leg |
| `-180.0` | `77.4` | `14.4` | `32.2` | Upper jaw (`s = 0.0 mm`) of Yane-Okkake Chevron V-Saddle Scarf |
| `-224.0` | `83.9` | `13.9` | `30.0` | Lower jaw (`s = 44.5 mm`) of Chevron Scarf (`4 mm` above TPU bumper) |
| `-280.0` | `90.3` | `13.5` | `27.2` | OEM `95A TPU` lower rub-bumper zone (`u = -228 .. -288 mm`) |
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

### 3.3 Yane-Okkake Chevron V-Saddle Scarf Joint, Replaceable Feet & OEM-Style `95A TPU` Rub Bumper

| Smooth Standard Left Foot (`0 mm` → `418 mm`, Chevron V-Keel Up) | Smooth Tall Left Foot (`+20 mm` → `438 mm`, Chevron V-Keel Up) |
| :---: | :---: |
| ![Smooth Standard Left Foot (`0 mm` → `418 mm`, Chevron V-Keel Up)](docs/images/optb_foot_left_iso.png) | ![Smooth Tall Left Foot (`+20 mm` → `438 mm`, Chevron V-Keel Up)](docs/images/optb_foot_left_tall_p20_iso.png) |

| OEM-Style Tapered Slip-On `95A TPU` Rub Bumper (`18.7 × 33.4 × 60.0 mm`) | Bare Clamped Structural Frame Showing Chevron Scarf Above TPU Zone |
| :---: | :---: |
| ![OEM-Style Tapered Slip-On `95A TPU` Rub Bumper (`18.7 × 33.4 × 60.0 mm`)](docs/images/optb_tpu_bumper_iso.png) | ![Bare Clamped Structural Frame Showing Chevron Scarf Above TPU Zone](docs/images/optb_assy_preview.png) |

#### Structural Joint Specifications (`s = 0` at `u = -180.0 mm` to `s = 44.48 mm` at `u = -224.0 mm`)
1. **Flush Continuous Leg Cross-Section (Zero Lateral Bulge):**
   - Both Upper Arch and Lower Feet are sliced directly from the same continuous C2 master U-arch solid (`build_smooth_optb_master_u_arch`) for both Left (`+Y`) and Right (`-Y`) legs—eliminating mirrored B-spline artifacts and keeping both inner (wheel-facing) and outer (pannier-facing) leg faces completely smooth (`14.37 × 32.20 mm → 13.87 × 30.00 mm`).
2. **Yane-Okkake Chevron V-Saddle Scarf Geometry (`837.1 mm²` Seated Contact per Leg):**
   - Analytical planar V-saddle split surface: `z_split(s_loc, t) = -(7.80 / 22.24) * s_loc + 0.60 * |t| - 2.10` (`0.15 mm` tunable `OPTB_CHEVRON_CLEARANCE` → `0.1232 mm` normal flank clearance; `0.25 mm` open axial jaw relief at both `ago` ends so M5 bolt clamping seats the V-saddle 100% flush).
   - **Root Depth Retention:** Upper Arch root (`u = -180 mm`) retains `21.8–26.1 mm` (`74.4%` mean of `32.2 mm` chord); Lower Foot root (`u = -224 mm`) retains `20.7–24.9 mm` (`76.1%` mean of `30.0 mm` chord). Cargo compression drives the oblique scarf and continuous `0.6|t|` V-keel/V-trough into self-centering compression.
3. **Deep-Root Counter-Opposed M5 Clamping (`0` Joint Overhangs on Print Bed):**
   - **Upper Bolt (`s = 12.0 mm`, `u ≈ -191.9 mm`):** `M5 × 25 mm` SHCS enters from the `+Z` forward tangent crown pad (`9.6 × 9.6 mm`, `50°` print-safe ramps) on the Lower Foot through a `Ø5.4 mm` clearance hole (`14.5 mm` grip) into an **`M5 × 5.8 mm` brass heatset insert** (`Ø6.4 × 8.8 mm` bore + `Ø7.5 mm` flattened V-trough entrance relief + `3.5 mm` tail) buried in the `17.3 mm` solid ASA Upper Arch root (`3.91 mm` side walls).
   - **Lower Bolt (`s = 32.5 mm`, `u ≈ -212.1 mm`):** `M5 × 20 mm` SHCS enters from the `-Z` rear tangent crown pad on the Upper Arch through a `Ø5.4 mm` clearance hole (`9.8 mm` grip) into an **`M5 × 5.8 mm` brass heatset insert** (`Ø6.4 × 9.8 mm` bore + `Ø7.5 mm` flattened V-keel entrance relief + `3.5 mm` tail) buried in the `21.0 mm` solid ASA Lower Foot root (`3.80 mm` side walls).
   - **Support-Free Joint Printing:** Upper Arch V-troughs face `+Z` upward; Lower Feet are exported pre-flipped `180°` around `X` so their V-keels also face `+Z` upward (`OK` in `cad model dfm`, `2.1 mm` min wall, `0` joint overhangs).
4. **Universal OEM-Style Tapered Slip-On `95A TPU` Rub Bumper (`src/carbon_arch_tpu_bumper_optb.py`):**
   - Outer dimensions: **`18.66 × 33.38 × 60.00 mm`** (`u = -228.0 .. -288.0 mm`, `10,001 mm³` / `~12.0 g` each), seated **`4.0 mm` cleanly below** the Chevron scarf lower jaw on the smooth lower foot—providing a full unbroken `2.8 mm` outer pannier-hook rub pad, `1.9 mm` sleek side/inner walls, and stealth-beveled `4.5 mm` rims without blocking joint bolt access.
   - **Universal Left & Right Fit (`det = +1` symmetry):** Print `2×` of one file standing vertically on `Z = 0` (wider `u = -228 mm` top end down). Verified in `cad model dfm` (`TPU_SHORE_95A`, `0.4 mm` nozzle): **`0` errors, `0` warnings, `0 mm²` overhangs under `45°`, `0` supports, `1.20 mm` min wall**.
   - **Verified Assembly Clearance:** `0.00000 mm³` overlap across all 3 poses (`level`, `seat_low`, `seat_high`) for both `with_mounts` and `no_mounts`, `0.1232 mm` normal Chevron print clearance (`0.0000 mm` in clamped FEA frame), and `0.107–0.113 mm` snug taper clearance on the TPU sleeves.

---

## 4. CalculiX 2.23 FEA Structural Load Ratings & Joint Verification

> [!IMPORTANT]
> **Linear Static FEA Scope & FDM Knockdown Note:** Linear static finite-element analysis (`CalculiX 2.23`, quadratic 10-node `C3D10` tetrahedra) models bulk isotropic elastic behavior (`Asa_GENERIC`: `E = 2,250 MPa` [range `1,900–2,600 MPa`], `ν = 0.375`, density `1.07 g/cm³`, evaluated against the conservative low-end bulk yield limit of **`40.0 MPa`** [range `40–50 MPa`]) on the **bare 4-part clamped load-bearing ASA frame** (`0.0 mm` seated V-saddle bonded contact, `0.25 mm` open end-jaw relief, omitting the non-structural `95A TPU` sleeves). It is a comparative structural sizing check, **not** a physical certification: real FDM prints exhibit `~55–65%` Z-interlayer tensile bond strength (`~22–26 MPa` across layers), infill stiffness knockdown, road-shock fatigue, and sustained bolt-clamp creep. Real-world payload ratings below already apply those FDM knockdown factors.

### Summary of All 5 CalculiX 2.23 Studies (`./FEA/optb_*/`)

| Study Folder | Load Case & Boundary Conditions | Mesh (`C3D10` Tets / DOF) | Applied vs. Reaction Force (`N`) | Peak von Mises (Gauss) | Safety Factor (vs. `40 MPa`) | Max Deflection (Plot Scale) | Peak Stress Location |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`optb_vertical_20kg`** | **4-Part ASA Frame:** `20 kg` (`196.2 N`) symmetric panniers + `1g` self-weight; clevis & `4×` dropout M5 bores fixed | `43,973` tets / `243,342` DOF | `[0, 0, -201.83]` / `[0, 0, +201.83]` | **`13.47 MPa`** (`13.06 MPa`) | **`2.97`** (`PASS`) | **`0.245 mm`** | Sharp bonded-edge jaw corner (`s=0`); feet `8.39–8.79 MPa` (`SF 4.6+`), stay `1.47 MPa` |
| **`optb_asymmetric_sway`** | **4-Part ASA Frame:** `10 kg` left bag + `0.3g` lateral sway + `0.5g` hard braking + `1g` gravity | `43,973` tets / `243,342` DOF | `[-51.87, 31.12, -103.73]` / `[+51.87, -31.12, +103.73]` | **`12.49 MPa`** (`12.06 MPa`) | **`3.20`** (`PASS`) | **`1.222 mm`** (`×28`) | Lower bonded-edge jaw corner on left leg; bulk joint `< 3–4 MPa`, right foot `5.92 MPa` (`SF 6.75`) |
| **`optb_combined_25kg`** | **4-Part ASA Frame:** `16 kg` panniers (`157.0 N`) + `9 kg` top trunk bag (`88.3 N`) + `1g` gravity (`25 kg` total) | `43,973` tets / `243,342` DOF | `[0, 0, -250.88]` / `[0, 0, +250.88]` | **`16.65 MPa`** (`16.13 MPa`) | **`2.40`** (`PASS`) | **`1.255 mm`** (`×27`) | Sharp bonded-edge jaw corner (`s=0`); top stay clevis `13.52 MPa` (`SF 2.96`), feet `10.2–10.8 MPa` |
| **`optb_foot_lap_sway`** | **Isolated Left Foot (`238.9 mm` cantilever):** `2×` dropout M5 bores fixed; `-115 N` axial + `31 N` sway + `25 N` braking on V-keel & `2× M5` bores | `22,262` tets / `116,682` DOF (`4.43 mm` refined) | `[-115.69, -31.00, -24.78]` / `[+115.69, +31.00, +24.78]` | **`19.68 MPa`** (`17.23 MPa`) | **`2.03`** (`PASS`) | **`6.347 mm`** (`×1.9`, unbraced) | Fixed upper M5 frame dropout hole edge (`0` straightened tets; Chevron V-keel `< 6 MPa`) |
| **`optb_upper_lap_20kg`** | **Isolated Upper Arch (Zero-Saddle Worst Case):** `20 kg` (`196.2 N`) hung *100% on the `4×` Chevron M5 bores* + top pivot roller | `28,261` tets / `143,370` DOF | `[-189.94, 0, -59.89]` / `[+189.94, 0, +59.89]` | **`8.36 MPa`** (`6.73 MPa`) | **`4.78`** (`PASS`) | **`0.062 mm`** | Pannier cross-tube root blend (`u = -70.5 mm`); Chevron M5 bores remain well below peak! |

*(For a full side-by-side FEA comparison against archived Option A, see [`archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md`](./archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md).)*

| `20 kg` Symmetric Panniers (`13.47 MPa` corner peak, `SF = 2.97`) | `10 kg` Asymmetric Left Bag + `0.3g` Sway + `0.5g` Braking (`12.49 MPa`, `SF = 3.20`, `×28` scale) |
| :---: | :---: |
| ![CalculiX FEA — 20 kg Symmetric Panniers (`13.47 MPa`, `SF = 2.97`)](docs/images/fea_optb_vertical_20kg_stress.png) | ![CalculiX FEA — 10 kg Asymmetric Left Bag + `0.3g` Sway + `0.5g` Braking (`12.49 MPa`, `SF = 3.20`, `×28` scale)](docs/images/fea_optb_asymmetric_sway_stress.png) |

| `25 kg` Combined Panniers + Top Bag (`16.65 MPa`, `SF = 2.40`, `×27` scale) | Isolated Foot V-Keel & Bolt Check (`19.68 MPa` at Dropout Hole; V-Keel `< 6 MPa`) |
| :---: | :---: |
| ![CalculiX FEA — 25 kg Combined Panniers + Top Bag (`16.65 MPa`, `SF = 2.40`, `×27` scale)](docs/images/fea_optb_combined_25kg_stress.png) | ![CalculiX FEA — Isolated Foot V-Keel & Bolt Check (`19.68 MPa` at Dropout Hole; V-Keel `< 6 MPa`)](docs/images/fea_optb_foot_lap_sway_stress.png) |

**Isolated Upper Arch Chevron M5 Bolt-Bearing Check (`8.36 MPa` peak at pannier blend, `SF = 4.78`, `0.062 mm` deflection):**

![CalculiX FEA — Isolated Upper Arch Chevron M5 Bolt-Bearing Check (`8.36 MPa` peak, `SF = 4.78`)](docs/images/fea_optb_upper_lap_20kg_stress.png)

### Key Engineering Takeaways & Safe Real-World Payload Limits
1. **Bulk Frame & Chevron Joint Stay Low-Stress (`< 4 MPa`):** Across all 3 full-frame load cases, bulk stress in the arch legs and `837.1 mm²` V-saddle stays deep blue (`< 3–4 MPa`), with single-node localized peaks (`12.5–16.7 MPa`) occurring only at the sharp `0.25 mm` open-jaw bonded edge discontinuity (`SF = 2.40–3.20` even at the singular corner). Overall stiffness matches or improves on the previous lower-split arch (`1.255 mm` under `25 kg` combined; `-44%` isolated upper-arch deflection down to `0.062 mm`).
2. **Safe Real-World FDM ASA Working Payload Ratings** *(accounting for `3–3.5×` pothole impact spikes, FDM Z-layer anisotropy, `55%` gyroid core, `45–55 °C` sun-soaked ASA creep, and counter-opposed `M5 × 25` / `M5 × 20 mm` Chevron bolts secured with **Vibra-Tite VC-3**)*:
   - **Paved Road / Commuting / Smooth Gravel:** **`12–15 kg` total** (`6–7.5 kg` per pannier; max **`5 kg`** on top stay deck).
   - **Light Gravel / Mixed Surface:** **`8–10 kg` total** (`4–5 kg` per pannier; max **`3 kg`** on top stay deck).
   - **Inspect First:** After heavy impacts or long rough rides, inspect the **front seatpost M5 clevis tongue**, the **lower M5 frame dropout shoes**, and the **`M5 × 25` / `M5 × 20 mm` Chevron scarf bolt preload**.

---

## 5. Slicer Settings, Hardware BOM & Step-by-Step Assembly

### 5.1 Recommended Slicer Settings

| Parameter | Structural Frame Parts (**ASA** — Plates 1A, 1B & 2) | OEM-Style Rub Bumpers (**`95A TPU`** — Plate 3) |
| :--- | :--- | :--- |
| **Material** | UV-stabilized **ASA** (dried `4 h @ 65 °C` before printing) | **`95A` Shore A TPU** (dried `4 h @ 55 °C`) |
| **Layer Height / Nozzle** | **`0.20 mm`** (`0.4 mm` or `0.6 mm` nozzle) | **`0.20 mm`** (`0.4 mm` nozzle) |
| **Wall Loops (Perimeters)** | **`6` walls (`2.4 mm` solid shell)** — ensures solid perimeter walls around Chevron V-saddles, insert bosses & M5 bores | **`3` walls (`1.2 mm` shell)** |
| **Top / Bottom Solid Layers** | **`6` top / `6` bottom (`1.2 mm`)** | **`4` top / `4` bottom (`0.8 mm`)** |
| **Infill** | **`55%` Gyroid** (or TPMS-FK; `100%` modifier around dropout shoes, Chevron scarfs & wishbone clevis optional) | **`20–25%` Gyroid** (preserves elastomeric cushion compliance) |
| **Temperatures** | Nozzle **`255–265 °C`**, Bed **`100–105 °C`**, Enclosed Chamber **`45–55 °C`** | Nozzle **`220–230 °C`**, Bed **`40–50 °C`** |
| **Part Cooling Fan** | **`0–15%`** (`25%` max on steep overhangs) for maximum Z-interlayer fusion | **`30–50%`** |
| **Supports** | **Build-plate-only Snug/Organic** under the rounded arch/foot underside; **`0` supports on Chevron V-troughs/V-keels** (`5–8 mm` outer brim recommended) | **None (`0` supports!)** — print standing upright on `Z = 0` (wider top end down) |

### 5.2 Complete Fastener & Heatset Insert Hardware BOM

| Qty | Fastener / Insert Specification | Location on Rack |
| :---: | :--- | :--- |
| **`6×`** *(or `2×` for no-mounts)* | **`M5 × 15 mm` (`Ø7.0 mm` OD) Opposing-Helical Knurled Brass Heatset Inserts** | Upper Arch: `2×` top wishbone pivot bosses (`Ø6.4 × 16.5 mm` bores, `+3.5 mm` relief) + `4×` pannier cross-tube ends (`Ø6.4 × 16.5 mm` bores, omitted on `no_mounts`; bridges past the `14–15 mm` Z-layer root) |
| **`4×`** | **`M5 × 5.8 mm` (Ruthex / CNC Kitchen, `Ø7.0 mm` OD) *Short* Knurled Brass Heatset Inserts** | Chevron V-Saddle Scarf Joints (`2×` per leg): `2×` in Upper Arch V-trough roots (`s = 12.0 mm`, `Ø6.4 mm` bore with `Ø7.5 mm` flat relief) + `2×` in Lower Foot V-keel roots (`s = 32.5 mm`, `Ø6.4 mm` bore with `Ø7.5 mm` flattened ridge relief) |
| **`2×`** | **`M5 × 25 mm` DIN 912 Stainless Socket-Head Cap Screws** *(+ optional `M5` washers)* | Chevron Scarf Upper Clamping Bolt (`1×` per leg): enters `+Z` forward tangent crown pad on Lower Foot, threads into Upper Arch `M5 × 5.8 mm` insert |
| **`2×`** | **`M5 × 20 mm` DIN 912 Stainless Socket-Head Cap Screws** *(+ optional `M5` washers)* | Chevron Scarf Lower Clamping Bolt (`1×` per leg): enters `-Z` rear tangent crown pad on Upper Arch, threads into Lower Foot `M5 × 5.8 mm` insert |
| **`2×`** | **`M5 × 22 mm` (or `M5 × 25 mm`) DIN 912 Socket-Head Cap Screws + `M5` Washers** | Top Wishbone Rear Lugs → Upper Arch `Ø16 mm` Pivot Bosses (`6.2 mm` lug web + `~1.0 mm` washer → `14.8–17.8 mm` engagement into `15 mm` insert / `20.0 mm` total bore depth) |
| **`4×`** | **`M5 × 16–20 mm` Stainless Bolts + `4× Ø15 mm` DIN 9021 Wide Fender Washers** | Lower Foot Direct-Mount Dropout Shoes → Bike Frame M5 Rack Eyelets (`2×` per side; wide washers prevent ASA bolt creep!) |
| **`1×`** | **`M5` Seatpost Clamp Clevis Pin / Bolt + `M5` DIN 985 Nyloc Nut** | Front `8.0 mm` Wishbone Tongue → Seatpost Collar Clamp |

> [!CAUTION]
> **NEVER Use Liquid Anaerobic Threadlocker (Loctite 242 / 243 / 262) on ASA!**
> Liquid methacrylate ester threadlockers chemically attack amorphous styrenic plastics (`ASA` and `ABS`), causing rapid environmental stress cracking around bolt holes within days. Use **plastic-safe dry-film Vibra-Tite VC-3 ONLY** (allowed to dry before installation), **nylon-patch bolts**, or **DIN 985 Nyloc nuts** where applicable. On the Chevron V-Saddle Scarf joint, torque the `M5 × 25 mm` and `M5 × 20 mm` bolts evenly to **`2.2–2.5 N·m` max** (and `2.5–3.0 N·m` on the pivot and dropout fasteners)—snug without crush-yielding the ASA.

### 5.3 Step-by-Step Assembly & Foot-Swapping Procedure

1. **Install the M5 Brass Heatset Inserts (`265–275 °C`, Vertical Heat-Set Press Recommended):**
   - Press `2×` (or `6×` with pannier mounts) **`M5 × 15 mm` (`Ø7.0 mm` OD)** inserts squarely and flush into the `Ø6.4 × 16.5 mm` top pivot bosses (and pannier cross-tube ends) on `carbon_arch_asa_optb_upper`.
   - Press `2×` **`M5 × 5.8 mm`** short inserts into the `Ø6.4 mm` pockets at the bottom of the Upper Arch's **`+Z` V-troughs** (`s = 12.0 mm`), seated `0.2 mm` below the flat `Ø7.5 mm` relief shelf so no melted plastic protrudes into the V-trough.
   - Press `2×` **`M5 × 5.8 mm`** short inserts into the `Ø6.4 mm` pockets on the flattened **`Ø7.5 mm` V-keel shelf** (`s = 32.5 mm`) of each Lower Foot (`1×` per foot), seated `0.2 mm` below the flat shelf. Let all inserts cool completely.
2. **Slide the Universal OEM-Style `95A TPU` Rub Bumpers onto the Lower Feet:**
   - Slide one `carbon_arch_tpu_bumper_optb` sleeve **up from the bottom `13.4 × 22.6 mm` dropout shoe** of each Lower Foot—**wider `33.4 mm` end facing UP**, thicker `2.8 mm` outer rub pad facing **OUTWARD** away from the wheel—until it self-wedges snugly at `u = -228 .. -288 mm` (`4.0 mm` cleanly below the Chevron scarf lower jaw).
3. **Seat & Bolt the Yane-Okkake Chevron V-Saddle Scarfs:**
   - Seat `optb_foot_left` (`+Y`) and `optb_foot_right` (`-Y`) onto the upper arch's V-troughs so the continuous `0.6|t|` V-keels self-center flush across the `837.1 mm²` V-saddle faces.
   - Install `1× M5 × 25 mm` bolt (pre-coated with dried **Vibra-Tite VC-3**) from the `+Z` forward tangent crown pad through each foot into the Upper Arch insert, and `1× M5 × 20 mm` bolt from the `-Z` rear tangent crown pad through the Upper Arch into each foot insert. Torque evenly to **`2.2–2.5 N·m` max**.
4. **Attach the Top Wishbone Stay & Mount to Bike:**
   - Fasten `carbon_top_stay_asa_strong` to the upper arch pivot bosses using `2× M5 × 22 mm` (or `M5 × 25 mm`) socket-head cap screws + `M5` washers (leave slightly rotatable until mounted on the bike).
   - Bolt both lower dropout shoes to your frame's direct-mount M5 eyelets using **`Ø15 mm` DIN 9021 stainless fender washers** against the flat outer ASA shoe faces (`2.5–3.0 N·m`), connect the front wishbone tongue to your seatpost clamp, and torque the rear wishbone pivot bolts to **`2.5–3.0 N·m`**.
5. **Swapping Feet for Another Bike (`< 3 Minutes`):**
   - Back out the `2×` exposed fore/aft M5 scarf bolts per side (no need to slide off the TPU bumpers!), swap in Standard (`0 mm`) or Tall (`+20 mm`) ASA feet (transferring the slip-on TPU bumpers from the bottom), and retorque with VC-3.
