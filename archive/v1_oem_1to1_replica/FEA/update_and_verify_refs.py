"""Automatically map FEA face refs by exact (area_mm2, center_mm) from `cad model solve` output."""

import json
import re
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


def find_face(faces, target_area, target_center, stype=None):
    tc = np.array(target_center, dtype=float)
    matches = []
    for f in faces:
        if stype and f["stype"] != stype:
            continue
        if abs(f["area"] - target_area) < 1.5 and np.linalg.norm(f["center"] - tc) < 0.5:
            matches.append(f["ref"])
    assert len(matches) == 1, f"Expected 1 match for area={target_area} at {target_center}, got {matches}"
    return matches[0]


def main():
    arch_faces = parse_faces(FEA_DIR / "arch_faces_v3.txt")
    assy_arch_faces = parse_faces(FEA_DIR / "assy_arch_faces_v3.txt")

    # 1. Single-part carbon_arch refs (part-frame: X=u, Y=lat, Z=0..80)
    a_drop_r = find_face(arch_faces, 127.23, (-406.60, -95.75, 40.00), "cylinder")
    a_drop_l = find_face(arch_faces, 127.23, (-406.60, 95.75, 40.00), "cylinder")
    a_ins_l = find_face(arch_faces, 168.89, (0.00, 32.20, 40.00), "cylinder")
    a_ins_r = find_face(arch_faces, 168.89, (0.00, -32.20, 40.00), "cylinder")
    a_shld_l = find_face(arch_faces, 108.57, (0.00, 37.00, 40.00), "plane")
    a_shld_r = find_face(arch_faces, 108.57, (0.00, -37.00, 40.00), "plane")
    a_pan_lr = find_face(arch_faces, 698.69, (-61.00, 55.50, 7.75), "cylinder")
    a_pan_lf = find_face(arch_faces, 698.69, (-61.00, 55.50, 72.25), "cylinder")
    a_pan_rr = find_face(arch_faces, 698.69, (-61.00, -55.50, 7.75), "cylinder")
    a_pan_rf = find_face(arch_faces, 698.69, (-61.00, -55.50, 72.25), "cylinder")

    (FEA_DIR / "arch_vertical_20kg" / "study.json").write_text(json.dumps({
        "fixtures": [
            {"faces": [a_drop_r, a_drop_l], "type": "fixed"},
            {"faces": [a_ins_l, a_ins_r, a_shld_l, a_shld_r], "type": "roller"},
        ],
        "loads": [
            {"faces": [a_pan_lr, a_pan_lf, a_pan_rr, a_pan_rf], "type": "force", "vector_N": [-187.12, 0.0, -59.0]},
            {"type": "gravity", "vector_g": [-0.953717, 0.0, -0.300706]},
        ],
        "margin": 2.0,
    }, indent=2))

    (FEA_DIR / "arch_sway_braking" / "study.json").write_text(json.dumps({
        "fixtures": [
            {"faces": [a_drop_r, a_drop_l], "type": "fixed"},
            {"faces": [a_ins_l, a_ins_r, a_shld_l, a_shld_r], "type": "roller"},
        ],
        "loads": [
            {"faces": [a_pan_lr, a_pan_lf], "type": "force", "vector_N": [-108.31, 29.43, 17.28]},
            {"type": "gravity", "vector_g": [-0.953717, 0.0, -0.300706]},
            {"type": "acceleration", "vector_g": [0.15035, -0.3, -0.47686]},
        ],
        "margin": 2.0,
    }, indent=2))

    # 2. Full-assembly refs (world bike-frame: +X rear, Y lat, +Z up)
    s_clevis = "carbon_top_stay/f:build_carbon_top_stay.stay_imciif5~206140ab7f04"
    s_deck = "carbon_top_stay/f:build_carbon_top_stay.stay_imciif4~bfea5ca6c92c"
    m_drop_r = find_face(assy_arch_faces, 127.23, (-122.27, -95.75, 9.00), "cylinder")
    m_drop_l = find_face(assy_arch_faces, 127.23, (-122.27, 95.75, 9.00), "cylinder")
    m_pan_lr = find_face(assy_arch_faces, 698.69, (12.41, 55.50, 328.91), "cylinder")
    m_pan_lf = find_face(assy_arch_faces, 698.69, (-49.10, 55.50, 348.30), "cylinder")
    m_pan_rr = find_face(assy_arch_faces, 698.69, (12.41, -55.50, 328.91), "cylinder")
    m_pan_rf = find_face(assy_arch_faces, 698.69, (-49.10, -55.50, 348.30), "cylinder")

    (FEA_DIR / "vertical_20kg" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": [s_clevis, m_drop_r, m_drop_l], "type": "fixed"}],
        "loads": [
            {"faces": [m_pan_lr, m_pan_lf, m_pan_rr, m_pan_rf], "type": "force", "vector_N": [0.0, 0.0, -196.2]},
            {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
        ],
        "margin": 2.0,
    }, indent=2))

    (FEA_DIR / "asymmetric_sway" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": [s_clevis, m_drop_r, m_drop_l], "type": "fixed"}],
        "loads": [
            {"faces": [m_pan_lr, m_pan_lf], "type": "force", "vector_N": [-49.05, 29.43, -98.1]},
            {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
            {"type": "acceleration", "vector_g": [0.5, -0.3, 0.0]},
        ],
        "margin": 2.0,
    }, indent=2))

    (FEA_DIR / "combined_25kg" / "study.json").write_text(json.dumps({
        "fixtures": [{"faces": [s_clevis, m_drop_r, m_drop_l], "type": "fixed"}],
        "loads": [
            {"faces": [m_pan_lr, m_pan_lf, m_pan_rr, m_pan_rf], "type": "force", "vector_N": [0.0, 0.0, -156.96]},
            {"faces": [s_deck], "type": "force", "vector_N": [0.0, 0.0, -88.29]},
            {"type": "gravity", "vector_g": [0.0, 0.0, -1.0]},
        ],
        "margin": 2.0,
    }, indent=2))

    print("Mapped all single-part and full-assembly FEA study face refs cleanly!")


if __name__ == "__main__":
    main()
