# [ARCHIVED — Option A] Modular Split-at-Bumper ASA + 95A TPU Pannier Rack — Engineering, CAD & Build Guide

> [!NOTE]
> **Archived Variant (v3 / Option A — Recessed Gothic-Stadium Mortise & Tenon):** Following a successful physical test print of the smooth Dual-V-Key stepped half-lap design (formerly **Option B**), the Smooth design has been promoted to the **active standard model** at the repository root.
> - **Active Standard Build Manual:** [`../../MODULAR_ASA_TPU_RACK_GUIDE.md`](../../MODULAR_ASA_TPU_RACK_GUIDE.md)
> - **Head-to-Head Engineering & FEA Comparison (Option A vs. Smooth Standard):** [`./OPTION_A_VS_OPTION_B_COMPARISON.md`](./OPTION_A_VS_OPTION_B_COMPARISON.md)
> - All Option A printable exports (`3MF/`, `STL/`, `STEP/`, `GLB/`), CalculiX 2.23 FEA studies (`FEA/`), and diagrams (`docs/modular_images/`) are preserved intact inside this folder (`archive/v3_option_a_mortise_tenon/`). The shared A-Truss top wishbone stay (`carbon_top_stay_asa_strong`) remains active in the root [`../../3MF/`](../../3MF/) directory.

This standalone manual documents the archived **Option A** build of the Highend Carbon Pannier Rack-compatible direct-mount rear pannier rack: the **6-Piece Modular Split-at-Bumper Reinforced ASA + Universal `95A TPU` Bumper Sleeve System** (`carbon_rack_assembly_asa_modular`).

> [!NOTE]
> Earlier design iterations (`v1` `1:1` OEM carbon-geometry replica and `v2` 1-piece reinforced ASA arch) are archived alongside this folder in [`../`](../).

---

## 1. System Architecture & Bill of Printable Parts

![Assembled & Exploded 6-Piece Modular Rack](docs/modular_images/modular_assy_exploded.png)

By splitting the reinforced ASA arch at the **authentic OEM lower pannier rub-guard datum (`u = -225.0 mm`)** and replacing the rigid molded bumper bulge with a **universal snap-fit `95A TPU` elastomer sleeve**, this architecture solves three problems simultaneously:
1. **Fits `354 × 370 mm` Build Plates Flat (`0` Internal Supports):** The entire `Upper Arch` plus both `Left` and `Right` replaceable lower feet fit flat on a single `354 × 370 mm` ASA plate (`~474 g` total), preserving continuous `XY` perimeter fiber paths around the crown bend, pannier cross-tubes, `40.0 mm` male tenons, and `40.8 mm` female sockets.
2. **True Shock-Absorbing Elastomer Rub Protection + Captive Bolt Lock:** Two identical `95A TPU` sleeves slide up from the dropout feet and snap between `+1.1 mm` ASA retention collars across the `u = -225.0 mm` seam—cushioning lower pannier hooks, sealing out road grit, and physically trapping the `M5` cross-bolts so they can never back out.
3. **Frame-Size Modularity (`-20 / 0 / +20 mm` Swappable Feet):** Swapping between `650b` / compact road frames (`398 mm` arch), standard `700c` road/gravel (`418 mm` arch), and `29er` / high-clearance frames (`438 mm` arch) only requires printing a `~66 g` pair of lower feet rather than reprinting the `340 g` upper arch.

| Assembled Modular Rack — With Pannier Mounts | Assembled Modular Rack — No-Mounts Variant (Top-Deck / Trunk-Bag Setup) |
| :---: | :---: |
| ![Assembled Modular Rack — With Pannier Mounts](docs/modular_images/modular_assy_preview.png) | ![Assembled Modular Rack — No-Mounts Variant (Top-Deck / Trunk-Bag Setup)](docs/modular_images/modular_assy_no_mounts_preview.png) |

### Active Printable Deliverables (`./3MF/`, `./STL/`, `./STEP/`, `./GLB/`)

| Component | File Base Name | Material | Qty | Print Bounds (`X × Y × Z`) | Volume / Est. Solid Mass |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1A. Modular Upper Arch (With Mounts)** | `carbon_arch_asa_modular_upper` | **ASA** | `1×` | `276.70 × 190.15 × 80.00 mm` | `317,936 mm³` (`~340 g` solid / `~235 g` @ 55% gyroid) |
| **1B. Modular Upper Arch (No Mounts)** | `carbon_arch_asa_modular_upper_no_mounts` | **ASA** | Alt `1×` | `276.70 × 190.15 × 37.87 mm` | `286,912 mm³` (`~307 g` solid / `~210 g` @ 55% gyroid; `-52.7%` Z-height!) |
| **2. Standard Left Foot (`0 mm`)** | `carbon_arch_asa_modular_foot_left` | **ASA** | `1×` | `194.19 × 36.59 × 33.80 mm` | `65,060 mm³` (`~70 g` solid / `~50 g` printed; sculpted C2 shoe) |
| **3. Standard Right Foot (`0 mm`)** | `carbon_arch_asa_modular_foot_right` | **ASA** | `1×` | `194.19 × 36.59 × 33.80 mm` | `65,060 mm³` (`~70 g` solid / `~50 g` printed; sculpted C2 shoe) |
| **4. Universal Bumper Sleeve** | `carbon_arch_tpu_bumper` | **`95A TPU`** | `2×` | `32.00 × 38.40 × 58.00 mm` | `18,431 mm³` (`~22 g` each × 2 = `~44 g` TPU) |
| **5. A-Truss Top Wishbone Stay** | `carbon_top_stay_asa_strong` | **ASA** | `1×` | `372.50 × 90.00 × 16.00 mm` | `115,913 mm³` (`~124 g` solid / `~92 g` printed) |
| *Alt: Short Feet (`-20 mm`)* | `carbon_arch_asa_modular_foot_{left,right}_short_m20` | **ASA** | Opt. | `174.19 × 36.59 × 33.80 mm` | `~60,300 mm³` (`~64 g` solid each; `398.0 mm` arch) |
| *Alt: Tall Feet (`+20 mm`)* | `carbon_arch_asa_modular_foot_{left,right}_tall_p20` | **ASA** | Opt. | `214.19 × 36.59 × 33.80 mm` | `~69,800 mm³` (`~75 g` solid each; `438.0 mm` arch) |
| *Reference Assemblies* | `carbon_rack_assembly_asa_modular[_no_mounts]` | Multi | Ref | `402.1 × 210.8 × 426.5 mm` (`382 × 210.8 × 420.2`) | Complete 6-part posed assemblies (do not slice directly) |

---

## 2. Assembled Bike-Frame Datums & Print-Bed Layout

![Sheet 1 — Assembled Modular Rack Global Datums](docs/modular_images/mod_blueprint_1_assembled_datums.png)

### Global Assembled Reference Coordinates (`src/rack_spec.py`)
All mounting interfaces preserve `100%` drop-in compatibility with Highend Carbon Pannier Rack direct-mount hardware and standard pannier hooks:
- **Arch Rake Angle (`ARCH_RAKE_DEG`):** `17.5°` tilted forward from vertical (`cos 17.5° = 0.9537`, `sin 17.5° = 0.3007`).
- **Crown-to-Dropout Span (Standard `0 mm` Feet):** `418.0 mm` along the raked arch plane (`u = +11.4 mm` crown apex down to `u = -406.6 mm` lower M5 dropout eyelet; `398.5 mm` vertical height above lower dropout center).
- **Direct-Mount Inner Dropout Spacing (`DROPOUT_INNER_SPAN`):** `184.0 mm` (`Y = ±92.00 mm` flat inner faces; `210.8 mm` outer span across the `13.4 × 22.6 mm` sculpted `R2.6 mm` perimeter-filleted dropout shoes—providing a smooth C2 transition from the aero leg shaft with `17.4 mm`-wide flat clamping faces for `Ø15 mm` DIN 9021 stainless fender washers).
- **Direct-Mount Frame Dropout Holes:** `2× Ø5.4 mm` M5 clearance bores per foot at `u = -406.6 mm` (lower) and `u = -391.6 mm` (upper, `15.0 mm` center-to-center spacing along the leg).
- **Pannier Cross-Tube Datum (`PANNIER_U`):** `u = -61.0 mm` below the top wishbone pivot axis; `111.0 mm` lateral center-to-center spacing (`Y = ±55.50 mm`); `80.0 mm` fore-aft bar length (`w = ±40.0 mm`); `Ø16.0 mm` outer clamping stubs (`15.0 mm` long per end) stepping via `51.3°` self-supporting tapers (`R2.8 mm` concave root fillets) into a `Ø21.6 mm` reinforced central collar.
- **Top Wishbone Stay Datum (`STAY_PIVOT_SPAN`):** `351.0 mm` center-to-center from front seatpost M5 clevis (`8.0 mm` tongue width) to rear arch pivot axis (`74.0 mm` inner / `90.0 mm` outer lug span; `RevoluteJoint` articulation range `-10°` to `+45°`).

![Sheet 5 — 354 × 370 mm Print Bed Layout & Swappable Foot Sizing](docs/modular_images/mod_blueprint_5_bed_and_foot_sizing.png)

### 3-Plate Print Strategy on a `354 × 370 mm` Bed
1. **Plate 1 (ASA — Arch & Feet Together):** Place `carbon_arch_asa_modular_upper` (`276.7 × 190.2 mm`) flat on `Z = 0` alongside `carbon_arch_asa_modular_foot_left` and `carbon_arch_asa_modular_foot_right` (`194.2 × 36.2 mm` each). Total footprint fits comfortably inside `354 × 370 mm` with zero internal supports.
2. **Plate 2 (ASA — Top Wishbone Stay):** Place `carbon_top_stay_asa_strong` (`372.5 × 90.0 × 16.0 mm`) flat on `Z = 0` **rotated `35°` diagonally** across the `354 × 370 mm` bed (`372.5 cos 35° + 90.0 sin 35° = 356.8 mm < 370 mm`; `372.5 sin 35° + 90.0 cos 35° = 287.4 mm < 354 mm`).
3. **Plate 3 (`95A TPU` — Universal Bumper Sleeves):** Print `2×` `carbon_arch_tpu_bumper` (`32.0 × 38.4 × 58.0 mm`) standing vertically on `Z = 0` (`0 mm²` overhangs under `45°`, `0` supports).

### Swappable Lower Foot Sizing Table (`foot_length_offset_mm`)

| Variant | `foot_length_offset_mm` | Printable Foot Length | Assembled Arch Span (`u`) | Vertical Drop (`Z`) | Target Bike / Tire Clearance |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Short (`-20 mm`)** | `-20.0 mm` | `174.2 mm` | `398.0 mm` | `379.6 mm` | `650b` / Small road frames (`700×28–32c` tight geometry) |
| **Standard (`0 mm`)** | `0.0 mm` | `194.2 mm` | `418.0 mm` | `398.5 mm` | OEM Highend Carbon Pannier Rack Carbon baseline (`700×35–45c` road & gravel) |
| **Tall (`+20 mm`)** | `+20.0 mm` | `214.2 mm` | `438.0 mm` | `417.7 mm` | `29er` MTB / Bikepacking (`29×2.2–2.4"` high clearance) |

*(Any custom intermediate offset from `-35 mm` to `+45 mm` can also be generated directly by adjusting `FOOT_LENGTH_OFFSET` in [`../../src/carbon_arch_asa_modular_feet.py`](../../src/carbon_arch_asa_modular_feet.py) while keeping `DROPOUT_INNER_SPAN = 184.0 mm` constant.)*

---

## 3. Component Schematics & Complete CAD Rebuild Specifications

### 3.1 Modular Upper Arch (`src/carbon_arch_asa_modular.py`)

![Sheet 2 — Modular Upper Arch Orthographic Blueprint](docs/modular_images/mod_blueprint_2_upper_arch.png)

| Modular Upper Arch — With Pannier Mounts (`80.0 mm` Z) | Modular Upper Arch — No-Mounts Variant (`37.87 mm` Z, `-52.7%` Print Height) |
| :---: | :---: |
| ![Modular Upper Arch — With Pannier Mounts (`80.0 mm` Z)](docs/modular_images/modular_upper_arch_iso.png) | ![Modular Upper Arch — No-Mounts Variant (`37.87 mm` Z, `-52.7%` Print Height)](docs/modular_images/modular_upper_arch_no_mounts_iso.png) |

> [!TIP]
> **Choosing Between `carbon_arch_asa_modular_upper` vs. `carbon_arch_asa_modular_upper_no_mounts`:**
> Both upper arches share **100% identical** `40.0 mm` male tenons, `+1.1 mm` TPU collar lips, and `Ø16.0 mm` top wishbone pivot bosses—so they interchange freely on the same lower feet, `95A TPU` sleeves, and top stay. If you only run a top trunk/AeroPack bag (or strap drybags directly to the arch legs), `carbon_arch_asa_modular_upper_no_mounts` cuts print Z-height from **`80.0 mm` down to `37.87 mm`**, reduces external build-plate-only support volume by **`~84%`** (`~22.5 cm³` shallow `1–5 mm` bed cradle vs. suspending the arch `21 mm` up on the pannier bars), and requires `4` fewer `M5` brass heatset inserts (`6×` total for the whole rack instead of `10×`).

- **C2 Horseshoe Loft Spine (`u = -1.1 mm` to `u = -218.5 mm`, trimmed internally at `s = -7.2 mm`):**

| Station `u` (mm) | Centerline `±Y` (mm) | Lateral Thickness `th` (mm) | Fore-Aft Chord `ch` (mm) | Section Type |
| :---: | :---: | :---: | :---: | :--- |
| `-1.1` | `0.0` | `25.0` | `34.0` | `SlotOverall(34.0, 25.0)` crown apex |
| `-6.5` | `13.5` | `21.0` | `35.0` | `SlotOverall` upper shoulder |
| `-16.5` | `24.5` | `18.4` | `36.4` | `SlotOverall` upper blend |
| `-31.0` | `34.8` | `17.4` | `37.6` | `SlotOverall` pre-pannier |
| `-61.0` | `48.4` | `16.6` | `38.0` | `SlotOverall` pannier mount level (`Y_pan = ±55.5 mm`) |
| `-105.0` | `61.9` | `15.5` | `36.0` | `SlotOverall` mid-upper leg |
| `-160.0` | `73.9` | `14.6` | `33.2` | `SlotOverall` pre-collar leg |
| `-220.0` | `83.4` | `13.9` | `30.2` | Enters `+1.1 mm` upper retention collar (`s = -8.0 mm`) |

- **Top Wishbone Pivot Bosses (`u = 0, w = 0`):** `74.0 mm` span (`Y = ±37.0 mm`), `Ø16.0 mm` outer boss diameter (`4.8 mm` radial wall around `Ø6.4 × 9.0 mm` M5 heatset insert bore + `Ø5.0 × 3.5 mm` thread relief), flaring via `R2.5 mm` concave root fillets into a `Ø21.2 mm` central crown bar.
- **Reinforced Pannier Cross-Tubes (`u = -61.0 mm, Y = ±55.5 mm`):** `80.0 mm` total fore-aft length (`w = -40.0 .. +40.0 mm`); `Ø16.0 mm` hook-clamping ends (`|w| = 25.0 .. 40.0 mm`) tapering at `51.3°` (`R2.8 mm` fillet) into a `Ø21.6 mm` central sleeve (`|w| ≤ 21.5 mm`) joined to the leg by a `39 → 48 mm` aerodynamic fairing; `4×` blind `Ø6.4 × 9.0 mm` M5 heatset insert bores (solid `54.0 mm` core—no hollow breakthrough).
- **Split Plane (`pl_split` at `U_SPLIT = -225.0 mm`):** Origin `(-225.00, ±84.08, 0.00) mm`, insertion tangent `z_dir = (-0.9912, ±0.1322, 0)` (`7.6°` outward splay angle), outward normal `x_dir = (±0.1322, +0.9912, 0)`.

### 3.2 A-Truss Top Wishbone Stay (`src/carbon_top_stay_asa_strong.py`)

![Sheet 3 — A-Truss Top Wishbone Stay Blueprint](docs/modular_images/mod_blueprint_3_top_stay_atruss.png)

![Reinforced Top Wishbone Stay CAD View](docs/modular_images/strong_stay_top.png)

- **Overall Envelope:** `372.5 mm` (`X = -9.5 .. +363.0 mm`) × `90.0 mm` (`Y = ±45.0 mm`) × `16.0 mm` (`Z = 0 .. 16.0 mm`), `0 mm²` overhangs under `45°` (`47.7°` nose/tail end bevels: `3.4 × 3.8 mm`).
- **Front Seatpost Clevis Tongue:** `8.0 mm` wide (`Y = ±4.0 mm` from `X = -9.5` to `+13.5 mm`) with `Ø5.4 mm` M5 transverse bore at `(X = 0, Z = 8.0 mm)` (`9.5 mm` front tip ligament) + `38.5 mm` solid Y-crotch gusset (`X = 13.5 .. 52.0 mm`, `R18 / R28 mm` outer fillets, `R9.5 mm` inner window fillet).
- **Twin Wishbone Blades & Mid-Span A-Truss Bridge:** `8.5 × 16.0 mm` rectangular blades (`2.24×` higher lateral `I_min` than `6.5 mm` carbon blades) tied together at `X = 178.0 .. 188.0 mm` by a `10.0 × 16.0 mm` crossbar (`R8.0 mm` fillets at all 4 window corners, `~9×` higher lateral buckling resistance).
- **Rear Pivot Lugs (`X = 351.0 mm`):** `74.0 mm` inner span (`Y = ±37.0 mm`), `90.0 mm` outer span (`Y = ±45.0 mm`, `8.0 mm` lug width), `Ø5.4 mm` M5 bore with shallow `Ø9.4 × 1.8 mm` outer counterbore leaving a **`6.2 mm` solid clamped lug web** (`12.0 mm` rear tip margin to `X = 363.0 mm`).

### 3.3 Joint Anatomy, Replaceable Lower Feet & Universal `95A TPU` Bumper Sleeve

![Sheet 4 — Joint Anatomy & Universal 95A TPU Sleeve Blueprint](docs/modular_images/mod_blueprint_4_joint_and_tpu_sleeve.png)

| Lower Foot Isometric View (`40.8 mm` Gothic-Stadium Socket & Spotfaces) | Lower Foot Mid-Plane Section Cut (`1.4 mm` Captive Stop Wall & Double-Shear Bores) |
| :---: | :---: |
| ![Lower Foot Isometric View (`40.8 mm` Gothic-Stadium Socket & Spotfaces)](docs/modular_images/modular_foot_left_iso.png) | ![Lower Foot Mid-Plane Section Cut (`1.4 mm` Captive Stop Wall & Double-Shear Bores)](docs/modular_images/modular_foot_section_cut.png) |

**Universal `95A TPU` Bumper Sleeve Section Cut (`61°` Snap Ramps & Screw-Head Relief Flute):**

![Universal `95A TPU` Bumper Sleeve Section Cut (`61°` Snap Ramps & Screw-Head Relief Flute)](docs/modular_images/modular_tpu_sleeve_section.png)

#### Structural Joint Specifications (`s = 0` at `u = -225.0 mm`)
1. **Male Gothic-Stadium Tenon (`Upper Arch`, `s = 0 .. +40.0 mm`):**
   - Cross-section: `12.0 mm` lateral (`X_local = -6.0 .. +6.0 mm`) × `24.4 mm` fore-aft (`Z = ±12.2 mm`, `±6.8 mm` flat side walls, `49°` self-supporting pointed-arch roof for flat `Z = 0` printing with zero sag), `1.6 mm` tip lead-in taper (`s = 38.4 .. 40.0 mm`).
   - Cross-bolt bores: `2× Ø5.4 mm` through-bores at **`s = 11.5 mm` and `s = 29.5 mm`** (`18.0 mm` center-to-center spacing).
2. **Flush Axial Compression Shoulder (`s = 0.0 mm`):**
   - **`397.5 mm²` perpendicular mating annulus per leg** (`795 mm²` total across both legs). Because the female socket is `40.8 mm` deep (`+0.8 mm` bottom tip clearance past the `40.0 mm` tenon), `100%` of downward cargo compression seats solidly on the flat `s = 0` shoulder rather than wedging the socket floor or shearing the bolts.
3. **Female Gothic-Stadium Socket & Captive-Shoulder Cuff (`Lower Foot`, `s = 0 .. +48.0 mm`):**
   - Socket bore: `12.4 × 24.8 mm` (`0.20 mm`/side slip clearance) × `40.8 mm` deep prismatic cavity (`0` internal supports).
   - Outer Recessed Cuff Belt (`s = -4.0 .. +44.0 mm`, `48.0 mm` total across seam): `25.2 mm` lateral (`X_local = -15.4 .. +9.8 mm`) × `31.6 mm` fore-aft (`Z = ±15.8 mm`), bounded at `s = -8.0 .. -5.8 mm` (on Upper Arch) and `s = +45.8 .. +48.0 mm` (on Lower Foot) by **`+1.1 mm` rounded snap-retention collars** (`27.4 × 33.8 mm`).
   - **Captive-Shoulder M5 Cross-Bolts (`s = 11.5` & `29.5 mm`):**
     * **Outer Face (`+X_local = +9.8 mm`):** `Ø9.6 × 1.6 mm` screw-head spotface leaving a `2.0 mm` solid clamping web (`+6.2 .. +8.2 mm`).
     * **Inner Face (`-X_local = -15.4 mm`):** `Ø6.4 × 7.8 mm` brass heatset insert bore (`-15.4 .. -7.6 mm`) stopping against a **`1.4 mm` solid internal ASA stop wall** (`-7.6 .. -6.2 mm`, pierced only by `Ø5.4 mm`). Tightening the outer `M5` bolt pulls the brass insert *into* solid compression against that `1.4 mm` stop wall—**pull-out into the tenon is physically impossible**.
4. **Universal `95A TPU` Bumper Sleeve (`src/carbon_arch_tpu_bumper.py`):**
   - Outer dimensions: `32.00 × 38.40 × 58.00 mm` (`s = -9.0 .. +49.0 mm`, centered at `s = +20.0 mm`; `3.4 mm` cushion wall over the recessed belt, `2.3 mm` wall over the `+1.1 mm` collars, `1.16 mm` minimum 3-bead end rim).
   - `100%` top-to-bottom and fore-to-aft symmetric (`det = +1` flip fits both Left `+Y` and Right `-Y` legs).
   - Internal `61°` self-supporting snap ramps (`z = 3.6 .. 5.4 mm` & `52.6 .. 54.4 mm`) + `0.15 mm` radial clearance + internal `+X` screw-head relief flute (`+8.8 .. +11.2 mm × ±5.2 mm`, `z = 9 .. 49 mm`) so button-head `M5` screws sit completely hidden without bulging the outer TPU surface.

---

## 4. CalculiX 2.23 FEA Structural Load Ratings & Joint Verification

> [!IMPORTANT]
> **Linear Static FEA Scope & FDM Knockdown Note:** Linear static finite-element analysis (`CalculiX 2.23`, quadratic 10-node `C3D10` tetrahedra) models bulk isotropic elastic behavior (`Asa_GENERIC`: `E = 2,250 MPa` [range `1,900–2,600 MPa`], `ν = 0.375`, density `1.07 g/cm³`, evaluated against the conservative low-end bulk yield limit of **`40.0 MPa`** [range `40–50 MPa`]). It is a comparative structural sizing check, **not** a physical certification: real FDM prints exhibit `~55–65%` Z-interlayer tensile bond strength (`~22–26 MPa` across layers), infill stiffness knockdown (`~75–80%` effective stiffness at `6` perimeters + `55%` gyroid infill), road-shock fatigue, and sustained bolt-clamp creep. All real-world kg payload ratings below already apply those FDM knockdown factors on top of the CalculiX stresses.

### Summary of All 5 Modular CalculiX 2.23 Studies (`./FEA/modular_*/`)

| Study Folder | Load Case & Boundary Conditions | Mesh (`C3D10` Tets / DOF) | Applied vs. Reaction Force (`N`) | Peak von Mises (Gauss) | Safety Factor (vs. `40 MPa`) | Max Deflection (Plot Scale) | Peak Stress Location |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`modular_vertical_20kg`** | **4-Part ASA Frame:** `20 kg` (`196.2 N`) symmetric panniers + `1g` self-weight; clevis & `4×` dropout M5 bores fixed | `68,073` tets / `370,776` DOF | `[0, 0, -202.12]` / `[0, 0, +202.12]` | **`4.33 MPa`** (`3.80 MPa`) | **`9.24`** (`PASS`) | **`0.194 mm`** (`×180`) | Right M5 dropout bore edge; upper arch `2.68 MPa`; joint cuff `< 1.0 MPa` |
| **`modular_asymmetric_sway`** | **4-Part ASA Frame:** `10 kg` left bag + `0.3g` lateral sway + `0.5g` hard braking + `1g` gravity | `68,073` tets / `370,776` DOF | `[-52.01, 31.21, -104.02]` / `[+52.01, -31.21, +104.02]` | **`7.41 MPa`** (`7.02 MPa`) | **`5.40`** (`PASS`) | **`1.080 mm`** (`×33`) | Left M5 dropout bore edge; upper arch peak `3.09 MPa` (`SF = 12.9`) |
| **`modular_combined_25kg`** | **4-Part ASA Frame:** `16 kg` panniers (`157.0 N`) + `9 kg` top trunk bag (`88.3 N`) + `1g` gravity (`25 kg` total) | `68,073` tets / `370,776` DOF | `[0, 0, -251.17]` / `[0, 0, +251.17]` | **`13.73 MPa`** (`12.70 MPa`) | **`2.91`** (`PASS`) | **`1.260 mm`** (`×28`) | Top stay front seatpost M5 clevis (`top_stay`); arch crown `6.94 MPa` |
| **`modular_foot_socket_sway`** | **Isolated Left Foot:** `2×` dropout M5 bores fixed; `-115.6 N` axial + `31.0 N` sway + `24.8 N` braking on socket & `2× M5` bolt bores | `21,638` tets / `116,211` DOF | `[-115.65, 31.00, 24.80]` / `[+115.65, -31.00, -24.80]` | **`14.25 MPa`** (`12.47 MPa`) | **`2.81`** (`PASS`) | **`3.053 mm`** (`×3.3`, unbraced) | Upper M5 frame dropout hole edge (`0` straightened tets; socket cuff `< 3.5 MPa`!) |
| **`modular_upper_tenon_20kg`** | **Isolated Upper Arch (Zero-Shoulder Worst Case):** `20 kg` (`196.2 N`) hung *100% on the `4× Ø5.4 mm` tenon M5 bolt bores* + top pivot roller | `30,922` tets / `169,137` DOF | `[-190.30, 0, -60.00]` / `[+190.30, 0, +60.00]` | **`1.97 MPa`** (`2.18 MPa`) | **`20.3`** (`PASS`) | **`0.094 mm`** (`×180`) | Upper `Ø5.4 mm` cross-bolt bore inside `12.0 × 24.4 mm` male tenon |

*(Modeling note: In the 3 assembly studies, the 4 load-bearing ASA parts meet with `0.000 mm` gap and `0.000 mm³` overlap across `2× 397.5 mm²` tenon shoulders and `253.3 mm²` wishbone pivot bosses, modeled as bonded interfaces; the `2×` non-structural `95A TPU` rub-guard sleeves float at `0.15 mm` slip clearance and are omitted from the structural mesh. In `modular_foot_socket_sway`, halving mesh size from `6.5` to `5.08 mm` shifted the nodal peak `22.5%` [`13.45 → 16.48 MPa`] right on the sharp fixed edge of the M5 dropout hole—an expected Dirichlet fixture singularity mitigated in service by wide `Ø15 mm` DIN 9021 stainless fender washers.)*

| `20 kg` Symmetric Panniers (`4.33 MPa` peak, `SF = 9.24`, `×180` scale) | `10 kg` Asymmetric Left Bag + `0.3g` Sway + `0.5g` Braking (`7.41 MPa` peak, `SF = 5.40`, `×33` scale) |
| :---: | :---: |
| ![CalculiX FEA — 20 kg Symmetric Panniers](docs/modular_images/fea_modular_vertical_20kg_stress.png) | ![CalculiX FEA — 10 kg Asymmetric Left Bag + 0.3g Sway + 0.5g Braking](docs/modular_images/fea_modular_asymmetric_sway_stress.png) |

| `25 kg` Combined Panniers + Top Bag (`13.73 MPa` peak at Clevis, `SF = 2.91`, `×28` scale) | Isolated Foot Socket & Bolt Check (`14.25 MPa` at Dropout Hole; Socket Cuff `< 3.5 MPa`) |
| :---: | :---: |
| ![CalculiX FEA — 25 kg Combined Panniers + Top Bag](docs/modular_images/fea_modular_combined_25kg_stress.png) | ![CalculiX FEA — Isolated Foot Socket & Bolt Check](docs/modular_images/fea_modular_foot_socket_sway_stress.png) |

**Isolated Upper Arch Tenon Double-Shear Bolt Check (`1.97 MPa` peak, `SF = 20.3`):**

![CalculiX FEA — Isolated Upper Arch Tenon Double-Shear Bolt Check (`1.97 MPa` peak, `SF = 20.3`)](docs/modular_images/fea_modular_upper_tenon_20kg_stress.png)

### Key Engineering Takeaways & Safe Real-World Payload Limits
1. **The Split Joint Is Stronger Than the Leg Shaft:** Placing the split inside the `25.2 × 31.6 mm` recessed cuff belt raises local section modulus well above the `13.9 × 30.2 mm` upper leg, keeping joint cuff stress **below `1.0–3.5 MPa`** across every load case. Even if the `397.5 mm²` compression shoulder were completely unloaded (`modular_upper_tenon_20kg`), the `4× M5` bolts in double shear stress the ASA tenon bores to just **`1.97 MPa` (`SF = 20.3`)**.
2. **Safe Real-World FDM ASA Working Payload Ratings** *(accounting for `3–3.5×` pothole impact spikes, FDM Z-layer anisotropy, `55%` gyroid core, and `45–55 °C` sun-soaked ASA creep)*:
   - **Paved Road / Commuting / Smooth Gravel:** **`15–18 kg` total** (`7.5–9 kg` per pannier; max **`5 kg`** on top stay deck).
   - **Rough Gravel / Unpaved Bikepacking:** **`10–12 kg` total** (`5–6 kg` per pannier; max **`3 kg`** on top stay deck).
   - **Inspect First:** If overloaded or struck in a crash, inspect the **front seatpost M5 clevis tongue** (`13.37 MPa` under `9 kg` top deck load) and the **lower M5 frame dropout shoes** (`5.77 MPa` sway peak) first.

---

## 5. Slicer Settings, Hardware BOM & Step-by-Step Assembly

### 5.1 Recommended Slicer Settings

| Parameter | Structural Frame Parts (**ASA** — Plates 1 & 2) | Universal Bumper Sleeves (**`95A TPU`** — Plate 3) |
| :--- | :--- | :--- |
| **Material** | UV-stabilized **ASA** (dried `4 h @ 65 °C` before printing) | **`95A` Shore A TPU** (dried `4 h @ 55 °C`) |
| **Layer Height / Nozzle** | **`0.20 mm`** (`0.4 mm` or `0.6 mm` nozzle) | **`0.20 mm`** (`0.4 mm` nozzle) |
| **Wall Loops (Perimeters)** | **`6` walls (`2.4 mm` solid shell)** — critical around tenons, sockets & M5 bores | **`3` walls (`1.2 mm` shell)** |
| **Top / Bottom Solid Layers** | **`6` top / `6` bottom (`1.2 mm`)** | **`4` top / `4` bottom (`0.8 mm`)** |
| **Infill** | **`55%` Gyroid** (`100%` modifier around dropout shoes & wishbone clevis optional) | **`20–25%` Gyroid** (preserves elastomeric cushion compliance) |
| **Temperatures** | Nozzle **`255–265 °C`**, Bed **`100–105 °C`**, Enclosed Chamber **`45–55 °C`** | Nozzle **`220–230 °C`**, Bed **`40–50 °C`** |
| **Part Cooling Fan** | **`0–15%`** (`25%` max on steep overhangs) for maximum Z-interlayer fusion | **`30–50%`** |
| **Supports** | **Build-plate-only Snug/Organic** under the rounded upper-arch underside (`~22.5 cm³` shallow `1–5 mm` cradle on `no_mounts`; `21 mm` bed standoffs on `with_mounts`); **`0` internal supports** inside tenon bores, sockets, or top stay (`5 mm` outer brim recommended) | **None (`0` supports!)** — print standing upright on `Z = 0` |

### 5.2 Complete Fastener & Heatset Insert Hardware BOM

| Qty | Fastener / Insert Specification | Location on Rack |
| :---: | :--- | :--- |
| **`6×`** | **`M5 × 8 mm` (`Ø6.4–6.5 mm` OD) Knurled Brass Heatset Inserts** | Upper Arch: `2×` top wishbone pivot bosses (`Ø6.4 × 9.0 mm` bores) + `4×` pannier cross-tube ends (`Ø6.4 × 9.0 mm` bores) |
| **`4×`** | **`M5 × 7–8 mm` (`Ø6.4–6.5 mm` OD) Knurled Brass Heatset Inserts** | Lower Feet (`2×` per foot): inner wheel-facing captive-shoulder bores (`Ø6.4 × 7.8 mm`, backed by `1.4 mm` solid stop wall) |
| **`4×`** | **`M5 × 22 mm` (or `25 mm` w/ thin washer) ISO 7380 Stainless Button-Head Screws** | Bumper Joint (`2×` per foot): enter outer `Ø9.6 mm` spotfaces, pass in double shear through `40 mm` tenon, thread into inner captive M5 inserts |
| **`2×`** | **`M5 × 16 mm` DIN 912 Socket-Head Cap Screws + `M5` Washers** | Top Wishbone Rear Lugs → Upper Arch `Ø16 mm` Pivot Bosses (`6.2 mm` lug web + `9.8 mm` insert engagement) |
| **`4×`** | **`M5 × 16–20 mm` Stainless Bolts + `4× Ø15 mm` DIN 9021 Wide Fender Washers** | Lower Foot Direct-Mount Dropout Shoes → Bike Frame M5 Rack Eyelets (`2×` per side; wide washers prevent ASA bolt creep!) |
| **`1×`** | **`M5` Seatpost Clamp Clevis Pin / Bolt + `M5` DIN 985 Nyloc Nut** | Front `8.0 mm` Wishbone Tongue → Seatpost Collar Clamp |

> [!CAUTION]
> **NEVER Use Liquid Anaerobic Threadlocker (Loctite 242 / 243) on ASA!**
> Liquid methacrylate ester threadlockers chemically attack amorphous styrenic plastics (`ASA` and `ABS`), causing rapid environmental stress cracking around bolt holes within days. Use **dry-film threadlocker ONLY (Vibra-Tite VC-3)**, **nylon-patch bolts**, or **DIN 985 Nyloc nuts** where applicable, and torque `M5` fasteners into ASA to **`2.5–3.0 N·m`** (snug—do not crush-yield the polymer). On the bumper joint, the snap-fit `95A TPU` sleeve also physically traps both screw heads!

### 5.3 Step-by-Step Assembly & Foot-Swapping Procedure

1. **Install the `10×` M5 Brass Heatset Inserts (`265–275 °C` Soldering Iron Tip):**
   - Press `6× M5 × 8 mm` inserts flush into the `2×` top pivot bosses and `4×` pannier bar ends on `carbon_arch_asa_modular_upper`.
   - Press `2× M5 × 7–8 mm` inserts into the **inner (wheel-facing)** `Ø6.4 × 7.8 mm` bores of each Lower Foot until they bottom gently against the `1.4 mm` internal captive stop wall (`0.2 mm` below flush). Let cool completely.
2. **Pre-Slide the Universal `95A TPU` Bumper Sleeves:**
   - Before bolting the feet onto the upper arch, slide one `carbon_arch_tpu_bumper` sleeve **up from the bottom `13 × 22.6 mm` dropout shoe** of each Lower Foot (orientation is reversible top-to-bottom and fore-to-aft; just keep the slightly thicker outer cushion / internal screw-relief flute facing **outward** away from the wheel) and park it temporarily down on the lower leg shaft below the cuff collar.
3. **Seat & Bolt the Mortise-and-Tenon Bumper Joints:**
   - Slide `modular_foot_left` (`+Y`) and `modular_foot_right` (`-Y`) onto the `40.0 mm` male tenons of `carbon_arch_asa_modular_upper` until the `397.5 mm²` `s = 0` compression shoulders seat **`100%` flush**.
   - Insert `2× M5 × 22 mm` button-head stainless screws (with dried Vibra-Tite VC-3 if desired) into the outer `Ø9.6 mm` spotfaces on each foot and torque evenly to **`2.5–3.0 N·m`**.
4. **Snap the `95A TPU` Bumper Sleeves Over the Seam:**
   - Push each `95A TPU` sleeve upward over the lower `+1.1 mm` retention collar until its upper skirt clicks over the upper `+1.1 mm` retention collar on the Upper Arch—sealing the `u = -225.0 mm` seam and locking all `4×` M5 cross-bolts invisibly underneath.
5. **Attach the Top Wishbone Stay & Mount to Bike:**
   - Fasten `carbon_top_stay_asa_strong` to the upper arch pivot bosses using `2× M5 × 16 mm` socket-head cap screws (leave slightly rotatable until mounted on the bike).
   - Bolt both lower dropout shoes to your frame's direct-mount M5 eyelets using **`Ø15 mm` DIN 9021 stainless fender washers** against the flat outer ASA shoe faces (`2.5–3.0 N·m`), connect the front wishbone tongue to your seatpost clamp, and torque the rear wishbone pivot bolts to **`2.5–3.0 N·m`**.
6. **Swapping Feet for Another Bike (`< 3 Minutes`):**
   - Simply flex each `95A TPU` sleeve downward off the upper collar, back out the `2× M5` cross-bolts per side, slide on your `-20 mm` Short or `+20 mm` Tall ASA feet, retorque, and snap the same `95A TPU` sleeves right back over the joints.
