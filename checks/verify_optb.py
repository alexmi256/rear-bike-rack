"""Comprehensive B-rep, Yane-Okkake Chevron V-Saddle Scarf & OEM-zone TPU slip-fit clearance,
256x256 mm bed-fit, and swappable foot-offset verification for the active standard 6-Piece Smooth
Modular ASA + Tapered `95A TPU` Rub-Bumper Rack.
"""

import math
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
    carbon_arch_asa_optb_foot_left_tall_p40,
    carbon_arch_asa_optb_foot_left_tall_p60,
    carbon_arch_asa_optb_foot_left_tall_p80,
    carbon_arch_asa_optb_foot_right,
    carbon_arch_asa_optb_foot_right_tall_p20,
    carbon_arch_asa_optb_foot_right_tall_p40,
    carbon_arch_asa_optb_foot_right_tall_p60,
    carbon_arch_asa_optb_foot_right_tall_p80,
)
from carbon_arch_tpu_bumper_optb import carbon_arch_tpu_bumper_optb
from carbon_rack_assembly_asa_optb import (
    carbon_rack_assembly_asa_optb,
    carbon_rack_assembly_asa_optb_no_mounts,
    optb_asa_structural_frame,
)
import rack_spec as spec
from carbon_top_stay_asa_split import (
    SPLIT_BUNGEE_HOLE_LEN,
    SPLIT_BUNGEE_HOLE_W,
    SPLIT_STAY_SIZES,
    SPLIT_WAVE_N_FRONT,
    SPLIT_WAVE_N_REAR,
    _wave_valley_centers,
    build_split_top_stay_piece,
    carbon_top_stay_split_front,
    carbon_top_stay_split_front_p30,
    carbon_top_stay_split_front_p60,
    carbon_top_stay_split_front_p90,
    carbon_top_stay_split_rear,
    split_stay_layout,
)
from carbon_top_stay_asa_strong import carbon_top_stay_asa_strong


def find_part(tree, label: str):
    matches = [p for p in leaves(tree) if p.label == label]
    assert len(matches) == 1, f"Expected 1 {label!r}, found {len(matches)}"
    return matches[0].solids()[0]


def min_square_bed_diag(solid: bd.Solid) -> tuple[float, float]:
    """Return `(min_square_side_mm, best_angle_deg)` of the rotated 3D solid over 0..90 deg."""
    best = (1e9, 0.0)
    for deg in range(0, 91, 2):
        bb = (bd.Rot(0, 0, deg) * solid).bounding_box()
        side = max(bb.size.X, bb.size.Y)
        if side < best[0]:
            best = (side, float(deg))
    return best


def main():
    print("=== 1. Verifying Active Standard Smooth Printable Parts (ASA & 95A TPU) ===")
    up_doc = carbon_arch_asa_optb_upper()
    up_nm_doc = carbon_arch_asa_optb_upper_no_mounts()
    fl_doc = carbon_arch_asa_optb_foot_left()
    fr_doc = carbon_arch_asa_optb_foot_right()
    fl_20 = carbon_arch_asa_optb_foot_left_tall_p20()
    fr_20 = carbon_arch_asa_optb_foot_right_tall_p20()
    fl_40 = carbon_arch_asa_optb_foot_left_tall_p40()
    fr_40 = carbon_arch_asa_optb_foot_right_tall_p40()
    fl_60 = carbon_arch_asa_optb_foot_left_tall_p60()
    fr_60 = carbon_arch_asa_optb_foot_right_tall_p60()
    fl_80 = carbon_arch_asa_optb_foot_left_tall_p80()
    fr_80 = carbon_arch_asa_optb_foot_right_tall_p80()
    tpu_doc = carbon_arch_tpu_bumper_optb()
    stay_rear_doc = carbon_top_stay_split_rear()
    stay_f0_doc = carbon_top_stay_split_front()
    stay_f30_doc = carbon_top_stay_split_front_p30()
    stay_f60_doc = carbon_top_stay_split_front_p60()
    stay_f90_doc = carbon_top_stay_split_front_p90()
    stay_1pc_doc = carbon_top_stay_asa_strong()

    for name, s, bed_mode in [
        ("optb_upper_arch (ASA)", up_doc.shape.solids()[0], "256_straight"),
        ("optb_upper_no_mounts (ASA)", up_nm_doc.shape.solids()[0], "256_straight"),
        ("optb_foot_left (ASA)", fl_doc.shape.solids()[0], "256_straight"),
        ("optb_foot_right (ASA)", fr_doc.shape.solids()[0], "256_straight"),
        ("optb_foot_left_tall_p20", fl_20.shape.solids()[0], "256_diag"),
        ("optb_foot_right_tall_p20", fr_20.shape.solids()[0], "256_diag"),
        ("optb_foot_left_tall_p40", fl_40.shape.solids()[0], "256_diag"),
        ("optb_foot_right_tall_p40", fr_40.shape.solids()[0], "256_diag"),
        ("optb_foot_left_tall_p60", fl_60.shape.solids()[0], "256_diag"),
        ("optb_foot_right_tall_p60", fr_60.shape.solids()[0], "256_diag"),
        ("optb_foot_left_tall_p80", fl_80.shape.solids()[0], "256_diag"),
        ("optb_foot_right_tall_p80", fr_80.shape.solids()[0], "256_diag"),
        ("tpu_bumper_optb (95A TPU)", tpu_doc.shape.solids()[0], "256_straight"),
        ("top_stay_split_rear (ASA)", stay_rear_doc.shape.solids()[0], "256_straight"),
        ("top_stay_split_front (+0)", stay_f0_doc.shape.solids()[0], "256_straight"),
        ("top_stay_split_front (+30)", stay_f30_doc.shape.solids()[0], "256_straight"),
        ("top_stay_split_front (+60)", stay_f60_doc.shape.solids()[0], "256_straight"),
        ("top_stay_split_front (+90)", stay_f90_doc.shape.solids()[0], "256_diag"),
        ("top_stay_asa_strong (1-pc)", stay_1pc_doc.shape.solids()[0], "none"),
    ]:
        bb = s.bounding_box()
        diag_note = ""
        assert s.is_valid, f"{name} failed BRepCheck is_valid"
        assert is_sound(s), f"{name} failed BOPAlgo is_sound"
        if bed_mode == "256_straight":
            assert bb.size.X < 250.0 and bb.size.Y < 250.0, f"{name} exceeds 256x256 mm straight bed: {bb.size}"
        elif bed_mode == "256_diag":
            side, ang = min_square_bed_diag(s)
            diag_note = f" | diag={side:.1f} mm @ {ang:.0f} deg"
            assert side < 245.0, f"{name} exceeds 256x256 mm diagonal bed (with brim margin): {side:.1f} mm"
        print(f"  {name:28s}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} mm | vol={s.volume:.0f} mm^3{diag_note}")

    print("\n=== 2. Verifying Both 7-Piece Assemblies (With & Without Pannier Mounts) ===")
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
            gap_sp = closest_points(p_sr, p_sf).distance
            gap_tl = min(closest_points(p_tl, p_up).distance, closest_points(p_tl, p_fl).distance)
            gap_tr = min(closest_points(p_tr, p_up).distance, closest_points(p_tr, p_fr).distance)
            print(
                f"  [{assy_lbl:11s}] pose={pose_name:9s}: overlap(L,R,TPU_L,TPU_R,Stay,Splice)="
                f"({ov_l:.5f}, {ov_r:.5f}, {ov_tl:.5f}, {ov_tr:.5f}, {ov_st:.5f}, {ov_sp:.5f}) mm^3 | "
                f"scarf_gap=({gap_l:.4f}, {gap_r:.4f}) stay_gap={gap_sp:.4f} tpu_gap=({gap_tl:.3f}, {gap_tr:.3f}) mm"
            )
            assert max(ov_l, ov_r, ov_tl, ov_tr, ov_st, ov_sp) < 0.01, f"Overlap detected in {assy_lbl}/{pose_name}!"
            assert 0.08 < gap_l < 0.20 and 0.08 < gap_r < 0.20, f"Unexpected Chevron print gap: ({gap_l}, {gap_r})"
            assert 0.10 < gap_sp < 0.20, f"Unexpected split-stay print gap: {gap_sp}"

    print("\n=== 3. Verifying 5-Piece Clamped FEA Structural Frame (0.0 mm Seated Joints) ===")
    fea_doc = optb_asa_structural_frame()
    fea_tree = posed(fea_doc, "level")
    f_up = find_part(fea_tree, "optb_upper_arch")
    f_fl = find_part(fea_tree, "optb_foot_left")
    f_fr = find_part(fea_tree, "optb_foot_right")
    f_sr = find_part(fea_tree, "top_stay_split_rear")
    f_sf = find_part(fea_tree, "top_stay_split_front")
    ov_fl = overlap_volume(f_up, f_fl)
    ov_fr = overlap_volume(f_up, f_fr)
    ov_fst = overlap_volume(f_up, f_sr) + overlap_volume(f_up, f_sf)
    ov_fsp = overlap_volume(f_sr, f_sf)
    g_fl = closest_points(f_up, f_fl).distance
    g_fr = closest_points(f_up, f_fr).distance
    g_fsp = closest_points(f_sr, f_sf).distance
    print(
        f"  [fea_clamped] overlap(L,R,Stay,Splice)=({ov_fl:.5f}, {ov_fr:.5f}, {ov_fst:.5f}, {ov_fsp:.5f}) mm^3 | "
        f"seated_gap(L,R,Stay)=({g_fl:.4f}, {g_fr:.4f}, {g_fsp:.4f}) mm"
    )
    assert max(ov_fl, ov_fr, ov_fst, ov_fsp) < 0.01, "Overlap detected in clamped FEA frame!"
    assert max(g_fl, g_fr, g_fsp) < 0.02, f"Clamped FEA seated gap > 0.02 mm: ({g_fl}, {g_fr}, {g_fsp})"

    print("\n=== 4. Verifying Split Top Stay Size Extensions (+0, +30, +60, +90 mm) ===")
    for ext in SPLIT_STAY_SIZES:
        sf_p = build_split_top_stay_piece("front", ext, 0.15)
        sr_p = build_split_top_stay_piece("rear", ext, 0.15)
        sf_0 = build_split_top_stay_piece("front", ext, 0.0)
        sr_0 = build_split_top_stay_piece("rear", ext, 0.0)
        assert sf_p.is_valid and is_sound(sf_p) and sr_p.is_valid and is_sound(sr_p)
        ov_p = overlap_volume(sf_p, sr_p)
        gap_p = closest_points(sf_p, sr_p).distance
        ov_0 = overlap_volume(sf_0, sr_0)
        gap_0 = closest_points(sf_0, sr_0).distance
        total_len = sr_p.bounding_box().max.X - sf_p.bounding_box().min.X
        expected_len = 372.5 + ext
        print(
            f"  ext=+{ext:4.1f} mm -> total_len={total_len:.2f} mm (exp {expected_len:.1f}) | "
            f"print_gap={gap_p:.4f} (ov={ov_p:.5f}) | seated_gap={gap_0:.4f} (ov={ov_0:.5f})"
        )
        assert abs(total_len - expected_len) < 0.1, f"Unexpected length {total_len} vs {expected_len}"
        assert ov_p < 0.01 and 0.10 < gap_p < 0.20, f"Bad print fit for +{ext}: ov={ov_p}, gap={gap_p}"
        assert ov_0 < 0.01 and gap_0 < 0.02, f"Bad seated fit for +{ext}: ov={ov_0}, gap={gap_0}"
        # Verify smooth 6 mm-deep wave valleys clear both Ø5.8 mm round & 10x5 mm oval hooks below Z = 16.0
        lay = split_stay_layout(ext)
        for piece_lbl, solid_p, x_r, n_val in [
            ("front", sf_p, lay["x_fr"], SPLIT_WAVE_N_FRONT),
            ("rear", sr_p, lay["x_rr"], SPLIT_WAVE_N_REAR),
        ]:
            for yc in _wave_valley_centers(n_val):
                hook = (
                    bd.Pos(x_r, yc, spec.STAY_HEIGHT - 3.0)
                    * bd.Rot(0.0, 90.0, 0.0)
                    * bd.Cylinder(2.9, 20.0)
                )
                assert overlap_volume(solid_p, hook) < 1e-6, f"Hook overlap on +{ext} {piece_lbl} Y={yc}"
                assert closest_points(solid_p, hook).distance >= 0.09, f"Hook clearance < 0.09 mm on +{ext} {piece_lbl} Y={yc}"
                pl = bd.Plane(origin=(x_r - 10.0, yc, spec.STAY_HEIGHT - 2.1), x_dir=(0.0, 1.0, 0.0), z_dir=(1.0, 0.0, 0.0))
                oval = bd.extrude(bd.make_face(pl * bd.Ellipse(4.9, 2.0)), amount=20.0)
                assert overlap_volume(solid_p, oval) < 1e-6, f"9.8x4.0 oval hook overlap on +{ext} {piece_lbl} Y={yc}"
        # Verify central splice pill hole clears Ø8 mm bungee cord & 20x3 mm strap vertically
        xc_hole = 0.5 * (lay["x_a"] + lay["x_b"])
        cord = bd.Pos(xc_hole, 0.0, spec.STAY_HEIGHT / 2.0) * bd.Cylinder(4.0, 30.0)
        strap = bd.Pos(xc_hole, 0.0, spec.STAY_HEIGHT / 2.0) * bd.Box(20.0, 3.0, 30.0)
        assert overlap_volume(sr_p, cord) < 1e-6, f"Ø8 mm bungee cord overlap in splice hole (+{ext})"
        assert overlap_volume(sr_p, strap) < 1e-6, f"20x3 mm strap overlap in splice hole (+{ext})"
        assert closest_points(sr_p, cord).distance >= 1.9, f"Ø8 mm cord clearance < 1.9 mm (+{ext})"

    print("\n=== 5. Verifying Swappable Foot Length Offsets (0, +20, +40, +60, +80 mm) ===")
    up_frame = build_optb_upper_arch_in_frame(chevron_clearance_mm=0.0)
    for offset in (0.0, 20.0, 40.0, 60.0, 80.0):
        f_off = build_optb_foot_in_frame(sign_y=1.0, foot_length_offset_mm=offset, chevron_clearance_mm=0.0)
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
            f"foot_len={bb_f.size.X:.1f} mm | Y_inner={y_in:.2f} mm (184.0 span) | overlap={ov:.4f} | seated_gap={cp:.4f}"
        )
        assert abs(y_in - 92.0) < 0.02 and ov < 0.01 and cp < 0.02

    print("\nALL ACTIVE STANDARD CHEVRON V-SADDLE SCARF RACK CHECKS PASSED!")


if __name__ == "__main__":
    main()
