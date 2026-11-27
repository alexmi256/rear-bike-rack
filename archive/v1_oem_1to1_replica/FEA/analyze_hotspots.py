"""Post-process CalculiX FEA result.json and result.vtu files across all 7 rack studies,
plus closed-form analytical failure-mode checks (bending, Euler buckling, M5 bolt tear-out,
M5 brass heatset pull-out, and FDM ASA Z-layer adhesion & infill knockdowns).
"""

import json
import math
from pathlib import Path
import meshio
import numpy as np

FEA_DIR = Path(__file__).resolve().parent


def analyze_study(name: str):
    out_dir = FEA_DIR / name
    res_file = out_dir / "result.json"
    vtu_file = out_dir / "result.vtu"
    if not res_file.exists():
        return

    data = json.loads(res_file.read_text())
    m = data["measurements"]
    print(f"\n==================== {name} ====================")
    print(f"Yield: {m['yield_MPa']} MPa | Nodal Peak: {m['max_von_mises_MPa']:.2f} MPa at {m['max_von_mises_at_mm']}")
    print(f"Gauss Peak: {m['max_von_mises_gauss_MPa']:.2f} MPa | Safety Factor: {m['safety_factor']}")
    print(f"Max Displacement: {m['max_displacement_mm']:.3f} mm at {m['max_displacement_at_mm']} (scale x{m.get('deformation_scale')})")
    print(f"Applied Force (N): {m['applied_force_N']} | Total Reaction (N): {m['reaction_force_N']}")
    print(f"Mesh: {m['mesh']['elements']} tets, {m['mesh']['dofs']} DOF, size {m['mesh']['size_mm']} mm | Refined: {m.get('refined')}")
    if "parts" in m:
        for p in m["parts"]:
            print(f"  Part {p['name']}: peak={p['peak_MPa']:.2f} MPa (Gauss {p['peak_gauss_MPa']:.2f}) at {p['peak_at_mm']}, SF={p['safety_factor']}, disp={p['max_displacement_mm']:.3f} mm")
    for fx in m.get("fixtures", []):
        print(f"  Fixture ({fx.get('type')}) {fx.get('faces')[0]}...: reaction_N = {fx.get('reaction_N')}")

    mesh = meshio.read(str(vtu_file))
    pts = mesh.points
    vm = mesh.point_data["von_mises"]
    disp = np.linalg.norm(mesh.point_data["displacement"], axis=1)

    if name in ("vertical_20kg", "asymmetric_sway", "combined_25kg"):
        # World bike-mounted coordinates (+X rear, Y lat, +Z up)
        # Fixtures: seatpost clevis (-351, 0, 396.78) and lower dropout bores (-122.27, +/-95.75, 9.00)
        d_clevis = np.linalg.norm(pts - np.array([-351.0, 0.0, 396.78]), axis=1)
        d_drop_l = np.linalg.norm(pts - np.array([-122.27, 95.75, 9.00]), axis=1)
        d_drop_r = np.linalg.norm(pts - np.array([-122.27, -95.75, 9.00]), axis=1)
        away_fix = (d_clevis > 5.0) & (d_drop_l > 5.0) & (d_drop_r > 5.0)

        zones = {
            "All nodes >5mm from fixed bolt edges": away_fix,
            "A1. Bottom dropout feet & clamping web (Z < 45 mm)": (pts[:, 2] < 45.0),
            "A1b. Dropout neck above M5 bolt (15 < Z < 55 mm)": (pts[:, 2] > 15.0) & (pts[:, 2] < 55.0),
            "A2. Mid/lower arch legs (55 <= Z < 290 mm)": (pts[:, 2] >= 55.0) & (pts[:, 2] < 290.0),
            "A3. Pannier cross-tubes & shoulder (290 <= Z < 370, |Y| > 38)": (pts[:, 2] >= 290.0) & (pts[:, 2] < 370.0) & (np.abs(pts[:, 1]) > 38.0),
            "A4. Top arch-to-stay pivot joint (Z >= 380, X > -25)": (pts[:, 2] >= 380.0) & (pts[:, 0] > -25.0),
            "S1. Stay slender wishbone arms (-310 < X < -35, Z >= 385)": (pts[:, 0] > -310.0) & (pts[:, 0] < -35.0) & (pts[:, 2] >= 385.0),
            "S2. Stay front seatpost clevis & Y-crotch (X <= -310, Z >= 385)": (pts[:, 0] <= -310.0) & (pts[:, 2] >= 385.0),
        }
        for zname, mask in zones.items():
            if np.any(mask):
                idx = np.argmax(vm[mask])
                pt = pts[mask][idx]
                print(f"    {zname}: max VM = {vm[mask].max():.2f} MPa at ({pt[0]:.1f}, {pt[1]:.1f}, {pt[2]:.1f}), disp = {disp[mask].max():.3f} mm")


def hand_checks():
    print("\n==================== ANALYTICAL HAND CHECKS (ASA FDM) ====================")
    E = 2250.0        # MPa (mid-range isotropic ASA)
    E_fdm = 1650.0    # MPa (realistic 45-50% gyroid + 5-6 wall FDM ASA effective modulus)
    sig_xy = 40.0     # MPa (low-end bulk XY yield from bd_materials)
    sig_xy_fdm = 28.0 # MPa (realistic FDM XY filament tensile yield)
    sig_z_fdm = 18.0  # MPa (realistic FDM Z-layer interlayer tensile strength for enclosed ASA)

    # 1. Pannier stub cantilever bending (Ø16 mm tube with Ø6.4 mm bore at outer 9 mm, solid Ø16 root!)
    # Hook hangs at center of 14 mm exposed Ø16 stub (lever arm L = 10 mm from Ø20.6 cone step)
    I_stub = math.pi * (16.0**4) / 64.0  # 3217 mm^4 (solid core at root!)
    # At 50 N per stub (10 kg per side = 20 kg total): M = 50 * 10 = 500 N*mm
    sig_stub_20kg = 50.0 * 10.0 * 8.0 / I_stub
    F_stub_z_break = sig_z_fdm * I_stub / (10.0 * 8.0)  # N per stub to snap Z-layers!
    print(f"1. Pannier Ø16 stub root (solid core, Z-layer axis!): I={I_stub:.0f} mm^4")
    print(f"   At 20 kg (49 N/stub, L=10 mm): bending = {sig_stub_20kg:.2f} MPa")
    print(f"   Z-layer snap force per stub (at sig_z={sig_z_fdm} MPa, L=10 mm): {F_stub_z_break:.0f} N ({F_stub_z_break/9.81:.1f} kg on ONE hook!)")
    # What if pannier bag single hook hangs near tip (L = 17 mm, where Ø6.4 bore is inside)?
    I_stub_hollow = math.pi * (16.0**4 - 6.4**4) / 64.0  # 3135 mm^4
    F_stub_tip_z = sig_z_fdm * I_stub_hollow / (17.0 * 8.0)
    print(f"   If bag hangs on 1 single hook near outer tip (L=17 mm): Z-layer snap at {F_stub_tip_z:.0f} N ({F_stub_tip_z/9.81:.1f} kg static, or {F_stub_tip_z/(9.81*3.0):.1f} kg at 3g pothole!)")

    # 2. Euler Column Buckling of carbon_top_stay slender wishbone blades (6.5 x 16 mm, L_eff = 280 mm)
    I_min_arm = 16.0 * (6.5**3) / 12.0   # 366.2 mm^4 (lateral weak axis of ONE 6.5x16 blade!)
    P_cr_pinned_1arm = (math.pi**2) * E_fdm * I_min_arm / (280.0**2)  # K=1.0 pinned-pinned
    P_cr_fixed_1arm = 2.046 * P_cr_pinned_1arm                         # K=0.7 fixed-pinned in Y
    print(f"2. Top Wishbone Blade Euler Buckling (6.5 x 16 mm, L=280 mm, E_fdm={E_fdm} MPa):")
    print(f"   I_weak = {I_min_arm:.1f} mm^4 per arm -> P_cr (K=1.0) = {P_cr_pinned_1arm:.1f} N/arm ({2*P_cr_pinned_1arm:.1f} N total)")
    print(f"   P_cr (K=0.7 clamped Y-crotch) = {P_cr_fixed_1arm:.1f} N/arm ({2*P_cr_fixed_1arm:.1f} N total compression under hard braking!)")

    # 3. Bottom Dropout Clamping Web (7.5 mm thick x 18.0 mm wide around Ø5.4 mm M5 hole, r_tip = 9.0 mm)
    A_net_dropout = (18.0 - 5.4) * 7.5   # 94.5 mm^2 net tension/shear section
    A_bear_dropout = 5.4 * 7.5           # 40.5 mm^2 M5 bolt pin bearing area
    # Lateral bending of 7.5 x 18.0 mm dropout web under side sway My_x at Z=9..20 mm:
    Z_mod_dropout_lat = 18.0 * (7.5**2) / 6.0  # 168.75 mm^3!
    M_lat_yield = sig_xy_fdm * Z_mod_dropout_lat
    print(f"3. Bottom Dropout Foot (7.5 mm web x 18 mm chord around Ø5.4 M5 hole):")
    print(f"   Net area = {A_net_dropout:.1f} mm^2, Pin bearing area = {A_bear_dropout:.1f} mm^2, Lateral section modulus Z = {Z_mod_dropout_lat:.1f} mm^3")
    print(f"   Lateral root bending yield moment at foot = {M_lat_yield:.0f} N*mm (yields at ~{M_lat_yield/25.0:.0f} N lateral peel at foot neck!)")

    # 4. Front Seatpost Clevis Tongue (8.0 mm thick x 16.0 mm tall around Ø5.4 mm M5 hole)
    A_net_clevis = (16.0 - 5.4) * 8.0    # 84.8 mm^2
    Z_lat_clevis = 16.0 * (8.0**2) / 6.0 # 170.7 mm^3
    print(f"4. Front Seatpost Clevis Tongue (8.0 x 16.0 mm, Ø5.4 hole): A_net = {A_net_clevis:.1f} mm^2, Z_lat = {Z_lat_clevis:.1f} mm^3")

    # 5. M5 Brass Heatset Insert Pull-out / Shear in ASA (Ø6.4 x 8-9 mm knurled insert)
    # Shear cylinder in ASA around Ø6.8 mm knurl OD x 7.5 mm effective engagement:
    tau_asa = 16.0 # MPa conservative shear around melted knurl in ASA
    A_knurl = math.pi * 6.8 * 7.5 # 160.2 mm^2
    # Pull-out is ~35-45% of full cylinder shear because knurl grooves engage ~40% land fraction:
    F_pullout = 0.40 * tau_asa * A_knurl
    print(f"5. M5 Heatset Insert Pull-Out in ASA (Ø6.8 knurl x 7.5 mm): ~{F_pullout:.0f} N ({F_pullout/9.81:.0f} kg axial pull-out per insert)")


if __name__ == "__main__":
    for s in ["vertical_20kg", "asymmetric_sway", "combined_25kg", "arch_vertical_20kg", "arch_sway_braking", "stay_lateral_sway", "stay_top_bag_10kg"]:
        analyze_study(s)
    hand_checks()
