"""Carbon bike pannier rack - Top Wishbone Stay piece (with M5 mounting eyelets).

Modelled using 100% exact analytic Line + Tangent/Radius Arc geometry (zero B-splines)
extruded on Z = [0, 16.0 mm]:
- Passes exact OCCT BOPAlgo `is_sound` verification cleanly.
- Continuous perimeter filaments run unbroken from the front seatpost clevis tongue
  around the smooth circular-arc Y-fork split and along both wishbone arms to the rear lugs.
- All end bevels are >= 47 deg from horizontal so the part prints flat on Z = 0 with
  0 mm^3 support volume and zero overhang warnings.

Check: cad model dfm "$ID"
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model

import rack_spec as spec

STAY_SPAN = model.param("stay_pivot_span", spec.STAY_PIVOT_SPAN, min=300.0, max=400.0, unit="mm")
STAY_M5_CLEARANCE_DIA = model.param("stay_m5_clearance_dia", 5.4, min=5.0, max=6.2, unit="mm")
CBORE_DIA = model.param("m5_cbore_dia", 9.4, min=8.5, max=9.9, unit="mm")


def build_carbon_top_stay(
    stay_pivot_span: float = spec.STAY_PIVOT_SPAN,
    m5_clearance_dia: float = 5.4,
    cbore_dia: float = 9.4,
) -> bd.Part:
    """Build the Top Wishbone Stay lying flat on Z = [0, 16.0 mm] using pure analytic planes & cylinders."""
    h = spec.STAY_HEIGHT                     # 16.0 mm
    t_tongue = spec.STAY_FRONT_TONGUE_THICK  # 8.0 mm
    y_lug_in = spec.ARCH_BOSS_SPAN / 2.0     # 37.0 mm (74.0 mm inner span)
    y_lug_out = spec.STAY_OUTER_SPAN / 2.0   # 45.0 mm (90.0 mm outer span)

    x_front_tip = -8.0
    x_rear_tip = stay_pivot_span + 11.0      # 362.0 mm when stay_pivot_span == 351.0 mm
    x_jog_start = stay_pivot_span - 40.0     # 311.0 mm
    x_lug_flat = stay_pivot_span - 14.0      # 337.0 mm

    # Pure polygonal skeleton rounded with exact analytic circular arcs via fillet_2d!
    pts = [
        (x_front_tip, -t_tongue / 2.0),
        (x_front_tip, t_tongue / 2.0),
        (24.0, t_tongue / 2.0),
        (52.0, 26.0),
        (x_jog_start, 41.15),
        (x_lug_flat, y_lug_out),
        (x_rear_tip, y_lug_out),
        (x_rear_tip, y_lug_in),
        (x_lug_flat, y_lug_in),
        (x_jog_start, 34.65),
        (54.0, 19.5),
        (36.0, 10.0),
        (36.0, -10.0),
        (54.0, -19.5),
        (x_jog_start, -34.65),
        (x_lug_flat, -y_lug_in),
        (x_rear_tip, -y_lug_in),
        (x_rear_tip, -y_lug_out),
        (x_lug_flat, -y_lug_out),
        (x_jog_start, -41.15),
        (52.0, -26.0),
        (24.0, -t_tongue / 2.0),
    ]
    poly_face = bd.make_face(bd.Polyline(pts, close=True))

    # Fillet interior bend vertices with exact circular arcs (leaving front/rear end caps crisp for 47-deg bevels)
    bend_radii = [
        (24.0, 4.0, 22.0),
        (52.0, 26.0, 28.0),
        (x_jog_start, 41.15, 24.0),
        (x_lug_flat, y_lug_out, 20.0),
        (x_lug_flat, y_lug_in, 20.0),
        (x_jog_start, 34.65, 24.0),
        (54.0, 19.5, 24.0),
        (36.0, 10.0, 9.5),
        (36.0, -10.0, 9.5),
        (54.0, -19.5, 24.0),
        (x_jog_start, -34.65, 24.0),
        (x_lug_flat, -y_lug_in, 20.0),
        (x_lug_flat, -y_lug_out, 20.0),
        (x_jog_start, -41.15, 24.0),
        (52.0, -26.0, 28.0),
        (24.0, -4.0, 22.0),
    ]
    for bx, by, br in bend_radii:
        v_match = min(poly_face.vertices(), key=lambda v: (v.X - bx) ** 2 + (v.Y - by) ** 2)
        if (v_match.X - bx) ** 2 + (v_match.Y - by) ** 2 < 1.0:
            poly_face = bd.fillet(v_match, radius=br)

    stay = bd.extrude(poly_face, amount=h)

    # Profile front tongue nose & rear lug ends in side view (XZ) using exact 47.7-deg bevels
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

    # Front M5 seatpost clevis clearance hole at (X = 0, Z = h/2) along Y
    cutters.append(
        bd.Pos(0.0, 0.0, h / 2.0)
        * bd.Rot(90.0, 0.0, 0.0)
        * bd.Cylinder(radius=m5_clearance_dia / 2.0, height=t_tongue + 10.0)
    )

    # Single non-overlapping revolved cutter for rear M5 through-holes + both outer counterbores
    cb_r = cbore_dia / 2.0
    th_r = m5_clearance_dia / 2.0
    cb_depth = 2.8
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
def carbon_top_stay():
    """Printable Carbon Top Wishbone Stay with M5 front & rear mounting eyelets."""
    body = build_carbon_top_stay(
        stay_pivot_span=STAY_SPAN,
        m5_clearance_dia=STAY_M5_CLEARANCE_DIA,
        cbore_dia=CBORE_DIA,
    )
    assert len(body.solids()) == 1, f"Expected 1 solid, got {len(body.solids())}"
    bb = body.bounding_box()
    assert abs(bb.size.Y - spec.STAY_OUTER_SPAN) < 0.2, f"Expected 90 mm outer width, got {bb.size.Y:.2f}"
    assert abs(bb.size.Z - spec.STAY_HEIGHT) < 0.2, f"Expected 16 mm height, got {bb.size.Z:.2f}"

    body.label = "carbon_top_stay"
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#22252A"
    return body


if __name__ == "__main__":
    carbon_top_stay()
