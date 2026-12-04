"""Map exact face refs, write CalculiX 2.23 study JSONs, and summarize FEA results for the
active standard Smooth Yane-Okkake Chevron V-Saddle Scarf + Split Keyed-Bridle Top Stay ASA Rack (`FEA/optb_*`):
1. `FEA/optb_vertical_20kg` (5-part ASA structural assembly under 20 kg symmetric panniers)
2. `FEA/optb_asymmetric_sway` (5-part ASA structural assembly under 10 kg left bag + 0.3g sway + 0.5g braking)
3. `FEA/optb_combined_25kg` (5-part ASA structural assembly under 16 kg panniers + 9 kg top bag across split stay)
4. `FEA/optb_foot_lap_sway` (Isolated Left Foot testing Chevron V-keel scarf & 2x M5 bores)
5. `FEA/optb_upper_lap_20kg` (Isolated Upper Arch testing Chevron V-trough 4x M5 bores with zero saddle contact)
6. `FEA/optb_split_stay_9kg` (Isolated Default 351 mm 2-piece split stay under 9 kg top deck load)
7. `FEA/optb_split_stay_p90_9kg` (Isolated Longest +90 mm / 441 mm 2-piece split stay under 9 kg top deck load)
"""

import json
import re
import sys
from pathlib import Path
import numpy as np

FEA_DIR = Path(__file__).resolve().parent
ROOT = FEA_DIR.parent
ARCHIVED_OPTA_FEA_DIR = ROOT / "archive" / "v3_option_a_mortise_tenon" / "FEA"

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


def near_all(faces, tc, stype, radius=22.0, min_area=80.0, max_area=1e9):
    tc = np.array(tc, dtype=float)
    cands = [
        f["ref"]
        for f in faces
        if f["stype"] == stype and min_area <= f["area"] <= max_area and np.linalg.norm(f["center"] - tc) <= radius
    ]
    assert cands, f"No {stype} faces near {tc}"
    return cands


def write_parts():
    fl_s = parse_faces(FEA_DIR / "_b_part_fl.txt")
    fl_cyls = [f for f in fl_s if f["stype"] == "cylinder"]
    z_all = [f["center"][2] for f in fl_s]
    z_mid = 0.5 * (min(z_all) + max(z_all))
    drop_holes = [c["ref"] for c in fl_cyls if 200.0 < c["area"] < 250.0 and c["center"][0] < -65.0 and abs(c["center"][2] - z_mid) < 5.0]
    joint_bores = [c["ref"] for c in fl_cyls if c["center"][0] > 70.0 and c["area"] > 120.0]
    lap_planes = [
        f["ref"]
        for f in fl_s
        if f["stype"] == "plane" and f["center"][0] > 70.0 and f["area"] > 200.0
    ]
    assert len(drop_holes) == 2 and len(joint_bores) == 2 and len(lap_planes) == 2, (
        len(drop_holes), len(joint_bores), len(lap_planes)
    )

    (FEA_DIR / "optb_foot_lap_sway").mkdir(exist_ok=True)
    (FEA_DIR / "optb_foot_lap_sway" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": drop_holes, "type": "fixed"}],
        "loads": [
            {"faces": lap_planes + joint_bores, "type": "force", "vector_N": [-115.0, -31.0, -25.0]},
            {"type": "gravity", "vector_g": [-0.95, 0.0, 0.30]},
        ],
        "mesh": {"size_mm": 6.5},
        "margin": 2.0,
    }, indent=2))

    up_s = parse_faces(FEA_DIR / "_b_part_up.txt")
    up_cyls = [f for f in up_s if f["stype"] == "cylinder"]
    lap_bores = [c["ref"] for c in up_cyls if c["center"][0] < -180.0 and c["area"] > 100.0]
    top_ins = [c["ref"] for c in up_cyls if abs(c["center"][0]) < 3.0 and 25.0 < abs(c["center"][1]) < 37.0 and c["area"] > 200.0]
    top_shld = [f["ref"] for f in up_s if f["stype"] == "plane" and abs(f["center"][0]) < 3.0 and abs(abs(f["center"][1]) - 37.0) < 1.0]
    pan_stubs = [c["ref"] for c in up_cyls if abs(c["center"][0] - (-61.0)) < 2.0 and c["area"] > 500.0]
    assert len(lap_bores) == 4 and len(top_ins) == 2 and len(pan_stubs) == 4, (
        len(lap_bores), len(top_ins), len(pan_stubs)
    )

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
    print(f"Wrote Smooth standard part studies: drop_holes={len(drop_holes)}, joint_bores={len(joint_bores)}, lap_planes={len(lap_planes)}, lap_bores={len(lap_bores)}")


def write_stays():
    """Write isolated 2-piece split top stay studies (default 351 mm & worst-case +90 mm / 441 mm)."""
    for folder, f_txt, r_txt, span in [
        ("optb_split_stay_9kg", "_b_stay0_front.txt", "_b_stay0_rear.txt", 351.0),
        ("optb_split_stay_p90_9kg", "_b_stay90_front.txt", "_b_stay90_rear.txt", 441.0),
    ]:
        sf = parse_faces(FEA_DIR / f_txt)
        sr = parse_faces(FEA_DIR / r_txt)
        clevis = closest(sf, (0.0, 0.0, 8.0), "cylinder", 100.0)
        rear_l = closest(sr, (span, 41.0, 8.0), "cylinder", 40.0)
        rear_r = closest(sr, (span, -41.0, 8.0), "cylinder", 40.0)
        deck_f = max([f for f in sf if f["stype"] == "plane" and f["center"][2] > 15.5], key=lambda f: f["area"])
        deck_r = max([f for f in sr if f["stype"] == "plane" and f["center"][2] > 15.5], key=lambda f: f["area"])
        (FEA_DIR / folder).mkdir(exist_ok=True)
        (FEA_DIR / folder / "study.json").write_text(json.dumps({
            "fixtures": [
                {"faces": [clevis["ref"], rear_l["ref"], rear_r["ref"]], "type": "fixed"},
            ],
            "loads": [
                {"faces": [deck_f["ref"], deck_r["ref"]], "type": "force", "vector_N": [0.0, 0.0, -88.29]},
                {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
            ],
            "mesh": {"size_mm": 6.5},
            "margin": 2.0,
        }, indent=2))
        print(
            f"Wrote {folder}: clevis={clevis['center'].round(1)}, "
            f"rear_pivots=({rear_l['center'].round(1)}, {rear_r['center'].round(1)}), "
            f"deck_area=({deck_f['area']:.0f} + {deck_r['area']:.0f} mm^2)"
        )


def write_assy():
    up_a = parse_faces(FEA_DIR / "_b_assy_up.txt")
    fl_a = parse_faces(FEA_DIR / "_b_assy_fl.txt")
    fr_a = parse_faces(FEA_DIR / "_b_assy_fr.txt")
    sf_a = parse_faces(FEA_DIR / "_b_assy_sf.txt")
    sr_a = parse_faces(FEA_DIR / "_b_assy_sr.txt")

    s_clevis = closest(sf_a, (-351.0, 0.0, 399.0), "cylinder", 100.0)
    dz = s_clevis["center"][2] - 396.781
    s_deck_f = max([f for f in sf_a if f["stype"] == "plane" and f["center"][2] > 400.0], key=lambda f: f["area"])
    s_deck_r = max([f for f in sr_a if f["stype"] == "plane" and f["center"][2] > 400.0], key=lambda f: f["area"])
    m_drop_l = near_all(fl_a, (-120.0, 98.70, 18.0 + dz), "cylinder", radius=22.0, min_area=200.0, max_area=250.0)
    m_drop_r = near_all(fr_a, (-120.0, -98.70, 18.0 + dz), "cylinder", radius=22.0, min_area=200.0, max_area=250.0)
    assert len(m_drop_l) == 2 and len(m_drop_r) == 2, (len(m_drop_l), len(m_drop_r))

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
                {"faces": [s_deck_f["ref"], s_deck_r["ref"]], "type": "force", "vector_N": [0.0, 0.0, -88.29]},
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
    print(f"Wrote 3 Smooth 5-part assembly studies: m_drop_l={len(m_drop_l)}, m_drop_r={len(m_drop_r)}, stay_decks=({s_deck_f['area']:.0f}+{s_deck_r['area']:.0f} mm^2)")


def summarize():
    for label, dpath in [
        ("Std(B) vertical_20kg", FEA_DIR / "optb_vertical_20kg/result.json"),
        ("Arch(A) vertical_20kg", ARCHIVED_OPTA_FEA_DIR / "modular_vertical_20kg/result.json"),
        ("Std(B) asymmetric_sway", FEA_DIR / "optb_asymmetric_sway/result.json"),
        ("Arch(A) asymmetric_sway", ARCHIVED_OPTA_FEA_DIR / "modular_asymmetric_sway/result.json"),
        ("Std(B) combined_25kg", FEA_DIR / "optb_combined_25kg/result.json"),
        ("Arch(A) combined_25kg", ARCHIVED_OPTA_FEA_DIR / "modular_combined_25kg/result.json"),
        ("Std(B) foot_lap_sway", FEA_DIR / "optb_foot_lap_sway/result.json"),
        ("Arch(A) foot_sock_sway", ARCHIVED_OPTA_FEA_DIR / "modular_foot_socket_sway/result.json"),
        ("Std(B) upper_lap_20kg", FEA_DIR / "optb_upper_lap_20kg/result.json"),
        ("Arch(A) upper_ten_20kg", ARCHIVED_OPTA_FEA_DIR / "modular_upper_tenon_20kg/result.json"),
        ("Std(B) split_stay_9kg", FEA_DIR / "optb_split_stay_9kg/result.json"),
        ("Std(B) split_stay_p90", FEA_DIR / "optb_split_stay_p90_9kg/result.json"),
    ]:
        if not dpath.exists():
            print(f"[{label:24s}] MISSING")
            continue
        m = json.loads(dpath.read_text()).get("measurements", {})
        print(
            f"{label:24s} | VM={m.get('max_von_mises_MPa'):6.2f} MPa (G={m.get('max_von_mises_gauss_MPa'):5.2f}) | "
            f"SF={m.get('safety_factor'):6.2f} | Disp={m.get('max_displacement_mm'):6.3f} mm | "
            f"Tets={m.get('mesh', {}).get('elements')} | Weak={m.get('weakest_part', '-')}"
        )


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "summary"
    if mode == "parts":
        write_parts()
    elif mode == "stays":
        write_stays()
    elif mode == "assy":
        write_assy()
    elif mode == "summary":
        summarize()
    else:
        write_parts()
        write_stays()
        write_assy()
