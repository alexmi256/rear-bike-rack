# Carbon Bike Pannier Rack — Complete Reverse-Engineered CAD Blueprint & ASA Redesign Guide

The original schematics only call out **8 high-level envelope dimensions** (`90 mm`, `111 mm`, `184 mm`, `195 mm`, `362 mm`, `418 mm`, `424 mm`, and `80 × Ø16 mm`). Every other curve, angle, cross-section, boss step, wall thickness, and hole offset needed to build the two pieces from scratch in SolidWorks, Fusion 360, Onshape, or FreeCAD was extracted directly from the vector-rendered orthographic views at their shared **`4.8923 px/mm`** scale and verified in 3D B-rep CAD.

![Rendered 3D CAD Assembly Preview](docs/images/assy_preview.png)

---

## Project File Index (in `/home/alex/Downloads/Pannier/`)

- **3D-Printable Fine Meshes (`0.02 mm` chord tolerance, `5°` angular resolution, ASA metadata)**:
  - `STL/carbon_arch.stl`, `STL/carbon_top_stay.stl`, `STL/carbon_rack_assembly.stl`
  - `3MF/carbon_arch.3mf`, `3MF/carbon_top_stay.3mf`, `3MF/carbon_rack_assembly.3mf`
- **Exact B-Rep CAD & Web Preview Models**:
  - `STEP/carbon_arch.step`, `STEP/carbon_top_stay.step`, `STEP/carbon_rack_assembly.step`
  - `GLB/carbon_arch.glb`, `GLB/carbon_top_stay.glb`, `GLB/carbon_rack_assembly.glb`
- **Engineering Drawing & Visual Blueprints**:
  - `PDF/carbon_top_stay_drawing.pdf` — 1-page ISO A3 orthographic sheet
  - `docs/images/diagram_1_assembled_datums.png` — Assembled side & rear master datums & rake angles
  - `docs/images/diagram_2_bottom_arch_blueprint.png` — Bottom arch loft table & cross-section details
  - `docs/images/diagram_3_top_stay_blueprint.png` — Top wishbone stay polygon vertices, fillets & counterbores
  - `docs/images/diagram_4_asa_structural_redesign.png` — Locked bike/bag datums vs. ASA reinforcement zones
  - `docs/images/arch_iso.png`, `docs/images/stay_iso.png`, `docs/images/assy_side.png`, `docs/images/assy_back.png`, `docs/images/assy_top.png` — Orthographic & isometric CAD renders
- **Parametric `build123d` Source & Verification Scripts**:
  - `src/rack_spec.py`, `src/carbon_arch.py`, `src/carbon_top_stay.py`, `src/carbon_rack_assembly.py`, `src/exports.py`, `src/carbon_top_stay_drawing.py`
  - `checks/verify_rack.py`

---

## 1. Global Assembly Coordinate System & Unlabeled Master Datums

![Assembled Master Datums & Derived Angles](docs/images/diagram_1_assembled_datums.png)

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

![Piece 1: Bottom Arch Loft Stations & Feature Details](docs/images/diagram_2_bottom_arch_blueprint.png)

![Bottom Arch Isometric Render](docs/images/arch_iso.png)

### 2.1 Recommended CAD Modeling Strategy
Model the Bottom Arch in its **natural inclined Arch Plane `(U, Y, W)`** first (where `U = 0` is the horizontal top pivot axis, `Y = 0` is the bike's symmetry plane, and `W = 0` is the arch mid-plane), then tilt the finished part by `17.5°` in the assembly:

1. **Cross-Section Profile Shape**: Every station along the crown and legs is a **Full-Round Stadium (Slot)** profile (`SlotOverall`): two semicircular leading/trailing noses of radius $R = \text{Thickness}/2$ joined by flat tangent side walls of total fore-aft depth $\text{Chord}$. Using 4-segment stadium sketches gives identical vertex/edge counts at every loft plane so SolidWorks/Fusion/FreeCAD lofts never twist.
2. **Avoid Spline Wobble**: Loft the crown (`S0` through `S2` mirrored, 5 sections) and each leg (`S2` through `S5`, 4 evenly spaced sections = single cubic Bezier span) separately, then boolean-union them.

### 2.2 U-Arch Loft Station Table (1:1 Baseline Geometry)
At each `(U, Y_center)` station, place a sketch plane normal to the in-plane curve tangent `(dU, dY)` with zero twist (`W` axis always perpendicular to the `U–Y` plane):

| Station | `U` along Arch (`mm`) | `±Y_center` (`mm`) | Inner `|Y|` (`mm`) | Outer `|Y|` (`mm`) | Tangent Slope `dU / dY` | In-Plane Thickness (`mm`) | Fore-Aft Chord (`mm`) | Tire Clearance Span (`mm`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **S0 (Crown Apex)** | `-1.1` | `0.0` | *(`U_bot = -13.6`)* | *(`U_top = +11.4`)* | `0.00` (horiz) | **`25.0`** | **`34.0`** | Apex at `U = -13.6` |
| **S1 (Crown Blend)** | `-10.5` | `24.0` | `15.5` | `32.5` | `-0.82` | **`20.0`** | **`36.0`** | `31.0` |
| **S2 (Upper Shoulder)** | `-38.0` | `45.5` | `37.1` | `53.9` | `-2.05` | **`16.8`** | **`37.8`** | `74.2` |
| *(Pannier Boss Ref)* | `-61.0` | `55.5` | `47.7` | `63.3` | `-2.85` | **`15.6`** | **`38.0`** | `95.4` |
| **S3 (Upper-Mid Leg)** | `-145.0` | `72.6` | `65.85` | `79.35` | `-5.80` | **`13.5`** | **`33.0`** | `131.7` |
| *(Bumper Start)* | `-228.0` | `83.7` | `77.6` | `89.8` | `-8.50` | `12.2` *(+2.8 pad)* | `28.2` *(+2.8 pad)* | `155.2` |
| **S4 (Mid-Lower Leg)** | `-262.0` | `87.2` | `81.3` | `93.1` | `-9.50` | **`11.8`** *(14.6 pad)* | **`26.2`** *(29.0 pad)* | `162.6` |
| *(Bumper End)* | `-288.0` | `89.8` | `84.1` | `95.5` | `-10.50` | `11.4` *(+2.8 pad)* | `24.7` *(+2.8 pad)* | `168.2` |
| **S5 (Foot Neck)** | `-380.0` | `97.25` | `92.0` | `102.5` | `-13.50` | **`10.5`** | **`19.0`** | `184.0` |

### 2.3 Bottom Arch Sub-Features (Unlabeled Dimensions)
- **Top Horizontal Pivot Bosses & Cheek Relief (`U = 0, W = 0`)**:
  - **Concentric Pivot-Seat Relief Cut**: Revolved pocket around the `Y`-axis (`U = 0, W = 0`) starting at `|Y| = 34.2 mm` with inner diameter **`Ø49.0 mm` (`R = 24.5 mm`)**, flaring outward at `45°` to `Ø56.0 mm` (`R = 28.0 mm`). This clears the sweeping wishbone arm across `-10°` to `+45°`.
  - **Stepped Pivot Boss**: Root shoulder **`Ø18.8 mm`** at `|Y| = 34.2 mm`, `45°` chamfer step (`1.8 mm` wide) down to **`Ø15.2 mm`** (`|Y| = 36.0..37.0 mm`), `0.6 × 45°` tip chamfer, flat clamping face at **`|Y| = 37.0 mm`** (`74.0 mm` total span).
  - **M5 Heatset Insert Bore**: Coaxial along `Y` from `|Y| = 37.0 mm` inward: **`Ø6.4 mm × 9.0 mm` deep** (`0.6 × 45°` lead-in chamfer) + **`Ø5.0 mm × 3.5 mm`** deeper bolt-tip relief (`12.5 mm` total blind depth).
- **Pannier Cross-Tubes (`U = -61.0 mm, Y = ±55.5 mm`, Axis along `W`)**:
  - Overall length: **`80.0 mm`** (`W = -40.0` to `+40.0 mm`).
  - Central reinforced hub sleeve: **`Ø20.6 mm × 46.0 mm`** (`W = -23.0` to `+23.0 mm`).
  - Step shoulders: **`2.3 mm × 45°`** down to **`Ø16.0 mm`** clamping cylinders (`14.7 mm` clamping length on each end, `0.8 × 45°` outer end chamfers).
  - Concentric bore: **`Ø9.4 mm` thru** (`0.5 × 45°` mouth chamfers; wall thickness = `3.3 mm` at the `Ø16.0 mm` ends).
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

![Piece 2: Top Wishbone Stay Vertices, Fillets & Counterbores](docs/images/diagram_3_top_stay_blueprint.png)

![Top Wishbone Stay Isometric Render](docs/images/stay_iso.png)

> [!TIP]
> A printable 1-page ISO A3 orthographic drawing with hole callouts is also saved at [`PDF/carbon_top_stay_drawing.pdf`](PDF/carbon_top_stay_drawing.pdf).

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

![ASA Structural Reinforcement Zones vs. Locked Datums](docs/images/diagram_4_asa_structural_redesign.png)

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
