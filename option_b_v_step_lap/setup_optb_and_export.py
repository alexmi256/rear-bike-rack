"""Verify, export, and set up apples-to-apples CalculiX 2.23 FEA studies for Smooth Zero-Bulge Option B
(Interlocking Dual-V-Key Stepped Half-Lap cut directly into the smooth ~13.7 mm arch leg, no bumper sleeve).
"""

import json
import re
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OPTB_DIR = Path(__file__).resolve().parent
FEA_DIR = OPTB_DIR / "FEA"
sys.path.insert(0, str(ROOT / "src"))

LINE_RE = re.compile(
    r"^\s+(.+?)\s{2,}([\d.]+)\s+mm\^2\s+at\s+\(([-\d.]+),\s*([-\d.]+),\s*([-\d.]+)\)\s+(\w+)"
)


def verify_and_export():
    from cad import model
    from cad.build123d import closest_points, is_sound, leaves, overlap_volume, posed
    from carbon_arch_asa_optb import carbon_arch_asa_optb_upper, carbon_arch_asa_optb_upper_no_mounts
    from carbon_arch_asa_optb_feet import (
        carbon_arch_asa_optb_foot_left,
        carbon_arch_asa_optb_foot_left_tall_p20,
        carbon_arch_asa_optb_foot_right,
        carbon_arch_asa_optb_foot_right_tall_p20,
    )
    from carbon_arch_tpu_bumper_optb import carbon_arch_tpu_bumper_optb
    from carbon_rack_assembly_asa_optb import (
        carbon_rack_assembly_asa_optb,
        carbon_rack_assembly_asa_optb_no_mounts,
        optb_asa_structural_frame,
    )

    print("=== 1. Verifying All 7 Smooth Option B Printable Parts (ASA & 95A TPU) ===")
    up_doc = carbon_arch_asa_optb_upper()
    up_nm_doc = carbon_arch_asa_optb_upper_no_mounts()
    fl_doc = carbon_arch_asa_optb_foot_left()
    fr_doc = carbon_arch_asa_optb_foot_right()
    fl_t_doc = carbon_arch_asa_optb_foot_left_tall_p20()
    fr_t_doc = carbon_arch_asa_optb_foot_right_tall_p20()
    tpu_doc = carbon_arch_tpu_bumper_optb()

    for name, s in [
        ("optb_upper_arch (ASA)", up_doc.shape.solids()[0]),
        ("optb_upper_no_mounts (ASA)", up_nm_doc.shape.solids()[0]),
        ("optb_foot_left (ASA)", fl_doc.shape.solids()[0]),
        ("optb_foot_right (ASA)", fr_doc.shape.solids()[0]),
        ("optb_foot_left_tall_p20", fl_t_doc.shape.solids()[0]),
        ("optb_foot_right_tall_p20", fr_t_doc.shape.solids()[0]),
        ("tpu_bumper_optb (95A TPU)", tpu_doc.shape.solids()[0]),
    ]:
        bb = s.bounding_box()
        print(f"  {name:28s}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} mm | vol={s.volume:.0f} mm^3")
        assert s.is_valid and is_sound(s), f"{name} invalid"
        assert bb.size.X < 350.0 and bb.size.Y < 366.0, f"{name} exceeds 354x370 bed"

    print("\n=== 2. Verifying Both Smooth Option B 6-Piece Assemblies (With & Without Pannier Mounts) ===")
    assy_doc = carbon_rack_assembly_asa_optb()
    assy_nm_doc = carbon_rack_assembly_asa_optb_no_mounts()

    def find_part(tree, lbl):
        return [p for p in leaves(tree) if p.label == lbl][0].solids()[0]

    for assy_lbl, doc_a in [("with_mounts", assy_doc), ("no_mounts", assy_nm_doc)]:
        for pose_name in ("level", "seat_low", "seat_high"):
            tree = posed(doc_a, pose_name)
            p_up = find_part(tree, "optb_upper_arch")
            p_fl = find_part(tree, "optb_foot_left")
            p_fr = find_part(tree, "optb_foot_right")
            p_tl = find_part(tree, "tpu_bumper_optb_left")
            p_tr = find_part(tree, "tpu_bumper_optb_right")
            p_st = find_part(tree, "carbon_top_stay_asa_strong")

            ov_l = overlap_volume(p_up, p_fl)
            ov_r = overlap_volume(p_up, p_fr)
            ov_tl = overlap_volume(p_tl, p_up) + overlap_volume(p_tl, p_fl)
            ov_tr = overlap_volume(p_tr, p_up) + overlap_volume(p_tr, p_fr)
            ov_st = overlap_volume(p_up, p_st)
            gap_l = closest_points(p_up, p_fl).distance
            gap_r = closest_points(p_up, p_fr).distance
            gap_tl = min(closest_points(p_tl, p_up).distance, closest_points(p_tl, p_fl).distance)
            gap_tr = min(closest_points(p_tr, p_up).distance, closest_points(p_tr, p_fr).distance)
            print(
                f"  [{assy_lbl:11s}] pose={pose_name:9s}: overlap(L,R,TPU_L,TPU_R,Stay)="
                f"({ov_l:.5f}, {ov_r:.5f}, {ov_tl:.5f}, {ov_tr:.5f}, {ov_st:.5f}) mm^3 | "
                f"shoulder=({gap_l:.4f}, {gap_r:.4f}) tpu_gap=({gap_tl:.3f}, {gap_tr:.3f}) mm"
            )
            assert max(ov_l, ov_r, ov_tl, ov_tr, ov_st) < 0.01, f"Overlap detected in {assy_lbl}/{pose_name}!"
            assert max(gap_l, gap_r) < 0.02, "Shoulder gap > 0.02 mm!"

    print("\n=== 3. Exporting All 9 Smooth Option B Deliverables ===")
    FEA_DIR.mkdir(parents=True, exist_ok=True)
    for name, doc in [
        ("carbon_arch_asa_optb_upper", up_doc),
        ("carbon_arch_asa_optb_upper_no_mounts", up_nm_doc),
        ("carbon_arch_asa_optb_foot_left", fl_doc),
        ("carbon_arch_asa_optb_foot_right", fr_doc),
        ("carbon_arch_asa_optb_foot_left_tall_p20", fl_t_doc),
        ("carbon_arch_asa_optb_foot_right_tall_p20", fr_t_doc),
        ("carbon_arch_tpu_bumper_optb", tpu_doc),
        ("carbon_rack_assembly_asa_optb", assy_doc),
        ("carbon_rack_assembly_asa_optb_no_mounts", assy_nm_doc),
    ]:
        model.export(doc, OPTB_DIR / f"STEP/{name}.step", OPTB_DIR / f"GLB/{name}.glb")
        model.export(doc, OPTB_DIR / f"STL/{name}.stl", OPTB_DIR / f"3MF/{name}.3mf", tolerance=0.02, angle=5)

    print("ALL SMOOTH OPTION B CHECKS & EXPORTS PASSED!")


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


def near_all(faces, tc, stype, radius=22.0, min_area=80.0):
    tc = np.array(tc, dtype=float)
    cands = [
        f["ref"]
        for f in faces
        if f["stype"] == stype and f["area"] >= min_area and np.linalg.norm(f["center"] - tc) <= radius
    ]
    assert cands, f"No {stype} faces near {tc}"
    return cands


def write_parts():
    fl_s = parse_faces(FEA_DIR / "_b_part_fl.txt")
    fl_cyls = [f for f in fl_s if f["stype"] == "cylinder"]
    z_all = [f["center"][2] for f in fl_s]
    z_mid = 0.5 * (min(z_all) + max(z_all))
    drop_holes = [c["ref"] for c in fl_cyls if c["area"] > 80.0 and c["center"][0] < -65.0 and abs(c["center"][2] - z_mid) < 5.0]
    joint_bores = [c["ref"] for c in fl_cyls if c["center"][0] > 45.0 and 15.0 < c["area"] < 120.0 and abs(c["center"][2] - z_mid) < 4.5]
    lap_planes = [
        f["ref"]
        for f in fl_s
        if f["stype"] == "plane" and f["center"][0] > 48.0 and f["area"] > 50.0 and f["center"][1] > -6.0
    ]
    assert drop_holes and joint_bores and lap_planes, (len(drop_holes), len(joint_bores), len(lap_planes))

    (FEA_DIR / "optb_foot_lap_sway").mkdir(exist_ok=True)
    (FEA_DIR / "optb_foot_lap_sway" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": drop_holes, "type": "fixed"}],
        "loads": [
            {"faces": lap_planes + joint_bores, "type": "force", "vector_N": [-115.0, 31.0, 25.0]},
            {"type": "gravity", "vector_g": [-0.95, 0.0, -0.30]},
        ],
        "mesh": {"size_mm": 6.5},
        "margin": 2.0,
    }, indent=2))

    up_s = parse_faces(FEA_DIR / "_b_part_up.txt")
    up_cyls = [f for f in up_s if f["stype"] == "cylinder"]
    lap_bores = [c["ref"] for c in up_cyls if c["center"][0] < -226.0 and abs(c["center"][2] - 40.0) < 4.5 and c["area"] > 30.0]
    top_ins = [c["ref"] for c in up_cyls if abs(c["center"][0]) < 3.0 and 25.0 < abs(c["center"][1]) < 37.0 and c["area"] > 55.0]
    top_shld = [f["ref"] for f in up_s if f["stype"] == "plane" and abs(f["center"][0]) < 3.0 and abs(abs(f["center"][1]) - 37.0) < 1.0]
    pan_stubs = [c["ref"] for c in up_cyls if abs(c["center"][0] - (-61.0)) < 2.0 and c["area"] > 500.0]
    assert lap_bores and top_ins and pan_stubs, (len(lap_bores), len(top_ins), len(pan_stubs))

    (FEA_DIR / "optb_upper_lap_20kg").mkdir(exist_ok=True)
    (FEA_DIR / "optb_upper_lap_20kg" / "study.json").write_text(json.dumps({
        "fixtures": [
            {"faces": lap_bores, "type": "fixed"},
            {"faces": top_ins + top_shld, "type": "roller"},
        ],
        "loads": [
            {"faces": pan_stubs, "type": "force", "vector_N": [-187.12, 0.0, -59.0]},
            {"type": "gravity", "vector_g": [-0.953717, 0.0, -0.300706]},
        ],
        "mesh": {"size_mm": 10.5},
        "margin": 2.0,
    }, indent=2))
    print(f"Wrote Smooth Option B part studies: drop_holes={len(drop_holes)}, joint_bores={len(joint_bores)}, lap_planes={len(lap_planes)}, lap_bores={len(lap_bores)}")


def write_assy():
    up_a = parse_faces(FEA_DIR / "_b_assy_up.txt")
    fl_a = parse_faces(FEA_DIR / "_b_assy_fl.txt")
    fr_a = parse_faces(FEA_DIR / "_b_assy_fr.txt")
    st_a = parse_faces(FEA_DIR / "_b_assy_st.txt")

    s_clevis = closest(st_a, (-351.0, 0.0, 399.0), "cylinder", 100.0)
    dz = s_clevis["center"][2] - 396.781
    s_deck = max([f for f in st_a if f["stype"] == "plane" and f["center"][2] > 400.0], key=lambda f: f["area"])
    m_drop_l = near_all(fl_a, (-122.27, 98.70, 9.0 + dz), "cylinder", radius=22.0, min_area=80.0)
    m_drop_r = near_all(fr_a, (-122.27, -98.70, 9.0 + dz), "cylinder", radius=22.0, min_area=80.0)

    m_pan_lr = closest(up_a, (12.41, 55.50, 328.91 + dz), "cylinder", 500.0)
    m_pan_lf = closest(up_a, (-49.10, 55.50, 348.30 + dz), "cylinder", 500.0)
    m_pan_rr = closest(up_a, (12.41, -55.50, 328.91 + dz), "cylinder", 500.0)
    m_pan_rf = closest(up_a, (-49.10, -55.50, 348.30 + dz), "cylinder", 500.0)

    fix_assy = [{"faces": [s_clevis["ref"]] + m_drop_r + m_drop_l, "type": "fixed"}]
    pan_all = [m_pan_lr["ref"], m_pan_lf["ref"], m_pan_rr["ref"], m_pan_rf["ref"]]

    for folder, loads in [
        (
            "optb_vertical_20kg",
            [
                {"faces": pan_all, "type": "force", "vector_N": [0.0, 0.0, -196.2]},
                {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
            ],
        ),
        (
            "optb_asymmetric_sway",
            [
                {"faces": [m_pan_lr["ref"], m_pan_lf["ref"]], "type": "force", "vector_N": [-49.05, 29.43, -98.1]},
                {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
                {"type": "acceleration", "vector_g": [0.5, -0.3, 0.0]},
            ],
        ),
        (
            "optb_combined_25kg",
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
    print(f"Wrote 3 Smooth Option B assembly studies: m_drop_l={len(m_drop_l)}, m_drop_r={len(m_drop_r)}")


def summarize():
    for label, dpath in [
        ("OptA vertical_20kg", ROOT / "FEA/modular_vertical_20kg/result.json"),
        ("OptB vertical_20kg", FEA_DIR / "optb_vertical_20kg/result.json"),
        ("OptA asymmetric_sway", ROOT / "FEA/modular_asymmetric_sway/result.json"),
        ("OptB asymmetric_sway", FEA_DIR / "optb_asymmetric_sway/result.json"),
        ("OptA combined_25kg", ROOT / "FEA/modular_combined_25kg/result.json"),
        ("OptB combined_25kg", FEA_DIR / "optb_combined_25kg/result.json"),
        ("OptA foot_socket_sway", ROOT / "FEA/modular_foot_socket_sway/result.json"),
        ("OptB foot_lap_sway", FEA_DIR / "optb_foot_lap_sway/result.json"),
        ("OptA upper_tenon_20kg", ROOT / "FEA/modular_upper_tenon_20kg/result.json"),
        ("OptB upper_lap_20kg", FEA_DIR / "optb_upper_lap_20kg/result.json"),
    ]:
        if not dpath.exists():
            print(f"[{label:22s}] MISSING")
            continue
        m = json.loads(dpath.read_text()).get("measurements", {})
        print(
            f"{label:22s} | VM={m.get('max_von_mises_MPa'):6.2f} MPa (G={m.get('max_von_mises_gauss_MPa'):5.2f}) | "
            f"SF={m.get('safety_factor'):6.2f} | Disp={m.get('max_displacement_mm'):6.3f} mm | "
            f"Tets={m.get('mesh', {}).get('elements')} | Weak={m.get('weakest_part', '-')}"
        )


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "verify"
    if mode == "verify":
        verify_and_export()
    elif mode == "parts":
        write_parts()
    elif mode == "assy":
        write_assy()
    elif mode == "summary":
        summarize()
