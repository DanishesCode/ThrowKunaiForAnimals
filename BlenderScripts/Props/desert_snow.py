"""Desert and Snow props (SA-4). Sheets: ConceptSheets/Props/Prop_Desert_*, Prop_Snow_*.
No plus shapes: the cactus flowers are plain pink squares with a yellow middle."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _prop_lib as P


# ---------------------------------------------------------------------------------------------- desert
def mini_pyramid():
    """Sheet: 8 square layers, 1 stud high each, each about 1 stud smaller than the one below; layers alternate
    between pale, tan and brown, the 5th from the bottom is turquoise; golden top block; doorway at the bottom
    front, 2 studs wide and 2 high, dark brown inside, pale stone frame that sticks out half a stud."""
    PALE2, TAN, PALE, BRN, TQ, GOLD, DARK = "#D3A65A", "#E3A541", "#FBD583", "#BA752B", "#0F9CB2", "#F5B92B", "#4A2A12"
    m = P.model("Prop_Desert_MiniPyramid", 0.5, odd=False); v = m.vox()
    for i, c in enumerate((BRN, PALE, TAN, PALE2, TQ, PALE, BRN, TAN)):
        h = 10 - i
        v.box(-h, -h, 2 * i, h - 1, h - 1, 2 * i + 1, c)
    v.box(-2, -2, 16, 1, 1, 17, GOLD)
    v.box(-3, -11, 0, 2, -9, 4, PALE); v.box(-2, -11, 0, 1, -11, 3, DARK)
    return P.done(m, v)


def oasis_palm():
    """Sheet: trunk of tan and brown bands that steps sideways twice; crown of 8 wide drooping fronds, dark green
    in the middle, lime tips; 2 orange date bunches hang at the left and right of the trunk; square sand rim 1
    block high round a bright blue pond, trunk stands in the middle; pairs of green reeds in the pond corners."""
    G, GD, LM, TAN, BRN, BLUE, DATE = "#33AC2E", "#126322", "#A5E246", "#C58B36", "#6E451D", "#0CBDED", "#F2801C"
    m = P.model("Prop_Desert_OasisPalm", 0.75, odd=False); v = m.vox()
    v.box(-4, -4, 0, 3, 3, 1, TAN); v.carve(-3, -3, 1, 2, 2, 1); v.paint(-3, -3, 0, 2, 2, 0, BLUE)
    band = lambda x, y, z: TAN if (z // 2) % 2 else BRN
    P.fill(v, -2, -1, 1, -1, 0, 5, band); P.fill(v, -1, -1, 5, 0, 0, 9, band); P.fill(v, 0, -1, 9, 1, 0, 13, band)
    P.crown(v, 0, -1, 15, 6, 6, 4, G, LM, cap=GD, hang=1)
    v.box(-2, -1, 10, -1, 0, 11, DATE); v.box(2, -1, 10, 3, 0, 11, DATE)
    for sx in (-3, 2):
        for sy in (-3, 2):
            v.box(sx, sy, 1, sx, sy, 3, G); v.box(sx, sy + (1 if sy < 0 else -1), 1, sx, sy + (1 if sy < 0 else -1), 2, GD)
    return P.done(m, v)


def saguaro():
    """Sheet: square green trunk with darker green vertical grooves and corners; 2 arms bend out and up, the left
    one lower with a pink flower, the right one higher without; pale yellow square bumps in regular rows on all
    sides; pink flower with a yellow middle on top, 5 blocks wide; uneven ring of yellow sand blocks at the foot."""
    G, GD, GL, PK, YE, SAND, MID = "#5CB32C", "#308333", "#9BE44B", "#FC628D", "#FEF585", "#F5D242", "#FFCB1F"
    m = P.model("Prop_Desert_SaguaroCactus", 0.45); v = m.vox()

    def skin(x, y, z):
        ax, ay = abs(x), abs(y)
        if ax == 2 and ay == 2:
            return GD
        if (ay == 2 and x == 0) or (ax == 2 and y == 0):
            return GD
        return YE if (ax == 2 or ay == 2) and z % 3 == 2 else G
    v.box(-4, -3, 0, 4, 3, 0, SAND)
    for x0, y0, x1, y1 in ((-4, -3, -3, -2), (3, 2, 4, 3), (2, -3, 4, -3), (-4, 1, -4, 3)):
        v.box(x0, y0, 1, x1, y1, 1, SAND)
    P.fill(v, -2, -2, 0, 2, 2, 20, skin)
    v.box(-2, -2, 21, 2, 2, 21, PK); v.box(-1, -1, 22, 1, 1, 22, PK); v.set(0, 0, 23, MID)
    v.box(-5, -1, 8, -3, 1, 10, G); v.box(-7, -1, 8, -5, 1, 14, G); v.paint(-7, -1, 14, -5, 1, 14, GL)
    v.box(-7, -1, 15, -5, 1, 15, PK); v.set(-6, 0, 16, MID)
    v.box(3, -1, 12, 4, 1, 14, G); v.box(4, -1, 12, 6, 1, 18, G); v.paint(4, -1, 18, 6, 1, 18, GL)
    return P.done(m, v)


def sandstone_pillar():
    """Sheet: base of 2 square steps, dark below and pale above; square column with 3 dark brown bands, the
    middle one has 3 turquoise tiles on the front and 1 on each side; pale broken top, a staircase that climbs to
    the back corner, a few brown blocks showing; 2 loose stone blocks on the base step at the front left."""
    ST, DK, PALE, BRN, TQ = "#E19944", "#A4652D", "#FEDD83", "#855025", "#39B1C3"
    m = P.model("Prop_Desert_SandstonePillar", 0.7); v = m.vox()
    P.cb(v, 4, 4, 0, 1, DK); P.cb(v, 3, 3, 2, 3, ST); P.cb(v, 2, 2, 4, 14, ST)
    for z in (4, 9, 14):
        P.cb(v, 3, 3, z, z, BRN)
    for x in (-2, 0, 2):
        v.set(x, -3, 9, TQ)
    v.set(-3, 0, 9, TQ); v.set(3, 0, 9, TQ)
    P.cb(v, 3, 3, 15, 15, ST)
    for x in range(-3, 4):
        for y in range(-3, 4):
            s = max(0, min(3, (x + y + 5) // 3))
            for z in range(16, 16 + s):
                v.set(x, y, z, BRN if (x, y, z) in ((0, 1, 16), (2, -1, 16), (3, 0, 17)) else PALE)
    v.box(-4, -4, 2, -3, -4, 3, PALE); v.set(-1, -4, 2, BRN)
    return P.done(m, v)


# ------------------------------------------------------------------------------------------------ snow
def frosted_pine():
    """Sheet: 4 square green tiers, each under a white snow slab 1 block thick that hangs over the edge; snow
    drips 1 to 2 blocks down at the corners, pale blue lower ends; white block on the tip; square brown trunk 2
    blocks wide; snow heap in 2 steps at the foot."""
    G, WH, BL, BR = "#1A9272", "#F4F4F7", "#BBDCF6", "#7A4D30"
    m = P.model("Prop_Snow_FrostedPine", 0.85, odd=False); v = m.vox()
    v.box(-3, -3, 0, 2, 2, 0, WH); v.box(-2, -2, 1, 1, 1, 1, BL); v.box(-1, -1, 1, 0, 0, 3, BR)
    for i, h in enumerate((5, 4, 3, 2)):
        z = 4 + 3 * i
        v.box(-h, -h, z, h - 1, h - 1, z + 1, G)
        v.box(-h - 1, -h - 1, z + 2, h, h, z + 2, WH)
        for cx in (-h - 1, h):
            for cy in (-h - 1, h):
                v.set(cx, cy, z + 1, BL if i else WH)
                if not i:
                    v.set(cx, cy, z, BL)
    v.box(-1, -1, 16, 0, 0, 16, WH)
    return P.done(m, v)


def ice_crystals():
    """Sheet: one tall square crystal in the middle, stepped tip; 6 shorter crystals lean outward around it; each
    fades from deep blue at the foot to nearly white at the tip; square snow base in 2 steps; as deep as wide."""
    C1, C2, C3, C4, SNOW = "#1C7CD4", "#34BBFA", "#53DCFD", "#DDF5FD", "#F6F9FB"
    m = P.model("Prop_Snow_IceCrystalCluster", 0.45, odd=False); v = m.vox()
    fade = lambda f: (C1, C2, C3)[min(2, int(f * 3))]
    v.box(-6, -6, 0, 5, 5, 0, SNOW); v.box(-4, -4, 1, 3, 3, 1, C4)
    for (dx, dy), n in (((1, 0), 11), ((-1, 0), 10), ((1, 1), 8), ((-1, 1), 9), ((1, -1), 7), ((-1, -1), 6)):
        for k in range(n):
            s = 2 + k // 3
            x = -1 + dx * s; y = -1 + dy * s
            v.box(x, y, 1 + k, x + 1, y + 1, 1 + k, fade(k / n))
        v.set(x + (1 if dx > 0 else 0), y + (1 if dy > 0 else 0), 1 + n, C4)
    for z in range(2, 15):
        v.box(-2, -2, z, 1, 1, z, fade((z - 2) / 13.0))
    v.box(-1, -1, 15, 0, 0, 17, C4)
    return P.done(m, v)


def igloo():
    """Sheet: stepped dome of 7 layers, white with pale blue bricks; square entrance that sticks out 2 blocks at
    the front: royal blue frame, warm yellow-orange glow inside, white roof block; small stepped snow heap on
    each side of the entrance."""
    WH, B1, B2, ROYAL, GLOW = "#E4EDF6", "#A3D0F4", "#6CB2EC", "#2C6AB6", "#F9C24F"
    m = P.model("Prop_Snow_IglooMini", 0.75, odd=False); v = m.vox()
    for z, h in enumerate((5, 5, 5, 4, 4, 3, 2)):
        for x in range(-h, h):
            for y in range(-h + 1, h - 1):
                if h >= 4 and x in (-h, h - 1) and y in (-h + 1, h - 2):
                    continue
                v.set(x, y, z, B2 if z == 6 else B1 if z % 2 and ((x + y + 16) // 2) % 2 == 0 else WH)
    v.box(-2, -6, 0, 1, -5, 3, ROYAL); v.box(-1, -6, 0, 0, -6, 2, GLOW); v.box(-2, -6, 4, 1, -5, 4, WH)
    for a, b, c in ((-4, -3, -3), (2, 3, 2)):
        v.box(a, -5, 0, b, -5, 0, WH); v.set(c, -5, 1, WH)
    return P.done(m, v)


def snowman():
    """Sheet: 3 white snow blocks, wide to narrow, pale blue corners; black hat with a red band and a wide brim;
    orange carrot nose 1 x 1 that sticks out 2 blocks, 2 black square eyes, smile of small black blocks; red
    scarf, one end on the chest (flat here, nothing hangs); 4 black buttons in a row; 2 brown stick arms bend up,
    each with 2 twigs."""
    WH, BL, OR, RED, BK, BR = "#EBEBF2", "#C5D8F1", "#F47E33", "#C43431", "#323953", "#7B452B"
    m = P.model("Prop_Snow_Snowman", 0.5); v = m.vox()
    snow = lambda h: (lambda x, y, z: BL if abs(x) == h and abs(y) == h else WH)
    P.cb(v, 3, 3, 0, 3, snow(3)); P.cb(v, 2, 2, 4, 7, snow(2)); P.cb(v, 2, 2, 9, 12, snow(2))
    P.cb(v, 2, 2, 8, 8, RED); v.box(-3, -2, 8, 3, 2, 8, RED); v.box(-2, -3, 8, 2, 3, 8, RED)
    v.paint(2, -2, 6, 2, -2, 7, RED)                                          # scarf end, flat on the chest
    v.set(-1, -2, 11, BK); v.set(1, -2, 11, BK)
    v.set(0, -3, 10, OR); v.set(0, -4, 10, OR)
    for x, z in ((-1, 9), (0, 9), (1, 9)):
        v.set(x, -2, z, BK)
    v.set(0, -2, 5, BK); v.set(0, -3, 1, BK); v.set(0, -3, 3, BK); v.set(0, -2, 7, BK)
    P.cb(v, 3, 3, 13, 13, BK); P.cb(v, 2, 2, 14, 14, RED); P.cb(v, 2, 2, 15, 15, BK)
    for sx in (-1, 1):
        for x, z in ((3, 6), (4, 6), (4, 7), (5, 7), (5, 8), (5, 9), (6, 7)):
            v.set(sx * x, 0, z, BR)
    return P.done(m, v)


REGISTRY = {
    "Prop_Desert_MiniPyramid": mini_pyramid, "Prop_Desert_OasisPalm": oasis_palm,
    "Prop_Desert_SaguaroCactus": saguaro, "Prop_Desert_SandstonePillar": sandstone_pillar,
    "Prop_Snow_FrostedPine": frosted_pine, "Prop_Snow_IceCrystalCluster": ice_crystals,
    "Prop_Snow_IglooMini": igloo, "Prop_Snow_Snowman": snowman,
}
