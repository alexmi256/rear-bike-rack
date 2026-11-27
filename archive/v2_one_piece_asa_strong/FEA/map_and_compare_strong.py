"""Map FEA faces on the Reinforced ASA Strong variant (`carbon_rack_assembly_asa_strong` &
`carbon_top_stay_asa_strong`) by surface type, center, and area, holding `mesh.size_mm` at
the exact baseline mesh sizes (`15.1293 mm` assembly, `4.7641 mm` stay) per `fea/SKILL.md`
variant-comparison rules, and print the side-by-side comparison after solving.
"""

import json
import re
import sys
from pathlib import Path
import numpy as np

FEA_DIR = Path(__file__).resolve().parent
LINE_RE = re.compile(
    r"^\s+(.+?)\s{2,}([\d.]+)\s+mm\^2\s+at\s+\(([-\d.]+),\s*([-\d.]+),\s*([-\d.]+)\)\s+(\w+)"
)


def parse_faces(txt_path: Path):
    faces = []
    for line in txt_path.read_text().splitlines():
        m = LINE_RE.match(line)
        if m:
            faces.append({
                "ref": m.group(1),
                "area": float(m.group(2)),
                "center": np.array([float(m.group(3)), float(m.group(4)), float(m.group(5))]),
                "stype": m.group(6),
            })
    return faces


def find_closest_face(faces, target_center, stype, min_area=20.0, max_dist=5.0):
    tc = np.array(target_center, dtype=float)
    cands = [
        f for f in faces
        if f["stype"] == stype and f["area"] >= min_area and np.linalg.norm(f["center"] - tc) <= max_dist
    ]
    assert len(cands) >= 1, f"No {stype} face near {target_center} (min_area={min_area})"
    cands.sort(key=lambda f: np.linalg.norm(f["center"] - tc))
    return cands[0]


def write_studies():
    assy_arch = parse_faces(FEA_DIR / "strong_assy_arch_faces.txt")
    assy_stay = parse_faces(FEA_DIR / "strong_assy_stay_faces.txt")
    part_stay = parse_faces(FEA_DIR / "strong_stay_faces.txt")

    # Note: In strong variant, r_tip grew from 9.0 -> 11.0 mm, shifting z_lift up by ~+2.0 mm!
    # Let's read exact clevis bore center at X=-351, Y=0 to detect z_lift automatically:
    s_clevis = find_closest_face(assy_stay, (-351.0, 0.0, 398.7), "cylinder", min_area=100.0, max_dist=5.0)
    dz = s_clevis["center"][2] - 396.781
    s_deck = max([f for f in assy_stay if f["stype"] == "plane" and f["center"][2] > 400.0], key=lambda f: f["area"])

    # Bottom dropout M5 bores (in strong variant: foot_thick=13.0 -> Y_mid = +/-98.5 mm, Z = 11.0 mm)
    m_drop_r = find_closest_face(assy_arch, (-122.27, -98.50, 9.0 + dz), "cylinder", min_area=150.0, max_dist=5.0)
    m_drop_l = find_closest_face(assy_arch, (-122.27, 98.50, 9.0 + dz), "cylinder", min_area=150.0, max_dist=5.0)

    # Outer Ø16 mm pannier clamping cylinders (4 stubs)
    m_pan_lr = find_closest_face(assy_arch, (12.41, 55.50, 328.91 + dz), "cylinder", min_area=500.0, max_dist=5.0)
    m_pan_lf = find_closest_face(assy_arch, (-49.10, 55.50, 348.30 + dz), "cylinder", min_area=500.0, max_dist=5.0)
    m_pan_rr = find_closest_face(assy_arch, (12.41, -55.50, 328.91 + dz), "cylinder", min_area=500.0, max_dist=5.0)
    m_pan_rf = find_closest_face(assy_arch, (-49.10, -55.50, 348.30 + dz), "cylinder", min_area=500.0, max_dist=5.0)

    print("=== FACE MAPPING: Baseline -> Reinforced ASA Strong (Assembly) ===")
    for label, f in [
        ("Front seatpost M5 clevis bore", s_clevis),
        ("Top wishbone +Z deck face", s_deck),
        ("Right lower dropout M5 bore", m_drop_r),
        ("Left lower dropout M5 bore", m_drop_l),
        ("Left-rear Ø16 pannier stub", m_pan_lr),
        ("Left-front Ø16 pannier stub", m_pan_lf),
        ("Right-rear Ø16 pannier stub", m_pan_rr),
        ("Right-front Ø16 pannier stub", m_pan_rf),
    ]:
        c = f["center"]
        print(f"  {label:32s} -> {f['ref']} ({f['stype']}, {f['area']:.1f} mm^2 at ({c[0]:.2f}, {c[1]:.2f}, {c[2]:.2f}))")

    # Hold mesh.size_mm = 15.1293 mm (exact baseline assembly mesh size!)
    mesh_assy = {"size_mm": 15.1293}

    (FEA_DIR / "strong_vertical_20kg").mkdir(exist_ok=True)
    (FEA_DIR / "strong_vertical_20kg" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": [s_clevis["ref"], m_drop_r["ref"], m_drop_l["ref"]], "type": "fixed"}],
        "loads": [
            {"faces": [m_pan_lr["ref"], m_pan_lf["ref"], m_pan_rr["ref"], m_pan_rf["ref"]], "type": "force", "vector_N": [0.0, 0.0, -196.2]},
            {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
        ],
        "mesh": mesh_assy,
        "margin": 2.0,
    }, indent=2))

    (FEA_DIR / "strong_asymmetric_sway").mkdir(exist_ok=True)
    (FEA_DIR / "strong_asymmetric_sway" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": [s_clevis["ref"], m_drop_r["ref"], m_drop_l["ref"]], "type": "fixed"}],
        "loads": [
            {"faces": [m_pan_lr["ref"], m_pan_lf["ref"]], "type": "force", "vector_N": [-49.05, 29.43, -98.1]},
            {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
            {"type": "acceleration", "vector_g": [0.5, -0.3, 0.0]},
        ],
        "mesh": mesh_assy,
        "margin": 2.0,
    }, indent=2))

    (FEA_DIR / "strong_combined_25kg").mkdir(exist_ok=True)
    (FEA_DIR / "strong_combined_25kg" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": [s_clevis["ref"], m_drop_r["ref"], m_drop_l["ref"]], "type": "fixed"}],
        "loads": [
            {"faces": [m_pan_lr["ref"], m_pan_lf["ref"], m_pan_rr["ref"], m_pan_rf["ref"]], "type": "force", "vector_N": [0.0, 0.0, -156.96]},
            {"faces": [s_deck["ref"]], "type": "force", "vector_N": [0.0, 0.0, -88.29]},
            {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
        ],
        "mesh": mesh_assy,
        "margin": 2.0,
    }, indent=2))

    # Single-part unbraced stay lateral sway comparison (hold mesh.size_mm = 4.7641 mm!)
    ps_clevis = find_closest_face(part_stay, (0.0, 0.0, 8.0), "cylinder", min_area=100.0, max_dist=2.0)
    ps_lug_l = find_closest_face(part_stay, (351.0, 39.1, 8.0), "cylinder", min_area=50.0, max_dist=3.0)
    ps_lug_r = find_closest_face(part_stay, (351.0, -39.1, 8.0), "cylinder", min_area=50.0, max_dist=3.0)
    print("\n=== FACE MAPPING: Baseline -> Reinforced ASA Strong (Top Stay) ===")
    for label, f in [("Front clevis bore", ps_clevis), ("Left rear M5 bore", ps_lug_l), ("Right rear M5 bore", ps_lug_r)]:
        c = f["center"]
        print(f"  {label:32s} -> {f['ref']} ({f['stype']}, {f['area']:.1f} mm^2 at ({c[0]:.2f}, {c[1]:.2f}, {c[2]:.2f}))")

    (FEA_DIR / "strong_stay_lateral_sway").mkdir(exist_ok=True)
    (FEA_DIR / "strong_stay_lateral_sway" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": [ps_clevis["ref"]], "type": "fixed"}],
        "loads": [
            {"faces": [ps_lug_l["ref"], ps_lug_r["ref"]], "type": "force", "vector_N": [52.6, 25.5, 0.0]},
            {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
        ],
        "mesh": {"size_mm": 4.7641},
        "margin": 2.0,
    }, indent=2))


def compare_results():
    pairs = [
        ("Symmetric 20 kg Panniers", "vertical_20kg", "strong_vertical_20kg"),
        ("Asymmetric 10 kg + Sway + Braking", "asymmetric_sway", "strong_asymmetric_sway"),
        ("Combined 25 kg (16 kg + 9 kg Top)", "combined_25kg", "strong_combined_25kg"),
        ("Unbraced Top Stay 25.5 N Side Load", "stay_lateral_sway", "strong_stay_lateral_sway"),
    ]
    print("\n==================== BASELINE vs REINFORCED ASA STRONG COMPARISON ====================")
    for title, base_dir, str_dir in pairs:
        b = json.loads((FEA_DIR / base_dir / "result.json").read_text())["measurements"]
        s = json.loads((FEA_DIR / str_dir / "result.json").read_text())["measurements"]
        vm_b, vm_s = b["max_von_mises_MPa"], s["max_von_mises_MPa"]
        sf_b, sf_s = b["safety_factor"], s["safety_factor"]
        dp_b, dp_s = b["max_displacement_mm"], s["max_displacement_mm"]
        print(f"\n[{title}]")
        print(f"  Peak von Mises : {vm_b:7.2f} MPa  ->  {vm_s:7.2f} MPa  ({(vm_s - vm_b)/vm_b*100:+.1f}%)")
        print(f"  Safety Factor  : {sf_b:7.3f}      ->  {sf_s:7.3f}      ({sf_s/sf_b:.2f}x)")
        print(f"  Max Deflection : {dp_b:7.3f} mm   ->  {dp_s:7.3f} mm   ({(dp_s - dp_b)/dp_b*100:+.1f}%)")
        print(f"  Peak Location  : {b['max_von_mises_at_mm']} -> {s['max_von_mises_at_mm']}")
        if "parts" in s:
            for pb, ps in zip(b["parts"], s["parts"]):
                print(f"    Part {ps['name']:26s}: {pb['peak_MPa']:.2f} -> {ps['peak_MPa']:.2f} MPa (SF {pb['safety_factor']} -> {ps['safety_factor']})")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "compare":
        compare_results()
    else:
        write_studies()
