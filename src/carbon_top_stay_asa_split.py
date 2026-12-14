"""Two-Piece Split ASA Top Wishbone Stay (`carbon_top_stay_asa_split.py`) for `256 x 256 mm` beds.

Replaces the single-piece 372.5 mm top stay with a modular 2-piece assembly (shared REAR piece +
length-variable FRONT piece) sized to print flat on standard `256 x 256 mm` FDM beds across all
four stay lengths (default `351.0 mm`, plus `+30`, `+60`, and `+90 mm`):

1. **Three Cargo Cross-Beams with Smooth Downward-Arching Wave Hook Valleys:**
   - Front cross-beam (`10.0 mm` wide) splitting the front span into two cargo windows, sculpted
     into a smooth **2-valley downward wave** (`Y = +/-8.0 mm`, `16.0 mm` pitch).
   - Middle joint cross-beam (`54.0 mm` long) formed directly by the splice block.
   - Rear cross-beam (`10.0 mm` wide) ahead of the `99 mm` rear open-U arch-pivot clearance,
     sculpted into a smooth **3-valley downward wave** (`Y = -16.0, 0.0, +16.0 mm`, matching `16.0 mm` pitch).
   - Both top and bottom surfaces use smooth G1-continuous bi-arc wave curves (zero sharp corners):
     valleys dip **`6.0 mm`** below the flat `Z = 16.0 mm` cargo shelf (`Z = 10.0 mm`, `~R4.7 mm` smooth
     valley radius / `~15.2 mm` wave opening clearing `10 mm`-wide × `5–6 mm`-thick bungee hooks
     below the shelf) with soft rounded crests (`~R3.1 mm`, `0.8 mm` flat bed-contact lands at `Z = 16.0 mm`)
     and a matching `R4.2/R3.2 mm` rounded downward wave belly (`Z = -3.0 mm` at valleys, `~13.0 mm`
     continuous rung thickness). One unified `0.8 mm` chamfer sweeps continuously across deck and waves.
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
   - Top cargo deck (`Z = 16.0 mm`) stays flat with zero exposed bolt heads, and the Rear tenon's
     low-stress central core carries a sculpted **`22.0 × 12.0 mm` pill bungee/strap pass-through
     slot** (`R6.0 mm` ends, `R4.2 mm` rounded underside fillet, and a support-free `1.6 mm × 45 deg`
     deck chamfer blended via an `R2.0 mm` throat fillet), maintaining `>= 3.0 mm` solid wall to the
     `Ø5.4 mm` bolt-tip pockets and `>= 5.5 mm` solid wall to the `Ø6.4 mm` heatset insert bores.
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

# --- Central Splice Bungee Tie-Down Pill Slot (Rear Tenon Core) --------------------------------
SPLIT_BUNGEE_HOLE_LEN = 22.0       # longitudinal pill length along X (16.0 mm margin to Win B & C)
SPLIT_BUNGEE_HOLE_W = 12.0         # lateral pill width along Y (>= 3.0 mm wall to Ø5.4 tails, >= 5.5 mm to Ø6.4 inserts)
SPLIT_BUNGEE_HOLE_R = 6.0          # end corner radius (W/2 -> pure pill; > R4.2 bottom fillet)
SPLIT_BUNGEE_TOP_CHAMFER = 1.6     # 45-deg bed-side deck chamfer (zero overhang printed deck-down)
SPLIT_BUNGEE_THROAT_FILLET = 2.0   # smooth 45->90 deg inner throat blend (all angles >= 45 deg)

# --- Cargo cross-beams (wavy bungee tie-down rungs) --------------------------------------------
SPLIT_RUNG_W = 10.0                # front & rear rung width along X
SPLIT_RUNG_CORNER_FILLET = 4.6     # 2D window corner fillet at rungs (> R4.2 bottom fillet!)
SPLIT_REAR_RUNG_D = 104.0          # rear rung center ahead of arch pivot (`X = 247` default)
SPLIT_FRONT_RUNG_FRAC = 0.52       # front rung position across front span (crotch -> joint)

# Downward-arching smooth bi-arc wave cross-beams (2 valleys on front beam, 3 valleys on rear
# beam) — 6.0 mm deep smooth curved hook cradles matching the flowing underside curvature,
# keeping clipped bungee hooks recessed below the flat Z = 16.0 mm cargo shelf.
SPLIT_WAVE_N_FRONT = 2             # 2 hook valleys on front rung (symmetric Y = +/-7.55 mm)
SPLIT_WAVE_N_REAR = 3              # 3 hook valleys on rear rung (symmetric Y = -15.6, 0, +15.6 mm)
SPLIT_WAVE_PITCH_FRONT = 15.1      # front valley pitch (exact inner/outer slope symmetry)
SPLIT_WAVE_PITCH_REAR = 15.6       # rear valley pitch (exact inner/outer slope symmetry)
SPLIT_WAVE_TOP_DROP = 6.0          # smooth valley depth below Z = 16.0 mm flat cargo shelf
SPLIT_WAVE_CREST_FLAT = 0.5        # subtle flat crest land at Z = 16.0 (bed adhesion & zero pinch)
SPLIT_WAVE_VALLEY_FRAC = 0.70      # broad smooth ~R5.4 mm cradle (>10 mm wide) into soft R2.3 crests
SPLIT_WAVE_BOT_DROP = 3.0          # smooth downward wave belly below Z = 0 (~13.0 mm rung depth)
SPLIT_WAVE_BOT_CREST_DROP = 0.8    # subtle underside dip at inner crests (continuous rolling wave)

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


def _wave_valley_centers(n_valleys: int, pitch: float | None = None) -> list[float]:
    """Symmetric Y centers for `n_valleys` bungee-hook wave pockets."""
    if pitch is None:
        pitch = SPLIT_WAVE_PITCH_FRONT if n_valleys == SPLIT_WAVE_N_FRONT else SPLIT_WAVE_PITCH_REAR
    return [(i - (n_valleys - 1) / 2.0) * pitch for i in range(n_valleys)]


def _wave_pocket_cutters(
    x_center: float, n_valleys: int, y_end: float, h: float
) -> list[bd.Part]:
    """Return X-extruded smooth G1 bi-arc wave valley cutters across a cross-beam.

    Uses the exact same smooth tangent-continuous bi-arc wave language as the underside belly:
    each valley drops `SPLIT_WAVE_TOP_DROP` (6.0 mm) below `Z = h` with zero sharp corners,
    leaving a crisp `SPLIT_WAVE_CREST_FLAT` (0.8 mm) flat landing at `Z = h` on inner crests
    for clean deck-down print bed adhesion and zero OCCT tangent pinches.
    """
    centers = _wave_valley_centers(n_valleys)
    z_val = h - SPLIT_WAVE_TOP_DROP
    z_over = h + 2.5
    half_flat = SPLIT_WAVE_CREST_FLAT / 2.0
    vf = SPLIT_WAVE_VALLEY_FRAC

    x0 = x_center - SPLIT_RUNG_W / 2.0 - 2.0
    x_len = SPLIT_RUNG_W + 4.0
    pl = bd.Plane(origin=(x0, 0.0, 0.0), x_dir=(0.0, 1.0, 0.0), z_dir=(1.0, 0.0, 0.0))

    cutters = []
    for i, yc in enumerate(centers):
        y_left = -y_end if i == 0 else 0.5 * (centers[i - 1] + yc) + half_flat
        y_right = y_end if i == len(centers) - 1 else 0.5 * (yc + centers[i + 1]) - half_flat

        # Left crest (y_left, h) -> valley (yc, z_val): valley arc is second arc (1 - vf -> vf)
        left_arcs = _biarc_edges(y_left, h, yc, z_val, frac0=1.0 - vf)
        # Valley (yc, z_val) -> right crest (y_right, h): valley arc is first arc (vf)
        right_arcs = _biarc_edges(yc, z_val, y_right, h, frac0=vf)

        wire = bd.Wire(
            left_arcs
            + right_arcs
            + [
                bd.Edge.make_line(bd.Vector(y_right, h, 0.0), bd.Vector(y_right, z_over, 0.0)),
                bd.Edge.make_line(bd.Vector(y_right, z_over, 0.0), bd.Vector(y_left, z_over, 0.0)),
                bd.Edge.make_line(bd.Vector(y_left, z_over, 0.0), bd.Vector(y_left, h, 0.0)),
            ]
        )
        cutters.append(bd.extrude(bd.make_face(pl * wire), amount=x_len))
    return cutters


def _biarc_edges(
    y0: float, z0: float, y1: float, z1: float, frac0: float = 0.5
) -> list[bd.Edge]:
    """Two G1-tangent circular arcs connecting `(y0, z0)` to `(y1, z1)` with horizontal tangents."""
    dy = y1 - y0
    dz = z1 - z0
    h = abs(dz)
    sgn = 1.0 if dz > 0.0 else -1.0
    r_sum = (dy * dy + h * h) / (2.0 * h)
    r0 = frac0 * r_sum
    r1 = (1.0 - frac0) * r_sum
    phi = math.acos(max(-1.0, min(1.0, 1.0 - h / r_sum)))

    p0 = bd.Vector(y0, z0, 0.0)
    pm = bd.Vector(y0 + frac0 * dy, z0 + sgn * frac0 * h, 0.0)
    p1 = bd.Vector(y1, z1, 0.0)
    mid0 = bd.Vector(
        y0 + r0 * math.sin(0.5 * phi),
        z0 + sgn * r0 * (1.0 - math.cos(0.5 * phi)),
        0.0,
    )
    mid1 = bd.Vector(
        y1 - r1 * math.sin(0.5 * phi),
        z1 - sgn * r1 * (1.0 - math.cos(0.5 * phi)),
        0.0,
    )
    return [
        bd.Edge.make_three_point_arc(p0, mid0, pm),
        bd.Edge.make_three_point_arc(pm, mid1, p1),
    ]


def _wave_belly_solid(x_center: float, n_valleys: int, y_end: float) -> bd.Part:
    """Analytical G1 bi-arc downward-arching wave underside belly (`Z <= 0`) for a cross-beam.

    Every concave-up valley arc keeps radius >= 5.2 mm (> R4.2 inner bottom fillet) and meets
    `Z = 0` horizontally at `|Y| = y_end` so underside fillets sweep cleanly across the wave.
    """
    centers = _wave_valley_centers(n_valleys)
    d_bot = SPLIT_WAVE_BOT_DROP
    d_crest = SPLIT_WAVE_BOT_CREST_DROP

    # Sequence of horizontal-tangent extrema along Y from -y_end to +y_end
    extrema: list[tuple[float, float]] = [(-y_end, 0.0)]
    for i, yc in enumerate(centers):
        extrema.append((yc, -d_bot))
        if i + 1 < len(centers):
            extrema.append((0.5 * (yc + centers[i + 1]), -d_crest))
    extrema.append((y_end, 0.0))

    bot_edges: list[bd.Edge] = []
    for idx in range(len(extrema) - 1):
        (y0, z0), (y1, z1) = extrema[idx], extrema[idx + 1]
        is_outer = idx == 0 or idx == len(extrema) - 2
        if is_outer:
            # Give the concave-up valley arc 76% of R_sum (~5.2 mm > 4.2 mm fillet radius)
            frac0 = 0.24 if z1 < z0 else 0.76
        else:
            frac0 = 0.50
        bot_edges.extend(_biarc_edges(y0, z0, y1, z1, frac0))

    z_top_overlap = 2.0
    wire = bd.Wire(bot_edges + [
        bd.Edge.make_line(bd.Vector(y_end, 0.0, 0.0), bd.Vector(y_end, z_top_overlap, 0.0)),
        bd.Edge.make_line(bd.Vector(y_end, z_top_overlap, 0.0), bd.Vector(-y_end, z_top_overlap, 0.0)),
        bd.Edge.make_line(bd.Vector(-y_end, z_top_overlap, 0.0), bd.Vector(-y_end, 0.0, 0.0)),
    ])
    x0 = x_center - SPLIT_RUNG_W / 2.0
    pl = bd.Plane(origin=(x0, 0.0, 0.0), x_dir=(0.0, 1.0, 0.0), z_dir=(1.0, 0.0, 0.0))
    return bd.extrude(bd.make_face(pl * wire), amount=SPLIT_RUNG_W)


def _edge_face_map(shape: bd.Shape) -> list[tuple[bd.Edge, list[bd.Face]]]:
    """Map every unique edge of `shape` to its adjacent faces."""
    ef: dict[bd.Edge, list[bd.Face]] = {}
    for face in shape.faces():
        for edge in face.edges():
            ef.setdefault(edge, []).append(face)
    return list(ef.items())


def _face_normal_at_edge(face: bd.Face, edge: bd.Edge) -> bd.Vector:
    """Outward face normal evaluated on `face` at the midpoint of `edge`."""
    pt = edge.position_at(0.5)
    try:
        return face.normal_at(pt)
    except Exception:
        return face.normal_at()


@memo
def build_split_stay_body(extension_mm: float = 0.0) -> bd.Part:
    """One-piece filleted 3-beam stay body (Z <= 16, flat deck up) with wavy hook cross-beams."""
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
    r_rung = SPLIT_RUNG_CORNER_FILLET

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
        (x_u, _y_inner(x_u, lay), r_rung),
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
            (x_fr0, _y_inner(x_fr0, lay), r_rung),
        ]),
    )
    win_b_half = [
        (x_fr1, _y_inner(x_fr1, lay)),
        (lay["x_win_f_end"], _y_inner(lay["x_win_f_end"], lay)),
    ]
    win_b = _fillet_2d_vertices(
        bd.make_face(bd.Polyline(_mirror_pts(win_b_half), close=True)),
        _fillet_specs([
            (x_fr1, _y_inner(x_fr1, lay), r_rung),
            (lay["x_win_f_end"], _y_inner(lay["x_win_f_end"], lay), 8.0),
        ]),
    )
    win_c_half = [
        (lay["x_win_r_start"], _y_inner(lay["x_win_r_start"], lay)),
        (x_rr0, _y_inner(x_rr0, lay)),
    ]
    win_c = _fillet_2d_vertices(
        bd.make_face(bd.Polyline(_mirror_pts(win_c_half), close=True)),
        _fillet_specs([
            (lay["x_win_r_start"], _y_inner(lay["x_win_r_start"], lay), 8.0),
            (x_rr0, _y_inner(x_rr0, lay), r_rung),
        ]),
    )

    plan = outer_face - win_a - win_b - win_c
    body = bd.extrude(plan, amount=h)

    # 3. Fuse downward-arching bi-arc wave bellies beneath front (2-wave) & rear (3-wave) rungs
    #    prior to underside filleting so R4.2 / R3.2 fillets sweep seamlessly across the waves.
    def _rung_straight_half_y(x_face: float) -> float:
        lines = [
            e for e in body.edges()
            if e.geom_type == bd.GeomType.LINE
            and abs(e.position_at(0.5).X - x_face) < 0.05
            and abs(e.position_at(0.5).Z) < 0.05
        ]
        assert len(lines) == 1, f"Expected 1 straight bottom rung edge at X={x_face}, got {len(lines)}"
        return min(abs(lines[0].bounding_box().min.Y), abs(lines[0].bounding_box().max.Y))

    y_end_fr = _rung_straight_half_y(x_fr0) - 0.5
    y_end_rr = _rung_straight_half_y(x_rr0) - 0.5
    body = body + _wave_belly_solid(lay["x_fr"], SPLIT_WAVE_N_FRONT, y_end_fr)
    body = body + _wave_belly_solid(lay["x_rr"], SPLIT_WAVE_N_REAR, y_end_rr)

    # 4. Aggressive underside fillets: R4.2 mm on all 3 interior window loops (including wavy beam
    #    undersides) + R3.2 mm on outer perimeter (preserving flat vertical seats for Ø9.4 cbore).
    #    Identify inner window loops cleanly via their X extents (x < x_u - 1 & strictly inside outer Y).
    def _is_inner_window_edge(e: bd.Edge) -> bool:
        c = e.position_at(0.5)
        if c.X <= X_CROTCH - 1.0 or c.X >= x_u - 0.5:
            return False
        return abs(c.Y) < _y_inner(c.X, lay) + 1.5

    def _collect_bottom_edges(solid: bd.Shape, inner: bool) -> list[bd.Edge]:
        selected = []
        for edge, faces in _edge_face_map(solid):
            if len(faces) != 2:
                continue
            nz = [_face_normal_at_edge(f, edge).Z for f in faces]
            has_bot = any(z < -0.25 for z in nz)
            has_vert = any(abs(z) < 0.15 for z in nz)
            if has_bot and has_vert and (_is_inner_window_edge(edge) == inner):
                selected.append(edge)
        return selected

    body = bd.fillet(_collect_bottom_edges(body, inner=True), radius=SPLIT_STAY_INNER_BOTTOM_FILLET)
    body = bd.fillet(_collect_bottom_edges(body, inner=False), radius=SPLIT_STAY_OUTER_BOTTOM_FILLET)

    # 5. Cut smooth 6.0 mm-deep G1 bi-arc wave valleys into front (2) & rear (3) cross-beams, then
    #    sweep one unified 0.8 mm x 45 deg top perimeter chamfer continuously across deck & waves.
    for cutter in (
        _wave_pocket_cutters(lay["x_fr"], SPLIT_WAVE_N_FRONT, y_end_fr, h)
        + _wave_pocket_cutters(lay["x_rr"], SPLIT_WAVE_N_REAR, y_end_rr, h)
    ):
        body = body - cutter

    rung_x_planes = (x_fr0, x_fr1, x_rr0, x_u)
    top_edges = []
    for edge, faces in _edge_face_map(body):
        if len(faces) != 2:
            continue
        ns = [_face_normal_at_edge(f, edge) for f in faces]
        if any(n.Z > 0.99 for n in ns) and any(abs(n.Z) < 0.05 for n in ns):
            top_edges.append(edge)
            continue
        c = edge.position_at(0.5)
        if (
            c.Z > 5.0
            and any(abs(c.X - rx) < 0.05 for rx in rung_x_planes)
            and any(abs(n.X) > 0.99 for n in ns)
            and any(abs(n.X) < 0.05 for n in ns)
        ):
            top_edges.append(edge)
    body = bd.chamfer(top_edges, length=SPLIT_STAY_TOP_CHAMFER)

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


def _cut_splice_bungee_hole(part: bd.Part, lay: dict) -> bd.Part:
    """Cut the filleted central bungee/strap pill pass-through in the Rear tenon core.

    Centered at the exact splice midpoint `X = 0.5 * (x_a + x_b), Y = 0`:
    - `22.0 x 12.0 mm` stadium/pill profile (`R6.0 mm` ends -> `>= 3.0 mm` solid wall to the
      `Ø5.4 mm` bolt-tip pockets and `>= 5.5 mm` to the `Ø6.4 mm` heatset insert melt bores).
    - `R4.2 mm` underside fillet matching `SPLIT_STAY_INNER_BOTTOM_FILLET` (prints upward, 0 overhang).
    - `1.6 mm x 45 deg` deck chamfer + `R2.0 mm` inner throat fillet (every point `>= 45 deg` from
      the print bed so it prints deck-down with zero sag and feels completely rounded to bungee cords).
    """
    h = spec.STAY_HEIGHT
    xc = 0.5 * (lay["x_a"] + lay["x_b"])
    hl = SPLIT_BUNGEE_HOLE_LEN / 2.0
    hw = SPLIT_BUNGEE_HOLE_W / 2.0
    r_c = SPLIT_BUNGEE_HOLE_R

    # 2D pill / rounded-rectangle cutout prism
    if abs(r_c - hw) < 1e-6:
        hole_face = bd.make_face(bd.Pos(xc, 0.0, 0.0) * bd.SlotOverall(SPLIT_BUNGEE_HOLE_LEN, SPLIT_BUNGEE_HOLE_W))
    else:
        rect = bd.make_face(bd.Pos(xc, 0.0, 0.0) * bd.Rectangle(SPLIT_BUNGEE_HOLE_LEN, SPLIT_BUNGEE_HOLE_W))
        hole_face = bd.fillet(rect.vertices(), radius=r_c)
    part = part - bd.extrude(bd.Pos(0.0, 0.0, -2.0) * hole_face, amount=h + 4.0)

    def _in_hole_xy(p: bd.Vector, pad: float = 0.5) -> bool:
        return abs(p.X - xc) <= hl + pad and abs(p.Y) <= hw + pad

    # 1. Underside R4.2 mm fillet (Z = 0.0, prints upward)
    bot_loop = [
        e for e in part.edges()
        if abs(e.position_at(0.5).Z) < 0.05 and _in_hole_xy(e.position_at(0.5))
    ]
    assert bot_loop, "Failed to locate bottom perimeter edges of splice bungee hole"
    part = bd.fillet(bot_loop, radius=SPLIT_STAY_INNER_BOTTOM_FILLET)

    # 2. Deck-side 1.6 mm x 45 deg chamfer (Z = 16.0, prints flat on build plate with zero overhang)
    top_loop = [
        e for e in part.edges()
        if abs(e.position_at(0.5).Z - h) < 0.05 and _in_hole_xy(e.position_at(0.5))
    ]
    assert top_loop, "Failed to locate top perimeter edges of splice bungee hole"
    part = bd.chamfer(top_loop, length=SPLIT_BUNGEE_TOP_CHAMFER)

    # 3. Smooth R2.0 mm throat fillet along the inner 45->90 deg chamfer crease (Z = h - chamfer)
    z_crease = h - SPLIT_BUNGEE_TOP_CHAMFER
    crease_loop = [
        e for e in part.edges()
        if abs(e.position_at(0.5).Z - z_crease) < 0.05 and _in_hole_xy(e.position_at(0.5))
    ]
    assert crease_loop, "Failed to locate inner chamfer crease edges of splice bungee hole"
    part = bd.fillet(crease_loop, radius=SPLIT_BUNGEE_THROAT_FILLET)
    return part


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
    z0, z1 = -SPLIT_WAVE_BOT_DROP - 5.0, spec.STAY_HEIGHT + 5.0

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

        # Central filleted pill bungee/strap pass-through slot in the low-stress tenon core
        part = _cut_splice_bungee_hole(part, lay)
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
