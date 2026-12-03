"""Active Standard — OEM-Style Tapered Slip-On `95A TPU` Rub-Bumper Sleeve (`carbon_arch_tpu_bumper_optb.py`).

Modeled after the sleek contoured Highend Carbon Pannier Rack OEM lower-leg rub bumper (`60.0 mm` tall,
gently tapered to follow the smooth arch leg with stealth beveled top & bottom rims), seated in its
authentic OEM pannier lower-hook rub zone (`u = -228.0 .. -288.0 mm`, `4.0 mm` cleanly below the higher
`u = -180.0 .. -224.0 mm` Chevron V-Saddle Scarf joint):
- Slides effortlessly up from the narrower `13.4 x 22.6 mm` dropout shoe (`27.0 mm` bottom bore!)
  and self-wedges snugly onto the tapered lower foot with zero 3M tape and zero ASA collars.
- Full solid `2.8 mm` outer pannier-facing rub pad (no lateral bolt-head cutout needed because the
  Chevron scarf bolts sit cleanly above the bumper on the fore-aft crowns!).
- Universal Left & Right fit (`det = +1` exact symmetry: print `2x` of this single file standing
  vertically on `Z = 0` with `0 mm^2` overhangs under `45 deg` and `0` print supports!).
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo
from OCP.ShapeFix import ShapeFix_Shape

import rack_spec as spec
from carbon_arch_asa_modular import MOD_DROPOUT_SPAN
from carbon_arch_asa_optb import (
    _interp_smooth_th_ch,
    get_smooth_optb_spine_and_lap_plane,
)
from carbon_arch_tpu_bumper import TPU_CLEARANCE

OPTB_TPU_U_TOP = spec.BUMPER_U_TOP   # -228.0 mm (4.0 mm cleanly below Chevron lower jaw at -224.0 mm)
OPTB_TPU_LEN = 60.0                  # 60.0 mm tall (matches OEM 60 mm lower pannier rub bumper!)
OPTB_TPU_S_START = 0.0               # Origin of `get_optb_bumper_plane` sits directly at `OPTB_TPU_U_TOP`


def get_optb_bumper_plane(dropout_inner_span: float = 184.0) -> tuple[bd.Plane, bd.Spline, list]:
    """Return chord-aligned `+Y` bumper plane starting at `u = spec.BUMPER_U_TOP (-228.0 mm)`
    and pointing downward toward `spec.BUMPER_U_BOT (-288.0 mm)` along the smooth lower foot.
    """
    _, _, spine_edge, pts_half, _, _ = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)

    def _find_frac(u_target: float) -> float:
        lo, hi = 0.5, 1.0
        for _ in range(42):
            mid = 0.5 * (lo + hi)
            if spine_edge.position_at(mid).X > u_target:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    p0 = spine_edge.position_at(_find_frac(spec.BUMPER_U_TOP))
    p1 = spine_edge.position_at(_find_frac(spec.BUMPER_U_BOT))
    z_dir = (p1 - p0).normalized()
    x_dir = bd.Vector(z_dir.Y, -z_dir.X, 0.0)
    pl_bumper = bd.Plane(origin=(p0.X, p0.Y, 0.0), x_dir=x_dir, z_dir=z_dir)
    return pl_bumper, spine_edge, pts_half


def _spine_section_at_s(pl_bumper: bd.Plane, spine_edge: bd.Spline, pts_half: list, s_mm: float):
    """Find exact `(x_camber, th, ch)` of the smooth arch leg at axial coordinate `s_mm` along `pl_bumper`."""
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
    return x_camber, th, ch


@memo
def build_tpu_bumper_optb(
    radial_clearance_mm: float = 0.18,
    outer_pad_wall_mm: float = 2.8,
    side_wall_mm: float = 1.9,
    dropout_inner_span: float = 184.0,
) -> bd.Part:
    """Build OEM-style tapered slip-on `95A TPU` rub-bumper sleeve (`Z = [0, 60.0 mm]`).

    Local sleeve coordinates match `get_optb_bumper_plane(dropout_inner_span)`:
    - `Z = 0` is the wider upper end (`u = -228.0 mm`, sits flat on print bed so taper leans inward!).
    - `Z = 60.0 mm` is the narrower lower end (`u ≈ -287.7 mm`).
    - `+X` is the outer pannier-facing rub pad (full solid `2.8 mm` wall).
    - `-X` is the sleek `1.9 mm` inner wheel-facing wall.
    """
    pl_bumper, spine_edge, pts_half = get_optb_bumper_plane(dropout_inner_span)
    L = OPTB_TPU_LEN
    c = radial_clearance_mm

    def _section_face(z_mm: float, x_in_pad: float, x_out_pad: float, y_pad: float, r_scale: float = 0.42) -> bd.Face:
        s_mm = max(0.0, min(L, z_mm))
        xc, th, ch = _spine_section_at_s(pl_bumper, spine_edge, pts_half, s_mm)
        w_x = th + x_in_pad + x_out_pad
        w_y = ch + 2.0 * y_pad
        cx = xc + 0.5 * (x_out_pad - x_in_pad)
        r_c = min(0.46 * min(w_x, w_y), r_scale * w_x)
        pl = bd.Plane(origin=(cx, 0.0, z_mm), x_dir=(1.0, 0.0, 0.0), z_dir=(0.0, 0.0, 1.0))
        return (pl * bd.RectangleRounded(w_x, w_y, radius=r_c)).faces()[0]

    # 1. Outer OEM-style contoured shell: sleek stealth-chamfered 4.5 mm lead-in/out ramps (~20 deg
    #    from vertical -> 0 overhangs < 45 deg!) + smooth tapered mid-body matching the lower leg curve.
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

    # 2. Inner tapered bore hugging the smooth lower leg with uniform `0.18 mm` snug slip clearance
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

    sleeve = outer - inner
    fixer = ShapeFix_Shape(sleeve.wrapped)
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


@model
def carbon_arch_tpu_bumper_optb():
    """OEM-Style Slip-On `95A TPU` Rub-Bumper Sleeve (`~18.6 x 33.6 x 60.0 mm`, Print x2,
    seats on smooth lower foot at `u = -228 .. -288 mm` cleanly below the Chevron scarf joint).
    """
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
