"""Comprehensive B-rep, TPU snap-fit & tenon slip-fit clearance, 354x370 mm bed-size, and
multi-frame-offset verification for the 6-Piece Modular ASA + `95A TPU` Bumper Rack.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build123d as bd
from cad.build123d import closest_points, is_sound, leaves, overlap_volume, posed

from carbon_arch_asa_modular import (
    build_modular_upper_arch_in_frame,
    carbon_arch_asa_modular_upper,
    carbon_arch_asa_modular_upper_no_mounts,
)
from carbon_arch_asa_modular_feet import (
    build_modular_foot_pos_y_in_frame,
    carbon_arch_asa_modular_foot_left,
    carbon_arch_asa_modular_foot_right,
)
from carbon_arch_tpu_bumper import carbon_arch_tpu_bumper
from carbon_rack_assembly_asa_modular import (
    carbon_rack_assembly_asa_modular,
    carbon_rack_assembly_asa_modular_no_mounts,
)


def find_part(tree, label: str):
    matches = [p for p in leaves(tree) if p.label == label]
    assert len(matches) == 1, f"Expected 1 {label!r}, found {len(matches)}"
    return matches[0].solids()[0]


def main():
    print("=== 1. Verifying Printable ASA & 95A TPU Parts + 354x370 mm Bed Fit ===")
    up = carbon_arch_asa_modular_upper().shape.solids()[0]
    up_nm = carbon_arch_asa_modular_upper_no_mounts().shape.solids()[0]
    fl = carbon_arch_asa_modular_foot_left().shape.solids()[0]
    fr = carbon_arch_asa_modular_foot_right().shape.solids()[0]
    tpu = carbon_arch_tpu_bumper().shape.solids()[0]

    for name, s in [
        ("modular_upper_arch (ASA)", up),
        ("modular_upper_no_mounts (ASA)", up_nm),
        ("modular_foot_left (ASA)", fl),
        ("modular_foot_right (ASA)", fr),
        ("tpu_bumper_sleeve (95A TPU)", tpu),
    ]:
        bb = s.bounding_box()
        print(f"  {name:30s}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} mm | vol={s.volume:.0f} mm^3")
        assert s.is_valid, f"{name} failed BRepCheck is_valid"
        assert is_sound(s), f"{name} failed BOPAlgo is_sound"
        assert bb.size.X < 350.0 and bb.size.Y < 366.0, f"{name} exceeds 354x370 mm bed: {bb.size}"

    print("\n=== 2. Verifying 6-Piece Assembly Clearances (With & Without Pannier Mounts) ===")
    for assy_name, assy_fn, up_lbl in [
        ("with_mounts", carbon_rack_assembly_asa_modular, "modular_upper_arch"),
        ("no_mounts", carbon_rack_assembly_asa_modular_no_mounts, "modular_upper_arch_no_mounts"),
    ]:
        assy_h = assy_fn()
        for pose_name in ("level", "seat_low", "seat_high"):
            tree = posed(assy_h, pose_name)
            p_up = find_part(tree, up_lbl)
            p_fl = find_part(tree, "modular_foot_left")
            p_fr = find_part(tree, "modular_foot_right")
            p_tl = find_part(tree, "tpu_bumper_left")
            p_tr = find_part(tree, "tpu_bumper_right")
            p_st = find_part(tree, "carbon_top_stay_asa_strong")

            ov_up_fl = overlap_volume(p_up, p_fl)
            ov_up_fr = overlap_volume(p_up, p_fr)
            ov_tl = overlap_volume(p_tl, p_up) + overlap_volume(p_tl, p_fl)
            ov_tr = overlap_volume(p_tr, p_up) + overlap_volume(p_tr, p_fr)
            ov_st = overlap_volume(p_up, p_st)
            cp_sh_l = closest_points(p_up, p_fl).distance
            cp_sh_r = closest_points(p_up, p_fr).distance
            print(
                f"  [{assy_name:11s}] pose={pose_name:9s}: overlap(L,R,TPU_L,TPU_R,Stay)="
                f"({ov_up_fl:.5f}, {ov_up_fr:.5f}, {ov_tl:.5f}, {ov_tr:.5f}, {ov_st:.5f}) mm^3 | "
                f"shoulder_gap=({cp_sh_l:.5f}, {cp_sh_r:.5f}) mm"
            )
            assert max(ov_up_fl, ov_up_fr, ov_tl, ov_tr, ov_st) < 0.01, "Overlap detected!"
            assert max(cp_sh_l, cp_sh_r) < 0.02, "Shoulder not seated flush!"

    print("\n=== 3. Verifying Swappable Foot Length Offsets (-20 mm Short, 0 mm Std, +20 mm Tall) ===")
    up_frame = build_modular_upper_arch_in_frame()
    for offset in (-20.0, 0.0, 20.0):
        f_off = build_modular_foot_pos_y_in_frame(foot_length_offset_mm=offset)
        bb_f = f_off.bounding_box()
        assert f_off.is_valid
        ov = overlap_volume(up_frame, f_off)
        cp = closest_points(up_frame, f_off).distance
        drop_faces = [
            f for f in f_off.faces()
            if f.geom_type == bd.GeomType.PLANE
            and abs(f.normal_at().Y + 1.0) < 1e-3
            and f.center().X < (-360.0 - offset)
        ]
        assert len(drop_faces) in (1, 2), f"Expected 1-2 inner dropout plane halves, got {len(drop_faces)}"
        y_in = sum(f.center().Y for f in drop_faces) / len(drop_faces)
        arch_len = 11.4 - (-406.6 - offset)
        print(
            f"  offset={offset:+5.1f} mm -> arch_len={arch_len:.1f} mm | "
            f"foot_len={bb_f.size.X:.1f} mm | Y_inner={y_in:.2f} mm (184.0 span) | overlap={ov:.4f} | gap={cp:.4f}"
        )
        assert abs(y_in - 92.0) < 0.02 and ov < 0.01 and cp < 0.02

    print("\nALL 6-PIECE MODULAR ASA + UNIVERSAL 95A TPU CHECKS PASSED!")


if __name__ == "__main__":
    main()
