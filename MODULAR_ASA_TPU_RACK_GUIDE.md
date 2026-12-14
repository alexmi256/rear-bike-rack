# Smooth Modular ASA + 95A TPU Pannier Rack — Engineering, CAD & Build Guide

This standalone manual documents the **active standard build** of the Highend Carbon Pannier Rack-compatible direct-mount rear pannier rack: the **7-Piece Smooth Yane-Okkake Chevron V-Saddle Scarf + Keyed-Bridle Split Top Stay ASA + OEM-Style Tapered Slip-On `95A TPU` Rub-Bumper System** (`carbon_rack_assembly_asa_optb`).

> [!NOTE]
> Earlier design iterations have been archived in [`./archive/`](./archive/) so the root workspace, [`./3MF/`](./3MF/), [`./STL/`](./STL/), [`./STEP/`](./STEP/), [`./GLB/`](./GLB/), [`./docs/images/`](./docs/images/), and [`./FEA/`](./FEA/) directories contain only files pertaining to this active standard build:
> - **v1 (`1:1` OEM Carbon Replica)** & **v2 (1-Piece Reinforced ASA):** [`./archive/v1_oem_1to1_replica/`](./archive/v1_oem_1to1_replica/), [`./archive/v2_one_piece_asa_strong/`](./archive/v2_one_piece_asa_strong/), and [`./archive/CAD_EVOLUTION_HISTORY_V1_TO_V3.md`](./archive/CAD_EVOLUTION_HISTORY_V1_TO_V3.md).
> - **v3 / Option A (Recessed Gothic-Stadium Mortise & Tenon + Snap-On TPU Cuff):** [`./archive/v3_option_a_mortise_tenon/`](./archive/v3_option_a_mortise_tenon/) (complete manual at [`MODULAR_ASA_TPU_RACK_GUIDE.md`](./archive/v3_option_a_mortise_tenon/MODULAR_ASA_TPU_RACK_GUIDE.md) and head-to-head engineering/FEA comparison at [`OPTION_A_VS_OPTION_B_COMPARISON.md`](./archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md)).

---

## 1. System Architecture & Bill of Printable Parts

By pairing a **`44.5 mm` Yane-Okkake Chevron V-Saddle Scarf** on the smooth continuous arch legs (`u = -180.0 .. -224.0 mm`), a **2-Piece Full-Depth `46.4°` Trapezoidal Keyed Twin-Rail Bridle Top Stay** (`+0 / +30 / +60 / +90 mm` modular spans with 3 bungee cross-beams and sleek `R3.2 / R4.2 mm` filleted undersides), and closed `360°` **OEM-style tapered slip-on `95A TPU` rub bumpers** cleanly below the arch joint (`u = -228.0 .. -288.0 mm`), this architecture delivers:
1. **100% Standard `256 × 256 mm` Printer-Bed Compatibility (`0` Joint Overhangs):** Every structural ASA part—Upper Arch (`236.4 × 181.7 mm`), Standard Lower Feet (`238.9 × 34.9 mm`), Split Top Stay Rear (`221.8 × 90.0 mm`), and Split Top Stay Front (`188.3 / 218.3 / 248.3 mm` straight; `+90 mm` at `226.5 mm` diagonal)—prints flat on standard `256 × 256 mm` beds (Bambu Lab X1C/P1S/A1, Prusa Core One/MK4) with zero supports on any mating joint face.
2. **Near-Isotropic Arch Splice (`837.1 mm²` Contact per Leg) & Full-Depth Mid-Span Top Stay Splice (`2,264 mm²` Contact):** On the arch, the oblique Chevron scarf retains `~74–76%` of leg height at both roots with `0.6|t|` V-saddle interlock. On the top stay, splitting in plan view retains **100% of the `16.0 mm` vertical depth** across both halves where mid-span cargo bending peaks, transferring load across `46.4°` trapezoidal keys clamped by `4×` flush lateral `M5 × 16 mm` bolts into `M5 × 5.8 mm` heatset inserts.
3. **3 Cargo Cross-Beams & Frame-Geometry Modularity (Feet `0..+80 mm`, Stay `+0..+90 mm`):** Three top-stay cross-beams (front rung, middle joint beam, rear rung) provide 3 enclosed cargo windows plus the rear open-U for flexible bungee cord hooking on a completely flat, bolt-free cargo deck. Swapping bike sizes only requires printing a pair of lower feet (`0 / +20 / +40 / +60 / +80 mm`) or a longer front top-stay half (`+0 / +30 / +60 / +90 mm`)—reusing the exact same upper arch, rear stay piece, and `95A TPU` bumpers.
4. **Independent OEM-Zone `95A TPU` Rub Bumpers:** Two universal `95A TPU` sleeves (`~12.0 g` each, `0` supports, unbroken `2.8 mm` outer rub pad) slide up from the narrower `22.6 mm` dropout shoes and self-wedge at `u = -228 .. -288 mm` (`4.0 mm` below the Chevron joint, allowing joint bolt inspection/retorquing without removing the bumpers).

| With Pannier Mounts & OEM TPU Bumpers | Side-Quarter Profile With TPU Bumpers |
| :---: | :---: |
| ![Assembled Smooth Standard Rack — With Pannier Mounts & OEM TPU Bumpers](docs/images/optb_assy_with_tpu_preview.png) | ![Assembled Smooth Standard Rack — Side-Quarter Profile With TPU Bumpers](docs/images/optb_assy_with_tpu_side.png) |

| No-Mounts Variant (Top-Deck / Trunk-Bag Setup) | Bare Clamped 5-Part ASA Frame Without TPU Sleeves |
| :---: | :---: |
| ![Assembled Smooth Standard Rack — No-Mounts Variant (Top-Deck / Trunk-Bag Setup)](docs/images/optb_assy_no_mounts_preview.png) | ![Bare Clamped 5-Part ASA Frame Without TPU Sleeves](docs/images/optb_assy_side.png) |

### Active Printable Deliverables (`./3MF/`, `./STL/`, `./STEP/`, `./GLB/`)

*(Note: Arch/foot filenames retain their `_optb` identifier to keep exact provenance with the CAD modules and CalculiX FEA files and prevent accidental part mixing with archived Option A `_modular_` files in slicers.)*

| Component | File Base Name | Material | Qty | Print Bounds (`X × Y × Z`) | Est. Solid Mass |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1A. Smooth Upper Arch (With Mounts)** | `carbon_arch_asa_optb_upper` | **ASA** | `1×` | `236.4 × 181.7 × 80.0 mm` | `~302 g` solid (`256 × 256` straight) |
| **1B. Smooth Upper Arch (No Mounts)** | `carbon_arch_asa_optb_upper_no_mounts` | **ASA** | Alt `1×` | `236.4 × 181.7 × 37.8 mm` | `~267 g` solid (`-52.7%` Z-height) |
| **2. Standard Left Foot (`0 mm`)** | `carbon_arch_asa_optb_foot_left` | **ASA** | `1×` | `238.9 × 34.9 × 31.0 mm` | `~74 g` solid (`418.0 mm` arch; V-keel up) |
| **3. Standard Right Foot (`0 mm`)** | `carbon_arch_asa_optb_foot_right` | **ASA** | `1×` | `238.9 × 34.9 × 31.0 mm` | `~74 g` solid (`418.0 mm` arch; V-keel up) |
| **4. Universal OEM-Style Rub Bumper** | `carbon_arch_tpu_bumper_optb` | **`95A TPU`** | `2×` | `18.7 × 33.4 × 60.0 mm` | `~12.0 g` each (`~24.0 g` pair) |
| **5. Split Top Stay — Rear (Shared)** | `carbon_top_stay_split_rear` | **ASA** | `1×` | `221.8 × 90.0 × 19.0 mm` | `~86 g` solid (central `22 × 12 mm` filleted bungee/strap pill slot + 3-wave `6 mm` rung; deck down; `256 × 256` straight) |
| **6A. Split Top Stay — Front (Default)** | `carbon_top_stay_split_front` | **ASA** | `1×` | `188.3 × 67.7 × 19.0 mm` | `~77 g` solid (2-wave `6 mm` rung; `351 mm` span; `256 × 256` straight) |
| *6B. Split Top Stay — Front (`+30 mm`)* | `carbon_top_stay_split_front_p30` | **ASA** | Opt. | `218.3 × 67.7 × 19.0 mm` | `~85 g` solid (2-wave `6 mm` rung; `381 mm` span; `256 × 256` straight) |
| *6C. Split Top Stay — Front (`+60 mm`)* | `carbon_top_stay_split_front_p60` | **ASA** | Opt. | `248.3 × 67.7 × 19.0 mm` | `~94 g` solid (2-wave `6 mm` rung; `411 mm` span; `256 × 256` straight/diag) |
| *6D. Split Top Stay — Front (`+90 mm`)* | `carbon_top_stay_split_front_p90` | **ASA** | Opt. | `278.4 × 67.7 × 19.0 mm` | `~102 g` solid (2-wave `6 mm` rung; `441 mm` span; `226.5 mm` diag @ `44°`) |
| *Legacy 1-Piece Top Stay* | `carbon_top_stay_asa_strong` | **ASA** | Opt. | `372.5 × 90.0 × 16.0 mm` | `~124 g` solid (`354 × 370 mm` large bed only) |
| *Alt: Tall Feet (`+20 mm`)* | `carbon_arch_asa_optb_foot_{left,right}_tall_p20` | **ASA** | Opt. | `258.9 × 34.9 × 31.0 mm` | `~81 g` solid each (`438.0 mm`; `191.7 mm` diag @ `40°`) |
| *Alt: Tall Feet (`+40 mm`)* | `carbon_arch_asa_optb_foot_{left,right}_tall_p40` | **ASA** | Opt. | `278.9 × 34.9 × 31.0 mm` | `~87 g` solid each (`458.0 mm`; `205.6 mm` diag @ `41°`) |
| *Alt: Tall Feet (`+60 mm`)* | `carbon_arch_asa_optb_foot_{left,right}_tall_p60` | **ASA** | Opt. | `298.9 × 34.9 × 31.0 mm` | `~93 g` solid each (`478.0 mm`; `219.8 mm` diag @ `41°`) |
| *Alt: Tall Feet (`+80 mm`)* | `carbon_arch_asa_optb_foot_{left,right}_tall_p80` | **ASA** | Opt. | `318.9 × 34.9 × 31.0 mm` | `~100 g` solid each (`498.0 mm`; `233.9 mm` diag @ `41°`) |
| *Reference Assemblies* | `carbon_rack_assembly_asa_optb[_no_mounts]` | Multi | Ref | `402.1 × 210.8 × 426.0 mm` (`382.0 × 210.8 × 419.6`) | `~644 g` (`~609 g` no-mounts); do not slice directly |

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

### Print-Bed Strategy (`100%` Standard `256 × 256 mm` Print-Bed Compatible!)
1. **Plate 1A (ASA — Upper Arch on `256 × 256 mm` Bed):** Place `carbon_arch_asa_optb_upper` (or `_no_mounts`, **`236.4 × 181.7 mm`**) flat on `Z = 0` with its **Chevron V-troughs facing `+Z` upward** (`0` supports on mating V-trough faces; build-plate-only support under the rounded underside).
2. **Plate 1B (ASA — Lower Feet on `256 × 256 mm` Bed):** Place `carbon_arch_asa_optb_foot_left` and `carbon_arch_asa_optb_foot_right` (**`238.9 × 34.9 mm`** each, pre-flipped `180°` so their **Chevron V-keels face `+Z` upward**) side-by-side straight on a `256 × 256 mm` bed. Optional Tall feet (`+20/+40/+60/+80 mm`) fit on a `256 × 256 mm` bed rotated `~40–41°` diagonally.
3. **Plate 2 (ASA — Two-Piece Split Top Stay on `256 × 256 mm` Bed):** Place `carbon_top_stay_split_rear` (**`221.8 × 90.0 × 19.0 mm`**) and your chosen `carbon_top_stay_split_front` (**`188.3 / 218.3 / 248.3 × 67.7 × 19.0 mm`** straight; `+90 mm` **`278.4 × 67.7 × 19.0 mm`** rotated `44°` diagonally → `226.5 mm` square envelope) **flat deck-face-down on `Z = 0`** (smooth wave crests touch the bed while the `6.0 mm`-deep curved hook arches and rounded downward-curving wave undersides print upward cleanly; both fit side-by-side on a single `256 × 256` plate for Default and `+30 mm` sizes). *(Legacy 1-piece `carbon_top_stay_asa_strong` remains available for `354 × 370 mm` beds at `35°` diagonal.)*
4. **Plate 3 (`95A TPU` — Universal OEM-Style Rub Bumpers):** Print `2×` `carbon_arch_tpu_bumper_optb` (`18.7 × 33.4 × 60.0 mm`) standing vertically on `Z = 0` with the **wider top end (`u = -228.0 mm`) down on the build plate** (`0 mm²` overhangs under `45°`, `0` supports).

### Swappable Top Stay Length Table (`extension_mm`, `src/carbon_top_stay_asa_split.py`)

| Variant | `extension_mm` | Front Piece Print Bounds | Pivot-to-Pivot Span | Total Assembled Length | `256 × 256` Bed Fit (with Shared `221.8 × 90.0 mm` Rear) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Default (`+0 mm`)** | `0.0 mm` | `188.3 × 67.7 × 19.0 mm` | `351.0 mm` | `372.5 mm` | Straight (`68 mm` margin; pairs on 1 plate with rear!) |
| **Extended (`+30 mm`)** | `+30.0 mm` | `218.3 × 67.7 × 19.0 mm` | `381.0 mm` | `402.5 mm` | Straight (`38 mm` margin; pairs on 1 plate with rear!) |
| **Extended (`+60 mm`)** | `+60.0 mm` | `248.3 × 67.7 × 19.0 mm` | `411.0 mm` | `432.5 mm` | Straight (`8 mm` margin) or `~204 mm` diag @ `43°` |
| **Extended (`+90 mm`)** | `+90.0 mm` | `278.4 × 67.7 × 19.0 mm` | `441.0 mm` | `462.5 mm` | Diagonal (`226.5 mm` @ `44°`, `29.5 mm` brim margin) |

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

### 3.2 Two-Piece Split Top Wishbone Stay (`src/carbon_top_stay_asa_split.py`)

| Assembled Two-Piece Split Top Stay (`351 mm` Default, 3 Cargo Cross-Beams) | Exploded `46.4°` Trapezoidal Keyed Twin-Rail Bridle Joint |
| :---: | :---: |
| ![Assembled Two-Piece Split Top Stay](docs/images/optb_split_stay_iso.png) | ![Exploded Keyed Bridle Split Top Stay](docs/images/optb_split_stay_exploded.png) |

| Printable Rear Piece (`221.8 × 90.0 mm`, Deck Down, `R3.2/R4.2 mm` Underside Up) | Printable Front Piece (`188.3 × 67.7 mm`, Deck Down, `0` Supports) |
| :---: | :---: |
| ![Printable Rear Split Top Stay](docs/images/optb_split_stay_rear_print.png) | ![Printable Front Split Top Stay](docs/images/optb_split_stay_front_print.png) |

- **Smooth Downward-Arching Wave Bungee-Hook Cross-Beams (`5` Recessed Hook Valleys):** Both the front cross-beam (`2` symmetric valleys at `Y = ±7.55 mm`, `15.1 mm` pitch) and rear cross-beam (`3` symmetric valleys at `Y = -15.6, 0.0, +15.6 mm`, `15.6 mm` pitch) curve smoothly downward using G1-continuous bi-arc waves matching the flowing underside profile—with zero sharp corners. Each valley dips **`6.0 mm`** below the flat `Z = 16.0 mm` cargo shelf (`Z = 10.0 mm`, `~R5.2–5.5 mm` smooth cradle arc clearing `Ø5.8 mm` round wire hooks and `~9.8 × 4.0 mm` flat/oval hook spines below the shelf), paired with soft rounded crests (`~R2.2–2.4 mm`, `0.5 mm` flat bed-contact lands at `Z = 16.0 mm`) and a matching `R4.2/R3.2 mm` rounded downward wave belly (`Z = -3.0 mm` at valleys, maintaining `~13.0 mm` continuous rung depth).
- **Full-Depth `46.4°` Trapezoidal Keyed Twin-Rail Bridle Joint (`2,264 mm²` Seated Contact):**
  - Splits in plan view at `|Y| = 20.5 mm` across a `38.0 mm` overlap (`x = span - 210 .. span - 172 mm`) so **both halves retain 100% of the full `16.0 mm` beam depth** right where mid-span cargo bending peaks.
  - Both Front rails continue colinearly into thick outer cheeks (`11.2 → 13.4 × 16.0 mm`) with inward `46.4°` trapezoidal keys (`2.5 mm` deep, `4.0 mm` flat crest); the Rear piece's `40.7 × 16.0 mm` solid grooved tenon slides forward (`-X`) into the Front U-yoke with uniform `0.15 mm` print clearance (`0.0000 mm` seated FEA contact).
  - Clamped laterally by **`4× M5 × 16 mm` SHCS** (`2` per rail, `19.0 mm` pitch, completely flush-recessed inside `Ø9.4 mm` side counterbores with `8.5 mm` clamped ASA flanges) threading into **`4× M5 × 5.8 mm` short brass heatset inserts** (`Ø6.4 × 6.4 mm` bore + `Ø7.5 × 0.6 mm` flat anti-mushroom landing pad + `Ø5.4 × 2.6 mm` bolt-tip relief) installed from the 100% open outer flanks of the Rear tenon.
- **Sleek Underside Fillets & Deck-Down Printing:** Underside edges carry **`R3.2 mm` outer perimeter fillets** (keeping flat vertical walls below every `Ø9.4 mm` side counterbore) and **`R4.2 mm` interior window fillets** sweeping seamlessly across the wavy underside bellies; one unified **`0.8 mm × 45°` perimeter chamfer** sweeps continuously along the flat top deck and through every smooth wave valley. Verified `OK` (`0` errors) in `cad model dfm --build-volume 256x256x256` across all 5 printable pieces (`rear`, `front` `+0/+30/+60/+90 mm`), min walls `2.50–4.20 mm` (minor localized `< 0.7%` surface-area warnings only on the small `~R5.3 mm` curved arch crowns and `~R2.3 mm` rounded wave crests touching the bed).
- **Mounting Interfaces (100% Unchanged Compatibility):** `8.0 mm` front seatpost clevis tongue (`Ø5.4 mm` M5 hole, `9.5 mm` tip ligament, `38.5 mm` solid Y-crotch gusset) and `74.0 mm` inner / `90.0 mm` outer rear pivot lugs (`6.2 mm` clamped web behind `Ø9.4 × 1.8 mm` counterbores). *(Legacy 1-piece `carbon_top_stay_asa_strong` remains available in `./3MF/` for large-bed printers.)*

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
> **Linear Static FEA Scope & FDM Knockdown Note:** Linear static finite-element analysis (`CalculiX 2.23`, quadratic 10-node `C3D10` tetrahedra) models bulk isotropic elastic behavior (`Asa_GENERIC`: `E = 2,250 MPa` [range `1,900–2,600 MPa`], `ν = 0.375`, density `1.07 g/cm³`, evaluated against the conservative low-end bulk yield limit of **`40.0 MPa`** [range `40–50 MPa`]) on the **bare 5-part clamped load-bearing ASA frame** (`0.0 mm` seated bonded contact on the arch Chevron V-saddles and `2,264 mm²` top-stay keyed bridle splice, omitting the non-structural `95A TPU` sleeves) plus isolated part/stay studies. It is a comparative first-pass structural sizing check, **not** a physical certification: real FDM prints exhibit `~55–65%` Z-interlayer tensile bond strength (`~22–26 MPa` across layers), infill stiffness knockdown, road-shock fatigue, and sustained bolt-clamp creep. Real-world payload ratings below already apply those FDM knockdown factors.

### Summary of All 7 CalculiX 2.23 Studies (`./FEA/optb_*/`)

| Study Folder | Load Case & Boundary Conditions | Mesh (`C3D10` Tets / DOF) | Applied vs. Reaction Force (`N`) | Peak von Mises (Gauss) | Safety Factor (vs. `40 MPa`) | Max Deflection (Plot Scale) | Peak Stress Location |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`optb_vertical_20kg`** | **5-Part ASA Frame:** `20 kg` (`196.2 N`) symmetric panniers + `1g` self-weight; clevis & `4×` dropout M5 bores fixed | `64,952` tets / `358,410` DOF (`15.13 mm`) | `[0, 0, -202.29]` / `[0, 0, +202.29]` | **`13.55 MPa`** (`13.14 MPa`) | **`2.95`** (`PASS`) | **`0.247 mm`** | Sharp bonded-edge arch jaw corner (`s=0`); feet `8.45–8.85 MPa` (`SF 4.5+`), split stay `1.43–1.50 MPa` (`SF 26+`) |
| **`optb_asymmetric_sway`** | **5-Part ASA Frame:** `10 kg` left bag + `0.3g` lateral sway + `0.5g` hard braking + `1g` gravity | `64,952` tets / `358,410` DOF (`15.13 mm`) | `[-52.09, 31.26, -104.19]` / `[+52.09, -31.26, +104.19]` | **`12.56 MPa`** (`12.12 MPa`) | **`3.19`** (`PASS`) | **`1.221 mm`** (`×28`) | Lower bonded-edge arch jaw corner on left leg; bulk joint `< 3–4 MPa`, split stay `0.80–2.92 MPa` (`SF 13–49`) |
| **`optb_combined_25kg`** | **5-Part ASA Frame:** `16 kg` panniers (`157.0 N`) + `9 kg` top trunk bag (`88.3 N` across both split-stay deck halves) + `1g` gravity | `64,952` tets / `358,410` DOF (`15.13 mm`) | `[0, 0, -251.34]` / `[0, 0, +251.34]` | **`16.83 MPa`** (`16.31 MPa`) | **`2.38`** (`PASS`) | **`1.410 mm`** (`×24`) | Sharp bonded-edge arch jaw corner (`s=0`); split stay front clevis `14.30 MPa` (`SF 2.80`), rear stay `6.37 MPa` (`SF 6.28`) |
| **`optb_split_stay_9kg`** | **Isolated Default Split Stay (`351 mm`):** front clevis & `2×` rear pivot M5 bores fixed; `9 kg` (`88.3 N`) top deck load + `1g` | `32,382` tets / `183,408` DOF (`5.59 mm` refined) | `[0, 0, -89.89]` / `[0, 0, +89.89]` | **`16.88 MPa`** (`14.74 MPa`) | **`2.37`** (`PASS`) | **`1.234 mm`** (`×16`) | Fixed rear M5 pivot bore edge (fixture singularity); front half `13.27 MPa` (`SF 3.01`), keyed bridle splice `< 3.0 MPa`, bungee pill rim `1.11 MPa` |
| **`optb_split_stay_p90_9kg`** | **Isolated Longest `+90 mm` Split Stay (`441 mm`):** front clevis & `2×` rear pivot M5 bores fixed; `9 kg` (`88.3 N`) top deck load + `1g` | `35,517` tets / `200,358` DOF (`5.83 mm` refined) | `[0, 0, -90.13]` / `[0, 0, +90.13]` | **`27.07 MPa`** (`23.74 MPa`) | **`1.48`** *(fixture edge)* | **`2.357 mm`** (`×10`) | Fixed rear M5 pivot bore edge (`peak_at_fixture`, `8.83 MPa` away from fixtures); front half `16.80 MPa` (`SF 2.38`), keyed bridle splice `< 3.0 MPa`, bungee pill rim `1.21 MPa` |
| **`optb_foot_lap_sway`** | **Isolated Left Foot (`238.9 mm` cantilever):** `2×` dropout M5 bores fixed; `-115 N` axial + `31 N` sway + `25 N` braking on V-keel & `2× M5` bores | `22,262` tets / `116,682` DOF (`4.43 mm` refined) | `[-115.69, -31.00, -24.78]` / `[+115.69, +31.00, +24.78]` | **`19.68 MPa`** (`17.23 MPa`) | **`2.03`** (`PASS`) | **`6.347 mm`** (`×1.9`, unbraced) | Fixed upper M5 frame dropout hole edge (`0` straightened tets; Chevron V-keel `< 6 MPa`) |
| **`optb_upper_lap_20kg`** | **Isolated Upper Arch (Zero-Saddle Worst Case):** `20 kg` (`196.2 N`) hung *100% on the `4×` Chevron M5 bores* + top pivot roller | `28,261` tets / `143,370` DOF | `[-189.94, 0, -59.89]` / `[+189.94, 0, +59.89]` | **`8.36 MPa`** (`6.73 MPa`) | **`4.78`** (`PASS`) | **`0.062 mm`** | Pannier cross-tube root blend (`u = -70.5 mm`); Chevron M5 bores remain well below peak! |

*(For a full side-by-side FEA comparison against archived Option A, see [`archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md`](./archive/v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md).)*

| `20 kg` Symmetric Panniers (`13.55 MPa`, `SF = 2.95`) | `10 kg` Asymmetric Left Bag + `0.3g` Sway + `0.5g` Braking (`12.56 MPa`, `SF = 3.19`, `×28` scale) |
| :---: | :---: |
| ![CalculiX FEA — 20 kg Symmetric Panniers (`13.55 MPa`, `SF = 2.95`)](docs/images/fea_optb_vertical_20kg_stress.png) | ![CalculiX FEA — 10 kg Asymmetric Left Bag + `0.3g` Sway + `0.5g` Braking (`12.56 MPa`, `SF = 3.19`, `×28` scale)](docs/images/fea_optb_asymmetric_sway_stress.png) |

| `25 kg` Combined Panniers + Split-Stay Top Bag (`16.83 MPa`, `SF = 2.38`, `×24` scale) | Isolated Default `351 mm` Split Stay — `9 kg` Top Deck (`17.23 MPa` at Pivot Hole; Splice `< 5 MPa`, `1.25 mm` Deflection) |
| :---: | :---: |
| ![CalculiX FEA — 25 kg Combined Panniers + Top Bag (`16.83 MPa`, `SF = 2.38`, `×24` scale)](docs/images/fea_optb_combined_25kg_stress.png) | ![CalculiX FEA — Default 351 mm Split Top Stay 9 kg Deck Load](docs/images/fea_optb_split_stay_9kg_stress.png) |

| Isolated Longest `+90 mm` (`441 mm`) Split Stay — `9 kg` Top Deck (`20.47 MPa` at Pivot Hole; Splice `< 6 MPa`, `2.38 mm` Deflection) | Isolated Foot V-Keel & Bolt Check (`19.68 MPa` at Dropout Hole; V-Keel `< 6 MPa`) |
| :---: | :---: |
| ![CalculiX FEA — Longest +90 mm Split Top Stay 9 kg Deck Load](docs/images/fea_optb_split_stay_p90_9kg_stress.png) | ![CalculiX FEA — Isolated Foot V-Keel & Bolt Check (`19.68 MPa` at Dropout Hole; V-Keel `< 6 MPa`)](docs/images/fea_optb_foot_lap_sway_stress.png) |

**Isolated Upper Arch Chevron M5 Bolt-Bearing Check (`8.36 MPa` peak at pannier blend, `SF = 4.78`, `0.062 mm` deflection):**

![CalculiX FEA — Isolated Upper Arch Chevron M5 Bolt-Bearing Check (`8.36 MPa` peak, `SF = 4.78`)](docs/images/fea_optb_upper_lap_20kg_stress.png)

### Key Engineering Takeaways & Safe Real-World Payload Limits
1. **Both Modular Joints Stay Deep Blue (`< 4–6 MPa`):** Across all 5-part frame and isolated split-stay load cases, the `837.1 mm²` arch Chevron V-saddles and the `2,264 mm²` top-stay keyed bridle splice stay deep blue (`< 4–6 MPa`). Even with the split joint and aggressive `R3.2 / R4.2 mm` underside fillets, the `25 kg` combined-load assembly stress (`16.83 MPa`, `SF = 2.38`) and deflection (`1.410 mm`) virtually match the legacy 1-piece rectangular stay (`16.65 MPa`, `1.255 mm`), and the `+90 mm` (`441 mm`) extended stay holds `9 kg` with only `2.38 mm` mid-span sag (`0.54%` of span).
2. **Safe Real-World FDM ASA Working Payload Ratings** *(accounting for `3–3.5×` pothole impact spikes, FDM Z-layer anisotropy, `55%` gyroid core, `45–55 °C` sun-soaked ASA creep, and M5 joint bolts secured with **Vibra-Tite VC-3**)*:
   - **Paved Road / Commuting / Smooth Gravel:** **`12–15 kg` total** (`6–7.5 kg` per pannier; max **`5 kg`** on default/`+30 mm` top stay deck, **`4 kg`** on `+60/+90 mm` extended stay).
   - **Light Gravel / Mixed Surface:** **`8–10 kg` total** (`4–5 kg` per pannier; max **`3 kg`** on top stay deck).
   - **Inspect First:** After heavy impacts or long rough rides, inspect the **front seatpost M5 clevis tongue**, the **lower M5 frame dropout shoes**, the **arch Chevron scarf bolt preload**, and the **`4× M5 × 16 mm` split-stay bridle bolts**.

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
| **`8×`** | **`M5 × 5.8 mm` (Ruthex / CNC Kitchen, `Ø7.0 mm` OD) *Short* Knurled Brass Heatset Inserts** | `4×` in Arch Chevron V-Saddle Scarfs (`2×` per leg: Upper Arch V-trough roots at `s = 12.0 mm` + Lower Foot V-keel roots at `s = 32.5 mm`) + **`4×` in Split Top Stay Rear Tenon** (`2×` per side in open `Ø6.4 mm` groove bores with `Ø7.5 × 0.6 mm` flat landing pads) |
| **`4×`** | **`M5 × 16 mm` DIN 912 Stainless Socket-Head Cap Screws** *(flush-recessed)* | Split Top Stay Keyed Bridle Splice (`2×` per side): enter flush `Ø9.4 mm` outer counterbores on Front U-yoke cheeks (`8.5 mm` clamped flange), engaging 100% of the Rear tenon `M5 × 5.8 mm` inserts |
| **`2×`** | **`M5 × 25 mm` DIN 912 Stainless Socket-Head Cap Screws** *(+ optional `M5` washers)* | Chevron Scarf Upper Clamping Bolt (`1×` per leg): enters `+Z` forward tangent crown pad on Lower Foot, threads into Upper Arch `M5 × 5.8 mm` insert |
| **`2×`** | **`M5 × 20 mm` DIN 912 Stainless Socket-Head Cap Screws** *(+ optional `M5` washers)* | Chevron Scarf Lower Clamping Bolt (`1×` per leg): enters `-Z` rear tangent crown pad on Upper Arch, threads into Lower Foot `M5 × 5.8 mm` insert |
| **`2×`** | **`M5 × 22 mm` (or `M5 × 25 mm`) DIN 912 Socket-Head Cap Screws + `M5` Washers** | Top Wishbone Rear Lugs → Upper Arch `Ø16 mm` Pivot Bosses (`6.2 mm` lug web + `~1.0 mm` washer → `14.8–17.8 mm` engagement into `15 mm` insert / `20.0 mm` total bore depth) |
| **`4×`** | **`M5 × 16–20 mm` Stainless Bolts + `4× Ø15 mm` DIN 9021 Wide Fender Washers** | Lower Foot Direct-Mount Dropout Shoes → Bike Frame M5 Rack Eyelets (`2×` per side; wide washers prevent ASA bolt creep!) |
| **`1×`** | **`M5` Seatpost Clamp Clevis Pin / Bolt + `M5` DIN 985 Nyloc Nut** | Front `8.0 mm` Wishbone Tongue → Seatpost Collar Clamp |

> [!CAUTION]
> **NEVER Use Liquid Anaerobic Threadlocker (Loctite 242 / 243 / 262) on ASA!**
> Liquid methacrylate ester threadlockers chemically attack amorphous styrenic plastics (`ASA` and `ABS`), causing rapid environmental stress cracking around bolt holes within days. Use **plastic-safe dry-film Vibra-Tite VC-3 ONLY** (allowed to dry before installation), **nylon-patch bolts**, or **DIN 985 Nyloc nuts** where applicable. Torque the `M5 × 25 / 20 mm` arch Chevron bolts and `4× M5 × 16 mm` split-stay bridle bolts evenly to **`2.2–2.5 N·m` max** (and `2.5–3.0 N·m` on the pivot and dropout fasteners)—snug without crush-yielding the ASA.

### 5.3 Step-by-Step Assembly & Modular Swapping Procedure

1. **Install the M5 Brass Heatset Inserts (`265–275 °C`, Vertical Heat-Set Press Recommended):**
   - Press `2×` (or `6×` with pannier mounts) **`M5 × 15 mm` (`Ø7.0 mm` OD)** inserts squarely and flush into the `Ø6.4 × 16.5 mm` top pivot bosses (and pannier cross-tube ends) on `carbon_arch_asa_optb_upper`.
   - Press `2×` **`M5 × 5.8 mm`** short inserts into the `Ø6.4 mm` pockets at the bottom of the Upper Arch's **`+Z` V-troughs** (`s = 12.0 mm`), seated `0.2 mm` below the flat `Ø7.5 mm` relief shelf, and `2×` into the flattened **`Ø7.5 mm` V-keel shelf** (`s = 32.5 mm`) of each Lower Foot (`1×` per foot).
   - Press `4×` **`M5 × 5.8 mm`** short inserts (`2×` per side) straight into the open `Ø6.4 mm` bores on the left and right grooved flanks of `carbon_top_stay_split_rear`, seated flush with the `Ø7.5 × 0.6 mm` flat landing pads. Let all inserts cool completely.
2. **Slide the Universal OEM-Style `95A TPU` Rub Bumpers onto the Lower Feet:**
   - Slide one `carbon_arch_tpu_bumper_optb` sleeve **up from the bottom `13.4 × 22.6 mm` dropout shoe** of each Lower Foot—**wider `33.4 mm` end facing UP**, thicker `2.8 mm` outer rub pad facing **OUTWARD** away from the wheel—until it self-wedges snugly at `u = -228 .. -288 mm` (`4.0 mm` cleanly below the Chevron scarf lower jaw).
3. **Seat & Bolt the Yane-Okkake Chevron V-Saddle Scarfs:**
   - Seat `optb_foot_left` (`+Y`) and `optb_foot_right` (`-Y`) onto the upper arch's V-troughs so the continuous `0.6|t|` V-keels self-center flush across the `837.1 mm²` V-saddle faces.
   - Install `1× M5 × 25 mm` bolt (pre-coated with dried **Vibra-Tite VC-3**) from the `+Z` forward tangent crown pad through each foot into the Upper Arch insert, and `1× M5 × 20 mm` bolt from the `-Z` rear tangent crown pad through the Upper Arch into each foot insert. Torque evenly to **`2.2–2.5 N·m` max**.
4. **Assemble the Two-Piece Split Top Stay & Mount to Bike:**
   - Slide the grooved tenon of `carbon_top_stay_split_rear` forward into the keyed U-yoke of your chosen `carbon_top_stay_split_front` (`+0 / +30 / +60 / +90 mm`) until seated flush (`0.15 mm` sliding fit), then install **`4× M5 × 16 mm` SHCS** (pre-coated with dried **Vibra-Tite VC-3**) into the flush side counterbores (`2.2–2.5 N·m` max).
   - Fasten the rear stay pivot lugs to the upper arch pivot bosses using `2× M5 × 22 mm` (or `M5 × 25 mm`) socket-head cap screws + `M5` washers (leave slightly rotatable until mounted on the bike).
   - Bolt both lower dropout shoes to your frame's direct-mount M5 eyelets using **`Ø15 mm` DIN 9021 stainless fender washers** against the flat outer ASA shoe faces (`2.5–3.0 N·m`), connect the front wishbone tongue to your seatpost clamp, and torque the rear wishbone pivot bolts to **`2.5–3.0 N·m`**.
5. **Swapping Feet or Stay Lengths for Another Bike (`< 3 Minutes`):**
   - **Arch Height (`0..+80 mm`):** Back out the `2×` exposed fore/aft M5 scarf bolts per side (no need to slide off the TPU bumpers!), swap in Standard (`0 mm`) or Tall (`+20/+40/+60/+80 mm`) ASA feet, and retorque with VC-3.
   - **Top Stay Reach (`+0..+90 mm`):** Back out the `4× M5 × 16 mm` flush side bolts on the split stay, slide off the front half, install a `+30 / +60 / +90 mm` front half onto the shared rear stay piece, and retorque with VC-3.

---

## 6. EZ Easy-to-Print Variant (`carbon_rack_assembly_asa_ez`)

The **EZ Variant** (`src/carbon_arch_asa_ez.py`, `src/carbon_arch_asa_ez_feet.py`, `src/carbon_arch_tpu_bumper_ez.py`, `src/carbon_rack_assembly_asa_ez.py`) is engineered specifically for **reliable, low-warp ASA FDM printing** and **simpler end-user assembly** while preserving `100%` of the bike-frame mounting datums (`rack_spec.py`) and reusing the exact same support-free 2-piece Split Top Stay (`carbon_top_stay_split_rear` + `carbon_top_stay_split_front*`).

> [!TIP]
> **Mountless-Only Focus:** Because side pannier cross-tubes inherently require supports and increase Z-height from `38.5 mm` to `80.0 mm`, the EZ variant is offered **exclusively without pannier mounts** so every user can print the upper arch flat with **zero supports**.

| EZ Upper Arch — Studio View (Aero Front & Sculpted `50°` Swept Pivot Corbel) | EZ Upper Arch — Crown End View (`~264°` Round Boss + Swept Aero Wings) |
| :---: | :---: |
| ![EZ Upper Arch Studio View](docs/images/ez_upper_arch_iso.png) | ![EZ Upper Arch Crown End View](docs/images/ez_upper_arch_crown.png) |

| EZ Upper Arch — `5,850 mm²` Continuous Flat Build-Plate Face | EZ Standard Left Foot (Matching Hybrid Aero-Bevel, Through-Bolt/Nut) |
| :---: | :---: |
| ![EZ Upper Arch Flat Build-Plate Face](docs/images/ez_upper_arch_bottom.png) | ![EZ Standard Left Foot](docs/images/ez_foot_left_iso.png) |

| Complete 7-Piece EZ Rack Assembly (With Split Top Stay & EZ TPU Bumpers) | Exact-Fit EZ `95A TPU` Rub Bumper (`0` Supports, `0 mm²` Overhangs) |
| :---: | :---: |
| ![Complete 7-Piece EZ Rack Assembly](docs/images/ez_assy_preview.png) | ![Exact-Fit EZ 95A TPU Rub Bumper](docs/images/ez_tpu_bumper_iso.png) |

### 6.1 Key Engineering Changes vs. Standard Smooth `optb` (No-Mounts)

| Feature / DFM Metric (`256 × 256 mm` Bed, `0.4 mm` Nozzle) | Standard `optb_upper_no_mounts` | **EZ `ez_upper`** | Engineering Benefit |
| :--- | :---: | :---: | :--- |
| **Flat Build-Plate Contact Area (`Z = 0`)** | `0 mm²` (`no_bed_contact`) | **`5,850 mm²`** (`58.5 cm²`) | Massive continuous planar ASA adhesion from crown & shoulders to both leg ends—strongly resists corner lifting & warping |
| **Overhang Area `< 45°`** (`cad model dfm`) | `6,908.4 mm²` (`14.9%`) | **`0.0 mm²` (`0.0%`)** | **100% support-free upper arch** (`0` DFM errors, `0` DFM warnings, `3.93 mm` min wall) |
| **Leg Build-Plate Edge Profile (`-Z` Rear)** | `R5.8–10.5 mm` aero fillet (`~2.4 mm` strip) | **Hybrid `R3.5–6.25 mm` C1-tangent aero arc → `48.5°` bevel** (`10.1–18.0 mm` flat) | Retains sleek rounded aero look while giving `> 4×` wider bed contact (`Ø10 mm` M5 washer fits flat inside!) with zero ASA edge curling |
| **Crown Apex, Shoulder & Pivot Bosses** | Floating `Ø16 mm` bar `~12 mm` above bed | **Sculpted `≥ 50°` swept aero wing-corbel (`|Y| ≤ 36.45 mm`) + `49.8°` tip chamfers** | Keeps `~264°` of the round `Ø16 mm` boss exposed while blending smoothly into the curving arch shoulders (no boxy vertical drop; clears top-stay lugs across `-10° .. +45°`) |
| **Top Pivot `Ø6.4 mm` Insert Bores** | Circular horizontal bore (can sag oval) | **`48°` Teardrop Roof Crest** (`+0.8 mm`) | Horizontal ASA bores stay crisp & round so `M5 × 15 mm` brass inserts press in straight |
| **Arch-to-Foot Chevron Fasteners** | `4× M5 × 5.8 mm` heatset inserts + `M5 × 25/20` bolts | **`4×` Straight-Through `Ø5.4 mm` Bores** (`M5 × 40` bolt + `M5` Nyloc nut) | **Zero heatset inserts** in the arch-to-foot joint (`0.5 mm` elephant-foot chamfers on bed-side mouths); lower feet carry two coplanar `+Z` washer/bolt pads |
| **Lower Foot Cross-Section & Print Leveling** | Symmetric aero (`8,072 mm³` support, `no_bed_contact`) | **Matching hybrid aero-bevel profile** (`-Z` arc+bevel, `+Z` aero; leveled onto coplanar `+Z` pads) | Seamless bit-for-bit profile match across the Chevron seam; foot support volume cut by **`~73%`** (`~2,178 mm³`) |

### 6.2 EZ Printable Deliverables (`./3MF/`, `./STL/`, `./STEP/`, `./GLB/`)

| Component | File Base Name | Material | Qty | Print Bounds (`X × Y × Z`) | Notes & Bed Fit (`256 × 256 mm`) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **1. EZ Mountless Upper Arch** | `carbon_arch_asa_ez_upper` | **ASA** | `1×` | `236.6 × 181.6 × 38.5 mm` | `~283 g` solid (`+5.9%` vs standard no-mounts); **`0` supports**, **`0 mm²` overhangs**, `5,850 mm²` flat bed face; fits `256 × 256` straight |
| **2. EZ Standard Left Foot (`0 mm`)** | `carbon_arch_asa_ez_foot_left` | **ASA** | `1×` | `239.1 × 35.3 × 30.3 mm` | `~77 g` solid (`418.0 mm` arch); V-keel up, leveled on `+Z` pads; fits `256 × 256` straight |
| **3. EZ Standard Right Foot (`0 mm`)** | `carbon_arch_asa_ez_foot_right` | **ASA** | `1×` | `239.1 × 35.2 × 30.3 mm` | `~77 g` solid (`418.0 mm` arch); V-keel up, leveled on `+Z` pads; fits `256 × 256` straight |
| *Alt: EZ Tall Feet (`+20 mm`)* | `carbon_arch_asa_ez_foot_{left,right}_tall_p20` | **ASA** | Opt. | `259.1 × 35.3 × 30.4 mm` | `438.0 mm` arch; `192.6 mm` diagonal @ `40°` |
| *Alt: EZ Tall Feet (`+40 mm`)* | `carbon_arch_asa_ez_foot_{left,right}_tall_p40` | **ASA** | Opt. | `279.1 × 35.3 × 30.5 mm` | `458.0 mm` arch; `207.9 mm` diagonal @ `40°` |
| *Alt: EZ Tall Feet (`+60 mm`)* | `carbon_arch_asa_ez_foot_{left,right}_tall_p60` | **ASA** | Opt. | `299.1 × 35.3 × 30.5 mm` | `478.0 mm` arch; `223.2 mm` diagonal @ `40°` |
| *Alt: EZ Tall Feet (`+80 mm`)* | `carbon_arch_asa_ez_foot_{left,right}_tall_p80` | **ASA** | Opt. | `319.1 × 35.3 × 30.6 mm` | `498.0 mm` arch; `237.1 mm` diagonal @ `42°` |
| **4A. EZ Left TPU Rub Bumper** | `carbon_arch_tpu_bumper_ez_left` | **`95A TPU`** | `1×` | `18.7 × 33.5 × 60.0 mm` | `~12.4 g` solid; **`0` supports**, **`0 mm²` overhangs**; print wider top end down |
| **4B. EZ Right TPU Rub Bumper** | `carbon_arch_tpu_bumper_ez_right` | **`95A TPU`** | `1×` | `18.7 × 33.5 × 60.0 mm` | `~12.4 g` solid; **`0` supports**, **`0 mm²` overhangs**; print wider top end down |
| **5–6. Split Top Stay (Shared)** | `carbon_top_stay_split_rear` + `_front[*]` | **ASA** | `1×` ea | `221.8 × 90.0` + `188.3–278.4 mm` | Unchanged from Standard build (`0` supports, deck down, `+0/+30/+60/+90 mm` spans) |
| *Reference Assembly* | `carbon_rack_assembly_asa_ez` | Multi | Ref | `383.7 × 211.0 × 419.7 mm` | Complete 7-piece EZ reference assembly (`0.000 mm³` interference across `-10°..+45°`) |

### 6.3 Simplified EZ Hardware BOM & Print Notes

Compared to the Standard build, the EZ arch eliminates **`4×` arch-to-foot heatset inserts** (and omits the `4×` pannier-mount inserts), cutting total rack inserts down to just **`2× M5 × 15 mm`** (top pivot) + **`4× M5 × 5.8 mm`** (split top stay):

| Qty | Fastener / Insert Specification | Location on EZ Rack |
| :---: | :--- | :--- |
| **`4×`** | **`M5 × 40 mm` DIN 912 Stainless Socket-Head Cap Screws** | Arch-to-Foot Chevron V-Saddle Scarfs (`2×` per leg, passing completely through the `~30.8–31.8 mm` clamped stack) |
| **`4×`** | **`M5` DIN 985 Stainless Nyloc Nuts** *(+ `4–8× M5` DIN 125 Washers)* | Flat rear (`-Z`) bed face of `ez_upper` (or `+Z` flat pads on `ez_foot`); plastic-safe vibration lock without liquid threadlocker! |
| **`2×`** | **`M5 × 15 mm` (`Ø7.0 mm` OD) Brass Heatset Inserts** | Top wishbone pivot bosses on `ez_upper` (`Ø6.4 × 16.5 mm` teardrop bores) |
| **`4×`** | **`M5 × 5.8 mm` Short Brass Heatset Inserts** + **`4× M5 × 16 mm` SHCS** | Shared 2-piece Split Top Stay keyed bridle splice (same as Standard build) |
| **`2×`** | **`M5 × 22–25 mm` SHCS + `M5` Washers** | Top stay rear pivot lugs → EZ upper arch pivot bosses |
| **`4×`** | **`M5 × 16–20 mm` Bolts + `4× Ø15 mm` DIN 9021 Fender Washers** | EZ lower foot dropout shoes → Bike frame M5 eyelets |
| **`1×`** | **`M5` Seatpost Clevis Bolt + `M5` DIN 985 Nyloc Nut** | Front wishbone tongue → Seatpost clamp |

- **Slicer Orientation (Pre-Leveled!):** Import `carbon_arch_asa_ez_upper` directly as exported—the entire `5,850 mm²` rear face already sits dead flat on `Z = 0` with **supports turned OFF** (an optional `5–8 mm` outer brim is still helpful for ASA corners). Import `carbon_arch_asa_ez_foot_left` / `_right` directly as exported (V-keel UP, leveled on the `+Z` pads and shoe nose) with build-plate-only snug support along the narrow aero underside. Print both EZ TPU sleeves standing upright on `Z = 0` with **supports OFF**.
- **Torque & ASA Chemical Safety:** Tighten the `4× M5 × 40 mm` scarf through-bolts + Nyloc nuts evenly to **`2.2–2.5 N·m` max** (never use liquid anaerobic threadlockers like Loctite 242/243/262 on ASA—rely on DIN 985 Nyloc nuts and dried **Vibra-Tite VC-3** only).
