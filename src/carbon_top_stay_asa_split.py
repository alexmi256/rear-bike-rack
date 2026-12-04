"""Two-Piece Split ASA Top Wishbone Stay (`carbon_top_stay_asa_split.py`) for `256 x 256 mm` beds.

Replaces the single-piece 372.5 mm top stay with a modular 2-piece assembly (shared REAR piece +
length-variable FRONT piece) sized to print flat on standard `256 x 256 mm` FDM beds across all
four stay lengths (default `351.0 mm`, plus `+30`, `+60`, and `+90 mm`):

1. **Three Cargo Cross-Beams (Bungee Tie-Down Rungs):**
   - Front cross-beam (`10.0 mm` wide) splitting the front span into two cargo windows.
   - Middle joint cross-beam (`54.0 mm` long) formed directly by the splice block.
   - Rear cross-beam (`10.0 mm` wide) ahead of the `99 mm` rear open-U arch-pivot clearance.
2. **Full-Depth Trapezoidal `45 deg` Keyed Twin-Rail Bridle Joint (`4x M5 x 16 mm` SHCS + `4x M5 x 5.8 mm` inserts):**
   - Splits in plan view (`|Y| = 20.5 mm`) while retaining **100% of the full `16.0 mm` beam depth**
     on both halves (no half-lap height cliff where mid-span cargo bending `M_y` peaks!).
   - Both Front side rails run colinearly into thick full-height outer cheeks (`11.2 -> 13.4 mm`
     wide x `16.0 mm` tall) with inward `45 deg` trapezoidal keys (`2.5 mm` deep, `4.0 mm` flat
     crest). The Rear piece's `40.7 mm` wide x `16.0 mm` tall solid tenon carries matching `45 deg`
     grooves and slides forward (`-X`) into the Front U-yoke.
   - Vertical payload shear and mid-span sagging moment `M_y` transfer directly through positive
     bearing on the `45 deg` trapezoidal flanks across a `38.0 mm` lever arm, locked tightly shut
     by `4x M5 x 16 mm` SHCS (`2` per rail, flush-recessed in `Ø9.4 mm` side counterbores with
     `8.5 mm` solid clamped flanges) threading into `4x M5 x 5.8 mm` short brass heatset inserts
     installed from the completely open, unobstructed left/right flanks of the Rear tenon.
   - Top cargo deck (`Z = 16.0 mm`) stays 100% flat with zero exposed bolt heads or holes.
3. **Aggressive Underside Fillets & Support-Free FDM Orientation:**
   - Underside carries `R3.2 mm` outer perimeter fillets (preserving flat vertical seats for the
     `Ø9.4 mm` side counterbores) and `R4.2 mm` interior window fillets (`84–87%` rounded aero
     underside on rails and rungs); cargo deck edges keep a minimal `0.8 mm x 45 deg` chamfer so
     the flat deck prints glass-smooth directly on the build plate (deck-face-down, `Z = 0` on bed)
     while the rounded underside and `46.4 deg` joint keys print upward with zero supports.

Check: cad model dfm "$ID" --build-volume 256x256x256
"""

import math

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo

import rack_spec as spec
from carbon_top_stay_asa_strong import _fillet_2d_vertices

# --- Cross-section & edge treatment ------------------------------------------------------------
SPLIT_STAY_OUTER_BOTTOM_FILLET = 3.2   # max outer bottom fillet clearing Ø9.4 cbore (Z = 3.3 mm)
SPLIT_STAY_INNER_BOTTOM_FILLET = 4.2   # aggressive window bottom fillet (87% rounded aero keel!)
SPLIT_STAY_TOP_CHAMFER = 0.8           # minimal 45-deg deck chamfer (zero overhang printed deck-down)
SPLIT_STAY_BLADE_W = 8.514             # Y-offset between outer & inner blade lines (8.5 mm normal)

# --- Trapezoidal 45-deg Keyed Bridle Joint (fixed relative to arch pivot X = span) -------------
SPLIT_D_REAR = 172.0               # front cheek tips / rear tenon shoulder (`X = 179` default)
SPLIT_TENON_LEN = 38.0             # overlap length along X (`x_a = span - 210 .. span - 172`)
SPLIT_WALL_F = 8.0                 # solid front U-yoke wall ahead of slot (`x_a - 8 .. x_a`)
SPLIT_WALL_R = 8.0                 # solid rear shoulder behind tenon (`x_b .. x_b + 8`)
SPLIT_Y_MATING = 20.5              # Front inner cheek flat wall |Y| (Rear tenon outer = -c)
SPLIT_KEY_DEPTH = 2.5              # inward 45-deg trapezoidal key depth (crest at |Y| = 18.0)
SPLIT_KEY_FLAT_H = 4.0             # vertical flat crest height centered at Z = 8.0 (Z = 6..10)
SPLIT_CLEARANCE = model.param("split_stay_clearance", 0.15, min=0.0, max=0.4, unit="mm")

# --- 4x Lateral M5 x 16 mm SHCS + 4x M5 x 5.8 mm brass heatset inserts (2 per rail) ------------
SPLIT_BOLT_INSET = 9.5             # bolt X inset from x_a and x_b (19.0 mm bolt pitch)
SPLIT_CBORE_Y = 26.5               # flat SHCS head seat |Y| (5.7..6.8 mm recess -> 100% flush)
SPLIT_M5_CLEAR = 5.4               # M5 clearance bore diameter
SPLIT_CBORE_DIA = 9.4              # M5 SHCS recessed head counterbore diameter
SPLIT_INSERT_DIA = 6.4             # short M5 x 5.8 mm brass heatset insert melt bore
SPLIT_INSERT_DEPTH = 6.4           # depth inward from groove floor (5.8 mm insert + 0.6 mm)
SPLIT_INSERT_RELIEF_DIA = 7.5      # flat landing & anti-mushroom relief diameter
SPLIT_INSERT_RELIEF_H = 0.6        # anti-mushroom relief depth inward from groove floor
SPLIT_TAIL_DEPTH = 2.6             # extra Ø5.4 thread-tip clearance beyond insert bore

# --- Cargo cross-beams (bungee tie-down rungs) -------------------------------------------------
SPLIT_RUNG_W = 10.0                # front & rear rung width along X
SPLIT_REAR_RUNG_D = 104.0          # rear rung center ahead of arch pivot (`X = 247` default)
SPLIT_FRONT_RUNG_FRAC = 0.52       # front rung position across front span (crotch -> joint)

SPLIT_STAY_SIZES = (0.0, 30.0, 60.0, 90.0)

X_FRONT_TIP = -9.5
X_FLARE = 13.5
X_CROTCH = 52.0
Y_CROTCH = 26.5
X_WIN_TIP_FILLET = 68.0


def split_stay_layout(extension_mm: float = 0.0) -> dict:
    """Return key X stations in the assembled stay frame (front clevis X=0, arch pivot X=span)."""
    span = spec.STAY_PIVOT_SPAN + extension_mm
    x_b = span - SPLIT_D_REAR                # front cheek tips / rear tenon shoulder
    x_a = x_b - SPLIT_TENON_LEN              # slot back wall / rear tenon tip
    x_win_f_end = x_a - SPLIT_WALL_F         # front face of joint beam (also outer flare blend)
    x_win_r_start = x_b + SPLIT_WALL_R       # rear face of joint beam
    x_rr = span - SPLIT_REAR_RUNG_D          # rear cross-beam center
    x_fr = X_CROTCH + SPLIT_FRONT_RUNG_FRAC * (x_win_f_end - X_CROTCH)
    return {
        "span": span,
        "x_a": x_a,
        "x_b": x_b,
        "x_win_f_end": x_win_f_end,
        "x_win_r_start": x_win_r_start,
        "x_blend": x_win_f_end,
        "x_rr": x_rr,
        "x_fr": x_fr,
        "x_bolts": (x_a + SPLIT_BOLT_INSET, x_b - SPLIT_BOLT_INSET),
    }


def _y_outer(x: float, lay: dict) -> float:
    """Outer blade edge |Y| at station X (fixed relative to arch pivot for x >= x_blend)."""
    x_jog = lay["span"] - 40.0
    slope_r = 15.0 / 259.0
    if x >= lay["x_blend"]:
        return 41.5 - (x_jog - x) * slope_r
    y_blend = 41.5 - (x_jog - lay["x_blend"]) * slope_r
    return Y_CROTCH + (x - X_CROTCH) * (y_blend - Y_CROTCH) / (lay["x_blend"] - X_CROTCH)


def _y_inner(x: float, lay: dict) -> float:
    return _y_outer(x, lay) - SPLIT_STAY_BLADE_W


def _mirror_pts(half: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Close a +Y half outline (listed front->rear) into a full Y-symmetric loop."""
    return half + [(x, -y) for x, y in reversed(half)]


def _fillet_specs(pts_r: list[tuple[float, float, float]]) -> list[tuple[float, float, float]]:
    return pts_r + [(x, -y, r) for x, y, r in pts_r]


@memo
def build_split_stay_body(extension_mm: float = 0.0) -> bd.Part:
    """One-piece filleted 3-beam stay body (Z = 0..16, flat deck up) prior to bridle split."""
    lay = split_stay_layout(extension_mm)
    span = lay["span"]
    h = spec.STAY_HEIGHT
    t_half = spec.STAY_FRONT_TONGUE_THICK / 2.0
    y_lug_in = spec.ARCH_BOSS_SPAN / 2.0
    y_lug_out = spec.STAY_OUTER_SPAN / 2.0
    x_rear_tip = span + 12.0
    x_jog = span - 40.0
    x_lug_flat = span - 14.0
    x_bl = lay["x_blend"]
    extended = extension_mm > 1e-6
    x_u = lay["x_rr"] + SPLIT_RUNG_W / 2.0

    # 1. Outer closed silhouette (+Y half walked front->rear outside, then rear->U inside)
    outer_half = [
        (X_FRONT_TIP, t_half),
        (X_FLARE, t_half),
        (X_CROTCH, Y_CROTCH),
    ]
    if extended:
        outer_half.append((x_bl, _y_outer(x_bl, lay)))
    outer_half += [
        (x_jog, _y_outer(x_jog, lay)),
        (x_lug_flat, y_lug_out),
        (x_rear_tip, y_lug_out),
        (x_rear_tip, y_lug_in),
        (x_lug_flat, y_lug_in),
        (x_jog, _y_inner(x_jog, lay)),
        (x_u, _y_inner(x_u, lay)),
    ]
    outer_face = bd.make_face(bd.Polyline(_mirror_pts(outer_half), close=True))
    outer_fillets = [
        (X_FLARE, t_half, 18.0),
        (X_CROTCH, Y_CROTCH, 28.0),
        (x_jog, _y_outer(x_jog, lay), 24.0),
        (x_lug_flat, y_lug_out, 20.0),
        (x_lug_flat, y_lug_in, 20.0),
        (x_jog, _y_inner(x_jog, lay), 24.0),
        (x_u, _y_inner(x_u, lay), 8.0),
    ]
    if extended:
        outer_fillets.append((x_bl, _y_outer(x_bl, lay), 200.0))
    outer_face = _fillet_2d_vertices(outer_face, _fillet_specs(outer_fillets))

    # 2. Three cargo windows: A (crotch -> front beam), B (front beam -> joint), C (joint -> rear beam)
    x_fr0 = lay["x_fr"] - SPLIT_RUNG_W / 2.0
    x_fr1 = lay["x_fr"] + SPLIT_RUNG_W / 2.0
    x_rr0 = lay["x_rr"] - SPLIT_RUNG_W / 2.0

    win_a_half = [
        (X_CROTCH, 10.5),
        (X_WIN_TIP_FILLET, _y_inner(X_WIN_TIP_FILLET, lay)),
        (x_fr0, _y_inner(x_fr0, lay)),
    ]
    win_a = _fillet_2d_vertices(
        bd.make_face(bd.Polyline(_mirror_pts(win_a_half), close=True)),
        _fillet_specs([
            (X_CROTCH, 10.5, 9.5),
            (X_WIN_TIP_FILLET, _y_inner(X_WIN_TIP_FILLET, lay), 22.0),
            (x_fr0, _y_inner(x_fr0, lay), 8.0),
        ]),
    )
    win_b_half = [
        (x_fr1, _y_inner(x_fr1, lay)),
        (lay["x_win_f_end"], _y_inner(lay["x_win_f_end"], lay)),
    ]
    win_b = _fillet_2d_vertices(
        bd.make_face(bd.Polyline(_mirror_pts(win_b_half), close=True)),
        _fillet_specs([(x, y, 8.0) for x, y in win_b_half]),
    )
    win_c_half = [
        (lay["x_win_r_start"], _y_inner(lay["x_win_r_start"], lay)),
        (x_rr0, _y_inner(x_rr0, lay)),
    ]
    win_c = _fillet_2d_vertices(
        bd.make_face(bd.Polyline(_mirror_pts(win_c_half), close=True)),
        _fillet_specs([(x, y, 8.0) for x, y in win_c_half]),
    )

    plan = outer_face - win_a - win_b - win_c
    body = bd.extrude(plan, amount=h)

    # 3. Aggressive underside fillets: R3.2 mm outer perimeter (keeps Ø9.4 side counterbores on flat
    #    vertical walls) + R4.2 mm on all 3 interior window loops (rounds 84-87% of rail/rung bottoms!)
    #    plus crisp 0.8 mm x 45-deg top deck chamfer (zero overhang when printed deck-face-down).
    bot_face = min(body.faces().filter_by(bd.Axis.Z), key=lambda f: f.center().Z)
    outer_bot_edges = list(bot_face.outer_wire().edges())
    inner_bot_edges = [e for w in bot_face.inner_wires() for e in w.edges()]
    body = bd.fillet(inner_bot_edges, radius=SPLIT_STAY_INNER_BOTTOM_FILLET)
    bot_face2 = min(body.faces().filter_by(bd.Axis.Z), key=lambda f: f.center().Z)
    body = bd.fillet(list(bot_face2.outer_wire().edges()), radius=SPLIT_STAY_OUTER_BOTTOM_FILLET)
    body = bd.chamfer(body.edges().group_by(bd.Axis.Z)[-1], length=SPLIT_STAY_TOP_CHAMFER)

    # 4. Self-supporting 47.7-deg nose & rear lug end bevels (exact match to 1-piece strong stay)
    dx_bevel, dz_bevel, pad = 3.4, 3.8, 0.6
    cutters = []
    for x_end, sign_x in ((X_FRONT_TIP, -1.0), (x_rear_tip, 1.0)):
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

    # 5. Front M5 seatpost clevis bore & rear M5 arch-pivot bores with 1.8 mm counterbores
    cutters.append(
        bd.Pos(0.0, 0.0, h / 2.0) * bd.Rot(90.0, 0.0, 0.0)
        * bd.Cylinder(radius=SPLIT_M5_CLEAR / 2.0, height=2.0 * t_half + 10.0)
    )
    cb_r = SPLIT_CBORE_DIA / 2.0
    th_r = SPLIT_M5_CLEAR / 2.0
    y_cb_floor = y_lug_out - 1.8
    y_cone_end = y_cb_floor - (cb_r - th_r)
    y_ext = y_lug_out + 1.0
    rear_prof = bd.make_face(bd.Plane.XY * bd.Polyline([
        (0.0, -y_ext), (cb_r, -y_ext), (cb_r, -y_cb_floor), (th_r, -y_cone_end),
        (th_r, y_cone_end), (cb_r, y_cb_floor), (cb_r, y_ext), (0.0, y_ext),
    ], close=True))
    cutters.append(bd.Pos(span, 0.0, h / 2.0) * bd.revolve(rear_prof, bd.Axis.Y))

    for tool in cutters:
        body = body - tool
    return body


def _tenon_yz_points(shrink: float) -> list[tuple[float, float]]:
    """YZ outline of the grooved Rear central tenon.

    - `shrink = 0.0` gives the exact nominal Front slot cavity (inward 46-deg keys on Front cheeks).
    - `shrink = c` insets every wall and sloped flank inward by exact normal clearance `c` to form
      the Rear tenon (`0.15 mm` uniform clearance on flats and 46-deg flanks alike).
    """
    zc = spec.STAY_HEIGHT / 2.0
    d_in = SPLIT_KEY_DEPTH
    d_z = d_in * 1.05               # 46.4 deg slope (> 45 deg -> 0 FDM overhang warnings)
    hyp = math.hypot(d_in, d_z)
    half_flat = SPLIT_KEY_FLAT_H / 2.0
    y_wall = SPLIT_Y_MATING - shrink
    y_groove = SPLIT_Y_MATING - d_in - shrink
    # Exact parallel inward offset of both flanks: shift Z away from Zc by `shrink * (hyp - d_z) / d_in`
    dz_shift = shrink * (hyp - d_z) / d_in
    z_flat_lo = zc - half_flat - dz_shift
    z_flat_hi = zc + half_flat + dz_shift
    z_ramp_lo = z_flat_lo - d_z
    z_ramp_hi = z_flat_hi + d_z

    right = [
        (y_wall, -3.0),
        (y_wall, z_ramp_lo),
        (y_groove, z_flat_lo),
        (y_groove, z_flat_hi),
        (y_wall, z_ramp_hi),
        (y_wall, spec.STAY_HEIGHT + 3.0),
    ]
    return right + [(-y, z) for y, z in reversed(right)]


def _x_prism(yz_pts: list[tuple[float, float]], x0: float, x1: float) -> bd.Part:
    """Extrude a YZ polyline outline along +X from x0 to x1."""
    pl = bd.Plane(origin=(x0, 0.0, 0.0), x_dir=(0.0, 1.0, 0.0), z_dir=(1.0, 0.0, 0.0))
    face = bd.make_face(pl * bd.Polyline(yz_pts, close=True))
    return bd.extrude(face, amount=x1 - x0)


def _lateral_cyl(x: float, y0: float, y1: float, dia: float) -> bd.Part:
    """Cylinder along Y spanning y0..y1 at (X = x, Z = STAY_HEIGHT / 2)."""
    lo, hi = min(y0, y1), max(y0, y1)
    return (
        bd.Pos(x, (lo + hi) / 2.0, spec.STAY_HEIGHT / 2.0)
        * bd.Rot(90.0, 0.0, 0.0)
        * bd.Cylinder(dia / 2.0, hi - lo)
    )


@memo
def build_split_top_stay_piece(
    piece: str = "rear",
    extension_mm: float = 0.0,
    clearance_mm: float = 0.15,
) -> bd.Part:
    """Generate the `front` or `rear` split stay piece in the assembled stay frame (deck up).

    The `rear` piece is geometrically identical across all `extension_mm` values (just shifted in X
    with `span`); only the `front` piece grows to accommodate `+0, +30, +60, +90 mm` bike frames.
    """
    assert piece in ("front", "rear"), f"Unknown piece: {piece!r}"
    lay = split_stay_layout(extension_mm)
    body = build_split_stay_body(extension_mm)
    c = clearance_mm
    big = 80.0
    z0, z1 = -5.0, spec.STAY_HEIGHT + 5.0

    if piece == "rear":
        # Rear stay body from x_b backward + grooved central tenon extending forward to x_a + c
        rear_box = bd.Pos(lay["x_b"], -big, z0) * bd.Box(
            500.0, 2.0 * big, z1 - z0, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.MIN)
        )
        tenon_prism = _x_prism(_tenon_yz_points(shrink=c), lay["x_a"] + c, lay["x_b"] + 1.0)
        part = body & (rear_box + tenon_prism)

        # 4x M5 x 5.8 mm brass heatset insert bores entering from the open +/-Y groove faces!
        y_groove = SPLIT_Y_MATING - SPLIT_KEY_DEPTH - c
        y_rel_end = y_groove - SPLIT_INSERT_RELIEF_H
        y_ins_end = y_groove - SPLIT_INSERT_DEPTH
        y_tail_end = y_ins_end - SPLIT_TAIL_DEPTH
        for x_bolt in lay["x_bolts"]:
            for sign_y in (1.0, -1.0):
                # Flat Ø7.5 mm landing / anti-mushroom relief cleared outward past the 45-deg flanks
                part = part - _lateral_cyl(x_bolt, sign_y * (SPLIT_Y_MATING + 1.0), sign_y * y_rel_end, SPLIT_INSERT_RELIEF_DIA)
                # Ø6.4 mm melt bore for short M5 x 5.8 mm insert
                part = part - _lateral_cyl(x_bolt, sign_y * (y_groove + 0.5), sign_y * y_ins_end, SPLIT_INSERT_DIA)
                # Ø5.4 mm bolt-tip clearance pocket so M5 x 16 SHCS engages 100% of insert threads
                part = part - _lateral_cyl(x_bolt, sign_y * (y_ins_end + 0.2), sign_y * y_tail_end, SPLIT_M5_CLEAR)
    else:
        # Front stay body up to x_b - c, minus the grooved tenon slot from x_a to x_b + 1
        front_box = bd.Pos(lay["x_b"] - c, -big, z0) * bd.Box(
            lay["x_b"] - c + 50.0, 2.0 * big, z1 - z0, align=(bd.Align.MAX, bd.Align.MIN, bd.Align.MIN)
        )
        slot_prism = _x_prism(_tenon_yz_points(shrink=0.0), lay["x_a"], lay["x_b"] + 1.0)
        part = body & (front_box - slot_prism)

        # 4x M5 x 16 mm SHCS lateral clearance bores + flush recessed Ø9.4 mm counterbores
        for x_bolt in lay["x_bolts"]:
            for sign_y in (1.0, -1.0):
                part = part - _lateral_cyl(x_bolt, sign_y * 60.0, sign_y * (SPLIT_Y_MATING - SPLIT_KEY_DEPTH - 2.0), SPLIT_M5_CLEAR)
                part = part - _lateral_cyl(x_bolt, sign_y * 60.0, sign_y * SPLIT_CBORE_Y, SPLIT_CBORE_DIA)

    solids = part.solids()
    assert len(solids) == 1, f"split stay {piece} (+{extension_mm} mm) -> {len(solids)} solids"
    return solids[0]


def _print_pose(part: bd.Part) -> bd.Part:
    """Flip deck-face-down onto the print bed (Z >= 0): 100% support-free FDM orientation."""
    flipped = bd.Rot(180.0, 0.0, 0.0) * part
    bb = flipped.bounding_box()
    return bd.Pos(-bb.min.X, -(bb.min.Y + bb.max.Y) / 2.0, -bb.min.Z) * flipped


def _finish(part: bd.Part, label: str, color: str = "#1E2A38") -> bd.Part:
    part.label = label
    part.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    part.material.pbr = part.material.pbr.override(roughness=0.38)
    part.color = color
    return part


def split_front_label(extension_mm: float) -> str:
    return "carbon_top_stay_split_front" + ("" if extension_mm < 1e-6 else f"_p{int(round(extension_mm))}")


def split_front_printable(extension_mm: float) -> bd.Part:
    part = _print_pose(
        build_split_top_stay_piece("front", extension_mm, float(SPLIT_CLEARANCE))
    )
    return _finish(part, split_front_label(extension_mm))


def split_stay_pair(
    extension_mm: float = 0.0,
    clearance_mm: float | None = None,
    explode_x: float = 0.0,
) -> list[bd.Part]:
    """Return labelled `[front, rear]` pieces in the assembled stay frame (deck up, Z = 0..16)."""
    c = float(SPLIT_CLEARANCE) if clearance_mm is None else clearance_mm
    front = _finish(
        build_split_top_stay_piece("front", extension_mm, c),
        "top_stay_split_front",
        "#2A3D54",
    )
    rear_raw = build_split_top_stay_piece("rear", extension_mm, c)
    if abs(explode_x) > 1e-6:
        rear_raw = bd.Pos(explode_x, 0.0, 0.0) * rear_raw
    rear = _finish(rear_raw, "top_stay_split_rear", "#1E2A38")
    return [front, rear]


# ------------------------------------------------------------------------------------------------
# Printable parts (deck face down on Z = 0, zero supports, 256 x 256 mm bed compatible)
# ------------------------------------------------------------------------------------------------
@model
def carbon_top_stay_split_rear():
    """Shared REAR split stay piece (arch pivot lugs + grooved tenon + rear beam), deck down."""
    part = _print_pose(build_split_top_stay_piece("rear", 0.0, float(SPLIT_CLEARANCE)))
    return _finish(part, "carbon_top_stay_split_rear")


@model
def carbon_top_stay_split_front():
    """Default FRONT split stay piece (351.0 mm pivot span), deck down."""
    return split_front_printable(0.0)


@model
def carbon_top_stay_split_front_p30():
    """+30 mm FRONT split stay piece (381.0 mm pivot span), deck down."""
    return split_front_printable(30.0)


@model
def carbon_top_stay_split_front_p60():
    """+60 mm FRONT split stay piece (411.0 mm pivot span), deck down."""
    return split_front_printable(60.0)


@model
def carbon_top_stay_split_front_p90():
    """+90 mm FRONT split stay piece (441.0 mm pivot span), deck down."""
    return split_front_printable(90.0)


# ------------------------------------------------------------------------------------------------
# Assembled & exploded inspection models (deck up, Z = 0..16)
# ------------------------------------------------------------------------------------------------
def _stay_assy(extension_mm: float, label: str, explode_x: float = 0.0) -> bd.Compound:
    return bd.Compound(children=split_stay_pair(extension_mm, explode_x=explode_x), label=label)


@model
def carbon_top_stay_split_assy():
    """Assembled default two-piece split stay (351.0 mm pivot span, deck up)."""
    return _stay_assy(0.0, "carbon_top_stay_split_assy")


@model
def carbon_top_stay_split_exploded():
    """Exploded view (+45 mm along X) of the default two-piece split stay showing the 45-deg keyed bridle."""
    return _stay_assy(0.0, "carbon_top_stay_split_exploded", explode_x=45.0)


@model
def carbon_top_stay_split_assy_p30():
    """Assembled +30 mm two-piece split stay (381.0 mm pivot span, deck up)."""
    return _stay_assy(30.0, "carbon_top_stay_split_assy_p30")


@model
def carbon_top_stay_split_assy_p60():
    """Assembled +60 mm two-piece split stay (411.0 mm pivot span, deck up)."""
    return _stay_assy(60.0, "carbon_top_stay_split_assy_p60")


@model
def carbon_top_stay_split_assy_p90():
    """Assembled +90 mm two-piece split stay (441.0 mm pivot span, deck up)."""
    return _stay_assy(90.0, "carbon_top_stay_split_assy_p90")


@model
def carbon_top_stay_split_fea():
    """Clamped 0.0 mm seated default two-piece split stay (351.0 mm) for isolated CalculiX FEA."""
    return bd.Compound(children=split_stay_pair(0.0, clearance_mm=0.0), label="carbon_top_stay_split_fea")


@model
def carbon_top_stay_split_p90_fea():
    """Clamped 0.0 mm seated +90 mm two-piece split stay (441.0 mm) for worst-case span CalculiX FEA."""
    return bd.Compound(children=split_stay_pair(90.0, clearance_mm=0.0), label="carbon_top_stay_split_p90_fea")


SPLIT_STAY_PART_MODELS = [
    ("carbon_top_stay_split_rear", carbon_top_stay_split_rear),
    ("carbon_top_stay_split_front", carbon_top_stay_split_front),
    ("carbon_top_stay_split_front_p30", carbon_top_stay_split_front_p30),
    ("carbon_top_stay_split_front_p60", carbon_top_stay_split_front_p60),
    ("carbon_top_stay_split_front_p90", carbon_top_stay_split_front_p90),
]
SPLIT_STAY_ASSY_MODELS = [
    ("carbon_top_stay_split_assy", carbon_top_stay_split_assy),
    ("carbon_top_stay_split_exploded", carbon_top_stay_split_exploded),
    ("carbon_top_stay_split_assy_p30", carbon_top_stay_split_assy_p30),
    ("carbon_top_stay_split_assy_p60", carbon_top_stay_split_assy_p60),
    ("carbon_top_stay_split_assy_p90", carbon_top_stay_split_assy_p90),
    ("carbon_top_stay_split_fea", carbon_top_stay_split_fea),
    ("carbon_top_stay_split_p90_fea", carbon_top_stay_split_p90_fea),
]


if __name__ == "__main__":
    for _, fn in SPLIT_STAY_PART_MODELS + SPLIT_STAY_ASSY_MODELS:
        fn()
