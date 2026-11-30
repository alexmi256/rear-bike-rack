# Carbon Bike Pannier Rack — Archived Design Evolution History (`v1` → `v2` → `v3`)

> [!NOTE]
> **Historical Reference Document:** For the **active standard Smooth Modular Dual-V-Key Lap ASA + OEM-Style `95A TPU` Bumper Sleeve** specification, CalculiX FEA studies, and build guide, see [`../MODULAR_ASA_TPU_RACK_GUIDE.md`](../MODULAR_ASA_TPU_RACK_GUIDE.md). The archived **v3 / Option A** recessed mortise-and-tenon build and A-vs-B comparison live in [`./v3_option_a_mortise_tenon/`](./v3_option_a_mortise_tenon/).

The original schematics only call out **8 high-level envelope dimensions** (`90 mm`, `111 mm`, `184 mm`, `195 mm`, `362 mm`, `418 mm`, `424 mm`, and `80 × Ø16 mm`). Every other curve, angle, cross-section, boss step, wall thickness, and hole offset needed to build the two pieces from scratch in SolidWorks, Fusion 360, Onshape, or FreeCAD was extracted directly from the vector-rendered orthographic views at their shared **`4.8923 px/mm`** scale and verified in 3D B-rep CAD.

![Rendered 3D CAD Assembly Preview](legacy_docs_images/images/assy_preview.png)

---

## Archived File Index (relative to `archive/`)

- **v1 (`1:1` OEM Carbon-Geometry Replica — in `v1_oem_1to1_replica/`)**:
  - `v1_oem_1to1_replica/STL/carbon_arch.stl`, `v1_oem_1to1_replica/STL/carbon_top_stay.stl`, `v1_oem_1to1_replica/STL/carbon_rack_assembly.stl` (plus matching `3MF/`, `STEP/`, `GLB/`, and `FEA/`)
  - [`v1_oem_1to1_replica/PDF/carbon_top_stay_drawing.pdf`](v1_oem_1to1_replica/PDF/carbon_top_stay_drawing.pdf) — 1-page ISO A3 orthographic sheet
- **v2 (1-Piece Reinforced ASA Variant — in `v2_one_piece_asa_strong/`)**:
  - `v2_one_piece_asa_strong/STL/carbon_arch_asa_strong.stl`, `v2_one_piece_asa_strong/STL/carbon_rack_assembly_asa_strong.stl` (plus matching `3MF/`, `STEP/`, `GLB/`, and `FEA/`)
- **v3 / Option A (Recessed Gothic-Stadium Mortise & Tenon + Snap-On `95A TPU` Cuff — in `v3_option_a_mortise_tenon/`)**:
  - Complete Option A exports (`3MF/`, `STL/`, `STEP/`, `GLB/`), 5 CalculiX 2.23 FEA studies (`FEA/`), diagrams (`docs/modular_images/`), [`v3_option_a_mortise_tenon/MODULAR_ASA_TPU_RACK_GUIDE.md`](v3_option_a_mortise_tenon/MODULAR_ASA_TPU_RACK_GUIDE.md), and [`v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md`](v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md)
- **Visual Blueprints & Renders (`legacy_docs_images/images/`)**:
  - `legacy_docs_images/images/diagram_1_assembled_datums.png` — Assembled side & rear master datums & rake angles
  - `legacy_docs_images/images/diagram_2_bottom_arch_blueprint.png` — Bottom arch loft table & cross-section details
  - `legacy_docs_images/images/diagram_3_top_stay_blueprint.png` — Top wishbone stay polygon vertices, fillets & counterbores
  - `legacy_docs_images/images/diagram_4_asa_structural_redesign.png` — Locked bike/bag datums vs. ASA reinforcement zones
  - `legacy_docs_images/images/arch_iso.png`, `legacy_docs_images/images/stay_iso.png`, `legacy_docs_images/images/assy_side.png`, `legacy_docs_images/images/assy_back.png`, `legacy_docs_images/images/assy_top.png` — Orthographic & isometric CAD renders
- **Parametric `build123d` Source & Verification Scripts (`../src/` & `../checks/`)**:
  - `../src/rack_spec.py`, `../src/carbon_arch.py`, `../src/carbon_top_stay.py`, `../src/carbon_rack_assembly.py`, `../src/exports.py`, `../src/carbon_top_stay_drawing.py`
  - `../checks/verify_rack.py`

---

## 1. Global Assembly Coordinate System & Unlabeled Master Datums

![Assembled Master Datums & Derived Angles](legacy_docs_images/images/diagram_1_assembled_datums.png)

> [!IMPORTANT]
> **Critical Hidden Datum — `351.0 mm` vs. `362.0 mm`:** On the OEM side and top schematics, the `362 mm` witness line runs from the **front seatpost pivot pin** to the **rear-most outer edge** of the top stay lug (`+11.0 mm` behind the arch pivot axis), NOT center-to-center between the two pivot pins. The true center-to-center pivot span of the Top Wishbone Stay is **`351.0 mm`**.

| Master Assembly Feature | OEM Schematic Value | Derived / Unlabeled CAD Value | Notes for Scratch CAD Setup |
| :--- | :--- | :--- | :--- |
| **Arch Forward Rake Angle** | *Unlabeled* | **`17.5°`** from vertical | `72.5°` acute / `107.5°` obtuse angle relative to level Top Stay |
| **Top Pivot to Dropout Vertical Drop ($\Delta Z$)** | *Unlabeled* | **`387.8 mm`** | $406.6 \times \cos(17.5^\circ)$ below top pivot axis |
| **Top Pivot to Dropout Forward Offset ($\Delta X$)** | *Unlabeled* | **`122.2 mm`** forward | $406.6 \times \sin(17.5^\circ)$ ahead of top pivot axis |
| **Crown Top Above Pivot Axis ($+u$)** | *Unlabeled* | **`+11.4 mm`** | Along inclined arch plane ($11.4 + 406.6 = 418.0\text{ mm}$) |
| **Pivot Axis to Direct-Mount Eyelet ($-u$)** | `418 mm` (from top) | **`-406.6 mm`** (from pivot) | Measured along the `17.5°` inclined arch plane |
| **Arch Top Clamping Boss Span** | *Unlabeled* | **`74.0 mm`** (`Y = ±37.0 mm`) | Mates inside the two `8.0 mm`-thick stay lugs ($74 + 2 \times 8 = 90\text{ mm}$) |
| **Top Stay Outer Rear Width** | `90 mm` | **`90.0 mm`** (`Y = ±45.0 mm`) | Flush outer faces with recessed M5 counterbores |
| **Top Stay Pivot-to-Pivot Span** | `362 mm` (to rear tip) | **`351.0 mm`** (hole-to-hole) | `+11.0 mm` rear lug tail, `+8.0 mm` front nose (`370.0 mm` overall) |
| **Pannier Cross-Tube Position** | `111 mm` span | **`u = -61.0 mm, Y = ±55.5 mm`** | Axis is perpendicular (`90°`) to the `17.5°` arch plane |
| **Direct-Mount Dropout Width** | `184 mm` inner | **`205.0 mm` outer** | Two `10.5 mm`-thick vertical feet (`Y = ±92.0` to `±102.5 mm`) |

---

## 2. Piece 1: Bottom Arch (`carbon_arch`) — Scratch CAD Construction Spec

![Piece 1: Bottom Arch Loft Stations & Feature Details](legacy_docs_images/images/diagram_2_bottom_arch_blueprint.png)

![Bottom Arch Isometric Render](legacy_docs_images/images/arch_iso.png)

### 2.1 Recommended CAD Modeling Strategy
Model the Bottom Arch in its **natural inclined Arch Plane `(U, Y, W)`** first (where `U = 0` is the horizontal top pivot axis, `Y = 0` is the bike's symmetry plane, and `W = 0` is the arch mid-plane), then tilt the finished part by `17.5°` in the assembly:

1. **Cross-Section Profile Shape**: Every station along the crown and legs is a **Full-Round Stadium (Slot)** profile (`SlotOverall`): two semicircular leading/trailing noses of radius $R = \text{Thickness}/2$ joined by flat tangent side walls of total fore-aft depth $\text{Chord}$. Using 4-segment stadium sketches gives identical vertex/edge counts at every loft plane so SolidWorks/Fusion/FreeCAD lofts never twist.
2. **Single Unbroken U-Arch Loft (Zero Join Seams)**: Fit **one single continuous C2 spline** from the left foot neck (`U = -384.0, Y = -97.25`) up over the crown apex (`U = -1.1, Y = 0.0`) and down to the right foot neck (`U = -384.0, Y = +97.25`) with vertical end tangents `(±1, 0, 0)`, and loft **25 uniformly arc-length-spaced stadium sections** along that single spine. Do **not** split the crown and legs into two overlapping lofts.

### 2.2 U-Arch Master Spine & Loft Table (1:1 Baseline Geometry)
Fit one symmetric spline through the control stations below (mirrored across `Y = 0`) and sample stadium cross-sections normal to the spline:

| Station | `U` along Arch (`mm`) | `±Y_center` (`mm`) | Inner `|Y|` (`mm`) | Outer `|Y|` (`mm`) | In-Plane Thickness (`mm`) | Fore-Aft Chord (`mm`) | Tire Clearance Span (`mm`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Crown Apex** | `-1.1` | `0.0` | *(`U_bot = -13.6`)* | *(`U_top = +11.4`)* | **`25.0`** | **`34.0`** | Apex at `U = -13.6` |
| **Crown Blend 1** | `-6.5` | `13.5` | `3.0` | `24.0` | **`21.0`** | **`35.0`** | `6.0` |
| **Crown Blend 2** | `-16.5` | `24.5` | `15.3` | `33.7` *(<37.0!)* | **`18.4`** | **`36.4`** | `30.6` |
| **Upper Shoulder** | `-31.0` | `34.8` | `26.2` | `43.4` | **`17.2`** | **`37.5`** | `52.4` |
| **Pannier Level** | `-61.0` | `48.2` | `40.1` | `56.3` *(Boss @ 55.5)* | **`16.2`** | **`38.0`** | `80.2` |
| **Upper Leg** | `-105.0` | `61.5` | `54.2` | `68.8` | **`14.6`** | **`35.5`** | `108.4` |
| **Mid Leg** | `-160.0` | `73.2` | `66.45` | `79.95` | **`13.5`** | **`32.2`** | `132.9` |
| **Above Bumper** | `-220.0` | `82.5` | `76.3` | `88.7` | **`12.4`** | **`28.6`** | `152.6` |
| **Bumper Lower** | `-280.0` | `89.2` | `83.45` | `94.95` *(+2.8 pad)* | **`11.5`** *(14.3 pad)* | **`25.0`** *(27.8 pad)* | `166.9` |
| **Lower Leg** | `-335.0` | `94.0` | `88.55` | `99.45` | **`10.9`** | **`21.4`** | `177.1` |
| **Foot Neck** | `-384.0` | `97.25` | `92.0` | `102.5` | **`10.5`** | **`18.0`** | `184.0` |

### 2.3 Bottom Arch Sub-Features (Unlabeled Dimensions)
- **Top Horizontal Pivot Bosses (`U = 0, W = 0`)**:
  - **Natural Stay Clearance (No Cheek Gouge Needed)**: Because the true OEM crown outer width is only `±33.7 mm` at `U = -16.5 mm`, the Top Wishbone Stay's rear lugs (`|Y| = 37.0..45.0 mm`) clear the entire upper arch across `-10°` to `+45°` with no relief cut into the arch shoulder.
  - **Tapered Pivot Boss**: Conical root collar **`Ø20.4 mm`** inside the crown (`|Y| = 20.0 mm`) tapering smoothly to **`Ø15.2 mm`** at `|Y| = 33.5..37.0 mm`, `0.6 × 45°` tip chamfer, flat clamping face at **`|Y| = 37.0 mm`** (`74.0 mm` total span).
  - **M5 Heatset Insert Bore**: Coaxial along `Y` from `|Y| = 37.0 mm` inward: **`Ø6.4 mm × 9.0 mm` deep** (`0.6 × 45°` lead-in chamfer) + **`Ø5.0 mm × 3.5 mm`** deeper bolt-tip relief (`12.5 mm` total blind depth).
- **Pannier Cross-Tubes (`U = -61.0 mm, Y = ±55.5 mm`, Axis along `W`)**:
  - Overall length: **`80.0 mm`** (`W = -40.0` to `+40.0 mm`), **solid `55.0 mm` center structural core** (`W = -27.5` to `+27.5 mm`) through the leg.
  - Central reinforced hub sleeve: **`Ø20.6 mm × 46.0 mm`** (`W = -23.0` to `+23.0 mm`), bridged inward into the leg center (`Y = ±48.2 mm`).
  - Step shoulders: **`2.3 mm × 45°`** down to **`Ø16.0 mm`** clamping cylinders (`14.7 mm` clamping length on each end, `0.8 × 45°` outer end chamfers).
  - **M5 Heatset Insert End Bores (4× total, both ends of left & right cross-tubes)**: **`Ø6.4 mm × 9.0 mm` deep** (`0.6 × 45°` mouth chamfer + `Ø5.0 × 3.5 mm` screw-tip relief = `12.5 mm` total blind depth), leaving a **`4.8 mm` solid radial wall** inside the `Ø16.0 mm` clamping stubs.
- **Lower Pannier Rub-Pad Sleeves (`U = -228.0` to `-288.0 mm`)**:
  - `60.0 mm` total length along each leg: `7.0 mm` ruled taper ramp (`-228` to `-235 mm`), `46.0 mm` constant **`+1.4 mm` proud offset** (`+2.8 mm` wider laterally and fore-aft), `7.0 mm` lower taper ramp (`-281` to `-288 mm`).
- **Direct-Mount Dropout Feet (`U = -384.0` to `-415.6 mm`)**:
  - Ruled collar transition from `S5` (`U = -374..-380 mm`) into vertical parallel-sided foot at `U = -384.0 mm`.
  - Foot cross-section: **`10.5 mm` lateral thickness** (`|Y| = 92.0 mm` inner flat face to `102.5 mm` outer face) × **`18.0 mm` fore-aft width** (`W = -9.0` to `+9.0 mm`), ending in a **`R = 9.0 mm` full-round bottom tip** centered on `U = -406.6 mm` (tip at `U = -415.6 mm`).
  - Outer counterbore slot: **`10.6 mm` wide × `3.0 mm` deep** cut into the outer face (`|Y| = 99.5..102.5 mm`) from `U = -386.5 mm` open through the bottom tip, leaving a **`7.5 mm` clamping web**.
  - **Two `Ø5.4 mm` M5 through-holes** along `Y`:
    1. **Lower Direct-Mount Frame Eyelet Hole**: `U = -406.6 mm, W = 0` (`418.0 mm` from crown top).
    2. **Upper Adapter Hole**: `U = -391.6 mm, W = 0` (`15.0 mm` center-to-center above lower hole).

---

## 3. Piece 2: Top Wishbone Stay (`carbon_top_stay`) — Scratch CAD Construction Spec

![Piece 2: Top Wishbone Stay Vertices, Fillets & Counterbores](legacy_docs_images/images/diagram_3_top_stay_blueprint.png)

![Top Wishbone Stay Isometric Render](legacy_docs_images/images/stay_iso.png)

> [!TIP]
> A printable 1-page ISO A3 orthographic drawing with hole callouts is also saved at [`v1_oem_1to1_replica/PDF/carbon_top_stay_drawing.pdf`](v1_oem_1to1_replica/PDF/carbon_top_stay_drawing.pdf).

### 3.1 Exact 2D Planform Polygon & Circular Fillet Table (`Z = 0..16.0 mm`)
To recreate the exact wishbone in any sketcher with 100% analytic lines and arcs (no splines needed), sketch the symmetric polygon below on `X–Y` (`X = 0` at front seatpost M5 hole) and apply 2D sketch fillets at the interior vertices, then extrude **`16.0 mm`** in `+Z`:

| Feature Station | `(X, ±Y)` Sharp Polygon Vertex (`mm`) | 2D Sketch Fillet Radius (`mm`) | Resulting Geometry |
| :--- | :---: | :---: | :--- |
| **Front Tongue Tip** | `(-8.0, ±4.0)` | *None in XY* | `8.0 mm` wide clevis tongue (`8.0 mm` ahead of front hole) |
| **Neck Transition** | `(24.0, ±4.0)` | **`R 22.0`** | Smooth outward flare from `8.0 mm` tongue into Y-fork |
| **Inner Y-Crotch** | `(36.0, ±10.0)` | **`R 9.5`** (×2) | Forms tangent semicircular inner crotch at `X = 36.0 mm` |
| **Outer Fork Shoulder** | `(52.0, ±26.0)` | **`R 28.0`** | Transitions into straight `1.93°` tapered outer blade wall |
| **Inner Fork Shoulder** | `(54.0, ±19.5)` | **`R 24.0`** | Transitions into straight `1.93°` tapered inner blade wall (`6.5 mm` arm) |
| **Rear Jog Outer Start** | `(311.0, ±41.15)` | **`R 24.0`** | Begins outward S-jog from `82.3 mm` span toward `90.0 mm` rear lugs |
| **Rear Jog Inner Start** | `(311.0, ±34.65)` | **`R 24.0`** | Begins outward S-jog from `69.3 mm` span toward `74.0 mm` clevis |
| **Rear Lug Outer Corner** | `(337.0, ±45.0)` | **`R 20.0`** | Parallel outer lug face (`|Y| = 45.0 mm` → `90.0 mm` span) |
| **Rear Lug Inner Corner** | `(337.0, ±37.0)` | **`R 20.0`** | Parallel inner mating face (`|Y| = 37.0 mm` → `74.0 mm` span, `8.0 mm` lug) |
| **Rear Lug Tip** | `(362.0, ±37.0 .. ±45.0)` | *None in XY* | `11.0 mm` behind `X = 351.0 mm` pivot hole (`370.0 mm` total length) |

### 3.2 Side Profile Bevels & M5 Hole Callouts
- **Vertical Blade Height**: **`16.0 mm`** uniform (`Z = 0.0` to `16.0 mm`).
- **End Bevels (`X = -8.0` and `X = +362.0 mm`)**: **`3.4 mm` (`X`) × `3.8 mm` (`Z`)** chamfers (`47.7°` from horizontal print bed so bottom bevels print cleanly with zero support).
- **Front Seatpost Clevis Hole**: **`Ø5.4 mm` thru** along `Y` at `(X = 0.0, Z = 8.0 mm)`.
- **Rear Arch Pivot Holes & Counterbores**: Coaxial along `Y` at `(X = 351.0 mm, Z = 8.0 mm)`:
  - Through-hole: **`Ø5.4 mm` thru** both lugs.
  - Outer counterbores (from `|Y| = 45.0 mm` inward): **`Ø9.4 mm × 2.8 mm` deep** with a `45°` conical transition seat (`2.0 mm` cone) so M5 socket/button-head bolts sit flush inside the `90.0 mm` width, leaving a `5.2 mm` clamping wall.

---

## 4. Engineering Changes for Printing in **ASA** vs. Carbon Fiber

![ASA Structural Reinforcement Zones vs. Locked Datums](legacy_docs_images/images/diagram_4_asa_structural_redesign.png)

### 4.1 Why Geometry Changes Are Needed for ASA
Molded carbon-fiber tubing (`E ≈ 55–70 GPa`, tensile strength `~600+ MPa`) achieves high stiffness with thin `1.2–1.5 mm` hollow walls. By contrast, **FDM-printed ASA** has:
- **In-plane (`XY`) Elastic Modulus**: $E_{\text{ASA}} \approx 2.0\text{–}2.2\text{ GPa}$ (~`28×` more flexible per unit $I$ than CFRP), yield strength $\sigma_{y,XY} \approx 40\text{–}45\text{ MPa}$.
- **Inter-layer (`Z`) Tensile Strength**: $\sigma_{z} \approx 18\text{–}25\text{ MPa}$ (weakest across layer lines).
- **Thermal Shrinkage**: **`0.5%` to `0.7%`** upon cooling from a heated chamber (`95–105 °C` bed, `45–60 °C` enclosure).

Because bending stiffness scales with the **cube** of section depth ($EI = E \cdot \frac{b h^3}{12}$) and bending strength scales with the **square** ($S = \frac{b h^2}{6}$):

$$\frac{(EI)_{\text{ASA, beefed}}}{(EI)_{\text{ASA, 1:1}}} = \left(\frac{b_{\text{new}}}{b_0}\right)\left(\frac{h_{\text{new}}}{h_0}\right)^3$$

Growing the non-mating outer dimensions by just **`1.4×` to `1.6×`** boosts bending stiffness by **`3.8×` to `8.2×`** and bending strength by **`2.7×` to `4.8×`** while keeping total ASA rack weight around **`~620–700 g`** (up from `461 g` at 1:1 solid volume).

### 4.2 Locked Interface Datums vs. Recommended ASA Section Upgrades

> [!WARNING]
> **Never thicken inward toward the tire or move mating planes!** All structural thickening on the Bottom Arch legs must grow **outward (`+Y` / `-Y` away from the wheel)** and **fore-aft (`±W`)**, keeping the `Inner |Y|` column in Table 2.2 untouched so tire clearance (`131.7 mm` at mid-tire) and `184.0 mm` dropout fit are preserved.

| Region / Feature | 1:1 Carbon Replica Size | Recommended **ASA** Size | How to Modify in Your CAD | Structural Gain |
| :--- | :--- | :--- | :--- | :--- |
| **Arch Legs (`S2–S4`)** | `13.5 × 33.0 mm` (at `S3`) | **`19.0 × 46.0 mm`** | Shift `Y_center` outward by `+2.75 mm` so `Inner |Y|` stays identical; add `±6.5 mm` fore-aft chord | **`3.8×`** fore-aft $I$, **`3.9×`** lateral $I$ |
| **Arch Crown (`S0`)** | `25.0 × 34.0 mm` | **`32.0 × 44.0 mm`** | Grow `U_top` upward from `+11.4` → `+18.4 mm` (free air above crown; keep `U_bot = -13.6 mm` for tire clearance!) | **`2.8×`** crown arch stiffness |
| **Pannier Cross-Tube (`Ø16 × 80`)** | `Ø16.0` OD, `Ø9.4` bore | **`Ø16.0` OD + `Ø10.2` bore w/ epoxied `Ø10 × 80 mm` Alu/CF rod** *(or solid ASA)* | Keep outer `Ø16.0 × 14.7 mm` ends identical for X-Clamp hooks; epoxy a cheap `10 mm` aluminum or carbon tube inside! | **Eliminates Z-layer shear** on potholes |
| **Top Pivot Connection (`74 mm` span)** | `2× Ø6.4 × 9.0` blind inserts | **`Ø5.2 mm` full thru-bore across entire `74 mm` crown + `M5 × 95 mm` threaded rod / bolt** | Keep `Ø6.4 × 9.0` heatset inserts at ends OR pass one continuous M5 stainless rod all the way across `Y = -45..+45 mm` with nyloc nuts | Puts crown in **compression** instead of plastic tension |
| **Dropout Foot Thickness** | `10.5 mm` (`7.5 mm` web) | **`14.0 mm`** (`11.0 mm` web) | Keep inner face locked at `Y = ±92.0 mm` (`184.0 mm`); grow outer face to `Y = ±106.0 mm` (use `M5 × 20 mm` frame bolts) | **`2.1×`** dropout bolt tear-out stiffness |
| **Top Stay Blades (`X = 52..311`)** | `6.5 W × 16.0 H mm` | **`11.0 W × 22.0 H mm`** + **1 cross-bridge** | Thicken blades to `11 × 22 mm` and taper back to `8.0 × 16.0 mm` at `X = 325..362 mm`; add one `10 × 22 mm` lateral crossbar at `X = 180 mm` | **`4.4×`** vertical $I$, **`8.2×`** buckling resistance |
| **Front Seatpost Tongue** | `8.0 W × 16.0 H mm` | **`10.0 W × 22.0 H mm`** *(check clamp slot width!)* | Measure your seatpost clamp clevis gap; maximize tongue width to fit, and increase nose radius from `8` → `11 mm` | **`1.9×`** pin bearing tear-out area |

### 4.3 ASA Slicing & Post-Processing Checklist
1. **Shrinkage Scaling**: Scale **`X` and `Y` to `100.55%` (`1.0055×`)** in your slicer (or run a `100 mm` calibration bar on your ASA spool first) so the `184.0 mm` dropout span and `351.0 mm` stay length cool to exact nominal dimensions without pre-stressing the legs when bolted to the bike.
2. **Perimeters Over Infill**: Bending and torsion live in the outer skin — print with **`6 to 8` walls (`2.4–3.2 mm` shell with a `0.4` or `0.6 mm` nozzle)**, **`6` top/bottom solid layers (`1.2 mm`)**, and **`40–50%` Gyroid or Cubic infill**.
3. **Chamber & Cooling**: Enclosed chamber (`45–60 °C`), `100–105 °C` bed, `255–265 °C` nozzle, **minimal part fan (`0–15%`)** outside steep bridges to maximize inter-layer polymer chain diffusion (raises Z-strength by up to `40%`), plus an `8–10 mm` outer brim to prevent corner curl on the `370–427 mm` footprint.


---

## 5. FEA Structural Load Capacity & Failure-Point Analysis (CalculiX 2.23 + FDM Mechanics)

> **Engineering Scope Note**: The 3D finite-element results below are a **first-pass linear static engineering check, not a product certification**. CalculiX solves a 100% solid, isotropic, room-temperature elastic body with rigid bolt-bore fixtures and bonded assembly contact (`217.1 mm²` at the top pivot shoulders). Vibration, cyclic road fatigue, impact, bolt preload/creep, FDM infill/layer-bond anisotropy, and column buckling are outside linear static FEA and are evaluated alongside the FEA via closed-form engineering estimates below.

### 5.1 Material & Mesh Setup
- **Solver & Elements**: CalculiX `2.23` (`C3D10` 10-node quadratic tetrahedra) meshed with Netgen (`34,682` elements / `184,464 DOF` on `carbon_rack_assembly` at `15.1 mm` global size with automatic feature sizing down to `0.002 mm` at thin chamfers/bores; `34,455` elements / `179,247 DOF` on pinned `carbon_arch`; `7,063` elements / `43,521 DOF` on `carbon_top_stay` after automatic 2× refinement from `9.53 mm` to `4.76 mm`).
- **Baseline Isotropic ASA Properties (`bd_materials` `Asa_GENERIC`)**:
  - Young's modulus `E = 2,250 MPa` (mid-range of `[1900, 2600] MPa`), Poisson's ratio `ν = 0.375` (mid-range of `[0.35, 0.40]`), density `ρ = 1.07e-9 t/mm³` (`0.480 kg` total rack mass = `4.70 N`).
  - Yield strength `σ_y = 40.0 MPa` (**low end** of the `[40.0, 50.0] MPa` bulk ASA range).
- **FDM 3D-Printing Knockdowns Applied for Real-World Ratings** (`5–6` walls, `45–50%` gyroid infill):
  - Effective in-plane (`XY`) tensile yield `σ_xy,FDM ≈ 27 MPa` (`~0.68×` solid bulk); effective modulus `E_FDM ≈ 1,650 MPa`.
  - Inter-layer (`Z`) tensile adhesion `σ_z,FDM ≈ 16–18 MPa` in a hot enclosed chamber (`~10–12 MPa` if cooled aggressively).
  - Road shock & cyclic fatigue: `3.0g` peak pothole/curb-drop shock factor and `1.5×` polymer fatigue/creep margin (`σ_allow,1g ≈ 6.0 MPa` nominal `1g` working stress).

### 5.2 CalculiX FEA Study Summary (`FEA/*/result.json`)

| Study Folder | Load Case Description | Applied Force (`N`) | Fixture Reaction (`N`) | Peak von Mises (`MPa`) | SF (vs `40 MPa`) | Max Deflection (`mm`) | Peak Stress Location |
|---|---|---|---|---|---|---|---|
| `FEA/vertical_20kg` | `20 kg` (`10 kg × 2`) symmetric panniers + `1g` self-weight | `[0, 0, -200.9]` | `[0, 0, +200.9]` | **`6.73`** (Gauss `5.98`; `4.30` >5 mm from bolt) | **`5.94`** | `0.48` (`x62` plot) | Bottom dropout `7.5 mm` pocket & M5 bore (`Z = 10.5 mm`) |
| `FEA/asymmetric_sway` | Single `10 kg` left pannier + `0.3g` (`30.8 N`) sway + `0.5g` (`51.4 N`) braking | `[-51.4, +30.8, -102.8]` | `[+51.4, -30.8, +102.8]` | **`12.45`** (Gauss `10.37`; `8.24` across foot neck) | **`3.21`** | **`2.68`** (`x11` plot) | Left bottom dropout clamping web & foot neck (`Z = 11.5–30 mm`) |
| `FEA/combined_25kg` | `16 kg` panniers + `9 kg` top trunk bag (`25 kg` total) + `1g` | `[0, 0, -250.0]` | `[0, 0, +250.0]` | **`12.10`** (Gauss `12.18`; `6.97` at top boss) | **`3.31`** | `1.65` (`x18` plot) | Front seatpost M5 clevis bore (`X = -349.6 mm`) & top pivot boss |
| `FEA/arch_vertical_20kg` | Single-part `carbon_arch` with exact `roller` RevoluteJoint at M5 inserts + `20 kg` | `[-190.8, 0, -60.2]` | `[+190.8, 0, +60.2]` | **`3.56`** (Gauss `3.22`) | **`11.24`** | `0.27` (`x88` plot) | Lower M5 dropout bore (`100 N` shared cleanly into top M5 inserts) |
| `FEA/stay_top_bag_10kg` | Pinned `carbon_top_stay` alone + `10 kg` (`98.1 N`) top deck load | `[0, 0, -98.9]` | `[0, 0, +98.9]` | **`7.74`** at Y-crotch (`55.98` at roller edge) | `5.17` (`0.71` edge) | **`2.91`** (`x6.6` plot) | Mid-span wishbone sag (`X = 196 mm`) & front Y-crotch |
| `FEA/stay_lateral_sway` | Unbraced `carbon_top_stay` alone + `25.5 N` (`2.6 kg`) side push at rear lugs | `[+52.6, +25.5, -0.8]` | `[-52.6, -25.5, +0.8]` | **`134.10`** (Gauss `98.70`) — **YIELDS** | **`0.30`** | **`336.2`** (`x1.0` plot) | Front `8 mm` seatpost tongue-to-Y-crotch outer fillet (`X = 37.6 mm`) |

![Symmetric 20 kg Pannier Stress (x62 Exaggerated Deformation)](legacy_docs_images/images/fea_vertical_20kg_stress.png)

![Asymmetric 10 kg Pannier + 0.3g Sway + 0.5g Braking Stress (x11 Exaggerated Deformation)](legacy_docs_images/images/fea_asymmetric_sway_stress.png)

![Asymmetric 10 kg Sway Displacement (x11 Exaggerated Deformation)](legacy_docs_images/images/fea_asymmetric_sway_disp.png)

![Combined 25 kg (16 kg Panniers + 9 kg Top Bag) Stress (x18 Exaggerated Deformation)](legacy_docs_images/images/fea_combined_25kg_stress.png)

![Unbraced Top Wishbone 25.5 N Lateral Sway Stress (True x1.0 Scale)](legacy_docs_images/images/fea_stay_unbraced_sway_stress.png)

### 5.3 Realistic Weight Ratings (Static Bench vs. Real-World Riding)

| Configuration | Static Workstand Yield / Buckling Limit | Safe Paved-Road Working Payload (`3g` Shock + Fatigue) | Safe Rough Gravel / Bikepacking Payload |
|---|---|---|---|
| **Current `1:1` Carbon Geometry printed in ASA** (`5–6` walls, `50%` gyroid) | **`~55–75 kg`** symmetric panniers (`~25–30 kg` on top stay alone) | **`8–10 kg` total** (`4–5 kg` per pannier; max `5 kg` single-sided; max `3 kg` top bag) | **`6–7 kg` total** (`3–3.5 kg` per pannier; avoid top-deck bag) |
| **Beefed-Up ASA Redesign (Section 3 upgrades)** (`12 mm` solid dropouts + washers, `10 × 20 mm` bridged wishbone) | **`~110–130 kg`** symmetric static | **`16–18 kg` total** (`8–9 kg` per pannier, matching OEM road rating) | **`12–14 kg` total** (`6–7 kg` per pannier) |

### 5.4 Ranked Common Failure Points & Mitigations

1. **#1 Most Likely Riding Failure — Bottom Direct-Mount Dropout Foot Web (`Z = 9–30 mm` on `carbon_arch`)**:
   - *Mechanism*: Peak stress reaches `12.45 MPa` under a single `10 kg` swaying bag (`37.4 MPa` under a `3g` pothole hit — past FDM ASA's `~27 MPa` effective yield). The `3.0 mm` outer bolt pocket thins the foot to `7.5 mm` (`Z_lat = 168.8 mm³`), and bare M5 socket heads creep into ASA over time, loosening preload and prying the foot sideways.
   - *Mitigation*: Fill in the `3 mm` outer recess (`12 mm` solid foot thickness) and clamp through wide stainless DIN 9021 fender washers + nyloc/Nord-Lock hardware.
2. **#2 Most Likely Handling / Loose-Bolt Failure — Front Seatpost Clevis Tongue & Y-Crotch (`X = 0–45 mm` on `carbon_top_stay`)**:
   - *Mechanism*: When bolted to the wide `184 mm` A-frame arch, the arch carries ~99% of side sway (`stay` sees only `2.1 MPa`). **However**, if a bottom dropout bolt loosens — or if the wishbone is bumped sideways by just `2.6 kg` (`25.5 N`) while detached from the arch — the `8 × 16 mm` front tongue acts as a `351 mm` lever and hits **`134.1 MPa`**, snapping at the Y-crotch (`X = 37.6 mm`).
   - *Mitigation*: Widen the clevis tongue to `11–12 mm` if seatpost clamp clearance allows, and always unbolt the seatpost clamp *before* unbolting the bottom dropouts.
3. **#3 Hard-Braking Instability — Lateral Euler Buckling of Slender `6.5 × 16 mm` Wishbone Arms**:
   - *Mechanism*: Closed-form Euler buckling of the `280 mm`-long × `6.5 mm`-thin blades (`I_min = 366.2 mm⁴`, `E_FDM ≈ 1,650 MPa`) is `76 N/arm` (`152 N` total pinned) to `156 N/arm` (`311 N` clamped). Emergency braking (`0.8g–1.2g`) combined with downward top-bag bow (`1.7–4.0 mm`) can buckle the unbraced arms laterally even when linear static stress is below `5 MPa`.
   - *Mitigation*: Thicken arms to `10 × 20 mm` (`5.7×` stiffer) and add one central `8 × 16 mm` lateral crossbar (`4×` buckling gain).
4. **#4 FDM Layer-Orientation Risk — `Ø16 mm` Pannier Stub Z-Layer Shear/Delamination (`U = -61 mm`)**:
   - *Mechanism*: Because `carbon_arch` prints flat (`+Z = fore-aft W`), the `Ø16 × 80 mm` pannier cross-tubes have horizontal layer lines perpendicular to the tube axis. Our solid `55 mm` central core keeps 2-hook root stress tiny (`1.24–2.53 MPa` at `20 kg`), **but** hanging a heavy bag on a *single* outer hook near the tip (`L = 17 mm`, overlapping the `9 mm`-deep M5 insert bore) during a `3g` pothole (`~14 kg` single-hook limit at `σ_z = 18 MPa`, or `~8 kg` if poor layer fusion) can delaminate a Z-layer at the `Ø20.6 → Ø16 mm` step.
   - *Mitigation*: Keep both pannier hooks seated inboard against the `Ø20.6 mm` shoulder, print hot (`260 °C` nozzle, `50–60 °C` chamber, `0–15%` fan), or run a continuous `M5` stainless threaded tie-rod through the `80 mm` tube to pre-compress the Z-layers.
5. **#5 Hardware / Chemical Attack Risk — Brass Heatset Insert Creep & Threadlocker Cracking**:
   - *Mechanism*: Each `Ø6.4 × 9 mm` M5 knurled brass insert holds `~1,025 N` (`~105 kg`) axial pull-out at `20 °C`, but ASA softens near `85–95 °C` (black ASA in direct summer sun on a car rack can exceed `65 °C`).
   - *Critical Warning*: **NEVER use standard anaerobic liquid threadlockers (Loctite 242 / 243 / 262) anywhere near ASA!** Methacrylate esters chemically attack styrenic polymers (ASA/ABS), causing brittle environmental stress cracking around every insert within hours. Use **nyloc nuts, Nord-Lock washers, or plastic-safe Vibra-Tite VC-3** only, and limit M5 insert torque to **`2.5–3.0 N·m`**.


---

## 6. Separate Reinforced ASA Variant (`*_asa_strong`) & Head-to-Head FEA Comparison

All **6 structural upgrades** have been built as a standalone drop-in variant alongside the `1:1` carbon-geometry replica, keeping every bike-frame and pannier mounting interface (`184.0 mm` inner dropout width, `351.0 mm` stay pivot span, `74.0 / 90.0 mm` top pivot lugs, `8.0 mm` front seatpost clevis slot width, `111.0 mm` pannier center spacing, `Ø16.0 × 80.0 mm` pannier stubs, and `6× Ø6.4 × 9.0 mm` M5 heatset insert bores) 100% compatible:

### 6.1 Generated Files in `/home/alex/Downloads/Pannier/`
- **CAD Source**: `src/carbon_arch_asa_strong.py` (`418,910 mm³`, `~448 g`), `src/carbon_top_stay_asa_strong.py` (`115,913 mm³`, `~124 g`), `src/carbon_rack_assembly_asa_strong.py` (`534,823 mm³`, **`~572 g` total** vs. `480 g` baseline — only **`+92 g` added mass**).
- **3D-Printable Meshes**: `STL/carbon_arch_asa_strong.stl`, `3MF/carbon_arch_asa_strong.3mf`, `STL/carbon_top_stay_asa_strong.stl`, `3MF/carbon_top_stay_asa_strong.3mf` (+ full-assembly `.stl` / `.3mf`).
- **CAD Exchange & Previews**: `STEP/carbon_arch_asa_strong.step`, `STEP/carbon_top_stay_asa_strong.step`, `STEP/carbon_rack_assembly_asa_strong.step`, and matching `GLB/*.glb` files.

![Reinforced ASA Rack Assembly Preview](legacy_docs_images/images/strong_assy_preview.png)

![Reinforced ASA Top Wishbone Stay (A-Truss Crossbar + Deep Y-Gusset)](legacy_docs_images/images/strong_stay_top.png)

![Reinforced ASA Bottom Arch (Solid 13x22 Dropout Feet + R2.8 Filleted Cross-Tubes)](legacy_docs_images/images/strong_arch_iso.png)

### 6.2 Summary of the 6 Applied Upgrades
1. **Flush Solid `13.0 × 22.0 mm` Dropout Feet**: Removed the `3.0 mm` outer rectangular pocket and its `90°` stress-riser ledge (`Z_lat` increased **`3.67×`**, from `168.8 mm³` to `619.7 mm³`); use `3 mm` longer M5 frame bolts with wide `Ø15 mm` DIN 9021 stainless fender washers.
2. **A-Truss Top Wishbone (`8.5 × 16.0 mm` Blades + `10 × 16 mm` Mid-Span Crossbar)**: Widened blades `+2.0 mm` inward (`I_min` increased `2.24×` from `366` to `819 mm⁴`) and added a central `10 × 16 mm` crossbar (`X = 178–188 mm` with `R8 mm` fillets), raising lateral Euler buckling resistance **`~9×`** (`0 mm²` overhangs under `45°`).
3. **Deep `38.5 mm` Front Seatpost Y-Crotch Gusset**: Keeps `8.0 mm` slot width for the front `23 mm` (`X = -9.5` to `+13.5 mm`), then flares immediately with the inner cutout shifted back from `X = 36 mm` to `X = 52 mm`.
4. **`R2.8 mm` Concave Root Fillets + `51.3°` Self-Supporting Step on `Ø21.6 → Ø16.0 mm` Pannier Tubes**: Eliminates the sharp Z-layer seam notch while preserving `13.2 mm` of pure cylindrical `Ø16.0 mm` hook clamping zone on all 4 ends and widening the internal leg fairing.
5. **Flush `Ø16.0 mm` Top Arch Pivot Bosses (`4.8 mm` Insert Wall + `R2.5 mm` Root Fillets) & `1.8 mm` Shallow Stay Counterbores**: Increases brass insert hoop wall thickness (`+19%` boss area) and thickens the clamped rear stay lug web from `5.2 mm` to `6.2 mm` (`+42%` lug bending strength).
6. **Outward-Grown Lower Arch Leg Taper (`13.0 × 22.0 mm` at Foot, `R11 mm` Nose)**: Grows strictly outward so the `184.0 mm` (`Y = ±92.0 mm`) inner frame dropout faces stay untouched (`0.000 mm³` overlap across `level`, `-10°`, and `+15°` poses).

### 6.3 CalculiX 2.23 Head-to-Head Variant Comparison (`mesh.size_mm` Held Identical)

To ensure differences reflect **only** geometry and not mesh discretization, `mesh.size_mm` was locked to the exact baseline values (`15.1293 mm` on the assembly: `45,134` C3D10 tets / `235,776 DOF`; `4.7641 mm` target / `3.0489 mm` refined on the isolated stay: `23,967` tets / `127,281 DOF`), with fixtures and loads mapped by surface type, center, and area:

| Feature Role | Baseline `1:1` Face Ref | Reinforced `*_asa_strong` Mapped Face Ref (`type`, `area`, `center mm`) |
|---|---|---|
| Front seatpost M5 bore (`fixed`) | `carbon_top_stay/f:...stay_imciif5~206140ab7f04` | `carbon_top_stay_asa_strong/f:...stay_imciif5~315737b003af` (`cylinder`, `135.7 mm²`, `(-351.0, 0.0, 398.8)`) |
| Right lower dropout M5 bore (`fixed`) | `carbon_arch/face 18` | `carbon_arch_asa_strong/face 18` (`cylinder`, `220.5 mm²`, `(-122.3, -98.5, 11.0)`) |
| Left lower dropout M5 bore (`fixed`) | `carbon_arch/face 140` | `carbon_arch_asa_strong/face 144` (`cylinder`, `220.5 mm²`, `(-122.3, +98.5, 11.0)`) |
| `4×` Outer `Ø16 mm` pannier stubs (`force`) | `carbon_arch/face 63, 66, 126, 127` | `carbon_arch_asa_strong/f:...fixer.15, .19, .11, .12` (`cylinder`, `664.4 mm²` each, `Y = ±55.5`) |
| Top wishbone `+Z` deck (`force`) | `carbon_top_stay/f:...stay_imciif4~bfea5ca6c92c` | `carbon_top_stay_asa_strong/f:...stay_imciif4~2bf26eb10f2f` (`plane`, `7239.6 mm²`, `Z = 406.8`) |

| Load Case | Metric | `1:1` Carbon Geometry (ASA) | Reinforced `*_asa_strong` (ASA) | Improvement |
|---|---|---|---|---|
| **1. Symmetric `20 kg` Panniers** (`FEA/strong_vertical_20kg`) | Peak von Mises (`MPa`)<br>Safety Factor (vs `40 MPa`)<br>Top Stay Peak (`MPa`)<br>Max Deflection (`mm`) | `6.73 MPa`<br>`5.94`<br>`3.72 MPa`<br>`0.484 mm` | **`3.85 MPa`** (Gauss `3.50`)<br>**`10.40`**<br>**`1.51 MPa`**<br>**`0.284 mm`** | **`-42.9%` stress**<br>**`1.75×` stronger**<br>**`-59.4%` stay stress**<br>**`-41.3%` sag** |
| **2. Asymmetric `10 kg` + `0.3g` Sway + `0.5g` Braking** (`FEA/strong_asymmetric_sway`) | Peak von Mises (`MPa`)<br>Safety Factor (vs `40 MPa`)<br>`3g` Pothole Peak (`MPa`)<br>Max Sway Deflection (`mm`) | `12.45 MPa`<br>`3.21`<br>`37.4 MPa` *(yields FDM!)*<br>`2.679 mm` | **`6.67 MPa`** (Gauss `5.87`)<br>**`6.00`**<br>**`20.0 MPa`** *(below `~27 MPa` FDM yield)*<br>**`1.523 mm`** | **`-46.4%` stress**<br>**`1.87×` stronger**<br>**Survives `3g` shock**<br>**`-43.2%` sway** |
| **3. Combined `25 kg` (`16 kg` + `9 kg` Top)** (`FEA/strong_combined_25kg`) | Arch Peak (`MPa`)<br>Wishbone Deck Sag (`mm`)<br>Front Bore Edge Peak (`MPa`) | `7.85 MPa`<br>`1.652 mm`<br>`12.10 MPa` | **`6.71 MPa`**<br>**`1.285 mm`**<br>`14.00 MPa` *(at fixed bore edge)* | **`-14.5%` arch stress**<br>**`-22.2%` deck sag**<br>Stiffer stay draws `+8%` share to front pin |
| **4. Unbraced Top Stay `25.5 N` Side Push** (`FEA/strong_stay_lateral_sway`) | Y-Crotch Stress (`MPa`)<br>Fixed Bore Edge (`MPa`)<br>Lateral Tip Deflection (`mm`) | `134.10 MPa` *(Y-crotch snaps!)*<br>`—`<br>`336.19 mm` | **`< 12 MPa` in Y-crotch!**<br>`95.61 MPa` *(at fixed hole edge)*<br>**`48.81 mm`** | **Y-crotch bottleneck eliminated**<br>**`-28.7%` peak**<br>**`-85.5%` (`6.9×` stiffer!)** |
| **Safe Real-World Paved-Road Payload** | **Working Cargo Limit** | **`8–10 kg` total** (`4–5 kg`/side) | **`15–18 kg` total** (`7.5–9 kg`/side; up to `5 kg` top bag) | **`~1.8×` real-world payload** for `+92 g` filament |

![Reinforced Asymmetric 10 kg + Sway + Braking Stress (x20 Exaggerated Scale)](legacy_docs_images/images/fea_strong_asymmetric_sway_stress.png)

![Reinforced Unbraced Top Stay 25.5 N Side Load Stress (True x1.0 Scale)](legacy_docs_images/images/fea_strong_stay_sway_stress.png)


---

## 7. Modular Split-at-Bumper ASA + Removable `95A TPU` Bumper Variant (`*_asa_modular_*` + `carbon_arch_tpu_bumper`)

Optimized for a **`354 × 370 mm` printer bed** and modelled after the real OEM Highend Carbon Pannier Rack product (where the lower leg bumpers are removable elastomer rub-guards rather than rigid arch plastic), this **6-piece modular system** splits `carbon_arch_asa_strong` right at the authentic OEM lower pannier hook zone (`u = -225.0 mm`):
- **All 3 ASA arch pieces** — Upper Arch (`276.7 × 190.2 × 80.0 mm`) + Left & Right Swappable Feet (`193.9 × 36.2 × 33.8 mm` standard; `173.9 mm` short; `213.9 mm` tall) — **fit flat together on a single `354 × 370 mm` build plate** (even the `372.5 × 90 mm` A-Truss Top Stay fits diagonally at `35°` on `354 × 370 mm`!).
- **Two Universal `95A TPU` Snap-On Bumper Sleeves (`31.4 × 37.8 × 58.0 mm`, `~20 g` each)** print **standing vertically on `Z = 0`** with **`0.0 mm²` overhangs under `45°` and `0 mm³` supports**, then slide up from the bottom of each foot and **snap into a `48.0 mm` recessed belt (`s = -4.0 .. +44.0 mm`) across both ASA halves**.

### 7.1 How the Removable `95A TPU` Sleeve + Recessed Gothic Socket Work Together

| Engineering Feature | Dimensions & Tolerance | Structural & Functional Payoff |
|---|---|---|
| **Self-Supporting `49°` Gothic-Stadium Tenon & Socket** | `12.0 × 24.4 × 40.0 mm` Male Tenon inside `12.4 × 24.8 × 40.8 mm` Female Socket (`0.20 mm`/side slip fit) | **`Z_lat = 468 mm³`** (`2.8×` stronger than the baseline `1:1` foot; just `~4.0 MPa` root bending under `10 kg` sway + braking) and **`0 mm³` internal socket print supports** |
| **Flush `385 mm²` Compression Shoulder + `0.8 mm` Tip Relief** | Perpendicular shoulder at `u = -225.0 mm` (`s = 0.0 mm`) | `100%` of downward cargo and `3g` road bumps transfer directly in ASA-to-ASA compression (`< 1 MPa`) with **zero vertical shear on the M5 bolts** |
| **Captive-Shoulder Double-Shear `2× M5` Joint** | `2× M5 × 22–25 mm` button/low-head screws (`18.0 mm` c-c) + `2× M5 × 8 mm` brass inserts (`Ø6.4 × 7.8 mm` bore + **`1.4 mm` solid internal stop wall**) | Tightening the screws pulls the brass inserts **inward against the `1.4 mm` solid ASA stop wall** (impossible to pull out!) while clamping the tenon in **true double shear** |
| **Universal Snap-Fit `95A TPU` Bumper Jacket** | `58.0 mm` tall (`3.1 mm` elastomer cushion over belt), locked between `+1.1 mm` upper (`s = -8..-5.8`) & lower (`s = +45.8..+48`) retention collars | Damps pannier lower-hook rattle, seals out water/mud, **physically traps both M5 bolts inside** so a screw can never fall out on the road, and **1 universal file fits both Left & Right legs** (`det = +1` flip symmetry)! |

![Diagram 5: Recessed Gothic Joint + Removable 95A TPU Bumper Sleeve](legacy_docs_images/images/diagram_5_modular_joint_anatomy.png)

![Diagram 6: Single-Plate 354 x 370 mm Bed Layout & Swappable Feet](legacy_docs_images/images/diagram_6_bed_fit_and_foot_sizing.png)

### 7.2 6-Piece CAD Renders & Internal Cutaways

![Modular 6-Piece Assembled Rack Preview (ASA Strong + Matte-Black 95A TPU Bumpers)](legacy_docs_images/images/modular_assy_preview.png)

![Modular 6-Piece Exploded Assembly View](legacy_docs_images/images/modular_assy_exploded.png)

![Modular Upper Arch (`276.7 x 190.2 x 80.0 mm`) Showing Retention Lip, Recessed Belt & 40 mm Tenons](legacy_docs_images/images/modular_upper_arch_iso.png)

![Replaceable Left Lower Foot (`193.9 x 36.2 x 33.8 mm`) Showing Recessed Belt & Gothic Socket](legacy_docs_images/images/modular_foot_left_iso.png)

![3D CAD Section Cut of Lower Foot Socket & Captive-Shoulder M5 Insert Bores](legacy_docs_images/images/modular_foot_section_cut.png)

![3D CAD Section Cut of Universal `95A TPU` Bumper Sleeve Showing Internal Snap Groove & Screw Flute](legacy_docs_images/images/modular_tpu_sleeve_section.png)

### 7.3 Modular Deliverables & Hardware Bill of Materials (`BOM`)

| File Stem (in `STL/`, `3MF/`, `STEP/`, `GLB/`) | Material | Dimensions (`mm`) | Mass | Purpose / Frame Compatibility |
|---|---|---|---|---|
| `carbon_arch_asa_modular_upper` | **ASA** | `276.7 × 190.2 × 80.0` | `~344 g` | Universal Upper Arch (`6× Ø6.4` M5 insert bores + `2×` Male Tenons) |
| `carbon_arch_asa_modular_foot_left` / `_right` | **ASA** | `193.9 × 36.2 × 33.8` | `~69 g` ea | **Standard (`0 mm` offset → `418 mm` arch)**: `700c` Road & Gravel (to `700×45c`) |
| `carbon_arch_asa_modular_foot_left_short_m20` / `_right_short_m20` | **ASA** | `173.9 × 36.2 × 33.8` | `~62 g` ea | **Short (`-20 mm` offset → `398 mm` arch)**: `650b` / Compact Road / Tight Aero Gap |
| `carbon_arch_asa_modular_foot_left_tall_p20` / `_right_tall_p20` | **ASA** | `213.9 × 36.2 × 33.8` | `~76 g` ea | **Tall (`+20 mm` offset → `438 mm` arch)**: `29" × 2.2–2.4"` MTB & Low Eyelets |
| `carbon_arch_tpu_bumper` *(Print `2×`)* | **`95A TPU`** | `31.4 × 37.8 × 58.0` | `~20 g` ea | **Universal Snap-On Bumper Sleeve** (`0 mm²` overhangs, `1.17 mm` min wall, fits Left & Right!) |
| `carbon_top_stay_asa_strong` | **ASA** | `372.5 × 90.0 × 16.0` | `~124 g` | Reinforced A-Truss Top Wishbone Stay (`0 mm²` overhangs) |
| `carbon_rack_assembly_asa_modular` | **ASA + TPU** | `402.1 × 210.0 × 426.3` | `~646 g` | Complete 6-Piece Assembled Modular Rack (`0.000 mm³` overlap across all poses) |

**Bumper Joint Hardware & Assembly Steps (for Both Feet Combined)**:
1. Melt **`4× M5 × 7–8 mm` (`Ø6.4–7.0 mm` OD) Brass Knurled Heatset Inserts** flush into the `Ø6.4 × 7.8 mm` inner-face bores on the Left & Right Feet (`2` per foot).
2. Slide one **`95A TPU` Bumper Sleeve** up from the bottom `13 × 22 mm` dropout end of each Lower Foot so it rests temporarily on the lower leg below the cuff.
3. Slide the Left & Right Feet onto the Upper Arch's `40 mm` Male Tenons until the `385 mm²` shoulders seat flush, and install **`4× M5 × 22 mm` (or `M5 × 25 mm`) Stainless Button-Head / Low-Profile Socket Screws** (`2.5–3.0 N·m` max torque; use **Vibra-Tite VC-3** if desired — **never** anaerobic liquid Loctite on ASA!).
4. Push each **`95A TPU` Bumper Sleeve** upward until its internal channel clicks over both `+1.1 mm` retention collars (`s = -8..-5.8` and `s = +45.8..+48.0`), sealing the seam and locking the screws inside. To swap foot heights later, simply pull the TPU sleeve down `60 mm` to expose the two M5 screws!

### 7.4 Evaluated Modular Joint Alternatives (`Option A` vs. `Option B` vs. `Option C` & Ruled-Out Joints)

When designing the split-at-bumper joint (`u = -225.0 mm`) after separating the rigid ASA bumper into a removable `95A TPU` rub-guard sleeve, three primary architectures were evaluated alongside conventional woodworking/3D-printing joints:

| Joint Architecture | Mechanism & Fasteners | Outer TPU Width | Structural Summary & Status |
| :--- | :--- | :---: | :--- |
| **Option A — Recessed Gothic-Stadium Mortise & Tenon** *(Archived in [`v3_option_a_mortise_tenon/`](v3_option_a_mortise_tenon/))* | `12.0 × 24.4 × 40.0 mm` male tenon inside a `360°` enclosed female socket + `397.5 mm²` compression shoulder + `2× M5 × 22 mm` bolts in **double shear** | `32.0 × 38.4 mm` | **Archived former primary build.** Mechanically fail-safe against bolt loosening, `~30%` stronger isolated bolt-bearing (`1.97 MPa`, `SF = 20.30`), `0` internal supports via `49°` gothic roof. Full archived manual: [`v3_option_a_mortise_tenon/MODULAR_ASA_TPU_RACK_GUIDE.md`](v3_option_a_mortise_tenon/MODULAR_ASA_TPU_RACK_GUIDE.md). |
| **Option B — Smooth Zero-Bulge Dual-V-Key Stepped Half-Lap + OEM-Style Slip-On TPU** *(Promoted to Active Standard Build at Repo Root)* | Flush `~6.3 mm` outer upper lap + `~7.1 mm` inner foot lap cut directly into smooth `13.9→13.5 mm` leg + twin `45°` V-keys + `207.9 mm²` shoulder + `2× M5 × 12 mm` bolts in **single shear** (`5.7 mm` short inserts) + tapered `360°` slip-on `95A TPU` sleeve (`0` collars) | **`18.7 × 33.9 mm`** w/ TPU (`13.9 mm` bare smooth leg) | **Active standard build at repository root** (promoted after positive physical test-print fitment; with/without pannier mounts, Std & `+20 mm` Tall feet, `0`-support OEM TPU sleeve, 5 CalculiX FEA studies). Sleek OEM-smooth silhouette (`~50 g` lighter); global sway `+5.6%` stress / `+12.3%` flex (`7.83` vs. `7.41 MPa`, `SF 5.11`), isolated bolt-bearing `+37.9%` (`2.72 MPa`, `SF 14.71`), `12–15 kg` paved payload w/ Vibra-Tite VC-3. See [`../MODULAR_ASA_TPU_RACK_GUIDE.md`](../MODULAR_ASA_TPU_RACK_GUIDE.md) and [`OPTION_A_VS_OPTION_B_COMPARISON.md`](v3_option_a_mortise_tenon/OPTION_A_VS_OPTION_B_COMPARISON.md). |
| **Option C — Internal Metal Spine / Carbon Tube Dowel Splice** *(Evaluated, Not Built)* | `Ø10–12 mm` aluminum or pultruded CFRP dowel (`70–80 mm` long) bridging both ASA leg cores + `2×` cross-pins/M5 bolts | `~23–25 mm` | Slimmest & highest pure bending stiffness, but requires sourcing/cutting extra hardware rods and creates tight radial tolerances in printed vertical/angled bores; skipped to keep the rack 100% printable + standard M5 hardware. |
| **Ruled-Out Joints** *(Butt, Dovetail, Unbolted Scarf)* | Pure flat butt, sliding dovetail without bolts, or acute scarf lap | Varies | Rejected: flat butt lacks shear/bending registration; unbolted dovetails creep and loosen under cyclic bicycle vibration in ASA; acute feather-edge scarfs delaminate along FDM layer planes. |
