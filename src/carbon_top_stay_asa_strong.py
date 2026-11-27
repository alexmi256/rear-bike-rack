"""Reinforced ASA variant - Top Wishbone Stay piece (`carbon_top_stay_asa_strong`).

Incorporates all 3 wishbone-side structural upgrades over the 1:1 carbon-geometry replica while
keeping exact mounting compatibility (8.0 mm front seatpost tongue slot width, 351.0 mm pivot span,
74.0 mm inner / 90.0 mm outer rear pivot lugs, 0 mm^3 print support):
1. +2.0 mm inward-thickened wishbone blades (8.5 x 16.0 mm vs 6.5 x 16.0 mm -> 2.24x lateral I_min)
   plus a 10.0 x 16.0 mm mid-span A-truss crossbar bridge (X = 178..188 mm) with R8.0 mm corner
   fillets -> ~9x higher lateral Euler buckling resistance!
2. Reinforced front seatpost Y-crotch gusset: flare starts immediately behind the seatpost clamp at
   X = 13.5 mm and the inner Y-cutout starts at X = 52.0 mm (38.5 mm solid gusset vs 12.0 mm), plus
   longer front tip ligament (X = -9.5 mm).
3. Stronger rear pivot lugs: shallower 1.8 mm counterbore (6.2 mm clamped web vs 5.2 mm -> +42%
   lug bending strength) and +1.0 mm longer rear lug tip (X = 363.0 mm).

Check: cad model dfm "$ID"
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model

import rack_spec as spec

STRONG_STAY_SPAN = model.param("strong_stay_pivot_span", spec.STAY_PIVOT_SPAN, min=300.0, max=400.0, unit="mm")
STRONG_STAY_M5_DIA = model.param("strong_stay_m5_clearance_dia", 5.4, min=5.0, max=6.2, unit="mm")
STRONG_CBORE_DIA = model.param("strong_m5_cbore_dia", 9.4, min=8.5, max=9.9, unit="mm")


def _fillet_2d_vertices(face: bd.Face, specs: list[tuple[float, float, float]]) -> bd.Face:
    """Fillet 2D polygonal face vertices matched by exact (X, Y) coordinates."""
    out = face
    for bx, by, br in specs:
        v_match = min(out.vertices(), key=lambda v: (v.X - bx) ** 2 + (v.Y - by) ** 2)
        if (v_match.X - bx) ** 2 + (v_match.Y - by) ** 2 < 1.0:
            out = bd.fillet(v_match, radius=br)
    return out


def build_carbon_top_stay_asa_strong(
    stay_pivot_span: float = spec.STAY_PIVOT_SPAN,
    m5_clearance_dia: float = 5.4,
    cbore_dia: float = 9.4,
) -> bd.Part:
    """Build the Reinforced ASA Top Wishbone Stay lying flat on Z = [0, 16.0 mm]."""
    h = spec.STAY_HEIGHT                     # 16.0 mm
    t_tongue = spec.STAY_FRONT_TONGUE_THICK  # 8.0 mm (preserves seatpost clevis slot fit!)
    y_lug_in = spec.ARCH_BOSS_SPAN / 2.0     # 37.0 mm (74.0 mm inner span)
    y_lug_out = spec.STAY_OUTER_SPAN / 2.0   # 45.0 mm (90.0 mm outer span)

    x_front_tip = -9.5                       # +1.5 mm extra ligament ahead of Ø5.4 M5 hole
    x_rear_tip = stay_pivot_span + 12.0      # 363.0 mm (+1.0 mm extra rear lug margin)
    x_jog_start = stay_pivot_span - 40.0     # 311.0 mm
    x_lug_flat = stay_pivot_span - 14.0      # 337.0 mm

    # 1. Outer closed silhouette (flares earlier at X = 13.5 mm for a 38.5 mm solid Y-crotch gusset)
    outer_pts = [
        (x_front_tip, -t_tongue / 2.0),
        (x_front_tip, t_tongue / 2.0),
        (13.5, t_tongue / 2.0),
        (52.0, 26.5),
        (x_jog_start, 41.5),
        (x_lug_flat, y_lug_out),
        (x_rear_tip, y_lug_out),
        (x_rear_tip, y_lug_in),
        (x_lug_flat, y_lug_in),
        (x_jog_start, 33.0),
        # Rear inner window loop ends at mid-span crossbar (X = 188.0 mm)
        (188.0, 25.86),
        (188.0, -25.86),
        (x_jog_start, -33.0),
        (x_lug_flat, -y_lug_in),
        (x_rear_tip, -y_lug_in),
        (x_rear_tip, -y_lug_out),
        (x_lug_flat, -y_lug_out),
        (x_jog_start, -41.5),
        (52.0, -26.5),
        (13.5, -t_tongue / 2.0),
    ]
    outer_face = bd.make_face(bd.Polyline(outer_pts, close=True))
    outer_face = _fillet_2d_vertices(
        outer_face,
        [
            (13.5, 4.0, 18.0),
            (52.0, 26.5, 28.0),
            (x_jog_start, 41.5, 24.0),
            (x_lug_flat, y_lug_out, 20.0),
            (x_lug_flat, y_lug_in, 20.0),
            (x_jog_start, 33.0, 24.0),
            (188.0, 25.86, 8.0),
            (188.0, -25.86, 8.0),
            (x_jog_start, -33.0, 24.0),
            (x_lug_flat, -y_lug_in, 20.0),
            (x_lug_flat, -y_lug_out, 20.0),
            (x_jog_start, -41.5, 24.0),
            (52.0, -26.5, 28.0),
            (13.5, -4.0, 18.0),
        ],
    )

    # 2. Front interior A-truss window between reinforced Y-crotch (X = 52.0 mm) and crossbar (X = 178.0 mm)
    #    Leaves exact 8.5 mm wide wishbone blades on both sides and a 10.0 mm wide crossbar at X = 178..188!
    front_win_pts = [
        (52.0, -10.5),
        (52.0, 10.5),
        (68.0, 18.93),
        (178.0, 25.28),
        (178.0, -25.28),
        (68.0, -18.93),
    ]
    front_win_face = bd.make_face(bd.Polyline(front_win_pts, close=True))
    front_win_face = _fillet_2d_vertices(
        front_win_face,
        [
            (52.0, 10.5, 9.5),
            (68.0, 18.93, 22.0),
            (178.0, 25.28, 8.0),
            (178.0, -25.28, 8.0),
            (68.0, -18.93, 22.0),
            (52.0, -10.5, 9.5),
        ],
    )

    stay = bd.extrude(outer_face, amount=h) - bd.extrude(front_win_face, amount=h + 2.0).translate((0.0, 0.0, -1.0))

    # 3. Profile front tongue nose & rear lug ends in side view (XZ) using 47.7-deg self-supporting bevels
    dx_bevel = 3.4
    dz_bevel = 3.8
    pad = 0.6
    cutters = []
    for x_end, sign_x in ((x_front_tip, -1.0), (x_rear_tip, 1.0)):
        x_in = x_end - sign_x * dx_bevel
        x_out = x_end + sign_x * pad
        wedge_bot = bd.make_face(
            bd.Plane.XZ * bd.Polyline([(x_out, -pad), (x_out, dz_bevel), (x_in, -pad)], close=True)
        )
        wedge_top = bd.make_face(
            bd.Plane.XZ * bd.Polyline([(x_out, h + pad), (x_in, h + pad), (x_out, h - dz_bevel)], close=True)
        )
        cutters.append(bd.extrude(wedge_bot, amount=60.0, both=True))
        cutters.append(bd.extrude(wedge_top, amount=60.0, both=True))

    # 4. Front M5 seatpost clevis clearance hole at (X = 0, Z = h/2) along Y
    cutters.append(
        bd.Pos(0.0, 0.0, h / 2.0)
        * bd.Rot(90.0, 0.0, 0.0)
        * bd.Cylinder(radius=m5_clearance_dia / 2.0, height=t_tongue + 10.0)
    )

    # 5. Rear M5 clearance holes + shallower 1.8 mm counterbores (leaves 6.2 mm clamped lug web!)
    cb_r = cbore_dia / 2.0
    th_r = m5_clearance_dia / 2.0
    cb_depth = 1.8
    cone_dy = cb_r - th_r
    y_cb_floor = y_lug_out - cb_depth
    y_cone_end = y_cb_floor - cone_dy
    y_ext = y_lug_out + 1.0

    rear_cutter_pts = [
        (0.0, -y_ext),
        (cb_r, -y_ext),
        (cb_r, -y_cb_floor),
        (th_r, -y_cone_end),
        (th_r, y_cone_end),
        (cb_r, y_cb_floor),
        (cb_r, y_ext),
        (0.0, y_ext),
    ]
    rear_cutter_prof = bd.make_face(bd.Plane.XY * bd.Polyline(rear_cutter_pts, close=True))
    rear_cutter = bd.Pos(stay_pivot_span, 0.0, h / 2.0) * bd.revolve(rear_cutter_prof, bd.Axis.Y)
    cutters.append(rear_cutter)

    for tool in cutters:
        stay = stay - tool
    return stay


@model
def carbon_top_stay_asa_strong():
    """Reinforced ASA Top Wishbone Stay with A-truss crossbar, thicker blades & stronger Y-crotch."""
    body = build_carbon_top_stay_asa_strong(
        stay_pivot_span=STRONG_STAY_SPAN,
        m5_clearance_dia=STRONG_STAY_M5_DIA,
        cbore_dia=STRONG_CBORE_DIA,
    )
    assert len(body.solids()) == 1, f"Expected 1 solid, got {len(body.solids())}"
    bb = body.bounding_box()
    assert abs(bb.size.Y - spec.STAY_OUTER_SPAN) < 0.2, f"Expected 90 mm outer width, got {bb.size.Y:.2f}"
    assert abs(bb.size.Z - spec.STAY_HEIGHT) < 0.2, f"Expected 16 mm height, got {bb.size.Z:.2f}"

    body.label = "carbon_top_stay_asa_strong"
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#1E2A38"
    return body


if __name__ == "__main__":
    carbon_top_stay_asa_strong()
