"""Comprehensive B-rep, flat bed-contact, through-bolt alignment, TPU slip-fit clearance,
256x256 mm bed-fit, multi-pose interference (`-10..+45 deg`), and swappable foot-offset
verification for the EZ Easy-to-Print Modular ASA + `95A TPU` Rack (`verify_ez.py`).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build123d as bd
from cad.build123d import closest_points, is_sound, leaves, overlap_volume, posed

from carbon_arch_asa_ez import (
    build_ez_upper_arch_in_frame,
    carbon_arch_asa_ez_upper,
)
from carbon_arch_asa_ez_feet import (
    build_ez_foot_in_frame,
    carbon_arch_asa_ez_foot_left,
    carbon_arch_asa_ez_foot_left_tall_p20,
    carbon_arch_asa_ez_foot_left_tall_p40,
    carbon_arch_asa_ez_foot_left_tall_p60,
    carbon_arch_asa_ez_foot_left_tall_p80,
    carbon_arch_asa_ez_foot_right,
    carbon_arch_asa_ez_foot_right_tall_p20,
    carbon_arch_asa_ez_foot_right_tall_p40,
    carbon_arch_asa_ez_foot_right_tall_p60,
    carbon_arch_asa_ez_foot_right_tall_p80,
)
from carbon_arch_tpu_bumper_ez import (
    carbon_arch_tpu_bumper_ez_left,
    carbon_arch_tpu_bumper_ez_right,
)
from carbon_rack_assembly_asa_ez import carbon_rack_assembly_asa_ez


def find_part(tree, label: str):
    matches = [p for p in leaves(tree) if p.label == label]
    assert len(matches) == 1, f"Expected 1 {label!r}, found {len(matches)}"
    return matches[0].solids()[0]


def min_square_bed_diag(solid: bd.Solid) -> tuple[float, float]:
    best = (1e9, 0.0)
    for deg in range(0, 91, 2):
        bb = (bd.Rot(0, 0, deg) * solid).bounding_box()
        side = max(bb.size.X, bb.size.Y)
        if side < best[0]:
            best = (side, float(deg))
    return best


def flat_bed_contact_area(solid: bd.Solid, z_tol: float = 0.05) -> float:
    """Total area (mm^2) of planar faces resting flat on `Z = min_Z` (facing -Z)."""
    z_min = solid.bounding_box().min.Z
    area = 0.0
    for f in solid.faces():
        if f.geom_type == bd.GeomType.PLANE:
            n = f.normal_at()
            if n.Z < -0.999 and abs(f.center().Z - z_min) < z_tol:
                area += f.area
    return area


def main():
    print("=== 1. Verifying EZ Easy-to-Print Printable Parts (ASA & 95A TPU) ===")
    up_doc = carbon_arch_asa_ez_upper()
    fl_doc = carbon_arch_asa_ez_foot_left()
    fr_doc = carbon_arch_asa_ez_foot_right()
    fl_20 = carbon_arch_asa_ez_foot_left_tall_p20()
    fr_20 = carbon_arch_asa_ez_foot_right_tall_p20()
    fl_40 = carbon_arch_asa_ez_foot_left_tall_p40()
    fr_40 = carbon_arch_asa_ez_foot_right_tall_p40()
    fl_60 = carbon_arch_asa_ez_foot_left_tall_p60()
    fr_60 = carbon_arch_asa_ez_foot_right_tall_p60()
    fl_80 = carbon_arch_asa_ez_foot_left_tall_p80()
    fr_80 = carbon_arch_asa_ez_foot_right_tall_p80()
    tpu_l_doc = carbon_arch_tpu_bumper_ez_left()
    tpu_r_doc = carbon_arch_tpu_bumper_ez_right()

    for name, s, bed_mode in [
        ("ez_upper_arch (ASA)", up_doc.shape.solids()[0], "256_straight"),
        ("ez_foot_left (ASA)", fl_doc.shape.solids()[0], "256_straight"),
        ("ez_foot_right (ASA)", fr_doc.shape.solids()[0], "256_straight"),
        ("ez_foot_left_tall_p20", fl_20.shape.solids()[0], "256_diag"),
        ("ez_foot_right_tall_p20", fr_20.shape.solids()[0], "256_diag"),
        ("ez_foot_left_tall_p40", fl_40.shape.solids()[0], "256_diag"),
        ("ez_foot_right_tall_p40", fr_40.shape.solids()[0], "256_diag"),
        ("ez_foot_left_tall_p60", fl_60.shape.solids()[0], "256_diag"),
        ("ez_foot_right_tall_p60", fr_60.shape.solids()[0], "256_diag"),
        ("ez_foot_left_tall_p80", fl_80.shape.solids()[0], "256_diag"),
        ("ez_foot_right_tall_p80", fr_80.shape.solids()[0], "256_diag"),
        ("tpu_bumper_ez_left (TPU)", tpu_l_doc.shape.solids()[0], "256_straight"),
        ("tpu_bumper_ez_right (TPU)", tpu_r_doc.shape.solids()[0], "256_straight"),
    ]:
        bb = s.bounding_box()
        diag_note = ""
        assert s.is_valid, f"{name} failed BRepCheck is_valid"
        assert is_sound(s), f"{name} failed BOPAlgo is_sound"
        if bed_mode == "256_straight":
            assert bb.size.X < 250.0 and bb.size.Y < 250.0, f"{name} exceeds 256x256 straight bed: {bb.size}"
        elif bed_mode == "256_diag":
            side, ang = min_square_bed_diag(s)
            diag_note = f" | diag={side:.1f} mm @ {ang:.0f} deg"
            assert side < 245.0, f"{name} exceeds 256x256 diagonal bed: {side:.1f} mm"
        bed_a = flat_bed_contact_area(s)
        print(
            f"  {name:26s}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} mm | "
            f"vol={s.volume:.0f} mm^3 | flat_bed={bed_a:.0f} mm^2{diag_note}"
        )

    up_bed_area = flat_bed_contact_area(up_doc.shape.solids()[0])
    assert up_bed_area > 4000.0, f"Expected massive flat bed contact on EZ upper arch (>4000 mm^2), got {up_bed_area:.1f}"
    fl_bed_area = flat_bed_contact_area(fl_doc.shape.solids()[0])
    assert fl_bed_area > 120.0, f"Expected flat pad bed contact on EZ standard foot (>120 mm^2), got {fl_bed_area:.1f}"

    print("\n=== 2. Verifying 7-Piece EZ Rack Assembly Across All 4 Articulation Poses ===")
    assy_doc = carbon_rack_assembly_asa_ez()
    for pose_name in ("level", "seat_low", "seat_high", "seat_max"):
        tree = posed(assy_doc, pose_name)
        p_up = find_part(tree, "ez_upper_arch")
        p_fl = find_part(tree, "ez_foot_left")
        p_fr = find_part(tree, "ez_foot_right")
        p_tl = find_part(tree, "tpu_bumper_ez_left")
        p_tr = find_part(tree, "tpu_bumper_ez_right")
        p_sr = find_part(tree, "top_stay_split_rear")
        p_sf = find_part(tree, "top_stay_split_front")

        ov_l = overlap_volume(p_up, p_fl)
        ov_r = overlap_volume(p_up, p_fr)
        ov_tl = overlap_volume(p_tl, p_up) + overlap_volume(p_tl, p_fl)
        ov_tr = overlap_volume(p_tr, p_up) + overlap_volume(p_tr, p_fr)
        ov_st = overlap_volume(p_up, p_sr) + overlap_volume(p_up, p_sf)
        ov_sp = overlap_volume(p_sr, p_sf)
        gap_l = closest_points(p_up, p_fl).distance
        gap_r = closest_points(p_up, p_fr).distance
        gap_tl = min(closest_points(p_tl, p_up).distance, closest_points(p_tl, p_fl).distance)
        gap_tr = min(closest_points(p_tr, p_up).distance, closest_points(p_tr, p_fr).distance)
        print(
            f"  pose={pose_name:9s}: overlap(L,R,TPU_L,TPU_R,Stay,Splice)="
            f"({ov_l:.5f}, {ov_r:.5f}, {ov_tl:.5f}, {ov_tr:.5f}, {ov_st:.5f}, {ov_sp:.5f}) mm^3 | "
            f"scarf_gap=({gap_l:.4f}, {gap_r:.4f}) tpu_gap=({gap_tl:.3f}, {gap_tr:.3f}) mm"
        )
        assert max(ov_l, ov_r, ov_tl, ov_tr, ov_st, ov_sp) < 0.01, f"Overlap detected in pose {pose_name}!"
        assert 0.08 < gap_l < 0.20 and 0.08 < gap_r < 0.20, f"Unexpected Chevron print gap: ({gap_l}, {gap_r})"
        assert gap_tl > 0.05 and gap_tr > 0.05, f"TPU clearance too tight: ({gap_tl}, {gap_tr})"

    print("\n=== 3. Verifying Swappable EZ Foot Length Offsets (0, +20, +40, +60, +80 mm) & Clamped Seating ===")
    up_frame = build_ez_upper_arch_in_frame(chevron_clearance_mm=0.0)
    for offset in (0.0, 20.0, 40.0, 60.0, 80.0):
        f_off = build_ez_foot_in_frame(sign_y=1.0, foot_length_offset_mm=offset, chevron_clearance_mm=0.0)
        bb_f = f_off.bounding_box()
        assert f_off.is_valid and is_sound(f_off)
        ov = overlap_volume(up_frame, f_off)
        cp = closest_points(up_frame, f_off).distance
        drop_faces = [
            f for f in f_off.faces()
            if f.geom_type == bd.GeomType.PLANE
            and abs(f.normal_at().Y + 1.0) < 1e-3
            and f.center().X < (-380.0 - 0.5 * offset)
        ]
        assert len(drop_faces) >= 1, f"Expected inner dropout plane(s), got {len(drop_faces)}"
        y_in = sum(f.center().Y for f in drop_faces) / len(drop_faces)
        arch_len = 11.4 - (-406.6 - offset)
        print(
            f"  offset={offset:+5.1f} mm -> arch_len={arch_len:.1f} mm | "
            f"foot_len={bb_f.size.X:.1f} mm | Y_inner={y_in:.2f} mm (184.0 span) | overlap={ov:.5f} | seated_gap={cp:.4f}"
        )
        assert abs(y_in - 92.0) < 0.02 and ov < 0.01 and cp < 0.02

    print("\nALL EZ EASY-TO-PRINT RACK CHECKS PASSED!")


if __name__ == "__main__":
    main()
