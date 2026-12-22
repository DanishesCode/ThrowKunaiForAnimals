"""Sakura and Alien props (SA-4). Sheets: ConceptSheets/Props/Prop_Sakura_*, Prop_Alien_*.
Extra parts: FloatingCrystal (Ring, Crystal, CrystalL, CrystalR) and PlasmaPillar (Frame, Plasma).
No plus shapes or letters: pagoda windows are plain yellow (no mullions), the spiral plant's loop is a closed
square ring centred on the stem, and its 4 leaves lie on the diagonals."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _prop_lib as P


def _oct(v, h, cut, z0, z1, col, odd=False):
    """Rounded square slab: half-width h, corners cut by `cut` cells."""
    lo, hi = (-h, h) if odd else (-h, h - 1)
    for x in range(lo, hi + 1):
        for y in range(lo, hi + 1):
            ax = abs(x) if odd else (x if x >= 0 else -x - 1); ay = abs(y) if odd else (y if y >= 0 else -y - 1)
            m = h if odd else h - 1
            if (m - ax) + (m - ay) >= cut:
                for z in range(z0, z1 + 1):
                    v.set(x, y, z, col)


# ---------------------------------------------------------------------------------------------- sakura
def blossom_tree():
    """Sheet: dark brown trunk that steps to one side and back, stepped foot; 4 short branches under the canopy;
    round canopy of blossom clouds, light pink above to deep pink below; about 8 loose pink petal blocks flat on
    the ground round the foot."""
    PK, DP, LP, BR, BD = "#FD93BD", "#EC5D96", "#FDC4DE", "#653526", "#45241A"
    m = P.model("Prop_Sakura_BlossomTree", 0.6, odd=False); v = m.vox()
    v.box(-3, -3, 0, 2, 2, 1, BD); v.box(-2, -2, 2, 1, 1, 6, BR); v.box(-1, -2, 6, 2, 1, 10, BR); v.box(-2, -2, 10, 1, 1, 15, BR)
    for a, b in ((2, 4), (-5, -3)):
        v.box(a, -1, 12, b, 0, 13, BR); v.box(-1, a, 12, 0, b, 13, BR)
    for a, b in ((4, 5), (-6, -5)):
        v.box(a, -1, 14, b, 0, 15, BR); v.box(-1, a, 14, 0, b, 15, BR)
    _oct(v, 8, 4, 16, 17, DP); _oct(v, 11, 6, 18, 21, PK); _oct(v, 9, 5, 22, 24, PK); _oct(v, 6, 3, 25, 26, LP)
    _oct(v, 3, 1, 27, 28, LP)
    for sx in (-1, 1):                                                         # 4 lower lumps, so it is no plain dome
        a, b = (7, 10) if sx > 0 else (-11, -8)
        v.box(a, -4, 16, b, 3, 17, DP); v.box(-4, a, 16, 3, b, 17, DP)
    for x, y, c in ((-7, -4, PK), (-6, -4, LP), (6, -5, PK), (5, 5, LP), (6, 5, PK), (-7, 4, PK), (8, 0, LP), (-4, -7, PK),
                    (3, -7, LP), (-9, 0, PK)):
        v.set(x, y, 0, c)
    return P.done(m, v)


def castle_turret():
    """Sheet: sloped grey stone base in steps; 2 white floors with small dark square windows on all sides; 2 dark
    blue stepped roofs with a gold block on each corner; plain pink cloth on a gold rod on the front, no pattern;
    2 small gold fish on the top roof, turned toward each other."""
    WH, SH, BLUE, GREY, GOLD, PINK, G2 = "#ECECED", "#CAD7EB", "#355482", "#818693", "#FDC32B", "#FA7CAE", "#9A9EAA"
    m = P.model("Prop_Sakura_CastleTurret", 0.75, odd=False); v = m.vox()
    v.box(-7, -5, 0, 6, 4, 0, GREY); v.box(-7, -5, 1, 6, 4, 1, G2); v.box(-6, -4, 2, 5, 3, 2, GREY); v.box(-6, -4, 3, 5, 3, 3, G2)
    v.box(-5, -4, 4, 4, 3, 7, WH); v.paint(-5, -4, 4, 4, 3, 4, SH)
    for x in (-3, 2):
        v.set(x, -4, 6, BLUE); v.set(x, 3, 6, BLUE)
    for y in (-2, 1):
        v.set(-5, y, 6, BLUE); v.set(4, y, 6, BLUE)
    v.box(-7, -5, 8, 6, 4, 8, BLUE); v.box(-6, -4, 9, 5, 3, 9, BLUE)
    for x in (-7, 6):
        for y in (-5, 4):
            v.set(x, y, 9, GOLD)
    v.box(-4, -3, 10, 3, 2, 12, WH)
    for x in (-2, 1):
        v.set(x, -3, 11, BLUE); v.set(x, 2, 11, BLUE)
    v.set(-4, -1, 11, BLUE); v.set(-4, 0, 11, BLUE); v.set(3, -1, 11, BLUE); v.set(3, 0, 11, BLUE)
    v.box(-6, -4, 13, 5, 3, 13, BLUE); v.box(-5, -3, 14, 4, 2, 14, BLUE); v.box(-4, -2, 15, 3, 1, 15, BLUE)
    v.box(-3, -1, 16, 2, 0, 16, BLUE)
    for x in (-6, 5):
        for y in (-4, 3):
            v.set(x, y, 14, GOLD)
    for sx in (-1, 1):                                                         # 2 fish: body, raised tail outside
        a, b = (-4, -3) if sx < 0 else (2, 3)
        v.box(a, -1, 17, b, 0, 17, GOLD); x = -4 if sx < 0 else 3
        v.box(x, -1, 18, x, 0, 18, GOLD)
    v.box(-3, -5, 6, 2, -5, 6, GOLD); v.box(-2, -5, 2, 1, -5, 5, PINK)        # rod and cloth
    return P.done(m, v)


def pagoda():
    """Sheet: 3 floors, each smaller than the one below; red posts and beams, cream walls, yellow windows (plain
    here); dark blue-grey roof on every floor, raised corner blocks; dark blue double door with gold handles on
    the front, bottom floor; gold tip, 2-step grey stone base; plain back walls without windows."""
    RED, RD, ROOF, CRM, GOLD, WIN, GREY = "#CC2B20", "#9C1B15", "#35435C", "#FCEBCA", "#F9BC1B", "#FBD059", "#8E929C"
    m = P.model("Prop_Sakura_PagodaTower", 0.75); v = m.vox()
    P.cb(v, 7, 7, 0, 0, GREY); P.cb(v, 6, 6, 1, 1, GREY)

    def floor(h, z0, z1):
        P.fill(v, -h, -h, z0, h, h, z1, lambda x, y, z: RED if (abs(x) == h and abs(y) == h) or z == z1 else RD if z == z0 else CRM)

    def roof(h, z):
        P.cb(v, h, h, z, z, ROOF); P.cb(v, h - 1, h - 1, z + 1, z + 1, ROOF)
        for x in (-h, h):
            for y in (-h, h):
                v.set(x, y, z + 1, ROOF)
    floor(5, 2, 6); roof(7, 7); floor(4, 9, 12); roof(6, 13); floor(3, 15, 17); roof(5, 18)
    P.cb(v, 2, 2, 20, 20, ROOF); P.cb(v, 1, 1, 21, 21, GOLD); v.box(0, 0, 22, 0, 0, 23, GOLD)
    v.box(-1, -5, 2, 1, -5, 4, ROOF); v.set(-1, -5, 3, GOLD); v.set(1, -5, 3, GOLD)                       # door
    for x in (-3, 3):
        v.box(x, -5, 4, x, -5, 5, WIN)
    for sx in (-5, 5):
        v.box(sx, -2, 4, sx, -1, 5, WIN); v.box(sx, 1, 4, sx, 2, 5, WIN)
    for x in (-2, 2):
        v.box(x, -4, 10, x, -4, 11, WIN)
    for sx in (-4, 4):
        v.box(sx, -1, 10, sx, 1, 11, WIN)
    v.box(-1, -3, 16, 1, -3, 16, WIN)
    for sx in (-3, 3):
        v.box(sx, -1, 16, sx, 1, 16, WIN)
    return P.done(m, v)


def stone_lantern():
    """Sheet: square base in 2 steps, square post, 2 greys; square light box with a window on all 4 sides, warm
    yellow inside; wide roof with a raised block on each corner, 3 steps to a round knob on top; green moss
    patches on the roof."""
    ST, DK, LT, GLOW, MOSS = "#A1A5B2", "#7A7E8D", "#C1C4CE", "#FEDB65", "#6DA234"
    m = P.model("Prop_Sakura_StoneLantern", 0.35); v = m.vox()
    P.cb(v, 4, 4, 0, 1, DK); P.cb(v, 3, 3, 2, 3, ST); P.cb(v, 1, 1, 4, 8, ST); P.cb(v, 3, 3, 9, 9, DK)
    P.cb(v, 2, 2, 10, 13, LT)
    for a in (-1, 0, 1):
        for z in (11, 12):
            v.set(a, -2, z, GLOW); v.set(a, 2, z, GLOW); v.set(-2, a, z, GLOW); v.set(2, a, z, GLOW)
    P.cb(v, 5, 5, 14, 14, DK)
    for x in (-5, 5):
        for y in (-5, 5):
            v.set(x, y, 15, DK)
    P.cb(v, 4, 4, 15, 15, ST); P.cb(v, 3, 3, 16, 16, ST); P.cb(v, 2, 2, 17, 17, LT); v.set(0, 0, 18, DK); P.cb(v, 1, 1, 19, 19, DK)
    for x0, y0, x1, y1, z in ((-4, -4, -2, -3, 15), (-3, -3, -2, -2, 16), (2, 1, 4, 3, 15), (-5, 2, -3, 4, 14), (3, -5, 4, -4, 14)):
        v.paint(x0, y0, z, x1, y1, z, MOSS)
    return P.done(m, v)


# ----------------------------------------------------------------------------------------------- alien
def floating_crystal():
    """Sheet: big lime crystal in steps, pointed at both ends, darker green edges, pale tips (part Crystal); 2
    small matching crystals beside it at half height (CrystalL, CrystalR); purple rock ring on the ground, open in
    the middle, glowing violet line round it (Ring); about 1 stud of air between the ring and the crystal."""
    LM, GD, PALE, VIO, ROCK = "#A3F33E", "#55A413", "#E6FCBC", "#A26BFA", "#54348C"
    m = P.model("Prop_Alien_FloatingCrystal", 0.4); ring = m.vox(); c = m.vox(); s = m.vox()
    for x in range(-5, 6):
        for y in range(-5, 6):
            ax, ay = abs(x), abs(y)
            if ax + ay > 8 or max(ax, ay) <= 2:
                continue
            outer = max(ax, ay) == 5 or ax + ay == 8
            top = 3 if (outer and (x + y) % 2 == 0) else 2
            for z in range(top + 1):
                ring.set(x, y, z, VIO if outer and z == 1 else ROCK)
    for z0, z1, h in ((6, 7, 0), (8, 9, 1), (10, 11, 2), (12, 17, 3), (18, 19, 2), (20, 22, 1), (23, 24, 0)):
        P.fill(c, -h, -h, z0, h, h, z1, lambda x, y, z: PALE if h == 0 else GD if abs(x) == h and abs(y) == h else LM)
    s.box(7, 0, 11, 7, 0, 11, PALE); P.fill(s, 6, -1, 12, 8, 1, 14, lambda x, y, z: GD if abs(x - 7) == 1 and abs(y) == 1 else LM)
    s.box(7, 0, 15, 7, 0, 15, PALE)
    ring.fix_diagonals()
    m.part("Ring", ring, (0.0, 0.0, 0.0)); m.part("Crystal", c, joint_cells=(0.5, 0.5, 15))
    m.pair("CrystalL", "CrystalR", s, joint_cells=(7.5, 0.5, 13))
    return m


def spiral_plant():
    """Sheet: turquoise stem 2 blocks thick that ends in a square loop 6 blocks wide (a closed ring centred on
    the stem here); glowing pink ball in the middle of the loop, held by one thin block at the back; 4 broad
    leaves flat on the ground, turquoise with a lime edge (on the diagonals here); small purple mound at the foot;
    the loop is flat, 2 blocks thick."""
    TQ, TD, PK, LM, PU = "#0CD5C1", "#028A84", "#FD59B9", "#C2FC75", "#5E2D94"
    m = P.model("Prop_Alien_NeonSpiralPlant", 0.6, odd=False); v = m.vox()
    for sx in (-1, 1):
        for sy in (-1, 1):
            P.petal(v, (-0.5, -0.5, 0), (sx, sy, 0), (0, 0, 1), 6.5, 1.6, lambda t, s, e, k: LM if e < 0.6 else TQ, thick=1)
    v.box(-2, -2, 0, 1, 1, 1, PU); v.box(-1, -1, 2, 0, 0, 11, TQ)
    v.box(-3, -1, 12, 2, 0, 17, TQ); v.carve(-2, -1, 13, 1, 0, 16)
    v.box(-1, -1, 14, 0, 0, 15, PK); v.box(0, 1, 12, 0, 1, 14, TD)
    return P.done(m, v)


def plasma_pillar():
    """Sheet: square violet base in 2 steps, matching cap in 3 steps; 4 violet corner posts; glowing pink column
    inside with 2 pale pink bands (part Plasma); cyan square lights on the base and cap, 3 per side."""
    DK, VI, PK, PALE, CY = "#3E2474", "#6142AC", "#FE55E1", "#FEBAF8", "#6CFAFD"
    m = P.model("Prop_Alien_PlasmaPillar", 0.6); v = m.vox(); pl = m.vox()
    P.cb(v, 4, 4, 0, 1, DK); P.cb(v, 3, 3, 2, 3, VI)
    for x in (-3, 3):
        for y in (-3, 3):
            v.box(x, y, 4, x, y, 16, DK)
    P.cb(v, 3, 3, 17, 17, VI); P.cb(v, 4, 4, 18, 19, DK); P.cb(v, 3, 3, 20, 20, VI); P.cb(v, 2, 2, 21, 21, DK)
    for a in (-2, 0, 2):
        for z in (1, 18):
            v.set(a, -4, z, CY); v.set(a, 4, z, CY); v.set(-4, a, z, CY); v.set(4, a, z, CY)
    P.fill(pl, -2, -2, 4, 2, 2, 16, lambda x, y, z: PALE if z in (8, 9, 13, 14) else PK)
    m.part("Frame", v, (0.0, 0.0, 0.0)); m.part("Plasma", pl, joint_cells=(0.5, 0.5, 10))
    return m


def ufo_wreck():
    """Sheet: round silver saucer in steps, tilted forward; belt of pink and green square lights, 2 x 3 blocks
    each; cyan glass dome with a hole and a crack at the top right, dark and empty inside; purple earth heap
    under the low front left side; 1 loose grey plate on the ground at the front right."""
    S1, S2, CY, PK, GN, EARTH, DARK = "#929EBC", "#66769B", "#64EAFA", "#FB65CB", "#61CC64", "#5C449C", "#2A2F45"
    m = P.model("Prop_Alien_UFOWreck", 0.65); v = m.vox()
    for z, r in ((0, 5.2), (1, 4.2), (2, 3.2)):
        for x in range(-6, 7):
            for y in range(-6, 7):
                if math.hypot(x, y) <= r:
                    v.set(x, y, z, EARTH)
    v.box(-7, -7, 0, -2, -3, 0, EARTH); v.box(-6, -6, 1, -3, -4, 1, EARTH)
    layers = ((4.6, S2), (7.4, None), (7.4, None), (5.8, S1), (3.8, CY), (3.2, CY), (2.2, CY))
    for l, (r, c) in enumerate(layers):
        for x in range(-8, 9):
            for y in range(-8, 9):
                d = math.hypot(x, y)
                if d > r:
                    continue
                z = 3 + l + int(round(0.25 * y))
                col = c
                if c is None:
                    k = int((math.atan2(y, x) / (2 * math.pi) % 1.0) * 24)
                    col = ((PK, GN)[(k // 3) % 2] if k % 3 == 0 else S2) if d > 6.3 else S1
                if c == CY and ((l == 6 and x >= 1 and y <= 0) or (l == 5 and x >= 2 and -1 <= y <= 0)):
                    continue                                                   # the hole in the dome
                if c == CY and l == 5 and x >= 0 and y <= 1 and d < 2.2:
                    col = DARK                                                 # dark inside, seen through the hole
                v.set(x, y, z, col)
    v.box(5, -10, 0, 7, -9, 0, S1)                                              # loose plate
    return P.done(m, v)


REGISTRY = {
    "Prop_Sakura_BlossomTree": blossom_tree, "Prop_Sakura_CastleTurret": castle_turret,
    "Prop_Sakura_PagodaTower": pagoda, "Prop_Sakura_StoneLantern": stone_lantern,
    "Prop_Alien_FloatingCrystal": floating_crystal, "Prop_Alien_NeonSpiralPlant": spiral_plant,
    "Prop_Alien_PlasmaPillar": plasma_pillar, "Prop_Alien_UFOWreck": ufo_wreck,
}
