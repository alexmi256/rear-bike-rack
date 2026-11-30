# Option A (Archived) vs. Smooth Option B (Active Standard Build) — Engineering & FEA Comparison

> [!NOTE]
> **Status Update:** Following a successful physical test print of the Smooth Dual-V-Key arch and feet, **Smooth Option B has been promoted to the primary standard model** at the repository root ([`../../MODULAR_ASA_TPU_RACK_GUIDE.md`](../../MODULAR_ASA_TPU_RACK_GUIDE.md)), and **Option A** has been archived in this folder (`archive/v3_option_a_mortise_tenon/`). This document preserves the complete head-to-head CAD, mass, and CalculiX 2.23 FEA comparison between both modular joint architectures.

- **Option A (Archived in `archive/v3_option_a_mortise_tenon/` — Recessed Gothic-Stadium Mortise & Tenon + Snap-On `95A TPU` Sleeve)**: `12.0 × 24.4 × 40.0 mm` male tenon inside a `360°` enclosed female socket (`25.2 × 31.6 mm` recessed ASA cuff + `32.0 × 38.4 × 58.0 mm` removable `95A TPU` sleeve, `2× M5 × 22 mm` bolts in **double shear**). Full archived manual & files: [`./MODULAR_ASA_TPU_RACK_GUIDE.md`](./MODULAR_ASA_TPU_RACK_GUIDE.md).
- **Smooth Option B (Active Standard Build at Repo Root — OEM-Smooth Arch + Dual-V-Key Stepped Half-Lap + Tapered Slip-On `95A TPU` Bumper)**: Cuts the interlocking `44.3 mm` Dual-`45°`-V-Key half-lap directly into the smooth continuous **`13.86 × 29.95 mm → 13.49 × 27.75 mm`** arch leg (zero raised ASA bumper bulge, zero collars!), paired with a sleek OEM-inspired **`18.7 × 33.9 × 60.0 mm`** tapered slip-on `95A TPU` bumper sleeve (`~11.7 g` each, `0` supports, universal Left & Right fit!). Includes standard (`418 mm`) and **`+20 mm` Tall (`438 mm`)** Left/Right feet plus **With-Mounts** and **No-Pannier-Mounts (`37.8 mm` Z-height)** upper arches in the repository root ([`../../3MF/`](../../3MF/), [`../../STL/`](../../STL/), [`../../STEP/`](../../STEP/), [`../../GLB/`](../../GLB/), [`../../FEA/`](../../FEA/)). Full standard manual: [`../../MODULAR_ASA_TPU_RACK_GUIDE.md`](../../MODULAR_ASA_TPU_RACK_GUIDE.md).

Both options share the **exact same** arch crown, pannier cross-tubes, `U_SPLIT = -225.0 mm` split datum, sculpted `13.4 × 22.6 mm` (`R2.6 mm` filleted) dropout shoes, `184.0 mm` inner dropout span, and `carbon_top_stay_asa_strong` A-Truss wishbone.

---

## 1. Executive Summary & Engineering Verdict

| Question | Quantitative Answer (Smooth Standard / Option B vs. Archived Option A) |
| :--- | :--- |
| **How much slimmer & lighter is Smooth Option B?** | **Bare ASA leg is `13.9 mm` completely flush** (`-45.0%` slimmer than Option A's `25.2 mm` bare ASA cuff). With its OEM-style tapered `95A TPU` sleeve installed, outer bumper width is **`18.7 × 33.9 mm`** — **`13.3 mm` (`-41.5%`) slimmer** than Option A's `32.0 × 38.4 mm` bumper! Total 6-piece arch + 2 feet + 2 TPU mass is **`~472 g` solid** (`~50 g` lighter than Option A's `~522 g`). |
| **How much weaker is the bare ASA frame in linear static FEA?** | **Modest penalty (`+6%` to `+12%` in sway; dropouts & front clevis still govern, NOT the joint!).** Under `10 kg` left bag + `0.3g` sway + `0.5g` braking, global dropout peak rises **`+5.6%`** (`7.83` vs. `7.41 MPa`, `SF = 5.11` vs. `5.40`) and rack sway rises **`+12.3%`** (`1.213` vs. `1.080 mm`). Under `25 kg` combined load, the front seatpost clevis governs both (`SF = 3.07` vs. `2.91`, `1.26 mm` sag). Under `20 kg` vertical panniers, dropout-neck stress is `5.91` vs. `4.33 MPa` (`SF = 6.77` vs. `9.24`, `+9.8%` sag). |
| **How much weaker is the Smooth Option B joint *itself*?** | **~`38%` higher isolated bolt-bearing stress** (`2.72` vs. `1.97 MPa`, still **`SF = 14.71`** with zero shoulder contact!) and `47.7%` smaller `s = 0` axial shoulder (`207.9` vs. `397.5 mm²`), using a `5.03 mm` single-shear outer web + `M5 × 5.7 mm` short brass inserts (`1.45 mm` captive stop wall). |
| **How does the OEM-style `95A TPU` sleeve help Smooth Option B?** | Because it is a **closed `360°` tapered slip-on sleeve** (`0.096–0.18 mm` snug fit over the `30.3 → 27.3 mm` leg taper), it slides up from the narrower `22.6 mm` dropout shoe **with zero 3M tape and zero ASA collars**, hides the lap seam & `M5 × 12 mm` screw heads inside an internal relief channel, cushions lower pannier hooks, and wraps both lap halves in elastic hoop tension! |

> [!TIP]
> **Choosing Between Smooth Standard (Option B) and Archived Option A**:
> - **Smooth Standard / Option B (Repo Root Active Build)**: Selected as the primary standard build after positive test-print fitment—authentic **OEM-sleek Highend Carbon Pannier Rack carbon-arch look** (`18.7 mm` tapered bumper width, `~50 g` lighter, `12–15 kg` paved-road / `8–10 kg` light-gravel working payload with **Vibra-Tite VC-3** dry-film threadlocker on the `M5 × 12 mm` lap bolts).
> - **Archived Option A (`archive/v3_option_a_mortise_tenon/`)**: Preserved for heavy gravel/bikepacking (`15–18 kg` paved / `10–12 kg` rough gravel) and maximum fail-safe durability via its `360°` enclosed double-shear socket and longer `M5 × 8 mm` inserts.

---

## 2. Visual Gallery: Archived Option A vs. Smooth Standard (Option B)

### 2.1 Option A vs. Smooth Standard (With `95A TPU` Bumpers Installed)

| Archived Option A — Recessed Mortise & Tenon (`32.0 × 38.4 mm` Bumper) | Smooth Standard (Option B) — Flush V-Key Lap + OEM TPU (`18.7 × 33.9 mm`) |
| :---: | :---: |
| ![Option A Assembled Modular Rack](docs/modular_images/modular_assy_preview.png) | ![Smooth Standard 6-Piece Assembled Rack](../../docs/images/optb_assy_with_tpu_preview.png) |

| Smooth Standard Side-Quarter Profile (With OEM TPU Sleeves) | Smooth Standard Bare Flush Arch (Zero Bumper Bulge / Zero Collars) |
| :---: | :---: |
| ![Smooth Standard Side Profile With TPU](../../docs/images/optb_assy_with_tpu_side.png) | ![Smooth Standard Bare Arch Side Profile](../../docs/images/optb_assy_side.png) |

### 2.2 OEM-Style Tapered Slip-On `95A TPU` Bumper Sleeve (`carbon_arch_tpu_bumper_optb`)

Modeled after the contoured low-profile Highend Carbon Pannier Rack OEM bumper (`60.0 mm` tall, stealth-beveled top & bottom rims, thicker `2.8 mm` outer pannier rub pad, `1.9 mm` sleek side/inner walls), closed `360°` so it slips straight up from the bottom of the foot onto the leg's natural `30.3 → 27.3 mm` taper with **zero 3M adhesive tape and zero ASA collars**:
- **Universal Left & Right Fit** (`det = +1` symmetry — print `2×` of one file standing vertically on `Z = 0`, wider top end down).
- **Verified `cad model dfm` (`TPU_SHORE_95A`, `0.4 mm` nozzle)**: **`0` errors, `0` warnings**, **`0 mm²` overhangs under `45°`**, **`~0 mm³` support**, **`1.20 mm` min wall** (`p05 = 1.42 mm`, median `1.78 mm`), volume **`9,730 mm³`** (`~11.7 g` each).

| Tapered Slip-On `95A TPU` Bumper (`18.7 × 33.9 × 60.0 mm`) | Cutaway Showing Internal Tapered Bore & M5 Screw-Head Channel |
| :---: | :---: |
| ![Smooth Standard OEM TPU Bumper ISO](../../docs/images/optb_tpu_bumper_iso.png) | ![Smooth Standard OEM TPU Bumper Cutaway](../../docs/images/optb_tpu_bumper_section.png) |

### 2.3 Upper Arch Variants (`With Mounts` vs. `No Mounts`) & Feet (`Standard 418 mm` vs. `+20 mm Tall 438 mm`)

| Smooth Upper Arch — With Pannier Mounts (`80.0 mm` Z) | Smooth Upper Arch — No Pannier Mounts (`37.8 mm` Z, `-52.7%`) |
| :---: | :---: |
| ![Smooth Upper Arch](../../docs/images/optb_upper_arch_iso.png) | ![Smooth Upper Arch No Mounts](../../docs/images/optb_upper_no_mounts_iso.png) |
| ![Smooth Standard Left Foot](../../docs/images/optb_foot_left_iso.png) | ![Smooth Tall +20 mm Left Foot](../../docs/images/optb_foot_left_tall_p20_iso.png) |

![Smooth No-Pannier-Mounts 6-Piece Assembly Preview](../../docs/images/optb_assy_no_mounts_preview.png)

---

## 3. Dimension, Mass & Hardware Comparison

| Parameter | Archived Option A — Mortise & Tenon | Active Smooth Standard (Option B) — Flush V-Key Lap + OEM TPU | Delta (Smooth B vs. A) |
| :--- | :---: | :---: | :---: |
| **Split Datum (`U_SPLIT`)** | `-225.0 mm` (`398 / 418 / 438 mm` feet) | `-225.0 mm` (`418 mm` std / `438 mm` tall) | Identical |
| **Bare ASA Joint Section (`Y × W`)** | `25.2 × 31.6 mm` (recessed belt + collars) | **`13.86 × 29.95 → 13.49 × 27.75 mm`** (100% smooth leg) | **`-11.3 mm` (`-45.0%`)** slimmer ASA |
| **Assembled Width With `95A TPU` Sleeve** | `32.0 × 38.4 × 58.0 mm` (`18,431 mm³` ea) | **`18.71 × 33.87 × 60.0 mm`** (`9,730 mm³` ea) | **`-13.3 mm` (`-41.5%`)** slimmer bumper |
| **Axial Compression Shoulder (`s = 0`)** | `397.5 mm²` (`360°` closed ring) | `207.9 mm²` (`0.40 mm` bottom step relief) | `-47.7%` bearing area |
| **Assembly Clearance & Interference** | `0.20 mm` slip (`0.00000 mm³` overlap) | `0.22 mm` seam / `0.096 mm` snug TPU (`0.00000 mm³` overlap) | Verified `0` across all 3 poses × 2 assemblies |
| **Joint Shear & Interlock** | `12.0 × 24.4 × 40.0 mm` tenon in `360°` socket (**double shear**) | `~6.33 mm` outer lap (`5.03 mm` net web at `1.3 mm` spotface) + `~7.05 mm` inner lap + twin `45°` V-keys (**single shear**) | Closed double-shear socket vs. flush V-lap + hoop sleeve |
| **Joint Fasteners (Both Legs)** | `4× M5 × 22 mm` + `4× M5 × 8 mm` inserts (`18 mm` c-c) | **`4× M5 × 12 mm`** + **`4× M5 × 5.7 mm`** short inserts (`20 mm` c-c, `1.45 mm` stop wall) | Shorter `M5 × 12` screws & `5.7 mm` inserts |
| **Total Arch + 2 Std Feet + 2 TPU Mass** | `484,918 mm³` (`~522 g` solid) | **`438,709 mm³` (`~472 g` solid)** | **`~50 g` (`-9.6%`) lighter** |

---

## 4. Head-to-Head CalculiX 2.23 FEA Comparison (Bare Load-Bearing ASA Frames)

> [!NOTE]
> **Engineering Scope Disclaimer**: All 10 studies below are **first-pass linear static isotropic elastic checks in CalculiX 2.23 (`C3D10` 10-node quadratic tetrahedra)** on the load-bearing ASA frame (conservatively omitting any stiffening contribution from the `95A TPU` sleeves) — not a physical certification. Material: `Asa_GENERIC` (`E = 2,250 MPa`, `ν = 0.375`, `ρ = 1.07 × 10⁻⁹ t/mm³`, **conservative low-end yield `σ_y = 40.0 MPa`**). Assembly runs tie touching `s = 0` shoulders (`207.9` vs. `397.5 mm²`, conservatively omitting bolt clamping friction across the lap); Study 5 releases all shoulder contact and supports the upper arch solely by its four `M5` bolt bores. Cyclic fatigue, impact, ASA creep, bolt loosening, and FDM layer-bond anisotropy (`σ_xy,FDM ≈ 27 MPa`) are addressed in Section 5.

- **Locked `mesh.size_mm`**: Assembly `15.1293 mm` (Option A `68,073` tets / `370,776` DOF; Smooth Option B `44,778` tets / `250,122` DOF); Isolated Foot (auto-refined `< 3 SF`: Option A `21,638` tets / `116,211` DOF at `5.50 mm`; Smooth Option B `18,386` tets / `97,341` DOF at `4.53 mm`, `0` straightened); Isolated Upper Arch `10.5 mm` (Option A `30,922` tets / `169,137` DOF; Smooth Option B `23,428` tets / `129,774` DOF).

| Load Case | Metric | Archived Option A (Mortise & Tenon + Cuff) | Active Smooth Standard (Option B — Flush V-Key Lap) | Delta (Smooth B vs. A) |
| :--- | :--- | :---: | :---: | :--- |
| **1. `20 kg` Symmetric Panniers + `1g`**<br>(`vertical_20kg`) | Applied / React (`N`)<br>Peak Nodal / Gauss (`MPa`)<br>Safety Factor (vs `40 MPa`)<br>Upper Arch Peak (`MPa`)<br>Max Deflection (`mm`) | `[0, 0, ∓202.12]`<br>**`4.33`** / `3.80`<br>**`9.24`**<br>`2.68` (`SF 14.94`)<br>**`0.194`** (`×180` plot) | `[0, 0, ∓201.81]`<br>**`5.91`** / `4.85`<br>**`6.77`**<br>`2.44` (`SF 16.40`)<br>**`0.212`** (`×160` plot) | **`+36.5%`** dropout-neck stress (still `SF 6.77`); **`+9.8%`** sag; joint `< 2.5 MPa` |
| **2. `10 kg` Left Bag + `0.3g` Sway + `0.5g` Brake**<br>(`asymmetric_sway`) | Applied / React (`N`)<br>Peak Nodal / Gauss (`MPa`)<br>Safety Factor (vs `40 MPa`)<br>Upper Arch Peak (`MPa`)<br>Left Foot Dropout Peak (`MPa`)<br>Max Rack Sway (`mm`) | `[∓52.01, ±31.21, ∓104.02]`<br>**`7.41`** / `7.02`<br>**`5.40`**<br>`3.09` (`SF 12.94`)<br>`7.41` (`SF 5.40`)<br>**`1.080`** (`×33` plot) | `[∓51.86, ±31.11, ∓103.71]`<br>**`7.83`** / `8.28`<br>**`5.11`**<br>`2.66` (`SF 15.04`)<br>`7.83` (`SF 5.11`)<br>**`1.213`** (`×28` plot) | **`+5.6%`** dropout peak (`+18%` Gauss); **`+12.3%`** lateral sway; joint stays `< 2.7 MPa` |
| **3. `25 kg` Combined (`16 kg` Panniers + `9 kg` Top)**<br>(`combined_25kg`) | Applied / React (`N`)<br>Peak Nodal / Gauss (`MPa`)<br>Safety Factor (vs `40 MPa`)<br>Lower Foot Peak (`MPa`)<br>Max Wishbone Sag (`mm`) | `[0, 0, ∓251.17]`<br>**`13.73`** / `12.70`<br>**`2.91`**<br>`5.16` (`SF 7.76`)<br>**`1.260`** (`×28` plot) | `[0, 0, ∓250.86]`<br>**`13.05`** / `12.49`<br>**`3.07`**<br>`7.20` (`SF 5.55`)<br>**`1.265`** (`×27` plot) | **Virtually tied** — front seatpost clevis governs both (`1.26 mm` sag) |
| **4. Isolated Lower Foot Sway**<br>(`foot_socket_sway` vs. `foot_lap_sway`) | Applied / React (`N`)<br>Peak Nodal / Gauss (`MPa`)<br>Safety Factor (vs `40 MPa`)<br>Max Tip Deflection (`mm`) | `[∓115.65, ±31.00, ±24.80]`<br>**`14.25`** / `12.47`<br>**`2.81`**<br>**`3.053`** (`×3.3` plot) | `[∓115.52, ±31.00, ±24.83]`<br>**`15.45`** / `13.89`<br>**`2.59`**<br>**`3.389`** (`×2.9` plot) | **`+8.4%`** dropout bore stress & **`+11.0%`** flex; lap step `< 5 MPa` |
| **5. Isolated Upper Arch Bolt-Bearing Worst Case (Zero Shoulder Contact!)**<br>(`upper_tenon_20kg` vs. `upper_lap_20kg`) | Applied / React (`N`)<br>Peak Nodal / Gauss (`MPa`)<br>Safety Factor (vs `40 MPa`)<br>Max Flex (`mm`) | `[∓190.30, 0, ∓60.00]`<br>**`1.97`** / `2.18`<br>**`20.30`**<br>**`0.094`** (`×180` plot) | `[∓190.26, 0, ∓59.99]`<br>**`2.72`** / `2.54`<br>**`14.71`**<br>**`0.110`** (`×160` plot) | **True Joint-Strength Gap:** **`+37.9%` higher bolt-bore stress** (`5.03 mm` single-shear web) & **`+17.5%`** flex — still `SF = 14.71`! |

### 4.1 Side-by-Side Stress Contours

| Archived Option A Asymmetric Sway (`7.41 MPa`, `×33`) | Active Smooth Standard Asymmetric Sway (`7.83 MPa`, `×28`) |
| :---: | :---: |
| ![Option A Asymmetric Sway Stress](docs/modular_images/fea_modular_asymmetric_sway_stress.png) | ![Smooth Standard Asymmetric Sway Stress](../../docs/images/fea_optb_asymmetric_sway_stress.png) |

| Archived Option A Tenon Bores (`1.97 MPa`, `SF 20.30`, `×180`) | Active Smooth Standard Outer Lap Bores (`2.72 MPa`, `SF 14.71`, `×160`) |
| :---: | :---: |
| ![Option A Upper Tenon Bolt Stress](docs/modular_images/fea_modular_upper_tenon_20kg_stress.png) | ![Smooth Standard Upper Lap Bolt Stress](../../docs/images/fea_optb_upper_lap_20kg_stress.png) |

| Active Smooth Standard Isolated Foot Sway (`15.45 MPa`, `×2.9`) | Active Smooth Standard `20 kg` Vertical (`5.91 MPa`, `×160`) |
| :---: | :---: |
| ![Smooth Standard Foot Lap Sway](../../docs/images/fea_optb_foot_lap_sway_stress.png) | ![Smooth Standard 20 kg Vertical Stress](../../docs/images/fea_optb_vertical_20kg_stress.png) |

---

## 5. Non-Linear Mechanics, Hardware BOM & Assembly Summary

1. **Real-World Riding Payload**: With `M5 × 12 mm` lap screws properly tightened (`2.2–2.5 N·m` max + dry-film **Vibra-Tite VC-3**) and the `95A TPU` bumper sleeves seated over the lap, the active Smooth Standard build (Option B) is rated for **`12–15 kg` paved-road cargo** (`6–7.5 kg`/side; **`8–10 kg`** light gravel), compared to **`15–18 kg` paved / `10–12 kg` rough gravel** on archived Option A.
2. **Critical ASA Fastener Warning**: **NEVER use liquid anaerobic threadlockers (Loctite 242 / 243 / 262) on ASA!** Methacrylate esters chemically craze and crack ASA around brass heatset inserts. Use **plastic-safe dry-film Vibra-Tite VC-3** only.

### 5.1 Active Smooth Standard Printable Deliverables (Located at Repo Root `../../3MF/`, `../../STL/`, `../../STEP/`, `../../GLB/`)

All Smooth Standard parts reuse the exact same top wishbone stay ([`../../3MF/carbon_top_stay_asa_strong.3mf`](../../3MF/carbon_top_stay_asa_strong.3mf)) as Option A:

| File Stem (`../../3MF/`, `../../STL/`, `../../STEP/`, `../../GLB/`) | Material | Qty | Print Envelope (`X × Y × Z`) | Solid Mass | Role |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `carbon_arch_asa_optb_upper` | **ASA** | `1×` | `279.9 × 191.9 × 80.0 mm` | `~336 g` | Smooth upper arch **WITH** `Ø16 mm` pannier mounts & flush Dual-V-Key outer laps |
| `carbon_arch_asa_optb_upper_no_mounts` | **ASA** | Alt `1×` | `279.9 × 191.9 × 37.8 mm` | `~303 g` | Low-profile smooth upper arch **WITHOUT** pannier mounts (`-52.7%` Z-height; trunk-bag / aero build) |
| `carbon_arch_asa_optb_foot_left` | **ASA** | `1×` | `193.1 × 28.2 × 30.0 mm` | `~56 g` | **Standard (`0 mm` → `418 mm` arch)** Left (`+Y`) smooth foot + inner V-key lap |
| `carbon_arch_asa_optb_foot_right` | **ASA** | `1×` | `193.1 × 28.2 × 30.0 mm` | `~56 g` | **Standard (`0 mm` → `418 mm` arch)** Right (`-Y`) smooth foot + inner V-key lap |
| `carbon_arch_asa_optb_foot_left_tall_p20` | **ASA** | Opt. | `213.1 × 28.2 × 30.0 mm` | `~63 g` | **Tall (`+20 mm` → `438 mm` arch)** Left (`+Y`) smooth foot for 29er / high-clearance frames |
| `carbon_arch_asa_optb_foot_right_tall_p20` | **ASA** | Opt. | `213.1 × 28.2 × 30.0 mm` | `~63 g` | **Tall (`+20 mm` → `438 mm` arch)** Right (`-Y`) smooth foot for 29er / high-clearance frames |
| `carbon_arch_tpu_bumper_optb` | **`95A TPU`** | `2×` | `18.7 × 33.9 × 60.0 mm` | `~11.7 g` ea | **OEM-Style Tapered Slip-On Bumper Sleeve** (`0` supports, `1.20 mm` min wall, universal Left & Right!) |
| `carbon_rack_assembly_asa_optb` | **ASA + TPU** | Ref | `402.1 × 210.8 × 426.0 mm` | `~596 g` | Complete 6-piece Smooth reference assembly (with pannier mounts + 2× TPU bumpers) |
| `carbon_rack_assembly_asa_optb_no_mounts` | **ASA + TPU** | Ref | `382.0 × 210.8 × 419.6 mm` | `~563 g` | Complete 6-piece Smooth no-mounts reference assembly (+ 2× TPU bumpers) |

### 5.2 Smooth Standard Joint Hardware & Assembly Steps
- **Hardware (Both Legs Combined)**: `4× M5 × 12 mm` stainless button-head (ISO 7380) or ultra-low-head socket screws (DIN 7984) + `4× M5 × 5.7 mm` (or `M5 × 6 mm`, `Ø6.4–7.0 mm` OD) **short** knurled brass heatset inserts + **Vibra-Tite VC-3**.
- **Assembly**:
  1. Melt the `4× M5 × 5.7 mm` brass inserts flush into the inner-face bores on the Left & Right feet against the `1.45 mm` solid ASA internal stop wall.
  2. Slide one `95A TPU` bumper sleeve (wider `33.9 mm` end facing UP, thicker `2.8 mm` rub pad + internal screw channel facing OUTWARD) up from the bottom dropout end of each foot so it rests temporarily on the lower leg.
  3. Interlock each foot's twin `45°` V-keys into the upper arch's outer lap until the `s = 0` shoulders seat flush, and torque the `4× M5 × 12 mm` screws (pre-coated with dried Vibra-Tite VC-3) to **`2.2–2.5 N·m`** max.
  4. Slide each `95A TPU` bumper sleeve upward over the bolted joint until it wedges snugly onto the tapered `s = -7 .. +53 mm` zone, hiding the seam and capturing both screw heads inside the internal channel.
