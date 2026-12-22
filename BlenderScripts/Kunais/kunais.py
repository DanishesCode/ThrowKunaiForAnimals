"""Kunai weapons (SA-4). Origin at the grip centre, blade toward +Y, flat in the XY plane, 3 cells thick.
Parts: Blade, Collar, Handle, Ring (all share the grip-centre origin). One bump per voxel."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv


def kunai(id, voxel, blade_rows, blade_cols, collar, handle, ring, ridge=True, blade_fn=None, notes="",
          symmetric="X", tweak=None, names=None):
    """Shared kunai builder on an odd grid (a centre column), rows counted from the ring bottom (v = 0).
    blade_rows : half-widths per row from the collar up (0 = 1 wide, 5 = 11 wide)
    blade_cols : (edge, fill, ridge) hex
    collar     : (half_width, rows, hex)
    handle     : (half_width, rows, hex_a, hex_b)  diagonal stepped wrap
    ring       : (half_width, rows, bar, hex, wrap_hex or None)
    blade_fn   : optional callback(vox, v0) to reshape / recolour the blade.
    tweak      : optional callback(parts, rows) with parts = {"Blade","Collar","Handle","Ring"} voxel grids and
                 rows = {"handle","collar","blade"} start rows; runs last.
    symmetric  : "X", or None for a kunai that is lopsided on purpose."""
    m = kv.Model(id, "Kunais", "kunai", voxel=voxel, odd=True, origin="custom", notes=notes, symmetric=symmetric,
                 render_rot=(math.radians(90), 0, 0))
    T = 3                                             # thickness in cells; plate is the middle layer
    rw, rh, bar, rc, wrap = ring
    R = m.vox()
    R.box(-rw, 0, 0, rw, rh - 1, T - 1, rc)
    R.carve(-(rw - bar), bar, 0, rw - bar, rh - 1 - bar, T - 1)
    if bar > 1:
        for sx in (-rw, rw):                          # knock the corners off
            for sy in (0, rh - 1):
                R.carve(sx, sy, 0, sx, sy, T - 1)
    if wrap:
        R.paint(-(rw - bar), 0, 0, rw - bar, bar - 1, T - 1, wrap)
    hw, hh, ca, cb = handle
    H = m.vox()
    v0 = rh
    H.fill_if(lambda x, y, z: True, -hw, v0, 0, hw, v0 + hh - 1, T - 1,
              lambda x, y, z: ca if ((x + y + (z if abs(x) == hw else 0)) // 2) % 2 == 0 else cb)
    grip = v0 + hh / 2.0
    rows = {"handle": v0}
    v0 += hh
    rows["collar"] = v0
    cw, ch, cc = collar
    C = m.vox(); C.box(-cw, v0, 0, cw, v0 + ch - 1, T - 1, cc)
    v0 += ch
    edge, fill, rid = blade_cols
    B = m.vox()
    for i, w in enumerate(blade_rows):
        B.box(-w, v0 + i, 1, w, v0 + i, 1, fill)
    plate = set(B.c)
    for (x, y, z) in plate:                           # light border 1 block wide round the whole edge
        if any((x + dx, y + dy, z) not in plate for dx, dy in ((1, 0), (-1, 0), (0, 1))) or \
                (y > v0 and (x, y - 1, z) not in plate):
            B.c[(x, y, z)] = edge
    if ridge:
        n = len(blade_rows)
        for i, w in enumerate(blade_rows):
            if w >= 1 or i < n - 1:
                B.box(0, v0 + i, 0, 0, v0 + i, 2, rid if w >= 1 else edge)
    if blade_fn:
        blade_fn(B, v0)
    rows["blade"] = v0
    parts = {"Blade": B, "Collar": C, "Handle": H, "Ring": R}
    if tweak:
        tweak(parts, rows)                            # may add parts (Glow, Orb, Wings, Halo): parts[name] = grid
    origin = (0.0, grip * voxel, 1.5 * voxel)
    for name, v in parts.items():
        if v.c:
            m.part((names or {}).get(name, name), v, joint=origin)
    if "Glow" in parts and parts["Glow"].c:
        m.meta["neon"] = ["Glow"]
    m.meta["grip_centre"] = "origin"; m.meta["blade_axis"] = "+Y in Blender"
    m.meta["length_studs"] = (v0 + len(blade_rows)) * voxel
    return m


def iron_shinobi():
    """Sheet Kunai_03: stepped leaf blade 11 across, dark centre ridge raised on both faces, light steel border,
    dark collar, red handle with darker diagonal stepped bands, dark ring with a red-wrapped bottom bar."""
    rows = [2, 3, 4, 5, 5, 5, 5, 4, 4, 4, 3, 3, 3, 2, 2, 2, 1, 1, 1, 0, 0]
    return kunai("Kunai_03_IronShinobi", 0.105, rows, ("#CCDAE7", "#8191A3", "#4A5363"),
                 collar=(2, 2, "#4A5363"), handle=(1, 7, "#D53B33", "#932022"),
                 ring=(3, 8, 2, "#39343F", "#D53B33"))


def rusty():
    """Sheet Kunai_01: worn starter kunai, lopsided on purpose. Dark grey leaf blade 11 across with a paler
    border, orange rust patches and a 2 x 2 notch in the left edge; crooked rust collar; brown handle, darker
    toward the ring, 2 tan string loops with frayed ends; thin square ring, rusty on the right and lower bars."""
    GREY, EDGE, RUST, RUST2 = "#64595A", "#A79C99", "#BA5324", "#7C4324"
    W1, W2, W3, STR = "#7C4324", "#64351C", "#4B291A", "#E2B273"
    rows = [2, 3, 4, 5, 5, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1, 0]
    blobs = [(-2, 2, 1.3), (2, 5, 1.6), (-1, 9, 1.2), (1, 12, 0.8), (3, 2, 0.6), (-3, 7, 0.6)]

    def blade(B, v0):
        for (x, y, z) in list(B.c):
            r = y - v0
            if B.c[(x, y, z)] == GREY and any((x - bx) ** 2 + (r - by) ** 2 <= br * br for bx, by, br in blobs):
                B.c[(x, y, z)] = RUST
        B.carve(-5, v0 + 4, 0, -4, v0 + 5, 2)                    # the notch
        for c in ((-3, v0 + 4, 1), (-3, v0 + 5, 1), (-4, v0 + 6, 1), (-4, v0 + 3, 1)):
            if c in B.c:
                B.c[c] = EDGE

    def tweak(p, r):
        H, C, R = p["Handle"], p["Collar"], p["Ring"]
        h0, c0 = r["handle"], r["collar"]
        for (x, y, z) in list(H.c):                              # plain wood, darker toward the ring
            k = y - h0
            H.c[(x, y, z)] = W3 if k < 2 else (W2 if k < 4 else W1)
        for k in (5, 8):                                         # string loops stand 1 block proud
            H.box(-3, h0 + k, -1, 3, h0 + k, 3, STR)
        H.set(4, h0 + 5, 1, STR); H.set(4, h0 + 6, 1, STR)       # frayed ends
        H.set(-4, h0 + 8, 1, STR); H.set(-4, h0 + 7, 1, STR)
        C.box(-4, c0, -1, 4, c0 + 1, 3, RUST2)                   # crooked collar: one side steps a block lower
        C.carve(-4, c0 + 1, -1, -1, c0 + 1, 3)
        C.box(-4, c0 - 1, -1, -1, c0 - 1, 3, RUST2)
        for c in ((-3, c0, -1), (-2, c0 - 1, -1), (2, c0 + 1, -1), (3, c0, -1), (0, c0, 3), (-3, c0 - 1, 3), (3, c0 + 1, 3)):
            if c in C.c:
                C.c[c] = RUST
        for c in list(H.c):                                      # the collar owns the cells it covers
            if c in C.c:
                del H.c[c]
        for (x, y, z) in list(R.c):                              # rust on the right and lower bars
            if x >= 2 or y == 0:
                if (x + y) % 4 != 1:
                    R.c[(x, y, z)] = RUST
    return kunai("Kunai_01_Rusty", 0.105, rows, (EDGE, GREY, GREY), collar=(3, 2, RUST2),
                 handle=(2, 10, W1, W1), ring=(3, 7, 1, GREY, None), ridge=False, blade_fn=blade,
                 symmetric=None, tweak=tweak)


def bamboo():
    """Sheet Kunai_02: bright green leaf blade 11 across with a cream border and 2 dark node bands raised a
    block; a stepped leaf on each side at the blade's base; 3 tan twine rings; green stem handle with 2 raised
    dark node rings; cream square ring with a 5 x 5 hole."""
    G1, G2, G3, CREAM, TAN, TAN2 = "#8ECB29", "#5B9D14", "#357313", "#F6E79B", "#E3A63B", "#B97F28"
    rows = [1, 2, 3, 4, 4, 5, 5, 5, 5, 5, 4, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0]

    def blade(B, v0):
        for r in (5, 6, 11, 12):                                 # node bands, the full thickness
            w = rows[r] - 1
            B.box(-w, v0 + r, 0, w, v0 + r, 2, G3)
        for sx in (1, -1):                                       # leaves: up and out, 3 steps
            for (x0, x1, r, col) in ((2, 4, 0, G2), (3, 6, 1, G2), (4, 8, 2, G1), (7, 8, 3, G1)):
                for x in range(x0, x1 + 1):
                    if (sx * x, v0 + r, 1) not in B.c:
                        B.set(sx * x, v0 + r, 1, col)

    def tweak(p, r):
        H, C = p["Handle"], p["Collar"]
        h0, c0 = r["handle"], r["collar"]
        for (x, y, z) in list(H.c):                              # round stem: darker sides
            if abs(x) == 2:
                H.c[(x, y, z)] = G2
        for k in (2, 6):                                         # stem nodes stand 1 block proud all round
            H.box(-3, h0 + k, -1, 3, h0 + k, 3, G3)
        for k in (0, 3, 6):                                      # twine rings, 2 high, 1 block proud
            C.box(-3, c0 + k, -1, 3, c0 + k + 1, 3, TAN)
    return kunai("Kunai_02_Bamboo", 0.09, rows, (CREAM, G1, G1), collar=(2, 8, TAN2),
                 handle=(2, 10, G1, G1), ring=(4, 9, 2, CREAM, None), ridge=False, blade_fn=blade, tweak=tweak)


REGISTRY = {
    "Kunai_01_Rusty": rusty,
    "Kunai_02_Bamboo": bamboo,
    "Kunai_03_IronShinobi": iron_shinobi,
}
