"""Export standing 3D-printable deliverables (STL, 3MF, STEP, GLB) for the Carbon Rack."""

from pathlib import Path
from cad import model

from carbon_arch import carbon_arch
from carbon_rack_assembly import carbon_rack_assembly
from carbon_top_stay import carbon_top_stay

ROOT = Path(__file__).resolve().parent.parent

if __name__ == "__main__":
    # STEP & GLB exports (exact B-rep + web preview)
    model.export(
        carbon_arch(),
        ROOT / "STEP/carbon_arch.step",
        ROOT / "GLB/carbon_arch.glb",
    )
    model.export(
        carbon_top_stay(),
        ROOT / "STEP/carbon_top_stay.step",
        ROOT / "GLB/carbon_top_stay.glb",
    )
    model.export(
        carbon_rack_assembly(),
        ROOT / "STEP/carbon_rack_assembly.step",
        ROOT / "GLB/carbon_rack_assembly.glb",
    )

    # Fine-mesh 3D printing exports (0.02 mm chord tolerance, 5 deg angular resolution)
    model.export(
        carbon_arch(),
        ROOT / "STL/carbon_arch.stl",
        ROOT / "3MF/carbon_arch.3mf",
        tolerance=0.02,
        angle=5,
    )
    model.export(
        carbon_top_stay(),
        ROOT / "STL/carbon_top_stay.stl",
        ROOT / "3MF/carbon_top_stay.3mf",
        tolerance=0.02,
        angle=5,
    )
    model.export(
        carbon_rack_assembly(),
        ROOT / "STL/carbon_rack_assembly.stl",
        ROOT / "3MF/carbon_rack_assembly.3mf",
        tolerance=0.02,
        angle=5,
    )
