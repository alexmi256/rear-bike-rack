"""EZ Easy-to-Print — OEM-Style Tapered Slip-On `95A TPU` Rub-Bumper Sleeves
(`carbon_arch_tpu_bumper_ez.py`).

Exact-fit tapered slip-on `95A TPU` sleeves contoured specifically to the smooth hybrid-aero EZ
lower foot cross-section (rounded aero `+Z_arch` front, `R_bot = 0.25 * th` C1-tangent aero-arc +
`48.5 deg` bevel `-Z_arch` rear) in the OEM lower-leg rub zone (`u = -228.0 .. -288.0 mm`, `4.0 mm`
cleanly below the Chevron scarf):
- Slides smoothly up from the `13.4 x 22.6 mm` EZ dropout shoe and self-wedges snugly with uniform
  `0.20 mm` radial clearance, unbroken `2.8 mm` outer rub pad, and stealth-beveled `4.5 mm` rims.
- Handed Left (`carbon_arch_tpu_bumper_ez_left`) and Right (`carbon_arch_tpu_bumper_ez_right`)
  pairs (`det = +1` exact geometry), both printing standing vertically on `Z = 0` (wider top end
  down) with `0` supports and `0 mm^2` overhangs under `45 deg`.

Check: cad model dfm "$ID" --build-volume 256x256x256
"""

import math
import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo
from OCP.ShapeFix import ShapeFix_Shape

from carbon_arch_asa_ez import (
    EZ_BED_BEVEL_DEG,
    EZ_BOT_ARC_RATIO,
    ez_bottom_bevel_metrics,
    ez_z_bed,
)
from carbon_arch_asa_modular import MOD_DROPOUT_SPAN
from carbon_arch_asa_optb import _interp_smooth_th_ch
from carbon_arch_tpu_bumper import TPU_CLEARANCE
from carbon_arch_tpu_bumper_optb import (
    OPTB_TPU_LEN,
    get_optb_bumper_plane,
)


def _ez_spine_section_at_s(pl_bumper: bd.Plane, spine_edge: bd.Spline, pts_half: list, s_mm: float):
    """Return `(x_camber, th, z_front_pos, z_rear_neg)` of the EZ lower leg at `s_mm` along `pl_bumper`."""
    lo, hi = 0.5, 1.0
    for _ in range(42):
        mid = 0.5 * (lo + hi)
        p = spine_edge.position_at(mid)
        s_val = (p - pl_bumper.origin).dot(pl_bumper.z_dir)
        if s_val < s_mm:
            lo = mid
        else:
            hi = mid
    p = spine_edge.position_at(0.5 * (lo + hi))
    x_camber = (p - pl_bumper.origin).dot(pl_bumper.x_dir)
    th, ch = _interp_smooth_th_ch(pts_half, p.X)
    return x_camber, th, ch / 2.0, -ez_z_bed(p.X)


def _asym_bumper_face(
    z_mm: float,
    x_lo: float,
    x_hi: float,
    y_lo: float,
    y_hi: float,
    r_aero_side: float,
    r_flat_side: float,
    bevel_deg: float,
    flat_on_pos_y: bool,
) -> bd.Face:
    """Asymmetric 2D bumper section on `Z = z_mm` matching the hybrid C1 aero-arc + bevel EZ leg."""
    w_x = x_hi - x_lo
    r_a = min(r_aero_side, 0.45 * w_x)
    r_f = min(r_flat_side, 0.40 * w_x)
    k45 = 1.0 - math.sqrt(0.5)

    phi = math.radians(90.0 - bevel_deg)
    dx_t, dy_t, dx_bed = ez_bottom_bevel_metrics(r_f, bevel_deg)
    dx_m = r_f * (1.0 - math.cos(0.5 * phi))
    dy_m = r_f * (1.0 - math.sin(0.5 * phi))

    if flat_on_pos_y:
        # Aero arc on y_lo (-Y), hybrid C1 arc + bevel on y_hi (+Y)
        a_bl_0 = (x_lo + r_a, y_lo)
        a_bl_m = (x_lo + r_a * k45, y_lo + r_a * k45)
        a_bl_1 = (x_lo, y_lo + r_a)
        a_br_0 = (x_hi, y_lo + r_a)
        a_br_m = (x_hi - r_a * k45, y_lo + r_a * k45)
        a_br_1 = (x_hi - r_a, y_lo)

        f_r_0 = (x_hi, y_hi - r_f)
        f_r_m = (x_hi - dx_m, y_hi - dy_m)
        f_r_t = (x_hi - dx_t, y_hi - dy_t)
        f_r_b = (x_hi - dx_bed, y_hi)

        f_l_b = (x_lo + dx_bed, y_hi)
        f_l_t = (x_lo + dx_t, y_hi - dy_t)
        f_l_m = (x_lo + dx_m, y_hi - dy_m)
        f_l_0 = (x_lo, y_hi - r_f)

        edges = [
            bd.Edge.make_line(a_bl_0, a_br_1),
            bd.ThreePointArc(a_br_1, a_br_m, a_br_0),
            bd.Edge.make_line(a_br_0, f_r_0),
            bd.ThreePointArc(f_r_0, f_r_m, f_r_t),
            bd.Edge.make_line(f_r_t, f_r_b),
            bd.Edge.make_line(f_r_b, f_l_b),
            bd.Edge.make_line(f_l_b, f_l_t),
            bd.ThreePointArc(f_l_t, f_l_m, f_l_0),
            bd.Edge.make_line(f_l_0, a_bl_1),
            bd.ThreePointArc(a_bl_1, a_bl_m, a_bl_0),
        ]
    else:
        # Hybrid C1 arc + bevel on y_lo (-Y), aero arc on y_hi (+Y)
        f_l_b = (x_lo + dx_bed, y_lo)
        f_r_b = (x_hi - dx_bed, y_lo)
        f_r_t = (x_hi - dx_t, y_lo + dy_t)
        f_r_m = (x_hi - dx_m, y_lo + dy_m)
        f_r_0 = (x_hi, y_lo + r_f)

        a_tr_0 = (x_hi, y_hi - r_a)
        a_tr_m = (x_hi - r_a * k45, y_hi - r_a * k45)
        a_tr_1 = (x_hi - r_a, y_hi)
        a_tl_0 = (x_lo + r_a, y_hi)
        a_tl_m = (x_lo + r_a * k45, y_hi - r_a * k45)
        a_tl_1 = (x_lo, y_hi - r_a)

        f_l_0 = (x_lo, y_lo + r_f)
        f_l_m = (x_lo + dx_m, y_lo + dy_m)
        f_l_t = (x_lo + dx_t, y_lo + dy_t)

        edges = [
            bd.Edge.make_line(f_l_b, f_r_b),
            bd.Edge.make_line(f_r_b, f_r_t),
            bd.ThreePointArc(f_r_t, f_r_m, f_r_0),
            bd.Edge.make_line(f_r_0, a_tr_0),
            bd.ThreePointArc(a_tr_0, a_tr_m, a_tr_1),
            bd.Edge.make_line(a_tr_1, a_tl_0),
            bd.ThreePointArc(a_tl_0, a_tl_m, a_tl_1),
            bd.Edge.make_line(a_tl_1, f_l_0),
            bd.ThreePointArc(f_l_0, f_l_m, f_l_t),
            bd.Edge.make_line(f_l_t, f_l_b),
        ]
    return bd.Plane.XY.offset(z_mm) * bd.Face(bd.Wire(edges))


@memo
def build_tpu_bumper_ez(
    sign_y: float = 1.0,
    radial_clearance_mm: float = 0.20,
    outer_pad_wall_mm: float = 2.8,
    side_wall_mm: float = 1.9,
    dropout_inner_span: float = 184.0,
    bot_arc_ratio: float = 0.25,
    bevel_deg: float = 48.5,
) -> bd.Part:
    """Build exact-fit Left (`sign_y=+1`) or Right (`sign_y=-1`) EZ `95A TPU` rub bumper (`Z = [0, 60]`)."""
    pl_bumper, spine_edge, pts_half = get_optb_bumper_plane(dropout_inner_span)
    L = OPTB_TPU_LEN
    c = radial_clearance_mm
    flat_on_pos_y = sign_y >= 0.0

    def _section(z_mm: float, x_in_pad: float, x_out_pad: float, y_pad: float, is_outer: bool) -> bd.Face:
        s_mm = max(0.0, min(L, z_mm))
        xc, th, z_front, z_rear = _ez_spine_section_at_s(pl_bumper, spine_edge, pts_half, s_mm)
        x_lo = xc - th / 2.0 - x_in_pad
        x_hi = xc + th / 2.0 + x_out_pad
        if flat_on_pos_y:
            y_lo = -(z_front + y_pad)
            y_hi = +(z_rear + y_pad)
        else:
            y_lo = -(z_rear + y_pad)
            y_hi = +(z_front + y_pad)
        w_x = x_hi - x_lo
        r_a = (0.40 if is_outer else 0.42) * w_x
        r_f = bot_arc_ratio * th + (y_pad if is_outer else c)
        return _asym_bumper_face(z_mm, x_lo, x_hi, y_lo, y_hi, r_a, r_f, bevel_deg, flat_on_pos_y)

    rim = 1.65
    outer_stations = [
        (0.0,     rim,          rim,               rim),
        (4.5,     side_wall_mm, outer_pad_wall_mm, side_wall_mm),
        (18.0,    side_wall_mm, outer_pad_wall_mm, side_wall_mm),
        (32.0,    side_wall_mm, outer_pad_wall_mm, side_wall_mm),
        (46.0,    side_wall_mm, outer_pad_wall_mm, side_wall_mm),
        (L - 4.5, side_wall_mm, outer_pad_wall_mm, side_wall_mm),
        (L,       rim,          rim,               rim),
    ]
    outer_faces = [_section(z, xi, xo, yp, True) for z, xi, xo, yp in outer_stations]
    outer = (
        bd.loft(outer_faces[:2], ruled=True)
        + bd.loft(outer_faces[1:-1], ruled=True)
        + bd.loft(outer_faces[-2:], ruled=True)
    )

    inner_stations = [
        (-0.5,    c + 0.35, c + 0.35, c + 0.35),
        (1.5,     c,        c,        c),
        (15.0,    c,        c,        c),
        (30.0,    c,        c,        c),
        (45.0,    c,        c,        c),
        (L - 1.5, c,        c,        c),
        (L + 0.5, c + 0.35, c + 0.35, c + 0.35),
    ]
    inner_faces = [_section(z, xi, xo, yp, False) for z, xi, xo, yp in inner_stations]
    inner = bd.loft(inner_faces, ruled=True)

    sleeve = outer - inner
    fixer = ShapeFix_Shape(sleeve.wrapped)
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


def _make_tpu_ez_model(sign_y: float, label: str) -> bd.Part:
    body = build_tpu_bumper_ez(
        sign_y=sign_y,
        radial_clearance_mm=max(0.20, float(TPU_CLEARANCE)),
        outer_pad_wall_mm=2.8,
        side_wall_mm=1.9,
        dropout_inner_span=float(MOD_DROPOUT_SPAN),
        bot_arc_ratio=float(EZ_BOT_ARC_RATIO),
        bevel_deg=float(EZ_BED_BEVEL_DEG),
    )
    assert len(body.solids()) == 1
    body.label = label
    body.material = plastics.tpu(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.72)
    body.color = "#141619"
    return body


@model
def carbon_arch_tpu_bumper_ez_left():
    """EZ Left (+Y) OEM-Style Tapered Slip-On `95A TPU` Rub-Bumper Sleeve (`0` supports, print wider top down)."""
    return _make_tpu_ez_model(1.0, "carbon_arch_tpu_bumper_ez_left")


@model
def carbon_arch_tpu_bumper_ez_right():
    """EZ Right (-Y) OEM-Style Tapered Slip-On `95A TPU` Rub-Bumper Sleeve (`0` supports, print wider top down)."""
    return _make_tpu_ez_model(-1.0, "carbon_arch_tpu_bumper_ez_right")


if __name__ == "__main__":
    carbon_arch_tpu_bumper_ez_left()
    carbon_arch_tpu_bumper_ez_right()
