"""4-Piece Structural ASA Frame of the Modular Rack (excludes the 2 non-structural slip-fit
95A TPU rub sleeves so CalculiX solves the exact 4 bonded ASA structural members cleanly).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent.parent / "src"))

import build123d as bd
from cad import model
from cad.build123d import leaves

from carbon_rack_assembly_asa_modular import carbon_rack_assembly_asa_modular


@model
def modular_asa_structural_frame():
    full = carbon_rack_assembly_asa_modular().shape
    asa_parts = [p for p in leaves(full) if not p.label.startswith("tpu_")]
    return bd.Compound(children=asa_parts, label="modular_asa_structural_frame")


if __name__ == "__main__":
    model.export(
        modular_asa_structural_frame(),
        Path(__file__).resolve().parent / "modular_structural_frame.xbf",
    )
