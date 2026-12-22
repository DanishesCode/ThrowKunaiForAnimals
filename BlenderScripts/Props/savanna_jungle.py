"""Savanna and Jungle props (SA-4). Sheets: ConceptSheets/Props/Prop_Savanna_*, Prop_Jungle_*.
No plus shapes: the arch flowers are plain pink squares, its sun mark is one plain pale square, the palm stands
on a square foot."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _prop_lib as P


# --------------------------------------------------------------------------------------------- savanna
def acacia_tree():
    """Sheet: thick trunk in 5 steps, splits into 2 stepped branches, the left one taller; 2 flat square leaf
    slabs 2 blocks thick, lighter on top, that overlap a little in the middle."""
    BR, BRD, G, GL = "#B2611E", "#8B4A19", "#83AB23", "#CAD943"
    m = P.model("Prop_Savanna_AcaciaTree", 0.6); v = m.vox()
    v.box(-3, -2, 0, 3, 2, 1, BRD); v.box(-2, -2, 2, 2, 2, 4, BR); v.box(-2, -1, 5, 2, 1, 7, BR)
    v.box(-1, -1, 8, 1, 1, 10, BR); v.box(-3, -1, 11, 3, 1, 11, BR)
    v.box(-3, -1, 12, -2, 1, 12, BR); v.box(-4, -1, 13, -3, 1, 14, BR); v.box(-5, -1, 15, -4, 1, 16, BR)
    v.box(2, -1, 12, 3, 1, 12, BR); v.box(3, -1, 13, 4, 1, 13, BR)
    v.box(-7, -4, 17, 1, 3, 17, G); v.box(-7, -4, 18, 1, 3, 18, GL)
    v.box(-1, -4, 14, 7, 3, 14, G); v.box(-1, -4, 15, 7, 3, 15, GL)
    return P.done(m, v)


def dry_boulder():
    """Sheet: stepped sandstone boulder, 4 levels, higher toward the back; tan and darker bands, lighter top
    edges; one dark crack zigzags down the front; 3 tufts of yellow grass at the foot."""
    T, D, L, CR, Y = "#F5BB73", "#DD8A42", "#FDCB84", "#92542D", "#F3C524"
    m = P.model("Prop_Savanna_DryBoulder", 0.4, odd=False); v = m.vox()
    row = (D, D, T, L, T, D, L, T, T, L, T, L)
    lv = ((-7, -4, 6, 3, 0, 3), (-6, -3, 5, 3, 4, 6), (-5, -1, 4, 3, 7, 9), (-3, 0, 2, 3, 10, 11))
    cr = ((-2, -1), (-1, 0), (0, 1), (0, 1))
    for x0, y0, x1, y1, z0, z1 in lv:
        P.fill(v, x0, y0, z0, x1, y1, z1, lambda x, y, z: row[z])
    for i, (x0, y0, x1, y1, z0, z1) in enumerate(lv):
        for x in cr[i]:
            for z in range(z0, z1 + 1):
                v.set(x, y0, z, CR)
        ny = lv[i + 1][1] if i < 3 else y0 + 2
        nx = cr[i + 1] if i < 3 else cr[i]
        for x in range(min(cr[i][0], nx[0]), max(cr[i][1], nx[1]) + 1):
            for y in range(y0, ny):
                v.set(x, y, z1, CR)
    for x in (-5, 4):
        v.box(x - 1, -5, 0, x + 1, -5, 0, Y); v.set(x, -5, 1, Y)
    v.set(1, -5, 0, Y)
    return P.done(m, v)


def tall_grass():
    """Sheet: about 9 square blades 1 block thick, tallest in the middle, tips step outward; pale in front, mid
    in the middle, dark at the back; low brown-gold foot 2 blocks high; shallow."""
    MID, DK, PALE, FT = "#F8C324", "#DB9B13", "#FDDD62", "#B2781D"
    m = P.model("Prop_Savanna_TallGrassCluster", 0.3); v = m.vox()
    v.box(-5, -2, 0, 5, 1, 0, FT); v.box(-4, -1, 1, 4, 1, 1, FT)
    for x, y, top, tip, c in ((-2, 1, 9, -1, DK), (2, 1, 10, 1, DK), (0, 1, 10, 0, DK), (-4, 1, 4, 0, DK), (4, 1, 4, 0, DK),
                              (0, 0, 12, 1, MID), (-4, 0, 6, -1, MID), (4, 0, 7, 1, MID), (-2, 0, 7, 0, MID), (2, 0, 6, 0, MID),
                              (-2, -1, 5, 0, PALE), (2, -1, 4, 0, PALE), (-4, -1, 3, 0, PALE), (0, -1, 3, 0, PALE),
                              (4, -1, 2, 0, PALE)):
        v.box(x, y, 1, x, y, top, c)
        if tip:
            v.set(x + tip, y, top, c)
    return P.done(m, v)


def termite_mound():
    """Sheet: tall stepped red-orange spire with lower side towers, 2 on the front and more at the back;
    lighter top block on each tower; 4 dark square holes of different sizes on the front; small doorway at the
    bottom front with a lighter stepped frame; plain back."""
    C, D, L, HOLE = "#CB6228", "#A54B1E", "#E47E3B", "#3B1707"
    m = P.model("Prop_Savanna_TermiteMound", 0.45); v = m.vox()
    blocks = ((-5, 5, -2, 2, 2, D), (-4, 4, -3, 3, 4, C), (-3, 3, -2, 3, 7, D), (-2, 2, -2, 2, 12, C),
              (-1, 1, -1, 1, 16, D), (0, 0, 0, 0, 19, C),
              (-5, -4, -3, -1, 9, C), (3, 4, -3, -2, 8, C), (-5, -4, 1, 3, 6, C), (3, 5, 1, 3, 10, C),   # side towers
              (-1, 0, -3, -3, 6, C))
    tops = {8, 7, 5, 9, 18}

    def best(x, y):
        return max([(b[4], b[5]) for b in blocks if b[0] <= x <= b[1] and b[2] <= y <= b[3]] or [(0, C)])

    P.heights(v, lambda x, y: best(x, y)[0],
              lambda x, y, z, top: L if z == top and top in tops else best(x, y)[1])(-5, -3, 5, 3)
    for x, z in ((0, 9), (1, 9), (0, 10), (1, 10), (1, 14), (-4, 6), (3, 5), (3, 6)):
        P.front(v, x, z, HOLE)
    v.box(-2, -4, 0, 2, -4, 2, L); v.box(-1, -4, 3, 1, -4, 3, L); v.box(-1, -4, 0, 1, -4, 1, HOLE)
    return P.done(m, v)


# ---------------------------------------------------------------------------------------------- jungle
def giant_flower():
    """Sheet: 5 wide stepped petals, hot pink with a lighter pink edge and pale square spots; the top petal
    stands up, the others open forward and sideways like a bowl; stepped yellow cone in the middle; thick green
    stem, 6 broad stepped leaves flat on the ground."""
    PK, YE, LP, G, GD = "#CD1A60", "#F9CA2B", "#FDB4D5", "#2A9D35", "#1A6C2B"
    m = P.model("Prop_Jungle_GiantFlower", 0.33); v = m.vox()
    for k in range(6):
        a = math.radians(30 + 60 * k)
        P.petal(v, (0, 1, 0), (math.cos(a), math.sin(a), 0), (0, 0, 1), 6.5, 2.2, lambda t, s, e, k: G, thick=1)
    v.box(-1, 0, 0, 1, 2, 8, GD)
    axis = (0, -0.55, 0.83)

    def pc(t, s, e, k):
        if k:
            return PK                                                          # plain back
        if e < 0.55:
            return LP
        return LP if (int(round(t)), int(round(s))) in ((3, -1), (5, 1)) else PK
    P.petal(v, (0, 1, 9), (0, 0.15, 1), axis, 8.5, 3.6, pc)
    for sx in (-1, 1):
        P.petal(v, (0, 1, 9), (0.85 * sx, -0.3, 0.42), axis, 7, 3.0, pc)
        P.petal(v, (0, 1, 9), (0.5 * sx, -0.82, -0.1), axis, 7, 3.0, pc)
    v.box(-2, -2, 10, 2, 0, 11, YE); v.box(-1, -2, 12, 1, 0, 13, YE); v.box(0, -1, 14, 0, -1, 15, YE)
    return P.done(m, v)


def palm_tree():
    """Sheet: trunk of tan and brown bands, 2 blocks high each, 2 blocks wide, that shifts sideways by 1 block
    two thirds of the way up; stepped root foot (square here, not a plus); crown of 8 wide stepped fronds that
    bend down, dark green in the middle, lime tips; 3 dark brown square coconuts under the crown."""
    TAN, BRN, DK, G, GD, LM = "#BB7734", "#7A491D", "#3B2311", "#3AB54D", "#1B8535", "#8CEF6B"
    m = P.model("Prop_Jungle_PalmTree", 0.65, odd=False); v = m.vox()
    band = lambda x, y, z: TAN if (z // 2) % 2 else BRN
    v.box(-2, -2, 0, 1, 1, 0, BRN)
    P.fill(v, -1, -1, 1, 0, 0, 13, band); P.fill(v, 0, -1, 12, 1, 0, 18, band)
    v.box(-1, -2, 19, 2, 1, 20, G); v.box(0, -1, 21, 1, 0, 21, GD)
    for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = 5 if sx else 4
        for i in range(n):
            zt = 20 - max(0, i - 1) if sx else 20 - i
            z0 = zt - 2 if i == n - 1 else zt - 1
            c = LM if i == n - 1 else G
            if sx:
                x = 3 + i if sx > 0 else -2 - i
                v.box(x, -1, z0, x, 0, zt, c)
            else:
                y = 2 + i if sy > 0 else -3 - i
                v.box(0, y, z0, 1, y, zt, c)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx = 2 if sx > 0 else -1; cy = 1 if sy > 0 else -2
            for i in (1, 2, 3):
                xs = sorted((cx + sx * (i - 1), cx + sx * i)); ys = sorted((cy + sy * (i - 1), cy + sy * i))
                zt = 20 - i
                v.box(xs[0], ys[0], zt - (2 if i == 3 else 1), xs[1], ys[1], zt, LM if i == 3 else G)
    v.box(2, -1, 16, 3, 0, 17, DK); v.box(-2, -1, 17, -1, 0, 18, DK); v.box(0, -3, 17, 1, -2, 18, DK)
    return P.done(m, v)


def stone_totem():
    """Sheet: 3 stacked stone blocks, each with a cartoon face on the front: smiling, toothy and grumpy from top
    to bottom; square glowing yellow eyes in dark sockets; 2 small stepped stone ears on the sides of the top
    block; darker stone rims between the blocks, 1-step base; green moss on top and on each rim, one vine 1 block
    wide runs down one side of the front."""
    LT, ST, DK, MOSS, YE = "#B3CCBC", "#607D6E", "#3D594B", "#56B51E", "#F6CB16"
    m = P.model("Prop_Jungle_StoneTotem", 0.4); v = m.vox()
    v.box(-5, -3, 0, 5, 3, 1, DK)
    for b, face in ((2, "grumpy"), (10, "teeth"), (18, "smile")):
        v.box(-4, -2, b, 4, 2, b + 6, ST)
        v.paint(-3, -2, b, 3, -2, b + 6, LT)                                   # lighter face panel
        for sx in (-1, 1):
            v.box(min(2 * sx, 3 * sx), -2, b + 4, max(2 * sx, 3 * sx), -2, b + 5, YE)
            v.box(min(2 * sx, 3 * sx), -2, b + 6, max(2 * sx, 3 * sx), -2, b + 6, DK)
        if face == "smile":
            v.box(-2, -2, b + 1, 2, -2, b + 1, DK); v.set(-2, -2, b + 2, DK); v.set(2, -2, b + 2, DK)
        elif face == "teeth":
            v.box(-3, -2, b, 3, -2, b + 2, DK)
            for x in (-2, 0, 2):
                v.set(x, -2, b + 1, LT)
        else:
            v.box(-2, -2, b + 2, 2, -2, b + 2, DK); v.set(-2, -2, b + 1, DK); v.set(2, -2, b + 1, DK)
        if b < 18:
            v.box(-5, -3, b + 7, 5, 3, b + 7, DK)
    for sx in (-1, 1):
        v.box(5 * sx, -1, 20, 5 * sx, 1, 23, ST); v.box(6 * sx, -1, 22, 6 * sx, 1, 23, ST)
    v.box(-4, -2, 25, 4, 2, 25, MOSS); v.box(-2, -1, 26, 2, 1, 26, MOSS)
    for z, xs in ((9, (-5, -4, -1, 0, 3)), (17, (-3, -2, 1, 2, 5)), (1, (-5, -4, 2, 3))):
        for x in xs:
            v.set(x, -3, z, MOSS)
    for x, z in ((-4, 8), (0, 8), (-2, 16), (2, 16), (-3, 24), (1, 24), (1, 23)):
        v.set(x, -3, z, MOSS)                                                  # moss that hangs down
    for z in range(10, 25):
        v.set(4, -3, z, MOSS)                                                  # the vine
    return P.done(m, v)


def vine_arch():
    """Sheet: stone archway, 2 pillars on 2-step feet and a thick stepped arch, open in the middle so players
    can walk through; mixed light and dark grey-green stones; stone plate in the middle of the arch with a
    simple pale sun mark, front only (one plain square here); leaves over the top, vines 1 block wide hang into
    the opening at different lengths; pink flowers (plain squares here): 2 on the arch and 1 on each pillar."""
    S1, S2, G, GD, PK, DK, SUN = "#7A8E82", "#657A6E", "#4CAD35", "#267B32", "#EB648E", "#455C53", "#D5DC8E"
    m = P.model("Prop_Jungle_VineArch", 0.5, odd=False); v = m.vox()
    stone = lambda x, y, z: S2 if ((x // 2) * 5 + (z // 2) * 3 + (y // 2)) % 4 == 0 else S1
    for a, b in ((-12, -7), (6, 11)):
        v.box(a, -3, 0, b, 2, 1, DK); P.fill(v, a + 1, -2, 2, b - 1, 1, 19, stone)
    P.fill(v, -11, -2, 20, -6, 1, 21, stone); P.fill(v, 5, -2, 20, 10, 1, 21, stone)
    P.fill(v, -10, -2, 22, -4, 1, 23, stone); P.fill(v, 3, -2, 22, 9, 1, 23, stone)
    P.fill(v, -8, -2, 24, 7, 1, 27, stone)
    v.box(-3, -3, 24, 2, -3, 27, S1); v.box(-1, -3, 25, 0, -3, 26, SUN)       # plate and its sun
    v.box(-7, -3, 28, 6, 2, 28, G); v.box(-4, -2, 29, 3, 1, 29, G)            # leaves over the top
    for a, b, z in ((-10, -9, 24), (8, 9, 24), (-11, -11, 22), (10, 10, 22), (-9, -9, 25), (8, 8, 25)):
        v.box(a, -3, z, b, 2, z, G)
    for x, y, z, n in ((-2, 0, 23, 3), (1, -1, 23, 6), (-5, 0, 21, 4), (4, -1, 21, 2), (-7, 0, 19, 5), (6, -1, 19, 3)):
        v.box(x, y, z - n + 1, x, y, z, GD)                                   # hanging vines
    for x, z in ((-7, 25), (5, 25), (-11, 12), (8, 7)):
        v.box(x, -3, z - 1, x + 3, -3, z + 2, G)                              # leaf patch behind each flower
        v.box(x + 1, -4, z, x + 2, -4, z + 1, PK)
    return P.done(m, v)


REGISTRY = {
    "Prop_Savanna_AcaciaTree": acacia_tree, "Prop_Savanna_DryBoulder": dry_boulder,
    "Prop_Savanna_TallGrassCluster": tall_grass, "Prop_Savanna_TermiteMound": termite_mound,
    "Prop_Jungle_GiantFlower": giant_flower, "Prop_Jungle_PalmTree": palm_tree,
    "Prop_Jungle_StoneTotem": stone_totem, "Prop_Jungle_VineArch": vine_arch,
}
