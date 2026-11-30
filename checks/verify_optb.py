"""Comprehensive B-rep, Dual-V-Key lap & OEM-style tapered TPU slip-fit clearance, 354x370 mm
bed-fit, and swappable foot-offset verification for the active standard 6-Piece Smooth Modular ASA
+ Tapered `95A TPU` Bumper Rack (originally developed as Option B).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build123d as bd
from cad.build123d import closest_points, is_sound, leaves, overlap_volume, posed

from carbon_arch_asa_optb import (
    build_optb_upper_arch_in_frame,
    carbon_arch_asa_optb_upper,
    carbon_arch_asa_optb_upper_no_mounts,
)
from carbon_arch_asa_optb_feet import (
    build_optb_foot_in_frame,
    carbon_arch_asa_optb_foot_left,
    carbon_arch_asa_optb_foot_left_tall_p20,
    carbon_arch_asa_optb_foot_right,
    carbon_arch_asa_optb_foot_right_tall_p20,
)
from carbon_arch_tpu_bumper_optb import carbon_arch_tpu_bumper_optb
from carbon_rack_assembly_asa_optb import (
    carbon_rack_assembly_asa_optb,
    carbon_rack_assembly_asa_optb_no_mounts,
)
from carbon_top_stay_asa_strong import carbon_top_stay_asa_strong


def find_part(tree, label: str):
    matches = [p for p in leaves(tree) if p.label == label]
    assert len(matches) == 1, f"Expected 1 {label!r}, found {len(matches)}"
    return matches[0].solids()[0]


def main():
    print("=== 1. Verifying Active Standard Smooth Printable Parts (ASA & 95A TPU) ===")
    up_doc = carbon_arch_asa_optb_upper()
    up_nm_doc = carbon_arch_asa_optb_upper_no_mounts()
    fl_doc = carbon_arch_asa_optb_foot_left()
    fr_doc = carbon_arch_asa_optb_foot_right()
    fl_t_doc = carbon_arch_asa_optb_foot_left_tall_p20()
    fr_t_doc = carbon_arch_asa_optb_foot_right_tall_p20()
    tpu_doc = carbon_arch_tpu_bumper_optb()
    stay_doc = carbon_top_stay_asa_strong()

    for name, s, check_straight_bed in [
        ("optb_upper_arch (ASA)", up_doc.shape.solids()[0], True),
        ("optb_upper_no_mounts (ASA)", up_nm_doc.shape.solids()[0], True),
        ("optb_foot_left (ASA)", fl_doc.shape.solids()[0], True),
        ("optb_foot_right (ASA)", fr_doc.shape.solids()[0], True),
        ("optb_foot_left_tall_p20", fl_t_doc.shape.solids()[0], True),
        ("optb_foot_right_tall_p20", fr_t_doc.shape.solids()[0], True),
        ("tpu_bumper_optb (95A TPU)", tpu_doc.shape.solids()[0], True),
        ("top_stay_asa_strong (ASA)", stay_doc.shape.solids()[0], False),
    ]:
        bb = s.bounding_box()
        print(f"  {name:28s}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} mm | vol={s.volume:.0f} mm^3")
        assert s.is_valid, f"{name} failed BRepCheck is_valid"
        assert is_sound(s), f"{name} failed BOPAlgo is_sound"
        if check_straight_bed:
            assert bb.size.X < 350.0 and bb.size.Y < 366.0, f"{name} exceeds 354x370 mm bed: {bb.size}"

    print("\n=== 2. Verifying Both 6-Piece Assemblies (With & Without Pannier Mounts) ===")
    assy_doc = carbon_rack_assembly_asa_optb()
    assy_nm_doc = carbon_rack_assembly_asa_optb_no_mounts()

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

    print("\n=== 3. Verifying Swappable Foot Length Offsets (0 mm Std, +20 mm Tall) ===")
    up_frame = build_optb_upper_arch_in_frame()
    for offset in (0.0, 20.0):
        f_off = build_optb_foot_in_frame(sign_y=1.0, foot_length_offset_mm=offset)
        bb_f = f_off.bounding_box()
        assert f_off.is_valid and is_sound(f_off)
        ov = overlap_volume(up_frame, f_off)
        cp = closest_points(up_frame, f_off).distance
        drop_faces = [
            f for f in f_off.faces()
            if f.geom_type == bd.GeomType.PLANE
            and abs(f.normal_at().Y + 1.0) < 1e-3
            and f.center().X < (-360.0 - offset)
        ]
        assert len(drop_faces) >= 1, f"Expected inner dropout plane(s), got {len(drop_faces)}"
        y_in = sum(f.center().Y for f in drop_faces) / len(drop_faces)
        arch_len = 11.4 - (-406.6 - offset)
        print(
            f"  offset={offset:+5.1f} mm -> arch_len={arch_len:.1f} mm | "
            f"foot_len={bb_f.size.X:.1f} mm | Y_inner={y_in:.2f} mm (184.0 span) | overlap={ov:.4f} | gap={cp:.4f}"
        )
        assert abs(y_in - 92.0) < 0.02 and ov < 0.01 and cp < 0.02

    print("\nALL ACTIVE STANDARD SMOOTH MODULAR RACK CHECKS PASSED!")


if __name__ == "__main__":
    main()
