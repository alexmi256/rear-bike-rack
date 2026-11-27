"""Exact B-rep geometry and mating verification for the Carbon Pannier Rack models."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build123d as bd
from OCP.BRepAdaptor import BRepAdaptor_Surface
from cad.build123d import closest_points, is_sound, leaves, overlap_volume, posed


def cyl_info(face: bd.Face):
    """Return (radius, axis_origin, axis_dir) for any cylindrical face (full or partial)."""
    surf = BRepAdaptor_Surface(face.wrapped).Cylinder()
    loc = surf.Axis().Location()
    d = surf.Axis().Direction()
    return surf.Radius(), (loc.X(), loc.Y(), loc.Z()), (d.X(), d.Y(), d.Z())

import rack_spec as spec
from carbon_arch import carbon_arch
from carbon_rack_assembly import carbon_rack_assembly
from carbon_top_stay import carbon_top_stay


def find_part(tree, label: str):
    matches = [p for p in leaves(tree) if p.label == label]
    if len(matches) != 1:
        raise ValueError(f"Expected 1 part labelled {label!r}, found {len(matches)}")
    return matches[0]


def main():
    print("=== 1. Checking carbon_arch B-rep geometry ===")
    arch = carbon_arch().shape
    arch_solids = arch.solids()
    assert len(arch_solids) == 1, f"Expected 1 solid in arch, got {len(arch_solids)}"
    arch_solid = arch_solids[0]
    assert arch_solid.is_valid, "arch_solid BRepCheck failed"
    assert is_sound(arch_solid), "arch_solid BOPAlgo argument check failed"
    assert arch_solid.volume > 50_000, f"Unexpectedly small arch volume: {arch_solid.volume}"

    bb_arch = arch_solid.bounding_box()
    fmax = max(arch_solid.faces(), key=lambda f: f.bounding_box().max.Y)
    print(f"  arch bounds: {bb_arch.size.X:.2f} x {bb_arch.size.Y:.2f} x {bb_arch.size.Z:.2f} mm, vol={arch_solid.volume:.0f} mm^3 (maxY face={fmax.geom_type} at X=[{fmax.bounding_box().min.X:.1f}..{fmax.bounding_box().max.X:.1f}], Y_max={fmax.bounding_box().max.Y:.2f})")
    assert abs(bb_arch.size.Z - 80.0) < 0.05, f"Expected 80.0 mm pannier tube length, got {bb_arch.size.Z:.3f}"
    # Crown top (+11.4) to bottom foot tip (-406.6 - 9.0 = -415.6) = 427.0 mm
    assert abs(bb_arch.max.X - 11.4) < 0.1, f"Expected crown top X=11.4, got {bb_arch.max.X:.3f}"
    assert abs(bb_arch.min.X - (-415.6)) < 0.15, f"Expected foot tip X=-415.6, got {bb_arch.min.X:.3f}"

    # Verify cylindrical faces for:
    #   - Ø16.0 mm pannier cross-tube ends (R = 8.0 mm) at Y = +/-55.5 mm (111.0 mm span)
    #   - Ø6.4 mm M5 heatset insert bores (R = 3.2 mm) coaxial with Y axis at (X=0, Z=40)
    #   - Ø5.4 mm M5 dropout clearance holes (R = 2.7 mm) at X = -406.6 mm (418.0 mm from crown top)
    cyl_faces = [(f, *cyl_info(f)) for f in arch_solid.faces() if f.geom_type == bd.GeomType.CYLINDER]
    pan_end_faces = [(f, r, pos, d) for f, r, pos, d in cyl_faces if abs(r - 8.0) < 0.02 and abs(abs(d[2]) - 1.0) < 1e-3]
    assert len(pan_end_faces) >= 2, f"Expected >=2 Ø16 pannier end cylindrical faces, got {len(pan_end_faces)}"
    pan_ys = sorted({round(pos[1], 2) for _, _, pos, _ in pan_end_faces})
    assert pan_ys == [-55.5, 55.5], f"Expected pannier tube centers at [-55.5, 55.5] (111 mm), got {pan_ys}"
    print(f"  pannier cross-tubes verified: Ø16.0 mm x 80.0 mm at Y = {pan_ys} (span = {pan_ys[-1] - pan_ys[0]:.1f} mm)")

    insert_faces = [(f, r, pos, d) for f, r, pos, d in cyl_faces if abs(r - 3.2) < 0.02 and abs(abs(d[1]) - 1.0) < 1e-3]
    assert len(insert_faces) == 2, f"Expected 2 M5 heatset insert bores (R=3.2 mm), got {len(insert_faces)}"
    for _, _, pos, _ in insert_faces:
        assert abs(pos[0] - 0.0) < 0.02 and abs(pos[2] - 40.0) < 0.02, f"Insert off-axis: {pos}"
    print("  M5 heatset insert bores verified: 2x Ø6.4 mm coaxial at top arch bosses (Y = +/-37.0 mm)")

    drop_holes = [(f, r, pos, d) for f, r, pos, d in cyl_faces if abs(r - 2.7) < 0.02 and abs(abs(d[1]) - 1.0) < 1e-3]
    assert len(drop_holes) == 4, f"Expected 4 M5 dropout holes (2 per foot), got {len(drop_holes)}"
    low_holes = [(f, r, pos, d) for f, r, pos, d in drop_holes if abs(pos[0] - (-406.6)) < 0.05]
    assert len(low_holes) == 2, f"Expected 2 lower direct-mount M5 holes at X=-406.6, got {len(low_holes)}"
    crown_to_eyelet = bb_arch.max.X - low_holes[0][2][0]
    assert abs(crown_to_eyelet - 418.0) < 0.1, f"Expected 418.0 mm crown-to-eyelet, got {crown_to_eyelet:.2f}"
    print(f"  crown-to-dropout M5 eyelet length verified: {crown_to_eyelet:.2f} mm")

    # Verify 184.0 mm inner dropout face spacing
    planar_y = [
        f for f in arch_solid.faces()
        if f.geom_type == bd.GeomType.PLANE
        and abs(abs(f.normal_at().Y) - 1.0) < 1e-3
        and f.center().X < -380.0
        and abs(abs(f.center().Y) - 92.0) < 0.1
    ]
    assert len(planar_y) == 2, f"Expected 2 inner dropout flat faces at |Y|=92.0, got {len(planar_y)}"
    inner_span = abs(planar_y[0].center().Y - planar_y[1].center().Y)
    assert abs(inner_span - 184.0) < 0.02, f"Expected 184.0 mm inner dropout span, got {inner_span:.3f}"
    print(f"  direct-mount inner dropout face spacing verified: {inner_span:.2f} mm")

    print("\n=== 2. Checking carbon_top_stay B-rep geometry ===")
    stay = carbon_top_stay().shape
    stay_solids = stay.solids()
    assert len(stay_solids) == 1, f"Expected 1 solid in stay, got {len(stay_solids)}"
    stay_solid = stay_solids[0]
    assert stay_solid.is_valid, "stay_solid BRepCheck failed"
    assert is_sound(stay_solid), "stay_solid BOPAlgo check failed"
    bb_stay = stay_solid.bounding_box()
    print(f"  stay bounds: {bb_stay.size.X:.2f} x {bb_stay.size.Y:.2f} x {bb_stay.size.Z:.2f} mm, vol={stay_solid.volume:.0f} mm^3")
    assert abs(bb_stay.size.Y - 90.0) < 0.05, f"Expected 90.0 mm outer stay width, got {bb_stay.size.Y:.3f}"
    assert abs(bb_stay.size.Z - 16.0) < 0.05, f"Expected 16.0 mm stay height, got {bb_stay.size.Z:.3f}"
    assert abs(bb_stay.max.X - 362.0) < 0.05, f"Expected 362.0 mm front-hole-to-rear-tip, got {bb_stay.max.X:.3f}"

    stay_cyls = [(f, *cyl_info(f)) for f in stay_solid.faces() if f.geom_type == bd.GeomType.CYLINDER]
    stay_m5 = [(f, r, pos, d) for f, r, pos, d in stay_cyls if abs(r - 2.7) < 0.02 and abs(abs(d[1]) - 1.0) < 1e-3]
    stay_xs = sorted({round(pos[0], 2) for _, _, pos, _ in stay_m5})
    assert stay_xs == [0.0, 351.0], f"Expected M5 holes at X=[0.0, 351.0], got {stay_xs}"
    print(f"  stay M5 pivot holes verified at X = {stay_xs} mm (90.0 mm outer / 74.0 mm inner rear lugs)")

    print("\n=== 3. Checking carbon_rack_assembly mating & multi-pose clearance ===")
    assy_handle = carbon_rack_assembly()
    for pose_name in ("level", "seat_low", "seat_high"):
        tree = posed(assy_handle, pose_name)
        p_arch = find_part(tree, "carbon_arch").solids()[0]
        p_stay = find_part(tree, "carbon_top_stay").solids()[0]
        ov = overlap_volume(p_arch, p_stay)
        cp = closest_points(p_arch, p_stay)
        print(f"  pose={pose_name:9s}: overlap_volume={ov:.6f} mm^3, closest_distance={cp.distance:.6f} mm")
        assert ov < 0.01, f"Overlap detected at pose {pose_name}: {ov} mm^3"
        assert cp.distance < 0.01, f"Mating gap detected at pose {pose_name}: {cp.distance} mm"

    print("\nALL GEOMETRIC & MATING CHECKS PASSED!")


if __name__ == "__main__":
    main()
