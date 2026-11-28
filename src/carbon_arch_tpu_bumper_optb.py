"""Smooth Option B — OEM-Style Tapered Slip-On `95A TPU` Bumper Sleeve (`carbon_arch_tpu_bumper_optb.py`).

Modeled after the sleek contoured Highend Carbon Pannier Rack OEM lower-leg rub bumper (`~60 mm` tall, gently tapered
to follow the smooth carbon arch leg with stealth beveled top & bottom rims), adapted as a closed
360-deg slip-on `95A TPU` jacket for Smooth Option B:
- Slides effortlessly up from the narrower `13.4 x 22.6 mm` dropout shoe (`27.6 mm` bottom bore!)
  and seats snugly over the exact tapered `s = -7.0 .. +53.0 mm` (`60.0 mm`) joint zone with
  zero 3M tape and zero raised ASA collars needed!
- Wraps `360 deg` around the Smooth Option B Dual-V-Key lap joint to provide pannier lower-hook
  rub protection, seal out road grime, trap both `M5 x 12 mm` screw heads inside an internal
  relief channel (`1.4 mm` deep -> flush exterior!), and add elastic hoop compression around the lap.
- Universal Left & Right fit (`det = +1` exact symmetry: print `2x` of this single file standing
  vertically on `Z = 0` with `0 mm^2` overhangs under `45 deg` and `0` print supports!).
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo
from OCP.ShapeFix import ShapeFix_Shape

from carbon_arch_asa_modular import MOD_DROPOUT_SPAN
from carbon_arch_asa_optb import (
    OPTB_BOLT_S1,
    OPTB_BOLT_S2,
    _interp_smooth_th_ch,
    get_smooth_optb_spine_and_lap_plane,
)
from carbon_arch_tpu_bumper import TPU_CLEARANCE

OPTB_TPU_S_START = -7.0     # 7.0 mm above `s = 0.0` top seam (wider top end -> rests on Z = 0 print bed!)
OPTB_TPU_S_END = 53.0       # 8.7 mm below `s = 44.3` bottom step -> 60.0 mm total height (matches OEM 60 mm!)
OPTB_TPU_LEN = OPTB_TPU_S_END - OPTB_TPU_S_START   # 60.0 mm


def _spine_section_at_s(pl_lap: bd.Plane, spine_edge: bd.Spline, pts_half: list, s_mm: float):
    """Find exact `(x_camber, th, ch)` of the smooth arch leg at axial coordinate `s_mm` along `pl_lap`."""
    lo, hi = 0.5, 1.0
    for _ in range(42):
        mid = 0.5 * (lo + hi)
        p = spine_edge.position_at(mid)
        s_val = (p - pl_lap.origin).dot(pl_lap.z_dir)
        if s_val < s_mm:
            lo = mid
        else:
            hi = mid
    p = spine_edge.position_at(0.5 * (lo + hi))
    x_camber = (p - pl_lap.origin).dot(pl_lap.x_dir)
    th, ch = _interp_smooth_th_ch(pts_half, p.X)
    return x_camber, th, ch


@memo
def build_tpu_bumper_optb(
    radial_clearance_mm: float = 0.18,
    outer_pad_wall_mm: float = 2.8,
    side_wall_mm: float = 1.9,
    dropout_inner_span: float = 184.0,
) -> bd.Part:
    """Build Smooth Option B's OEM-style tapered slip-on `95A TPU` bumper sleeve (`Z = [0, 60.0 mm]`).

    Local sleeve coordinates match `lap_plane_at_s(pl_lap, OPTB_TPU_S_START)`:
    - `Z = 0` is the wider upper end (`s = -7.0 mm`, sits flat on print bed so taper leans inward!).
    - `Z = 60.0 mm` is the narrower lower end (`s = +53.0 mm`).
    - `+X` is the outer pannier-facing rub pad (extra `2.8 mm` wall + internal M5 screw-head channel).
    - `-X` is the sleek `1.9 mm` inner wheel-facing wall.
    """
    pl_lap, _, spine_edge, pts_half, _, _ = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)
    L = OPTB_TPU_LEN
    c = radial_clearance_mm

    def _section_face(z_mm: float, x_in_pad: float, x_out_pad: float, y_pad: float, r_scale: float = 0.42) -> bd.Face:
        s_mm = OPTB_TPU_S_START + max(0.0, min(L, z_mm))
        xc, th, ch = _spine_section_at_s(pl_lap, spine_edge, pts_half, s_mm)
        w_x = th + x_in_pad + x_out_pad
        w_y = ch + 2.0 * y_pad
        cx = xc + 0.5 * (x_out_pad - x_in_pad)
        r_c = min(0.46 * min(w_x, w_y), r_scale * w_x)
        pl = bd.Plane(origin=(cx, 0.0, z_mm), x_dir=(1.0, 0.0, 0.0), z_dir=(0.0, 0.0, 1.0))
        return (pl * bd.RectangleRounded(w_x, w_y, radius=r_c)).faces()[0]

    # 1. Outer OEM-style contoured shell: sleek stealth-chamfered 4.5 mm lead-in/out ramps (~20 deg
    #    from vertical -> 0 overhangs < 45 deg!) + smooth tapered mid-body matching the arch curve.
    rim = 1.65  # Leaves >= 1.12 mm min wall at the entry bevel (zero DFM errors for 0.4 mm nozzle!)
    outer_stations = [
        (0.0,       rim,           rim,               rim,          0.42),
        (4.5,       side_wall_mm,  outer_pad_wall_mm, side_wall_mm, 0.40),
        (18.0,      side_wall_mm,  outer_pad_wall_mm, side_wall_mm, 0.40),
        (32.0,      side_wall_mm,  outer_pad_wall_mm, side_wall_mm, 0.40),
        (46.0,      side_wall_mm,  outer_pad_wall_mm, side_wall_mm, 0.40),
        (L - 4.5,   side_wall_mm,  outer_pad_wall_mm, side_wall_mm, 0.40),
        (L,         rim,           rim,               rim,          0.42),
    ]
    outer_faces = [_section_face(z, xi, xo, yp, rs) for z, xi, xo, yp, rs in outer_stations]
    outer = bd.loft(outer_faces[:2], ruled=True) + bd.loft(outer_faces[1:-1], ruled=True) + bd.loft(outer_faces[-2:], ruled=True)

    # 2. Inner tapered bore hugging the smooth leg with uniform `0.18 mm` snug slip clearance
    #    + gentle 1.5 mm entry lead-in bevels at top & bottom ends.
    inner_stations = [
        (-0.5,      c + 0.35, c + 0.35, c + 0.35),
        (1.5,       c,        c,        c),
        (15.0,      c,        c,        c),
        (30.0,      c,        c,        c),
        (45.0,      c,        c,        c),
        (L - 1.5,   c,        c,        c),
        (L + 0.5,   c + 0.35, c + 0.35, c + 0.35),
    ]
    inner_faces = [_section_face(z, xi, xo, yp, 0.42) for z, xi, xo, yp in inner_stations]
    inner = bd.loft(inner_faces, ruled=True)

    # 3. Internal M5 button-head screw relief channel on outer (`+X`) inner wall (`z = 11 .. 47 mm`,
    #    covering `s = 12.0` -> `z = 19.0` & `s = 32.0` -> `z = 39.0` with 45-deg self-supporting ramps!).
    #    Leaves `>= 1.4 mm` solid outer TPU wall right over the screw heads for a completely smooth exterior!
    z_b1 = OPTB_BOLT_S1 - OPTB_TPU_S_START   # 19.0 mm
    z_b2 = OPTB_BOLT_S2 - OPTB_TPU_S_START   # 39.0 mm
    x_in_cut = 5.5
    x_out_cut = 8.40   # Leg outer surface is `~6.85..7.02 mm` -> gives `~1.4 mm` head recess (`<= 1.45 mm` above spotface!)
    flute_xz = bd.make_face(
        bd.Plane.XZ
        * bd.Polyline(
            [
                (x_in_cut, z_b1 - 8.0),
                (x_out_cut, z_b1 - 5.0),
                (x_out_cut, z_b2 + 5.0),
                (x_in_cut, z_b2 + 8.0),
            ],
            close=True,
        )
    )
    screw_flute = bd.extrude(flute_xz, amount=5.3, both=True)  # 10.6 mm wide channel for Ø9.5 mm button heads

    sleeve = outer - inner - screw_flute
    fixer = ShapeFix_Shape(sleeve.wrapped)
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


@model
def carbon_arch_tpu_bumper_optb():
    """Smooth Option B OEM-Style Slip-On `95A TPU` Bumper Sleeve (`~18.7 x 34.4 x 60.0 mm`, Print x2)."""
    body = build_tpu_bumper_optb(
        radial_clearance_mm=max(0.18, float(TPU_CLEARANCE)),
        outer_pad_wall_mm=2.8,
        side_wall_mm=1.9,
        dropout_inner_span=float(MOD_DROPOUT_SPAN),
    )
    assert len(body.solids()) == 1
    body.label = "carbon_arch_tpu_bumper_optb"
    body.material = plastics.tpu(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.72)
    body.color = "#141619"
    return body


if __name__ == "__main__":
    carbon_arch_tpu_bumper_optb()
