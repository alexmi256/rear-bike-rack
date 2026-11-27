"""Exact B-rep geometry and mating verification for both Carbon Pannier Rack variants:
1. Baseline 1:1 Carbon Replica (`carbon_arch`, `carbon_top_stay`, `carbon_rack_assembly`)
2. Reinforced ASA Variant (`carbon_arch_asa_strong`, `carbon_top_stay_asa_strong`, `carbon_rack_assembly_asa_strong`)
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build123d as bd
from OCP.BRepAdaptor import BRepAdaptor_Surface
from cad.build123d import closest_points, is_sound, leaves, overlap_volume, posed

from carbon_arch import carbon_arch
from carbon_arch_asa_strong import carbon_arch_asa_strong
from carbon_rack_assembly import carbon_rack_assembly
from carbon_rack_assembly_asa_strong import carbon_rack_assembly_asa_strong
from carbon_top_stay import carbon_top_stay
from carbon_top_stay_asa_strong import carbon_top_stay_asa_strong


def cyl_info(face: bd.Face):
    """Return (radius, axis_origin, axis_dir) for any cylindrical face (full or partial)."""
    surf = BRepAdaptor_Surface(face.wrapped).Cylinder()
    loc = surf.Axis().Location()
    d = surf.Axis().Direction()
    return surf.Radius(), (loc.X(), loc.Y(), loc.Z()), (d.X(), d.Y(), d.Z())


def find_part(tree, label: str):
    matches = [p for p in leaves(tree) if p.label == label]
    if len(matches) != 1:
        raise ValueError(f"Expected 1 part labelled {label!r}, found {len(matches)}")
    return matches[0]


def verify_variant(
    tag: str,
    arch_fn,
    stay_fn,
    assy_fn,
    arch_label: str,
    stay_label: str,
    expected_foot_tip_x: float,
    expected_stay_max_x: float,
):
    print(f"\n================ VERIFYING VARIANT: {tag} ================")
    arch = arch_fn().shape
    arch_solids = arch.solids()
    assert len(arch_solids) == 1, f"Expected 1 solid in {arch_label}, got {len(arch_solids)}"
    arch_solid = arch_solids[0]
    assert arch_solid.is_valid, f"{arch_label} BRepCheck failed"
    assert is_sound(arch_solid), f"{arch_label} BOPAlgo argument check failed"
    bb_arch = arch_solid.bounding_box()
    print(f"  {arch_label}: bounds {bb_arch.size.X:.2f} x {bb_arch.size.Y:.2f} x {bb_arch.size.Z:.2f} mm, vol={arch_solid.volume:.0f} mm^3")
    assert abs(bb_arch.size.Z - 80.0) < 0.05
    assert abs(bb_arch.max.X - 11.4) < 0.1
    assert abs(bb_arch.min.X - expected_foot_tip_x) < 0.15

    cyl_faces = [(f, *cyl_info(f)) for f in arch_solid.faces() if f.geom_type == bd.GeomType.CYLINDER]
    pan_end_faces = [(f, r, pos, d) for f, r, pos, d in cyl_faces if abs(r - 8.0) < 0.02 and abs(abs(d[2]) - 1.0) < 1e-3]
    assert len(pan_end_faces) >= 2
    pan_ys = sorted({round(pos[1], 2) for _, _, pos, _ in pan_end_faces})
    assert pan_ys == [-55.5, 55.5], f"Expected pannier centers [-55.5, 55.5], got {pan_ys}"

    insert_top_faces = [(f, r, pos, d) for f, r, pos, d in cyl_faces if abs(r - 3.2) < 0.02 and abs(abs(d[1]) - 1.0) < 1e-3]
    assert len(insert_top_faces) == 2
    insert_pan_faces = [(f, r, pos, d) for f, r, pos, d in cyl_faces if abs(r - 3.2) < 0.02 and abs(abs(d[2]) - 1.0) < 1e-3]
    assert len(insert_pan_faces) == 4

    drop_holes = [(f, r, pos, d) for f, r, pos, d in cyl_faces if abs(r - 2.7) < 0.02 and abs(abs(d[1]) - 1.0) < 1e-3]
    assert len(drop_holes) == 4
    low_holes = [(f, r, pos, d) for f, r, pos, d in drop_holes if abs(pos[0] - (-406.6)) < 0.05]
    assert len(low_holes) == 2
    assert abs((bb_arch.max.X - low_holes[0][2][0]) - 418.0) < 0.1

    planar_y = [
        f for f in arch_solid.faces()
        if f.geom_type == bd.GeomType.PLANE
        and abs(abs(f.normal_at().Y) - 1.0) < 1e-3
        and f.center().X < -380.0
        and abs(abs(f.center().Y) - 92.0) < 0.1
    ]
    assert len(planar_y) == 2, f"Expected 2 inner dropout flat faces at |Y|=92.0, got {len(planar_y)}"
    inner_span = abs(planar_y[0].center().Y - planar_y[1].center().Y)
    assert abs(inner_span - 184.0) < 0.02
    print(f"  {arch_label}: 184.0 mm inner dropout, 111.0 mm pannier span, 6x Ø6.4 M5 insert bores verified!")

    stay = stay_fn().shape
    stay_solids = stay.solids()
    assert len(stay_solids) == 1
    stay_solid = stay_solids[0]
    assert stay_solid.is_valid, f"{stay_label} BRepCheck failed"
    assert is_sound(stay_solid), f"{stay_label} BOPAlgo check failed"
    bb_stay = stay_solid.bounding_box()
    print(f"  {stay_label}: bounds {bb_stay.size.X:.2f} x {bb_stay.size.Y:.2f} x {bb_stay.size.Z:.2f} mm, vol={stay_solid.volume:.0f} mm^3")
    assert abs(bb_stay.size.Y - 90.0) < 0.05
    assert abs(bb_stay.size.Z - 16.0) < 0.05
    assert abs(bb_stay.max.X - expected_stay_max_x) < 0.05

    stay_cyls = [(f, *cyl_info(f)) for f in stay_solid.faces() if f.geom_type == bd.GeomType.CYLINDER]
    stay_m5 = [(f, r, pos, d) for f, r, pos, d in stay_cyls if abs(r - 2.7) < 0.02 and abs(abs(d[1]) - 1.0) < 1e-3]
    stay_xs = sorted({round(pos[0], 2) for _, _, pos, _ in stay_m5})
    assert stay_xs == [0.0, 351.0]

    assy_handle = assy_fn()
    for pose_name in ("level", "seat_low", "seat_high"):
        tree = posed(assy_handle, pose_name)
        p_arch = find_part(tree, arch_label).solids()[0]
        p_stay = find_part(tree, stay_label).solids()[0]
        ov = overlap_volume(p_arch, p_stay)
        cp = closest_points(p_arch, p_stay)
        print(f"  pose={pose_name:9s}: overlap_volume={ov:.6f} mm^3, closest_distance={cp.distance:.6f} mm")
        assert ov < 0.01, f"Overlap detected at pose {pose_name}: {ov} mm^3"
        assert cp.distance < 0.01, f"Mating gap detected at pose {pose_name}: {cp.distance} mm"


def main():
    verify_variant(
        "1:1 OEM Carbon Geometry",
        carbon_arch,
        carbon_top_stay,
        carbon_rack_assembly,
        "carbon_arch",
        "carbon_top_stay",
        expected_foot_tip_x=-415.6,
        expected_stay_max_x=362.0,
    )
    verify_variant(
        "Reinforced ASA Strong Variant",
        carbon_arch_asa_strong,
        carbon_top_stay_asa_strong,
        carbon_rack_assembly_asa_strong,
        "carbon_arch_asa_strong",
        "carbon_top_stay_asa_strong",
        expected_foot_tip_x=-417.6,
        expected_stay_max_x=363.0,
    )
    print("\nALL GEOMETRIC & MATING CHECKS PASSED ON BOTH VARIANTS!")


if __name__ == "__main__":
    main()
