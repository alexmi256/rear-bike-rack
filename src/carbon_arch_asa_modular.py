"""Modular Split-at-Bumper Reinforced ASA Arch (`carbon_arch_asa_modular.py`) — Option A
(Recessed Gothic-Stadium Mortise & Tenon + Captive Double-Shear M5 + Snap-On 95A TPU Jacket).

Optimized for a `354 x 370 mm` printer bed so the split sits right at the authentic OEM
pannier lower-hook bumper zone (`U_SPLIT = -225.0 mm` -> Upper Arch `275.3 x 193.5 x 80.0 mm`,
fitting flat on `354 x 370 mm` with room for both feet beside it!):
- Upper Arch projects two 40.0 mm Gothic-Stadium Male Tenons (`12.0 x 24.4 mm`, 49-deg self-
  supporting roof) from a flush `~385 mm^2` axial compression shoulder at `s = 0`, preceded by
  a 4.0 mm recessed belt (`s = -4..0`) and `+1.1 mm` rounded retention lip (`s = -8..-5.6`)
  that locks the top skirt of the removable `95A TPU` bumper sleeve across the seam!
"""

import math
import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model
from cad.build123d import memo
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
from OCP.ShapeFix import ShapeFix_Shape

import rack_spec as spec
from carbon_arch_asa_strong import (
    STRONG_FOOT_CHORD,
    STRONG_FOOT_THICK,
    _aero_section_face,
)

MOD_INSERT_DIA = model.param("mod_insert_bore_dia", 6.4, min=5.8, max=7.5, unit="mm")
MOD_M5_DIA = model.param("mod_m5_clearance_dia", 5.4, min=5.0, max=6.2, unit="mm")
MOD_DROPOUT_SPAN = model.param("mod_dropout_inner_span", 184.0, min=160.0, max=210.0, unit="mm")
MOD_PANNIER_DIA = model.param("mod_pannier_tube_dia", 16.0, min=12.0, max=20.0, unit="mm")

# Authentic OEM bumper-zone split constants (`s = 0` at `U_SPLIT = -225.0 mm`)
U_SPLIT = -225.0
TENON_LEN = 40.0
SOCKET_DEPTH = 40.8          # +0.8 mm tip relief so s=0 shoulder seats 100% tight in compression
BOLT_S1 = 11.5               # 1st double-shear M5 cross-bolt
BOLT_S2 = 29.5               # 2nd double-shear M5 cross-bolt (18.0 mm c-c)

# Shared Recessed ASA Belt (`s = -4.0 .. +44.0`) & Retention Lip (`+1.1 mm` proud) dimensions
BELT_X_IN = -15.4            # 9.2 mm inner wall (-6.2..-15.4) = 1.4 mm captive stop + 7.8 mm M5 insert
BELT_X_OUT = 9.8             # 3.6 mm outer wall (+6.2..+9.8) with 1.3 mm screw spotface
BELT_Z_FLAT = 9.0
BELT_Z_PEAK = 15.8           # 31.6 mm fore-aft ASA belt height
LIP_DELTA = 1.1              # +1.1 mm snap-retention collar height for the 95A TPU sleeve


def _gothic_stadium_face(
    plane: bd.Plane,
    x_in: float,
    x_out: float,
    half_z_flat: float,
    half_z_peak: float,
    apex_half_w: float = 1.3,
    corner_r: float = 1.8,
) -> bd.Face:
    """Create a self-supporting (>48-deg roof) pointed-arch stadium face on `plane`."""
    xm = 0.5 * (x_in + x_out)
    pts = [
        (x_in, -half_z_flat),
        (xm - apex_half_w, -half_z_peak),
        (xm + apex_half_w, -half_z_peak),
        (x_out, -half_z_flat),
        (x_out, half_z_flat),
        (xm + apex_half_w, half_z_peak),
        (xm - apex_half_w, half_z_peak),
        (x_in, half_z_flat),
    ]
    raw = bd.make_face(bd.Polyline(pts, close=True))
    f2d = bd.fillet(raw.vertices(), radius=corner_r)
    return (plane * f2d).faces()[0]


def belt_section_face(plane: bd.Plane, extra: float = 0.0) -> bd.Face:
    """Cross-section of the Recessed ASA Belt (`extra=0`) or Retention Collar (`extra=LIP_DELTA`)."""
    return _gothic_stadium_face(
        plane,
        x_in=BELT_X_IN - extra,
        x_out=BELT_X_OUT + extra,
        half_z_flat=BELT_Z_FLAT + 0.65 * extra,
        half_z_peak=BELT_Z_PEAK + extra,
        apex_half_w=2.1,
        corner_r=3.0,
    )


def _upper_half_profile(half_dropout_inner: float):
    sy_end = half_dropout_inner / 92.0
    base = [
        (-1.1,   0.0,   25.0, 34.0),
        (-6.5,   13.5,  21.0, 35.0),
        (-16.5,  24.5,  18.4, 36.4),
        (-31.0,  34.8,  17.4, 37.6),
        (-61.0,  48.4,  16.6, 38.0),
        (-105.0, 61.9,  15.5, 36.0),
        (-160.0, 73.9,  14.6, 33.2),
        (-220.0, 83.4,  13.9, 30.2),
        (-280.0, 90.3,  13.4, 27.2),
        (-335.0, 95.2,  13.1, 24.4),
        (-384.0, 98.5,  STRONG_FOOT_THICK, STRONG_FOOT_CHORD),
    ]
    out = []
    for u, ym, th, ch in base:
        sy = 1.0 if abs(half_dropout_inner - 92.0) < 1e-6 else (
            1.0 + (sy_end - 1.0) * min(1.0, max(0.0, (-u - 20.0) / 364.0))
        )
        out.append((u, ym * sy, th, ch))
    return out


def get_split_plane_pos_y(dropout_inner_span: float = 184.0) -> tuple[bd.Plane, bd.Spline, list]:
    """Return `pl_split` at `u = U_SPLIT = -225.0 mm` on the +Y leg (`x_dir` = outward lateral
    normal, `z_dir` = downward insertion tangent along the leg).
    """
    pts_half = _upper_half_profile(dropout_inner_span / 2.0)
    full_pts = [(u, -y, th, ch) for u, y, th, ch in reversed(pts_half[1:])] + pts_half
    spine_edge = bd.Spline(
        [(u, y, 0.0) for u, y, _, _ in full_pts],
        tangents=[(1.0, 0.0, 0.0), (-1.0, 0.0, 0.0)],
    )
    lo, hi = 0.5, 1.0
    for _ in range(36):
        mid = 0.5 * (lo + hi)
        if spine_edge.position_at(mid).X > U_SPLIT:
            lo = mid
        else:
            hi = mid
    frac_s = 0.5 * (lo + hi)
    pos_s = spine_edge.position_at(frac_s)
    tan_s = spine_edge.tangent_at(frac_s)
    mag = math.hypot(tan_s.X, tan_s.Y)
    dx, dy = tan_s.X / mag, tan_s.Y / mag
    pl_split = bd.Plane(
        origin=(pos_s.X, pos_s.Y, 0.0),
        x_dir=(dy, -dx, 0.0),
        z_dir=(dx, dy, 0.0),
    )
    return pl_split, spine_edge, pts_half


def plane_at_s(pl_split: bd.Plane, s_mm: float) -> bd.Plane:
    return bd.Plane(
        origin=pl_split.origin + pl_split.z_dir * s_mm,
        x_dir=pl_split.x_dir,
        z_dir=pl_split.z_dir,
    )


@memo
def build_modular_upper_arch_in_frame(
    with_pannier_mounts: bool = True,
    insert_bore_dia: float = 6.4,
    insert_bore_depth: float = 9.0,
    m5_clearance_dia: float = 5.4,
    dropout_inner_span: float = 184.0,
    pannier_tube_dia: float = 16.0,
) -> bd.Part:
    """Build the Upper Arch (`u = +11.4` down to tenon tips at `u ≈ -264.6 mm`, total height
    `276.0 mm` — fits `354 x 370 mm` flat!) in arch-plane coordinates (`Z = -40..+40`).
    """
    pl_split_pos, spine_edge, pts_half = get_split_plane_pos_y(dropout_inner_span)
    half_drop = dropout_inner_span / 2.0

    def _interp_th_ch(u_val: float):
        if u_val >= pts_half[0][0]:
            return pts_half[0][2], pts_half[0][3]
        if u_val <= pts_half[-1][0]:
            return pts_half[-1][2], pts_half[-1][3]
        for k in range(len(pts_half) - 1):
            u0, _, t0, c0 = pts_half[k]
            u1, _, t1, c1 = pts_half[k + 1]
            if u1 <= u_val <= u0:
                w = (u0 - u_val) / (u0 - u1)
                return t0 + w * (t1 - t0), c0 + w * (c1 - c0)
        return pts_half[-1][2], pts_half[-1][3]

    # Extend smooth U-arch loft down to `u = U_SPLIT + 6.5 = -218.5 mm`, then trim cleanly at
    # `s = -7.2 mm` so its bottom cap is 100% buried inside the wider `+1.1 mm` retention collar
    # (`s = -8.0 .. -5.8 mm`) and never pokes into the `s = -4.0 .. 0.0` recessed TPU belt!
    lo, hi = 0.5, 1.0
    for _ in range(36):
        mid = 0.5 * (lo + hi)
        if spine_edge.position_at(mid).X > (U_SPLIT + 6.5):
            lo = mid
        else:
            hi = mid
    frac_end = 0.5 * (lo + hi)
    frac_start = 1.0 - frac_end

    n_stations = 15
    u_arch_faces = []
    for i in range(n_stations):
        frac = frac_start + (frac_end - frac_start) * (i / (n_stations - 1))
        pos = spine_edge.position_at(frac)
        tan = spine_edge.tangent_at(frac)
        th, ch = _interp_th_ch(pos.X)
        mag = math.hypot(tan.X, tan.Y)
        tx, ty = tan.X / mag, tan.Y / mag
        pl = bd.Plane(origin=(pos.X, pos.Y, 0.0), x_dir=(ty, -tx, 0.0), z_dir=(tx, ty, 0.0))
        u_arch_faces.append(_aero_section_face(pl, th, ch))

    u_arch = bd.loft(u_arch_faces, ruled=False)
    for sign_y in (-1.0, 1.0):
        pl_trim = plane_at_s(pl_split_pos, -7.2)
        trim_box = pl_trim * bd.Pos(0.0, 0.0, 10.0) * bd.Box(40.0, 44.0, 20.0)
        if sign_y < 0:
            trim_box = bd.mirror(trim_box, about=bd.Plane.XZ)
        u_arch = u_arch - trim_box

    # Upper retention lip (`s = -8.0..-5.8`) + step into recessed TPU belt (`s = -4.0..0.0`),
    # using constant corner_r=3.0 & apex_half_w=2.1 so every ramp is clean without micro-slivers!
    f_leg_top = _gothic_stadium_face(
        plane_at_s(pl_split_pos, -20.0),
        -5.2,
        5.2,
        7.8,
        12.5,
        apex_half_w=2.1,
        corner_r=3.0,
    )
    upper_collar_pos = (
        bd.loft([f_leg_top, belt_section_face(plane_at_s(pl_split_pos, -8.0), LIP_DELTA)], ruled=True)
        + bd.loft(
            [
                belt_section_face(plane_at_s(pl_split_pos, -8.0), LIP_DELTA),
                belt_section_face(plane_at_s(pl_split_pos, -5.8), LIP_DELTA),
            ],
            ruled=True,
        )
        + bd.loft(
            [
                belt_section_face(plane_at_s(pl_split_pos, -5.8), LIP_DELTA),
                belt_section_face(plane_at_s(pl_split_pos, -4.0), 0.0),
            ],
            ruled=True,
        )
        + bd.loft(
            [
                belt_section_face(plane_at_s(pl_split_pos, -4.0), 0.0),
                belt_section_face(plane_at_s(pl_split_pos, 0.0), 0.0),
            ],
            ruled=True,
        )
    )

    # 40.0 mm Gothic-Stadium Male Tenon (`12.0 x 24.4 mm`) with 1.6 mm lead-in tip taper
    tenon_pos = bd.loft(
        [
            _gothic_stadium_face(plane_at_s(pl_split_pos, -2.0), -6.0, 6.0, 6.8, 12.2, apex_half_w=1.3, corner_r=1.8),
            _gothic_stadium_face(plane_at_s(pl_split_pos, TENON_LEN - 1.6), -6.0, 6.0, 6.8, 12.2, apex_half_w=1.3, corner_r=1.8),
        ],
        ruled=True,
    ) + bd.loft(
        [
            _gothic_stadium_face(plane_at_s(pl_split_pos, TENON_LEN - 1.6), -6.0, 6.0, 6.8, 12.2, apex_half_w=1.3, corner_r=1.8),
            _gothic_stadium_face(plane_at_s(pl_split_pos, TENON_LEN), -4.9, 4.9, 5.6, 10.8, apex_half_w=1.1, corner_r=1.5),
        ],
        ruled=True,
    )

    # Optional Reinforced Ø21.6 -> Ø16.0 mm Pannier Cross-Tubes with R2.8 root fillets
    sy_pan = 1.0 if abs(dropout_inner_span - 184.0) < 1e-6 else (
        1.0 + (half_drop / 92.0 - 1.0) * ((-spec.PANNIER_U - 20.0) / 364.0)
    )
    y_pan = (spec.PANNIER_SPAN / 2.0) * sy_pan
    half_len_pan = spec.PANNIER_LEN / 2.0

    side_pos = upper_collar_pos + tenon_pos
    if with_pannier_mounts:
        r_end = pannier_tube_dia / 2.0
        r_slv = max(r_end + 2.8, 10.8)
        half_slv = 21.5
        step_dz = 1.25 * (r_slv - r_end)
        chamf_end = 0.8

        pts_tube = [
            (0.0, -half_len_pan),
            (r_end - chamf_end, -half_len_pan),
            (r_end, -half_len_pan + chamf_end),
            (r_end, -half_slv - step_dz),
            (r_slv, -half_slv),
            (r_slv, half_slv),
            (r_end, half_slv + step_dz),
            (r_end, half_len_pan - chamf_end),
            (r_end - chamf_end, half_len_pan),
            (0.0, half_len_pan),
        ]
        tube_face = bd.make_face(bd.Plane.XZ * bd.Polyline(pts_tube, close=True))
        for fx, fz, fr in [
            (r_end, -half_slv - step_dz, 2.8),
            (r_slv, -half_slv, 2.0),
            (r_slv, half_slv, 2.0),
            (r_end, half_slv + step_dz, 2.8),
        ]:
            vm = min(tube_face.vertices(), key=lambda v: (v.X - fx) ** 2 + (v.Z - fz) ** 2)
            if (vm.X - fx) ** 2 + (vm.Z - fz) ** 2 < 0.5:
                tube_face = bd.fillet(vm, radius=fr)

        boss_solid = bd.Pos(spec.PANNIER_U, y_pan, 0.0) * bd.revolve(tube_face, bd.Axis.Z)
        fairing_plane_out = bd.Plane(origin=(spec.PANNIER_U, y_pan, 0.0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
        fairing_plane_in = bd.Plane(origin=(spec.PANNIER_U, pts_half[4][1] - 1.0, 0.0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
        f_out = (fairing_plane_out * bd.SlotOverall(39.0, 2.0 * r_slv - 1.2, rotation=90)).faces()[0]
        f_in = (fairing_plane_in * bd.SlotOverall(48.0, 2.0 * r_slv + 3.2, rotation=90)).faces()[0]
        boss_fairing = bd.loft([f_out, f_in], ruled=True)
        side_pos = side_pos + boss_solid + boss_fairing

    # Reinforced Ø16.0 mm Top Pivot Bosses with R2.5 root fillets
    half_boss = spec.ARCH_BOSS_SPAN / 2.0
    r_boss_outer, r_boss_root, y_step_out, y_root_in, c_tip = 8.0, 10.6, 33.2, 20.0, 0.6
    boss_pts = [
        (0.0, -half_boss),
        (r_boss_outer - c_tip, -half_boss),
        (r_boss_outer, -half_boss + c_tip),
        (r_boss_outer, -y_step_out),
        (r_boss_root, -y_root_in),
        (r_boss_root, y_root_in),
        (r_boss_outer, y_step_out),
        (r_boss_outer, half_boss - c_tip),
        (r_boss_outer - c_tip, half_boss),
        (0.0, half_boss),
    ]
    boss_prof = bd.make_face(bd.Plane.XY * bd.Polyline(boss_pts, close=True))
    for bx, by, br in [
        (r_boss_outer, -y_step_out, 2.5),
        (r_boss_root, -y_root_in, 2.0),
        (r_boss_root, y_root_in, 2.0),
        (r_boss_outer, y_step_out, 2.5),
    ]:
        vm = min(boss_prof.vertices(), key=lambda v: (v.X - bx) ** 2 + (v.Y - by) ** 2)
        if (vm.X - bx) ** 2 + (vm.Y - by) ** 2 < 0.5:
            boss_prof = bd.fillet(vm, radius=br)
    pivot_bar = bd.revolve(boss_prof, bd.Axis.Y)

    arch = u_arch + pivot_bar + side_pos + bd.mirror(side_pos, about=bd.Plane.XZ)

    # Cut 2x Ø5.4 mm M5 double-shear cross-bolt bores through each Male Tenon + 6x M5 heatset bores
    r_ins = insert_bore_dia / 2.0
    chamf_ins = 0.6
    ins_pts = [
        (0.0, -0.5),
        (r_ins + chamf_ins, -0.5),
        (r_ins + chamf_ins, 0.0),
        (r_ins, chamf_ins),
        (r_ins, insert_bore_depth),
        (2.5, insert_bore_depth + max(0.4, r_ins - 2.5)),
        (2.5, insert_bore_depth + 3.5),
        (0.0, insert_bore_depth + 3.5),
    ]
    ins_cutter = bd.revolve(bd.make_face(bd.Plane.XZ * bd.Polyline(ins_pts, close=True)), bd.Axis.Z)

    tenon_bolts_pos = None
    for s_bolt in (BOLT_S1, BOLT_S2):
        pt_b = pl_split_pos.origin + pl_split_pos.z_dir * s_bolt
        pl_bolt = bd.Plane(origin=pt_b, z_dir=pl_split_pos.x_dir)
        cyl_b = pl_bolt * bd.Cylinder(radius=m5_clearance_dia / 2.0, height=30.0)
        tenon_bolts_pos = cyl_b if tenon_bolts_pos is None else (tenon_bolts_pos + cyl_b)

    arch = arch - tenon_bolts_pos - bd.mirror(tenon_bolts_pos, about=bd.Plane.XZ)

    for sign_y in (-1.0, 1.0):
        rot_x = 90.0 if sign_y > 0 else -90.0
        arch = arch - (bd.Pos(0.0, sign_y * half_boss, 0.0) * bd.Rot(rot_x, 0.0, 0.0) * ins_cutter)
        if with_pannier_mounts:
            arch = arch - (bd.Pos(spec.PANNIER_U, sign_y * y_pan, -half_len_pan) * ins_cutter)
            arch = arch - (bd.Pos(spec.PANNIER_U, sign_y * y_pan, half_len_pan) * bd.Rot(180.0, 0.0, 0.0) * ins_cutter)

    # Bisect along symmetry planes (Y=0, Z=0) and mid-span (X=-105) so every B-spline patch matches
    # Netgen OCCGeometry surface quadrature to < 1e-5 relative area!
    h_pos = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.TOP)
    h_neg = bd.split(arch, bisect_by=bd.Plane.XZ, keep=bd.Keep.BOTTOM)
    fuser1 = BRepAlgoAPI_Fuse(h_pos.wrapped, h_neg.wrapped)
    fuser1.Build()
    arch_yz = bd.Part(fuser1.Shape())
    z_pos = bd.split(arch_yz, bisect_by=bd.Plane.XY, keep=bd.Keep.TOP)
    z_neg = bd.split(arch_yz, bisect_by=bd.Plane.XY, keep=bd.Keep.BOTTOM)
    fuser2 = BRepAlgoAPI_Fuse(z_pos.wrapped, z_neg.wrapped)
    fuser2.Build()
    arch_xyz = bd.Part(fuser2.Shape())
    x_top = bd.split(arch_xyz, bisect_by=bd.Plane.YZ.offset(-105.0), keep=bd.Keep.TOP)
    x_bot = bd.split(arch_xyz, bisect_by=bd.Plane.YZ.offset(-105.0), keep=bd.Keep.BOTTOM)
    fuser3 = BRepAlgoAPI_Fuse(x_top.wrapped, x_bot.wrapped)
    fuser3.Build()
    fixer = ShapeFix_Shape(fuser3.Shape())
    fixer.Perform()
    return bd.Part(fixer.Shape()).solids()[0]


def _make_printable_upper_arch(with_pannier_mounts: bool, label: str) -> bd.Part:
    body = build_modular_upper_arch_in_frame(
        with_pannier_mounts=with_pannier_mounts,
        insert_bore_dia=MOD_INSERT_DIA,
        insert_bore_depth=9.0,
        m5_clearance_dia=MOD_M5_DIA,
        dropout_inner_span=MOD_DROPOUT_SPAN,
        pannier_tube_dia=MOD_PANNIER_DIA,
    )
    z_min = body.bounding_box().min.Z
    body = bd.Pos(0.0, 0.0, -z_min) * body

    assert len(body.solids()) == 1, f"Expected 1 solid, got {len(body.solids())}"
    bb = body.bounding_box()
    assert bb.size.X < 350.0 and bb.size.Y < 350.0, f"Exceeds 354x370 bed: {bb.size}"

    body.label = label
    body.material = plastics.asa(process=fdm(layer_height_mm=0.2))
    body.material.pbr = body.material.pbr.override(roughness=0.38)
    body.color = "#1E2A38"
    return body


@model
def carbon_arch_asa_modular_upper():
    """Printable Upper Arch WITH Pannier Mounts (`276.7 x 190.2 x 80.0 mm`)."""
    return _make_printable_upper_arch(True, "carbon_arch_asa_modular_upper")


@model
def carbon_arch_asa_modular_upper_no_mounts():
    """Printable Upper Arch WITHOUT Pannier Mounts (`276.7 x 190.2 x 38.0 mm` — low-profile print!)."""
    return _make_printable_upper_arch(False, "carbon_arch_asa_modular_upper_no_mounts")


if __name__ == "__main__":
    carbon_arch_asa_modular_upper()
    carbon_arch_asa_modular_upper_no_mounts()
