"""ISO A3 Engineering Drawing PDF for the Top Wishbone Stay (ASA 3D-print configuration)."""

from pathlib import Path
from cad.eng_drawing import Sheet, eng_drawing

import rack_spec as spec
from carbon_top_stay import CBORE_DIA, STAY_M5_CLEARANCE_DIA, STAY_SPAN, carbon_top_stay

HERE = Path(__file__).resolve().parent


@eng_drawing(out=str(HERE.parent / "PDF/carbon_top_stay_drawing.pdf"))
def carbon_top_stay_drawing():
    part = carbon_top_stay().shape
    sheet = Sheet(
        "A3",
        scale=0.65,
        title="TOP WISHBONE STAY",
        part_number="PNR-STAY-ASA-01",
        material="ASA (FDM)",
        revision="A",
        general_tolerance="ISO 2768-m",
        notes=[
            "ALL DIMENSIONS IN MILLIMETERS (FLAT PRINT ORIENTATION ON Z = 0..16.0 MM).",
            "REAR CLEVIS INNER FACES (74.0 MM) MATE TO BOTTOM ARCH TOP PIVOT BOSSES.",
            "COMPENSATE +0.5% TO +0.7% XY SHRINKAGE IN SLICER FOR ASA.",
        ],
    )
    top, front, right, iso = sheet.three_views(part, iso=True, gap=50)

    # Top view (XY planform: X = [-8.0..362.0], Y = [-45.0..+45.0])
    top.overall()
    # Inner rear clevis span (74.0 mm)
    top.dim((STAY_SPAN + 11.0, -spec.ARCH_BOSS_SPAN / 2.0, 8.0), (STAY_SPAN + 11.0, spec.ARCH_BOSS_SPAN / 2.0, 8.0), orientation="v")
    # Front tongue width (8.0 mm)
    top.dim((-8.0, -spec.STAY_FRONT_TONGUE_THICK / 2.0, 8.0), (-8.0, spec.STAY_FRONT_TONGUE_THICK / 2.0, 8.0), orientation="v")

    # Front view (looks along +Y onto XZ side profile: X = [-8.0..362.0], Z = [0..16.0])
    front.dim((0.0, -4.0, 8.0), (STAY_SPAN, -45.0, 8.0), orientation="h")
    front.dim((0.0, -4.0, 8.0), (STAY_SPAN + 11.0, -45.0, 8.0), orientation="h")
    front.dim((150.0, -30.0, 0.0), (150.0, -30.0, spec.STAY_HEIGHT), orientation="v")
    front.hole(
        (0.0, -4.0, 8.0),
        STAY_M5_CLEARANCE_DIA,
        thru=True,
        angle=-65,
        label="CLEVIS",
    )
    front.hole(
        (STAY_SPAN, -45.0, 8.0),
        STAY_M5_CLEARANCE_DIA,
        thru=True,
        cbore=(CBORE_DIA, 2.8),
        count=2,
        angle=-115,
        label="PIVOT",
    )

    return sheet


if __name__ == "__main__":
    carbon_top_stay_drawing()
