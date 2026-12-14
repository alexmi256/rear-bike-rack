"""EZ Easy-to-Print Replaceable Lower Feet — `carbon_arch_asa_ez_feet.py`.

Matches `carbon_arch_asa_ez.py` bit-for-bit across the Yane-Okkake Chevron V-Saddle Scarf seam
(`u = -180.0 .. -224.0 mm`) by slicing directly from the exact same continuous smooth hybrid-aero
master U-arch (`build_ez_master_u_arch`) for BOTH Left (`+Y`) and Right (`-Y`) legs:
- **Exact Profile Match to EZ Upper Arch:** Rear (`-Z_arch`) side carries the identical flat
  `pl_bed` face + `R_bot = 0.25 * th` C1-tangent aero arc into a `48.5 deg` bevel (blending to
  `R2.2 mm` at the dropout shoe); front (`+Z_arch`) side retains the smooth aero curve (`r_aero =
  0.42 * th` blending to `R2.6 mm` at the dropout shoe).
- **Zero Heatset Inserts (Through-Bolt & Nut Joint):** Both Chevron joint holes (`s = 12.0 mm` and
  `s = 32.5 mm`) are straight-through `Ø5.4 mm` M5 clearance bores paired with two coplanar
  `10.2 x 10.2 mm` `+Z` washer/bolt-head pads (`50 deg` self-supporting ramps) + `0.5 mm`
  elephant-foot relief chamfers so `2x M5 x 40 mm` bolts + `M5` DIN 985 Nyloc nuts clamp cleanly.
- **Leveled Print Orientation:** Printable feet are flipped `180 deg` around X so the Chevron
  V-keel faces `+Z` upward (`0` joint overhangs!) and leveled so both `+Z` pads and the dropout
  shoe sit on `Z = 0`.
- **Swappable Frame Heights (`0 / +20 / +40 / +60 / +80 mm`):** Standard (`0 mm` -> `418 mm` arch)
  prints straight on `256 x 256 mm` beds; `+20..+80 mm` tall variants fit `256 x 256 mm` diagonally.

Check: cad model dfm "$ID" --build-volume 256x256x256
"""

import math
import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo
from OCP.ShapeFix import ShapeFix_Shape

import rack_spec as spec
from carbon_arch_asa_ez import (
    EZ_BED_BEVEL_DEG,
    EZ_BOT_ARC_RATIO,
    EZ_SHOE_BOT_ARC_R,
    build_ez_master_u_arch,
    ez_bottom_bevel_metrics,
    ez_leg_section_face,
)
from carbon_arch_asa_modular_feet import (
    FOOT_DROPOUT_SPAN,
    FOOT_LENGTH_OFFSET,
    FOOT_M5_DIA,
)
from carbon_arch_asa_optb import (
    OPTB_BOLT_S1,
    OPTB_BOLT_S2,
    OPTB_CHEVRON_CLEARANCE,
    OPTB_CHEVRON_JAW_RELIEF,
    SMOOTH_SHOE_CHORD,
    SMOOTH_SHOE_R,
    SMOOTH_SHOE_THICK,
    SMOOTH_U_SHOE_FLAT,
    get_chevron_plane,
    get_smooth_optb_spine_and_lap_plane,
    make_chevron_v_cutter,
)


def ez_z_front_crest(u_val: float) -> float:
    """Straight `+Z_arch` front-pad chord passing through `(u=-191.9, +15.90)` (`pad_b1`, clearing
    the `u=-180` crest by `0.05 mm`) and `(u=-406.6, +11.30)` (standard dropout shoe tangent) so
    BOTH flat `+Z` bolt pads (`~144 mm^2`) AND the dropout shoe nose sit on `Z = 0` simultaneously!
    """
    u0, z0 = -191.9, 15.90
    u1, z1 = spec.DROPOUT_LOWER_HOLE_U, SMOOTH_SHOE_CHORD / 2.0
    return z0 + (z1 - z0) * (u_val - u0) / (u1 - u0)


EZ_FOOT_FRONT_SLOPE = (SMOOTH_SHOE_CHORD / 2.0 - 15.90) / (spec.DROPOUT_LOWER_HOLE_U - (-191.9))
EZ_FOOT_PRINT_TILT_DEG = math.degrees(math.atan(EZ_FOOT_FRONT_SLOPE))  # +1.2275 deg


def _make_flush_top_pad(
    p_world: bd.Vector,
    pl_lap: bd.Plane,
    pad_w: float = 10.2,
    pad_x: float = 10.2,
) -> bd.Part:
    """Create a `+Z` crown bolt-head / washer pad whose flat top seat lies EXACTLY on the
    straight `+Z_arch` front-crest plane (`ez_z_front_crest(u)`) with `50 deg` print-safe ramps.
    """
    n_len = math.hypot(EZ_FOOT_FRONT_SLOPE, 1.0)
    n_front = bd.Vector(-EZ_FOOT_FRONT_SLOPE / n_len, 0.0, 1.0 / n_len)
    dir_leg = pl_lap.z_dir - n_front * pl_lap.z_dir.dot(n_front)
    dir_leg = dir_leg.normalized()

    p_top = bd.Vector(p_world.X, p_world.Y, ez_z_front_crest(p_world.X))
    pl_pad = bd.Plane(origin=p_top, x_dir=dir_leg, z_dir=n_front)

    ramp_h = 4.2
    dx_ramp = ramp_h / 1.2  # 50.2 deg ramp angle -> zero overhangs!
    pts = [
        (-pad_x / 2.0 - dx_ramp, -ramp_h),
        (pad_x / 2.0 + dx_ramp, -ramp_h),
        (pad_x / 2.0, 0.0),
        (-pad_x / 2.0, 0.0),
    ]
    poly = bd.Plane.XZ * bd.Polygon(*pts, align=None)
    pad_local = bd.extrude(poly, amount=pad_w / 2.0, both=True)
    return pl_pad * pad_local


def _build_ez_shoe_tip(
    u_hole_low: float,
    ym_shoe: float,
    bevel_deg: float = 48.5,
) -> bd.Part:
    """Build the 180-deg semicircular dropout nose around `(u_hole_low, ym_shoe, 0)` that smoothly
    blends from `R2.6 mm` fillets on the front (`+Z_arch`) side to the `R2.2 mm` C1-tangent aero-arc
    + `48.5 deg` bevel on the rear (`-Z_arch`) side with zero step at either equator.
    """
    ht = SMOOTH_SHOE_THICK / 2.0
    rad_nose = SMOOTH_SHOE_CHORD / 2.0  # 11.3 mm
    r_front = SMOOTH_SHOE_R             # 2.6 mm
    r_rear = EZ_SHOE_BOT_ARC_R          # 2.2 mm

    n_ang = 9
    faces = []
    for i in range(n_ang):
        t = i / (n_ang - 1)  # 0.0 at +Z (front), 1.0 at -Z (rear)
        s = t * t * (3.0 - 2.0 * t)
        phi = math.pi * t
        tx, tz = -math.cos(phi), -math.sin(phi)
        pl = bd.Plane(
            origin=(u_hole_low, ym_shoe, 0.0),
            x_dir=(0.0, -1.0, 0.0),
            z_dir=(tx, 0.0, tz),
        )
        r_loc = r_front + s * (r_rear - r_front)
        # Blend bevel angle smoothly from 2.0 deg (virtually pure circular R2.6 arc at +Z) to `bevel_deg` at -Z
        ang_loc = 2.0 + s * (bevel_deg - 2.0)
        phi_arc = math.radians(90.0 - ang_loc)
        dx_t, dz_t, dx_bed = ez_bottom_bevel_metrics(r_loc, ang_loc)
        dx_m = r_loc * (1.0 - math.cos(0.5 * phi_arc))
        dz_m = r_loc * (1.0 - math.sin(0.5 * phi_arc))

        r_in = 2.0
        p_0 = (-ht, r_in)
        p_1 = (ht, r_in)
        p_r_arc0 = (ht, rad_nose - r_loc)
        p_r_arcm = (ht - dx_m, rad_nose - dz_m)
        p_r_tan = (ht - dx_t, rad_nose - dz_t)
        p_r_bed = (ht - dx_bed, rad_nose)
        p_l_bed = (-ht + dx_bed, rad_nose)
        p_l_tan = (-ht + dx_t, rad_nose - dz_t)
        p_l_arcm = (-ht + dx_m, rad_nose - dz_m)
        p_l_arc0 = (-ht, rad_nose - r_loc)

        edges = [
            bd.Edge.make_line(p_0, p_1),
            bd.Edge.make_line(p_1, p_r_arc0),
            bd.ThreePointArc(p_r_arc0, p_r_arcm, p_r_tan),
            bd.Edge.make_line(p_r_tan, p_r_bed),
            bd.Edge.make_line(p_r_bed, p_l_bed),
            bd.Edge.make_line(p_l_bed, p_l_tan),
            bd.ThreePointArc(p_l_tan, p_l_arcm, p_l_arc0),
            bd.Edge.make_line(p_l_arc0, p_0),
        ]
        faces.append(pl * bd.Face(bd.Wire(edges)))

    ring = bd.loft(faces, ruled=False)
    core = (
        bd.Pos(u_hole_low, ym_shoe, 0.0)
        * bd.Rot(90.0, 0.0, 0.0)
        * bd.Cylinder(radius=3.5, height=SMOOTH_SHOE_THICK)
    )
    return ring + core


@memo
def build_ez_foot_in_frame(
    sign_y: float = 1.0,
    foot_length_offset_mm: float = 0.0,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
    chevron_clearance_mm: float = 0.15,
    bot_arc_ratio: float = 0.25,
    bevel_deg: float = 48.5,
) -> bd.Part:
    """Build EZ Easy-to-Print Left (`sign_y=+1`) or Right (`sign_y=-1`) Lower Foot in arch-plane
    coordinates (`Z = 0` mid-plane, V-keel facing `-Z` downward to seat into `ez_upper`).
    """
    pl_lap_pos, lap_len, _, _, _, _ = get_smooth_optb_spine_and_lap_plane(dropout_inner_span)
    if sign_y >= 0.0:
        pl_lap = pl_lap_pos
        half_plane = bd.Plane(origin=(0.0, 0.0, 0.0), z_dir=(0.0, 1.0, 0.0))
    else:
        pl_lap = bd.Plane(
            origin=(pl_lap_pos.origin.X, -pl_lap_pos.origin.Y, 0.0),
            x_dir=(pl_lap_pos.x_dir.X, -pl_lap_pos.x_dir.Y, 0.0),
            z_dir=(pl_lap_pos.z_dir.X, -pl_lap_pos.z_dir.Y, 0.0),
        )
        half_plane = bd.Plane(origin=(0.0, 0.0, 0.0), z_dir=(0.0, -1.0, 0.0))

    half_drop = dropout_inner_span / 2.0
    ym_shoe = sign_y * (half_drop + SMOOTH_SHOE_THICK / 2.0)  # +/-98.70 mm -> exact |Y_inner| = 92.00 mm
    half_j = lap_len / 2.0
    hc = chevron_clearance_mm / 2.0

    u_hole_low = spec.DROPOUT_LOWER_HOLE_U - foot_length_offset_mm
    u_hole_high = spec.DROPOUT_UPPER_HOLE_U - foot_length_offset_mm

    # 1. Slice directly from the shared smooth hybrid-aero EZ master U-arch solid
    master_side = bd.split(
        build_ez_master_u_arch(
            dropout_inner_span=dropout_inner_span,
            bot_arc_ratio=bot_arc_ratio,
            bevel_deg=bevel_deg,
        ),
        bisect_by=half_plane,
        keep=bd.Keep.TOP,
    )
    ez_leg = bd.split(master_side, bisect_by=pl_lap, keep=bd.Keep.TOP)

    # 2. Matching asymmetric dropout shoe (`13.4 x 22.6 mm`: R2.6 front, R2.2+48.5-deg bevel rear)
    pl_shoe_top = bd.Plane(
        origin=(SMOOTH_U_SHOE_FLAT, ym_shoe, 0.0),
        x_dir=(0.0, -1.0, 0.0),
        z_dir=(-1.0, 0.0, 0.0),
    )
    f_shoe_top = ez_leg_section_face(
        pl_shoe_top,
        SMOOTH_U_SHOE_FLAT,
        SMOOTH_SHOE_THICK,
        SMOOTH_SHOE_CHORD,
        bot_arc_ratio=bot_arc_ratio,
        bevel_deg=bevel_deg,
    )
    shoe_len = SMOOTH_U_SHOE_FLAT - u_hole_low
    shoe_rect = bd.extrude(f_shoe_top, amount=shoe_len)
    shoe_tip = _build_ez_shoe_tip(u_hole_low, ym_shoe, bevel_deg=bevel_deg)

    # Trim `shoe_rect` at the exact `z = -SMOOTH_SHOE_CHORD/2` rear plane so the 0.15 mm trim skirt on
    # `f_shoe_top` matches `ez_leg` (`pl_bed`) and `shoe_tip` (`-11.30 mm`) bit-for-bit!
    shoe_rect = bd.split(
        shoe_rect,
        bisect_by=bd.Plane(origin=(0.0, 0.0, -SMOOTH_SHOE_CHORD / 2.0), z_dir=(0.0, 0.0, 1.0)),
        keep=bd.Keep.TOP,
    )

    foot = ez_leg + shoe_rect + shoe_tip

    # 3. Add BOTH flush coplanar `+Z` washer/bolt-head pads (`s = 12.0` & `s = 32.5 mm`) & cut V-keel
    pl_chev = get_chevron_plane(pl_lap, lap_len)
    x_b1 = OPTB_BOLT_S1 - half_j
    x_b2 = OPTB_BOLT_S2 - half_j

    p_b1_w = pl_chev.from_local_coords((x_b1, 0.0, 0.0))
    p_b2_w = pl_chev.from_local_coords((x_b2, 0.0, 0.0))

    pad_b1 = _make_flush_top_pad(p_b1_w, pl_lap)
    pad_b2 = _make_flush_top_pad(p_b2_w, pl_lap)

    v_cut_lower = pl_chev * make_chevron_v_cutter(
        x_start=-half_j - 10.0,
        x_end=half_j + OPTB_CHEVRON_JAW_RELIEF,
        half_j=half_j,
        z_shift=+hc,
        upper=False,
    )
    foot = (foot + pad_b1 + pad_b2) - v_cut_lower

    # 4. Cut BOTH straight-through `Ø5.4 mm` M5 clearance holes along `Z_arch` + 0.5 mm bed chamfers
    r_m5 = m5_clearance_dia / 2.0
    n_len = math.hypot(EZ_FOOT_FRONT_SLOPE, 1.0)
    n_front_in = bd.Vector(EZ_FOOT_FRONT_SLOPE / n_len, 0.0, -1.0 / n_len)
    c_ef = 0.5
    for pw in (p_b1_w, p_b2_w):
        pl_hole = bd.Plane(origin=pw, z_dir=bd.Vector(0.0, 0.0, 1.0))
        foot = foot - (pl_hole * bd.Cylinder(r_m5, 56.0))
        p_top = bd.Vector(pw.X, pw.Y, ez_z_front_crest(pw.X))
        pl_ef = bd.Plane(origin=p_top, z_dir=n_front_in)
        ef_cone = bd.Pos(*(n_front_in * (-0.5))) * (
            pl_ef * bd.Cone(
                bottom_radius=r_m5 + c_ef + 0.5,
                top_radius=r_m5,
                height=c_ef + 0.5,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
            )
        )
        foot = foot - ef_cone

    # 5. Cut 2x Ø5.4 mm M5 Direct-Mount Dropout Clearance Holes
    for uh in (u_hole_low, u_hole_high):
        foot = foot - (
            bd.Pos(uh, ym_shoe, 0.0)
            * bd.Rot(90.0, 0.0, 0.0)
            * bd.Cylinder(radius=r_m5, height=SMOOTH_SHOE_THICK + 8.0)
        )

    fixer = ShapeFix_Shape(foot.wrapped)
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


def _make_printable_ez_foot(offset_mm: float, sign_y: float, label: str) -> bd.Part:
    raw = build_ez_foot_in_frame(
        sign_y=sign_y,
        foot_length_offset_mm=offset_mm,
        m5_clearance_dia=float(FOOT_M5_DIA),
        dropout_inner_span=float(FOOT_DROPOUT_SPAN),
        chevron_clearance_mm=float(OPTB_CHEVRON_CLEARANCE),
        bot_arc_ratio=float(EZ_BOT_ARC_RATIO),
        bevel_deg=float(EZ_BED_BEVEL_DEG),
    )
    u_low = spec.DROPOUT_LOWER_HOLE_U - offset_mm
    tilt_deg = math.degrees(math.atan((SMOOTH_SHOE_CHORD / 2.0 - 15.90) / (u_low - (-191.9))))
    leveled = bd.Rot(0.0, -tilt_deg, 0.0) * (bd.Rot(180.0, 0.0, 0.0) * raw)
    bb0 = leveled.bounding_box()
    body = bd.Pos(-bb0.center().X, -bb0.center().Y, -bb0.min.Z) * leveled
    assert len(body.solids()) == 1
    body.label = label
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#2C3E50"
    return body


@model
def carbon_arch_asa_ez_foot_left():
    """EZ Standard (0 mm -> 418 mm arch) Left (+Y) Replaceable Lower Foot (matching hybrid-aero
    EZ profile, zero heatset inserts, through-bolt + Nyloc nut Chevron V-keel; fits 256 x 256 straight).
    """
    return _make_printable_ez_foot(float(FOOT_LENGTH_OFFSET), 1.0, "carbon_arch_asa_ez_foot_left")


@model
def carbon_arch_asa_ez_foot_right():
    """EZ Standard (0 mm -> 418 mm arch) Right (-Y) Replaceable Lower Foot (matching hybrid-aero
    EZ profile, zero heatset inserts, through-bolt + Nyloc nut Chevron V-keel; fits 256 x 256 straight).
    """
    return _make_printable_ez_foot(float(FOOT_LENGTH_OFFSET), -1.0, "carbon_arch_asa_ez_foot_right")


@model
def carbon_arch_asa_ez_foot_left_tall_p20():
    """EZ Tall (+20 mm -> 438 mm arch) Left (+Y) Lower Foot (fits 256 x 256 mm bed diagonally)."""
    return _make_printable_ez_foot(20.0, 1.0, "carbon_arch_asa_ez_foot_left_tall_p20")


@model
def carbon_arch_asa_ez_foot_right_tall_p20():
    """EZ Tall (+20 mm -> 438 mm arch) Right (-Y) Lower Foot (fits 256 x 256 mm bed diagonally)."""
    return _make_printable_ez_foot(20.0, -1.0, "carbon_arch_asa_ez_foot_right_tall_p20")


@model
def carbon_arch_asa_ez_foot_left_tall_p40():
    """EZ Tall (+40 mm -> 458 mm arch) Left (+Y) Lower Foot (fits 256 x 256 mm bed diagonally)."""
    return _make_printable_ez_foot(40.0, 1.0, "carbon_arch_asa_ez_foot_left_tall_p40")


@model
def carbon_arch_asa_ez_foot_right_tall_p40():
    """EZ Tall (+40 mm -> 458 mm arch) Right (-Y) Lower Foot (fits 256 x 256 mm bed diagonally)."""
    return _make_printable_ez_foot(40.0, -1.0, "carbon_arch_asa_ez_foot_right_tall_p40")


@model
def carbon_arch_asa_ez_foot_left_tall_p60():
    """EZ Tall (+60 mm -> 478 mm arch) Left (+Y) Lower Foot (fits 256 x 256 mm bed diagonally)."""
    return _make_printable_ez_foot(60.0, 1.0, "carbon_arch_asa_ez_foot_left_tall_p60")


@model
def carbon_arch_asa_ez_foot_right_tall_p60():
    """EZ Tall (+60 mm -> 478 mm arch) Right (-Y) Lower Foot (fits 256 x 256 mm bed diagonally)."""
    return _make_printable_ez_foot(60.0, -1.0, "carbon_arch_asa_ez_foot_right_tall_p60")


@model
def carbon_arch_asa_ez_foot_left_tall_p80():
    """EZ Tall (+80 mm -> 498 mm arch) Left (+Y) Lower Foot (fits 256 x 256 mm bed diagonally)."""
    return _make_printable_ez_foot(80.0, 1.0, "carbon_arch_asa_ez_foot_left_tall_p80")


@model
def carbon_arch_asa_ez_foot_right_tall_p80():
    """EZ Tall (+80 mm -> 498 mm arch) Right (-Y) Lower Foot (fits 256 x 256 mm bed diagonally)."""
    return _make_printable_ez_foot(80.0, -1.0, "carbon_arch_asa_ez_foot_right_tall_p80")


if __name__ == "__main__":
    carbon_arch_asa_ez_foot_left()
    carbon_arch_asa_ez_foot_right()
    carbon_arch_asa_ez_foot_left_tall_p20()
    carbon_arch_asa_ez_foot_right_tall_p20()
    carbon_arch_asa_ez_foot_left_tall_p40()
    carbon_arch_asa_ez_foot_right_tall_p40()
    carbon_arch_asa_ez_foot_left_tall_p60()
    carbon_arch_asa_ez_foot_right_tall_p60()
    carbon_arch_asa_ez_foot_left_tall_p80()
    carbon_arch_asa_ez_foot_right_tall_p80()
