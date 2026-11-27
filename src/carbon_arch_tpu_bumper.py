"""Universal Removable `95A TPU` Bumper Sleeve (`carbon_arch_tpu_bumper.py`).

Designed to print standing vertically (`Z = 0 .. 58.0 mm`) in flexible `95A TPU` with ZERO
support material (`0 mm^2` overhangs under 45 deg!):
- Slides effortlessly up from the bottom of either Lower Foot (`13 x 22 mm` dropout easily
  clears the `25.5 x 31.9 mm` inner bore) and snaps into the `48.0 mm` recessed belt
  (`s = -4.0 .. +44.0 mm`, centered at `s = +20.0 mm`) across BOTH the Upper Arch and Lower Foot!
- Completely hides and seals the `u = -225 mm` split seam, both outer M5 screw heads (with an
  internal clearance relief channel so button/low-profile M5 heads never bulge the TPU!), and
  both inner M5 brass heatset inserts — physically trapping the screws so they can never fall out
  while providing genuine shock-absorbing elastomer rub protection for lower pannier hooks!
- 100% Top-to-Bottom & Fore-to-Aft Symmetric (`det = +1` flip symmetry): ONE universal part
  fits BOTH Left (+Y) and Right (-Y) rack legs!
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo
from OCP.ShapeFix import ShapeFix_Shape

from carbon_arch_asa_modular import (
    BELT_X_IN,
    BELT_X_OUT,
    BELT_Z_FLAT,
    BELT_Z_PEAK,
    LIP_DELTA,
    _gothic_stadium_face,
)

TPU_CLEARANCE = model.param("tpu_radial_clearance_mm", 0.15, min=0.0, max=0.40, unit="mm")
TPU_WALL_OVER_LIP = model.param("tpu_wall_over_lip_mm", 2.3, min=1.4, max=3.5, unit="mm")
TPU_SLEEVE_LEN = 58.0        # Spans `s = -9.0 .. +49.0 mm` (centered at `s_mid = +20.0 mm`)


@memo
def build_tpu_bumper_sleeve(
    radial_clearance_mm: float = 0.15,
    wall_over_lip_mm: float = 2.3,
) -> bd.Part:
    """Build the universal `95A TPU` bumper sleeve centered on XY and standing on `Z = [0, 58.0 mm]`
    (`+X` = outward pannier-facing side, `-X` = inner wheel-facing side, `+/-Y` = fore-aft).
    """
    L = TPU_SLEEVE_LEN                       # 58.0 mm (`s = -9.0 .. +49.0`, mid at `z = 29.0 <-> s = +20.0`)
    c = radial_clearance_mm                  # 0.15 mm snug slip/snap clearance
    t_lip = LIP_DELTA + wall_over_lip_mm     # 3.4 mm total TPU thickness over the recessed belt!

    def _pl(z_val: float) -> bd.Plane:
        return bd.Plane.XY.offset(z_val)

    # 1. Sleek outer TPU body (`~32.0 x 38.4 mm` soft rounded cushion with >=1.15 mm 3-bead end rims!)
    f_out_end0 = _gothic_stadium_face(
        _pl(0.0),
        BELT_X_IN - LIP_DELTA - 2.1,
        BELT_X_OUT + LIP_DELTA + 2.1,
        BELT_Z_FLAT + 0.65 * LIP_DELTA + 1.5,
        BELT_Z_PEAK + LIP_DELTA + 2.1,
        apex_half_w=2.5,
        corner_r=3.6,
    )
    f_out_mid0 = _gothic_stadium_face(
        _pl(2.4),
        BELT_X_IN - t_lip,
        BELT_X_OUT + t_lip,
        BELT_Z_FLAT + 0.65 * t_lip,
        BELT_Z_PEAK + t_lip,
        apex_half_w=2.8,
        corner_r=4.2,
    )
    f_out_mid1 = _gothic_stadium_face(
        _pl(L - 2.4),
        BELT_X_IN - t_lip,
        BELT_X_OUT + t_lip,
        BELT_Z_FLAT + 0.65 * t_lip,
        BELT_Z_PEAK + t_lip,
        apex_half_w=2.8,
        corner_r=4.2,
    )
    f_out_end1 = _gothic_stadium_face(
        _pl(L),
        BELT_X_IN - LIP_DELTA - 2.1,
        BELT_X_OUT + LIP_DELTA + 2.1,
        BELT_Z_FLAT + 0.65 * LIP_DELTA + 1.5,
        BELT_Z_PEAK + LIP_DELTA + 2.1,
        apex_half_w=2.5,
        corner_r=3.6,
    )
    outer = (
        bd.loft([f_out_end0, f_out_mid0], ruled=True)
        + bd.loft([f_out_mid0, f_out_mid1], ruled=True)
        + bd.loft([f_out_mid1, f_out_end1], ruled=True)
    )

    # 2. Symmetric inner snap-fit cavity:
    #    - Outer skirts (`z = 0..3.6` and `54.4..58.0` <-> `s = -9.0..-5.4` & `+45.4..+49.0`) clear
    #      both `+1.1 mm` ASA retention collars (`s = -8..-5.8` & `+45.8..+48.0`) by `c`!
    #    - 61-deg self-supporting internal snap ramps (`z = 3.6..5.4` & `52.6..54.4`)
    #    - Central snap land (`z = 5.4..52.6` <-> `s = -3.6..+43.6`, fitting inside `s = -4.0..+44.0`)!
    def _in_face(z_val: float, lip_extra: float) -> bd.Face:
        ex = lip_extra + c
        return _gothic_stadium_face(
            _pl(z_val),
            BELT_X_IN - ex,
            BELT_X_OUT + ex,
            BELT_Z_FLAT + 0.65 * ex,
            BELT_Z_PEAK + ex,
            apex_half_w=2.1,
            corner_r=3.0,
        )

    inner = (
        bd.loft([_in_face(-0.5, LIP_DELTA + 0.9), _in_face(3.6, LIP_DELTA)], ruled=True)
        + bd.loft([_in_face(3.6, LIP_DELTA), _in_face(5.4, 0.0)], ruled=True)
        + bd.loft([_in_face(5.4, 0.0), _in_face(L - 5.4, 0.0)], ruled=True)
        + bd.loft([_in_face(L - 5.4, 0.0), _in_face(L - 3.6, LIP_DELTA)], ruled=True)
        + bd.loft([_in_face(L - 3.6, LIP_DELTA), _in_face(L + 0.5, LIP_DELTA + 0.9)], ruled=True)
    )

    # 3. Internal vertical screw-head clearance flute along `+X` (`X = BELT_X_OUT .. BELT_X_OUT + 1.5`,
    #    `Y = +/-5.2`, `Z = 10..48` with 50-deg self-supporting roof!) so standard M5 button-head or
    #    low-profile socket screws sit inside the TPU sleeve without pushing a bump!
    flute_xz = bd.make_face(
        bd.Plane.XZ
        * bd.Polyline(
            [
                (BELT_X_OUT - 1.0, 9.0),
                (BELT_X_OUT + 1.4, 12.0),
                (BELT_X_OUT + 1.4, L - 12.0),
                (BELT_X_OUT - 1.0, L - 9.0),
            ],
            close=True,
        )
    )
    screw_flute = bd.extrude(flute_xz, amount=5.2, both=True)

    sleeve = outer - inner - screw_flute
    fixer = ShapeFix_Shape(sleeve.wrapped)
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


@model
def carbon_arch_tpu_bumper():
    """Universal Printable `95A TPU` Snap-On Bumper Sleeve (`~29.6 x 36.8 x 58.0 mm`, Print x2)."""
    body = build_tpu_bumper_sleeve(
        radial_clearance_mm=TPU_CLEARANCE,
        wall_over_lip_mm=TPU_WALL_OVER_LIP,
    )
    assert len(body.solids()) == 1, f"Expected 1 solid, got {len(body.solids())}"
    body.label = "carbon_arch_tpu_bumper"
    body.material = plastics.tpu(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.72)
    body.color = "#141619"
    return body


if __name__ == "__main__":
    carbon_arch_tpu_bumper()
