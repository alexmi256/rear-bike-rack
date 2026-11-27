"""Map exact face refs and write CalculiX 2.23 study JSONs for the Latest Modular Split-at-Bumper
ASA Design:
1. `FEA/modular_vertical_20kg` (4-part ASA structural assembly under 20 kg symmetric panniers)
2. `FEA/modular_asymmetric_sway` (4-part ASA structural assembly under 10 kg left bag + 0.3g sway + 0.5g braking)
3. `FEA/modular_combined_25kg` (4-part ASA structural assembly under 16 kg panniers + 9 kg top bag)
4. `FEA/modular_foot_socket_sway` (Isolated Left Foot testing Female Gothic Socket & 2x M5 cross-bolt bores)
5. `FEA/modular_upper_tenon_20kg` (Isolated Upper Arch testing 40 mm Male Tenons & 2x M5 cross-bolt bores)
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


def closest(faces, tc, stype, min_area=40.0):
    tc = np.array(tc, dtype=float)
    cands = [f for f in faces if f["stype"] == stype and f["area"] >= min_area]
    cands.sort(key=lambda f: np.linalg.norm(f["center"] - tc))
    return cands[0]


def near_all(faces, tc, stype, radius=8.0, min_area=40.0):
    tc = np.array(tc, dtype=float)
    cands = [
        f["ref"]
        for f in faces
        if f["stype"] == stype and f["area"] >= min_area and np.linalg.norm(f["center"] - tc) <= radius
    ]
    assert cands, f"No {stype} faces near {tc} within {radius} mm (min_area={min_area})"
    return cands


def write_parts():
    # Isolated Left Foot Socket & Bolt Check (2-bolt direct-mount dropout fixed; socket + 2x M5 cross-bolts loaded)
    fl_s = parse_faces(FEA_DIR / "_m_part_fl.txt")
    fl_cyls = [f for f in fl_s if f["stype"] == "cylinder"]
    drop_holes = [c["ref"] for c in fl_cyls if c["area"] > 80.0 and c["center"][0] < -65.0 and abs(c["center"][2] - 16.9) < 5.0]
    joint_bores = [c["ref"] for c in fl_cyls if c["center"][0] > 45.0 and 18.0 < c["area"] < 100.0 and abs(c["center"][2] - 16.9) < 4.5]
    sock_planes = [
        f["ref"]
        for f in fl_s
        if f["stype"] == "plane" and f["center"][0] > 50.0 and f["area"] > 150.0 and -8.5 < f["center"][1] < 8.5
    ]
    assert drop_holes and joint_bores and sock_planes, (len(drop_holes), len(joint_bores), len(sock_planes))

    (FEA_DIR / "modular_foot_socket_sway").mkdir(exist_ok=True)
    (FEA_DIR / "modular_foot_socket_sway" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": drop_holes, "type": "fixed"}],
        "loads": [
            {"faces": sock_planes + joint_bores, "type": "force", "vector_N": [-115.0, 31.0, 25.0]},
            {"type": "gravity", "vector_g": [-0.95, 0.0, -0.30]},
        ],
        "mesh": {"size_mm": 6.5},
        "margin": 2.0,
    }, indent=2))

    # Isolated Upper Arch Tenon & Cross-Bolt Check
    up_s = parse_faces(FEA_DIR / "_m_part_up.txt")
    up_cyls = [f for f in up_s if f["stype"] == "cylinder"]
    tenon_bores = [c["ref"] for c in up_cyls if c["center"][0] < -226.0 and abs(c["center"][2] - 40.0) < 4.5 and c["area"] > 30.0]
    top_ins = [c["ref"] for c in up_cyls if abs(c["center"][0]) < 3.0 and 25.0 < abs(c["center"][1]) < 37.0 and c["area"] > 55.0]
    top_shld = [f["ref"] for f in up_s if f["stype"] == "plane" and abs(f["center"][0]) < 3.0 and abs(abs(f["center"][1]) - 37.0) < 1.0]
    pan_stubs = [c["ref"] for c in up_cyls if abs(c["center"][0] - (-61.0)) < 2.0 and c["area"] > 500.0]
    assert tenon_bores and top_ins and pan_stubs, (len(tenon_bores), len(top_ins), len(pan_stubs))

    (FEA_DIR / "modular_upper_tenon_20kg").mkdir(exist_ok=True)
    (FEA_DIR / "modular_upper_tenon_20kg" / "study.json").write_text(json.dumps({
        "fixtures": [
            {"faces": tenon_bores, "type": "fixed"},
            {"faces": top_ins + top_shld, "type": "roller"},
        ],
        "loads": [
            {"faces": pan_stubs, "type": "force", "vector_N": [-187.12, 0.0, -59.0]},
            {"type": "gravity", "vector_g": [-0.953717, 0.0, -0.300706]},
        ],
        "mesh": {"size_mm": 10.5},
        "margin": 2.0,
    }, indent=2))
    print(f"Wrote part studies: drop_holes={len(drop_holes)}, joint_bores={len(joint_bores)}, tenon_bores={len(tenon_bores)}, pan_stubs={len(pan_stubs)}")


def write_assy():
    up_a = parse_faces(FEA_DIR / "_m_assy_up.txt")
    fl_a = parse_faces(FEA_DIR / "_m_assy_fl.txt")
    fr_a = parse_faces(FEA_DIR / "_m_assy_fr.txt")
    st_a = parse_faces(FEA_DIR / "_m_assy_st.txt")

    s_clevis = closest(st_a, (-351.0, 0.0, 399.0), "cylinder", 100.0)
    dz = s_clevis["center"][2] - 396.781
    s_deck = max([f for f in st_a if f["stype"] == "plane" and f["center"][2] > 400.0], key=lambda f: f["area"])

    # Capture both Z-split halves of both M5 direct-mount dropout holes (low + high) on each foot!
    m_drop_l = near_all(fl_a, (-122.27, 98.50, 9.0 + dz), "cylinder", radius=22.0, min_area=80.0)
    m_drop_r = near_all(fr_a, (-122.27, -98.50, 9.0 + dz), "cylinder", radius=22.0, min_area=80.0)

    m_pan_lr = closest(up_a, (12.41, 55.50, 328.91 + dz), "cylinder", 500.0)
    m_pan_lf = closest(up_a, (-49.10, 55.50, 348.30 + dz), "cylinder", 500.0)
    m_pan_rr = closest(up_a, (12.41, -55.50, 328.91 + dz), "cylinder", 500.0)
    m_pan_rf = closest(up_a, (-49.10, -55.50, 348.30 + dz), "cylinder", 500.0)

    fix_assy = [{"faces": [s_clevis["ref"]] + m_drop_r + m_drop_l, "type": "fixed"}]
    pan_all = [m_pan_lr["ref"], m_pan_lf["ref"], m_pan_rr["ref"], m_pan_rf["ref"]]

    for folder, loads in [
        (
            "modular_vertical_20kg",
            [
                {"faces": pan_all, "type": "force", "vector_N": [0.0, 0.0, -196.2]},
                {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
            ],
        ),
        (
            "modular_asymmetric_sway",
            [
                {"faces": [m_pan_lr["ref"], m_pan_lf["ref"]], "type": "force", "vector_N": [-49.05, 29.43, -98.1]},
                {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
                {"type": "acceleration", "vector_g": [0.5, -0.3, 0.0]},
            ],
        ),
        (
            "modular_combined_25kg",
            [
                {"faces": pan_all, "type": "force", "vector_N": [0.0, 0.0, -156.96]},
                {"faces": [s_deck["ref"]], "type": "force", "vector_N": [0.0, 0.0, -88.29]},
                {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
            ],
        ),
    ]:
        (FEA_DIR / folder).mkdir(exist_ok=True)
        (FEA_DIR / folder / "study.json").write_text(json.dumps({
            "fixtures": fix_assy,
            "loads": loads,
            "mesh": {"size_mm": 15.1293},
            "margin": 2.0,
        }, indent=2))
    print(f"Wrote 3 assembly studies: m_drop_l={len(m_drop_l)}, m_drop_r={len(m_drop_r)}")


def summarize():
    studies = [
        "modular_vertical_20kg",
        "modular_asymmetric_sway",
        "modular_combined_25kg",
        "modular_foot_socket_sway",
        "modular_upper_tenon_20kg",
    ]
    for s in studies:
        p = FEA_DIR / s / "result.json"
        if not p.exists():
            print(f"[{s}] MISSING result.json")
            continue
        d = json.loads(p.read_text())
        m = d.get("measurements", {})
        print(f"\n=== {s} ===")
        print(f"  Peak VM: {m.get('max_von_mises_MPa'):.2f} MPa (Gauss {m.get('max_von_mises_gauss_MPa'):.2f}) | SF: {m.get('safety_factor')} | Disp: {m.get('max_displacement_mm'):.3f} mm (scale x{m.get('deformation_scale')})")
        print(f"  Applied: {m.get('applied_force_N')} N | Reaction: {m.get('reaction_force_N')} N | Mesh: {m.get('mesh', {}).get('elements')} tets, {m.get('mesh', {}).get('dofs')} DOF")
        for pt in m.get("parts", []):
            print(f"    Part {pt['name']:28s}: peak={pt['peak_MPa']:.2f} MPa, SF={pt['safety_factor']}, disp={pt['max_displacement_mm']:.3f} mm")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode == "parts":
        write_parts()
    elif mode == "assy":
        write_assy()
    elif mode == "summary":
        summarize()
    else:
        write_parts()
        write_assy()
