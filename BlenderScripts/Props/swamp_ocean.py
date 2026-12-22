"""Swamp and Ocean props (SA-4). Sheets: ConceptSheets/Props/Prop_Swamp_*, Prop_Ocean_*.
Two models have a second part that can bob: the cauldron rock and the seaweed (part Bubbles).
No plus shapes: the anchor's starfish is one plain orange square."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _prop_lib as P


def _hsh(x, y, z=0):
    return (x * 7 + y * 13 + z * 5 + x * y) % 11


# ----------------------------------------------------------------------------------------------- swamp
def cauldron_rock():
    """Sheet: ring of dark grey-green boulders with bright moss patches, higher at the back; pool of lime green
    water one block below the rim with 5 bubble blocks on it; one lime drip 3 blocks wide runs down the front to
    the ground; 5 square bubbles float above (part Bubbles). As deep as wide."""
    R1, R2, MOSS, LIME, PALE = "#646E5B", "#444D41", "#6AB31F", "#8EDB14", "#E3FC8C"
    m = P.model("Prop_Swamp_BubbleCauldronRock", 0.35); v = m.vox(); b = m.vox()
    for x in range(-7, 8):
        for y in range(-7, 8):
            r = math.hypot(x, y)
            if r > 7.4:
                continue
            X, Y = x // 2, y // 2
            if r < 4.6:
                top = 5
            else:
                top = 6 + (1 if y > 0 else 0) + (1 if y > 3 else 0) + _hsh(X, Y) % 2 - (2 if r > 6.2 else 0)
            for z in range(top + 1):
                c = R2 if _hsh(X, Y, z // 2) % 3 == 0 else R1
                if z == top:
                    c = LIME if r < 4.6 else MOSS if _hsh(X, Y) % 4 == 1 and not (y < 0 and abs(x) < 5) else c
                v.set(x, y, z, c)
    for x in (-1, 0, 1):
        for y in (-7, -6, -5):
            P.top(v, x, y, LIME)
        for z in range(0, 8):
            P.front(v, x, z, LIME)
    for x, y in ((0, 0), (-2, 1), (2, -1), (1, 3), (-1, -2)):
        v.set(x, y, 5, PALE)
    b.set(1, 0, 9, PALE); b.set(-1, 1, 11, PALE); b.box(1, -1, 12, 2, 0, 13, PALE); b.set(-3, 0, 14, PALE)
    b.box(-1, 0, 15, 0, 1, 16, PALE)
    v.fix_diagonals()
    m.part("Rock", v, (0.0, 0.0, 0.0)); m.part("Bubbles", b, joint_cells=(0, 0, 12))
    return m


def _mush(v, x0, y0, w, z0, stem, levels, STEM):
    v.box(x0, y0, z0, x0 + w - 1, y0 + w - 1, z0 + stem - 1, STEM)
    z = z0 + stem
    for e, n, c in levels:
        v.box(x0 - e, y0 - e, z, x0 + w - 1 + e, y0 + w - 1 + e, z + n - 1, c)
        z += n


def glow_mushroom():
    """Sheet: 3 mushrooms, 1 tall in the middle, 1 medium at the front right, 1 small at the back left; teal caps
    in steps with a darker lower rim and pale mint square spots; purple gills under the caps, pale lilac square
    stems; purple moss mound in 2 to 3 steps with a few lighter blocks."""
    TEAL, RIM, MINT, GILL, MOUND, STEM = "#2CC6BB", "#268495", "#BDF9EC", "#8B43C5", "#5B3694", "#DCC3F2"
    m = P.model("Prop_Swamp_GlowMushroom", 0.35); v = m.vox()
    for x in range(-7, 8):
        for y in range(-7, 8):
            r = math.hypot(x, y)
            for z, lim in ((0, 7.4), (1, 5.2), (2, 3.2)):
                if r <= lim:
                    v.set(x, y, z, GILL if _hsh(x // 2, y // 2, z) % 5 == 0 else MOUND)
    _mush(v, -1, -1, 3, 3, 11, ((3, 1, GILL), (5, 1, RIM), (5, 2, TEAL), (3, 1, TEAL), (1, 1, TEAL)), STEM)
    _mush(v, 4, -5, 2, 1, 7, ((1, 1, GILL), (2, 1, RIM), (2, 1, TEAL), (1, 1, TEAL)), STEM)
    _mush(v, -6, 3, 2, 1, 4, ((1, 1, RIM), (1, 1, TEAL), (0, 1, TEAL)), STEM)
    for x, y, z in ((-3, -6, 16), (2, -6, 17), (6, -2, 16), (6, 3, 17), (-6, 1, 17), (-6, -3, 16), (-2, 6, 16), (3, 6, 17),
                    (-3, -4, 18), (2, 3, 18), (3, -2, 18), (-3, 2, 18), (0, 0, 19),
                    (4, -7, 10), (7, -4, 10), (5, -5, 11), (2, -5, 10), (-6, 2, 6), (-7, 4, 6), (-5, 4, 7)):
        v.paint(x, y, z, x, y, z, MINT)
    return P.done(m, v)


def lily_pad():
    """Sheet: big flat leaf 2 blocks thick with cut corners, dark green with a light green rim, square notch 3
    blocks wide at the front; 1 small leaf beside it on the right, 5 blocks wide; pink water lily on the big leaf
    in 2 rings of square petals, yellow middle; lies flat on the water."""
    G, GD, GL, PK, YE, PK2 = "#56B34B", "#357A36", "#96DC56", "#F583B3", "#FEEC7B", "#F9A9CB"
    m = P.model("Prop_Swamp_LilyPad", 0.4, odd=False); v = m.vox()

    def leaf(x0, y0, x1, y1, cut):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                d = min(x - x0, x1 - x) + min(y - y0, y1 - y)
                if d < cut:
                    continue
                edge = min(x - x0, x1 - x, y - y0, y1 - y) == 0 or d == cut
                v.set(x, y, 0, GD); v.set(x, y, 1, GL if edge else G)
    leaf(-9, -6, 2, 5, 3)
    v.carve(-5, -6, 0, -3, -3, 1)
    for x in (-6, -2):
        v.paint(x, -6, 1, x, -3, 1, GL)
    v.paint(-5, -2, 1, -3, -2, 1, GL)
    leaf(4, -3, 8, 1, 1)
    v.box(-6, -2, 2, -2, 2, 2, PK)
    for x in range(-6, -1):
        for y in range(-2, 3):
            if (x in (-6, -2)) != (y in (-2, 2)):
                v.set(x, y, 3, PK)
    v.box(-5, -1, 3, -3, 1, 4, PK2); v.set(-4, 0, 5, YE)
    return P.done(m, v)


def willow_tree():
    """Sheet: crooked dark brown trunk in steps, 2 to 3 blocks thick, 3 stepped roots; flat square canopy in 3
    layers, olive, dark olive, light green on top; hanging leaf strands 1 block wide on all 4 sides, 3 to 7 blocks
    long, lighter green, about 1 block apart."""
    OL, OD, LT, BR, BD = "#72922E", "#435D1B", "#BBD64D", "#734B2D", "#4B3222"
    m = P.model("Prop_Swamp_WillowTree", 0.8); v = m.vox()
    v.box(-2, -1, 0, 0, 1, 3, BD); v.box(0, -1, 4, 2, 1, 7, BR); v.box(-1, -1, 8, 1, 1, 11, BD)
    v.box(-1, -1, 4, -1, 1, 4, BR)
    v.box(-4, 0, 0, -3, 0, 0, BR); v.box(1, -1, 0, 2, -1, 0, BR); v.box(-1, 2, 0, -1, 3, 0, BR)
    P.cb(v, 7, 7, 12, 13, OL); P.cb(v, 5, 5, 14, 14, OD); P.cb(v, 3, 3, 15, 15, LT)
    for i in range(-7, 8, 2):
        for x, y in ((i, -7), (i, 7), (-7, i), (7, i)):
            n = 3 + _hsh(x, y) % 5
            v.box(x, y, 12 - n, x, y, 11, LT)
    return P.done(m, v)


# ----------------------------------------------------------------------------------------------- ocean
def anchor():
    """Sheet: upright ship anchor, square ring with a hole on top, thick grey shaft; short wooden beam with thick
    ends under the ring; 2 curved arms at the bottom with flat stepped points; tan rope winds round the shaft;
    2 short green seaweed strands hang from the beam, 1 orange starfish on the front (a plain square here); low
    sand heap at the foot."""
    GR, GD, GL, OR, GN, SAND, WOOD, ROPE = "#8A99B2", "#5C6981", "#ADBBCE", "#F5A345", "#54A333", "#E8C27A", "#A9591C", "#E5C07B"
    m = P.model("Prop_Ocean_Anchor", 0.35); v = m.vox()
    v.box(-5, -3, 0, 5, 2, 0, SAND); v.box(-3, -2, 1, 3, 1, 1, SAND)
    P.fill(v, -1, -1, 2, 1, 0, 20, lambda x, y, z: ROPE if (z - x) in (8, 9, 13, 14) else GR)
    v.box(-2, -1, 21, 2, 0, 25, GD); v.carve(-1, -1, 22, 1, 0, 24)
    v.box(-5, -1, 17, 5, 0, 18, WOOD)
    for sx in (-1, 1):
        a, b = sorted((5 * sx, 6 * sx)); v.box(a, -2, 16, b, 1, 19, WOOD)
        v.box(min(2 * sx, 4 * sx), -1, 2, max(2 * sx, 4 * sx), 0, 4, GD)
        a, b = sorted((5 * sx, 6 * sx)); v.box(a, -1, 3, b, 0, 6, GD)
        a, b = sorted((6 * sx, 7 * sx)); v.box(a, -1, 6, b, 0, 9, GD)
        a, b = sorted((5 * sx, 7 * sx)); v.box(a, -1, 10, b, 0, 10, GL)
        v.box(6 * sx, -1, 11, 6 * sx, 0, 11, GL)
    v.box(-4, -1, 12, -4, -1, 16, GN); v.set(-3, -1, 13, GN); v.box(3, 0, 13, 3, 0, 16, GN); v.set(4, 0, 14, GN)
    v.box(2, -2, 3, 3, -2, 4, OR)
    return P.done(m, v)


def coral_tree():
    """Sheet: thick square pink stem, 2 blocks wide, light pink tip; 2 rings of branches to the front, back, left
    and right, long ones below and short ones above, all bend up and end in light pink; small orange coral cups on
    the stem; low sandy base in 2 steps."""
    PK, PD, PL, OR, SAND = "#EE5C94", "#D33B6D", "#F19BC0", "#F99432", "#E4C49B"
    m = P.model("Prop_Ocean_CoralTree", 0.5, odd=False); v = m.vox()
    v.box(-4, -4, 0, 3, 3, 0, SAND); v.box(-3, -3, 1, 2, 2, 1, SAND)
    v.box(-1, -1, 2, 0, 0, 17, PK); v.box(-1, -1, 18, 0, 0, 19, PL)

    def arm(cells):
        """cells: (d0, d1, z0, z1, col), d = distance from the stem; drawn to all 4 sides."""
        for d0, d1, z0, z1, c in cells:
            v.box(d0, -1, z0, d1, 0, z1, c); v.box(-1 - d1, -1, z0, -1 - d0, 0, z1, c)
            v.box(-1, d0, z0, 0, d1, z1, c); v.box(-1, -1 - d1, z0, 0, -1 - d0, z1, c)
    arm(((1, 4, 7, 8, PD), (4, 5, 9, 11, PK), (5, 6, 12, 13, PL)))
    arm(((1, 2, 12, 13, PD), (2, 3, 14, 15, PK), (3, 4, 16, 17, PL)))
    v.box(1, -1, 3, 2, 0, 4, OR); v.box(-1, -3, 4, 0, -2, 5, OR); v.box(-3, -1, 10, -2, 0, 11, OR)
    v.box(-1, 1, 10, 0, 2, 11, OR); v.box(-3, -1, 3, -2, 0, 4, OR)
    return P.done(m, v)


def giant_clam():
    """Sheet: 2 thick purple shells in steps, wide open to the front, lilac ridges and edges; pink inside; round
    white pearl in the middle; low sand base in 2 steps."""
    PU, PD, LI, PK, WH, SAND = "#865CC2", "#66439B", "#E9CBF1", "#EB7EA9", "#EBEAED", "#ECCC95"
    m = P.model("Prop_Ocean_GiantClam", 0.35, odd=False); v = m.vox()
    ridge = lambda x: x in (-5, -2, 1, 4)
    v.box(-6, -4, 0, 5, 3, 0, SAND); v.box(-5, -3, 1, 4, 2, 1, SAND)
    P.fill(v, -4, -3, 2, 3, 3, 2, PD)
    P.fill(v, -5, -4, 3, 4, 4, 3, lambda x, y, z: LI if ridge(x) else PU)
    P.fill(v, -6, -5, 4, 5, 4, 4, lambda x, y, z: (LI if y == -5 or x in (-6, 5) else PK))
    v.carve(-6, -5, 4, -6, -5, 4); v.carve(5, -5, 4, 5, -5, 4)
    for z, h, yb in ((5, 6, 4), (6, 6, 4), (7, 6, 4), (8, 6, 4), (9, 6, 4), (10, 5, 3), (11, 5, 2), (12, 4, 1), (13, 2, 0)):
        for x in range(-h, h):                                                # the upper shell curls forward
            edge = x in (-h, h - 1) or z == 13
            v.set(x, yb, z, LI if ridge(x) else PU); v.set(x, yb - 1, z, LI if edge else PK)
    v.box(-2, -2, 5, 1, 1, 8, WH)
    for x in (-2, 1):
        for y in (-2, 1):
            v.carve(x, y, 8, x, y, 8); v.carve(x, y, 5, x, y, 5)
    return P.done(m, v)


def seaweed():
    """Sheet: about 9 ribbons 1 to 2 blocks wide that step left and right as they rise, in dark green, green,
    lime and teal; tallest in the middle, shortest at the outside; sand mound in 3 steps; 2 pale blue bubbles
    beside the top (part Bubbles)."""
    G, GD, LM, TE, SAND, BUB = "#36AD4C", "#227B3E", "#9DD94E", "#23968A", "#EECD92", "#A8E0F5"
    m = P.model("Prop_Ocean_SeaweedCluster", 0.3); v = m.vox(); b = m.vox()
    P.cb(v, 7, 6, 0, 0, SAND); P.cb(v, 5, 5, 1, 1, SAND); P.cb(v, 3, 3, 2, 2, SAND)
    wave = (0, 0, 0, 1, 1, 1, 1, 0, 0, 0, -1, -1, -1, -1)
    for x0, y, top, ph, c in ((-1, 0, 27, 0, GD), (-4, 0, 21, 5, LM), (3, 0, 22, 9, G), (-2, -3, 17, 3, LM), (2, -3, 14, 11, TE),
                              (-5, -3, 11, 7, G), (5, -3, 9, 1, GD), (-3, 3, 23, 8, TE), (1, 3, 19, 2, GD), (4, 3, 13, 6, LM),
                              (-6, 3, 12, 12, G)):
        for z in range(1, top + 1):
            x = x0 + wave[(z + ph) % len(wave)]
            v.box(x, y, z, x + 1, y + 1, z, c)
    b.box(4, 0, 26, 5, 1, 27, BUB); b.set(6, -1, 23, BUB)
    v.fix_diagonals()
    m.part("Weed", v, (0.0, 0.0, 0.0)); m.part("Bubbles", b, joint_cells=(5, 0, 24))
    return m


REGISTRY = {
    "Prop_Swamp_BubbleCauldronRock": cauldron_rock, "Prop_Swamp_GlowMushroom": glow_mushroom,
    "Prop_Swamp_LilyPad": lily_pad, "Prop_Swamp_WillowTree": willow_tree,
    "Prop_Ocean_Anchor": anchor, "Prop_Ocean_CoralTree": coral_tree,
    "Prop_Ocean_GiantClam": giant_clam, "Prop_Ocean_SeaweedCluster": seaweed,
}
