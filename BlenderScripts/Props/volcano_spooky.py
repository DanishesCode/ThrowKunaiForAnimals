"""Volcano and Spooky props (SA-4). Sheets: ConceptSheets/Props/Prop_Volcano_*, Prop_Spooky_*.
Extra parts: the geyser's lava jets (Lava) and the gate's two wings (GateL, GateR).
Left out on purpose: the square curl in each gate wing (a curl of blocks reads as a letter or number)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _prop_lib as P


def _hsh(x, y, z=0):
    return (x * 7 + y * 13 + z * 5 + x * y) % 11


# --------------------------------------------------------------------------------------------- volcano
def dino_ribcage():
    """Sheet: 5 cream rib arches in a row, 2 blocks thick, stepped at the shoulders; tan spine along the top with
    one square knob on each arch; 2 low strips of red-brown earth with a few orange blocks along the sides; open
    tunnel from front to back (5.5 studs wide and 7 high inside)."""
    CR, C2, SP, EARTH, OR = "#FBE0B4", "#DDB57C", "#AD8B5C", "#944525", "#FB7B22"
    m = P.model("Prop_Volcano_DinoRibcage", 0.55, odd=False); v = m.vox()
    for sx in (-1, 1):
        a, b = (-8, -5) if sx < 0 else (4, 7)
        P.fill(v, a, -1, 0, b, 18, 0, lambda x, y, z: OR if _hsh(x, y) % 6 == 0 else EARTH)
    for y in (0, 4, 8, 12, 16):
        for x0, x1, z0, z1 in ((-7, -6, 1, 9), (-6, -5, 10, 11), (-5, -3, 12, 13), (-3, 2, 14, 14)):
            v.box(x0, y, z0, x1, y + 1, z1, CR); v.box(-1 - x1, y, z0, -1 - x0, y + 1, z1, CR)
        v.box(-1, y, 16, 0, y + 1, 16, C2)
    v.box(-1, 0, 15, 0, 17, 15, SP)
    return P.done(m, v)


def fern_tree():
    """Sheet: straight trunk 4 blocks thick, 2 browns in a checker pattern; crown of 8 wide stepped fronds that
    hang down, dark green in the middle, lime tips; 2 lime fern curls on top, turned away from each other (a
    stalk with a square bud here: a hook of blocks reads as a letter)."""
    G, GD, LM, B1, B2 = "#4AA233", "#236D26", "#9CD62C", "#7A442C", "#442A20"
    m = P.model("Prop_Volcano_FernTree", 0.7, odd=False); v = m.vox()
    P.fill(v, -2, -2, 0, 1, 1, 11, lambda x, y, z: B1 if ((x + 2) // 2 + (y + 2) // 2 + z // 2) % 2 else B2)
    P.crown(v, -1, -1, 13, 5, 5, 3, G, LM, cap=GD)
    v.box(-2, -1, 14, -2, 0, 16, LM); v.box(-4, -1, 16, -3, 0, 17, LM)        # 2 curls: a stalk with a bud that
    v.box(1, -1, 14, 1, 0, 17, LM); v.box(2, -1, 17, 3, 0, 18, LM)            # leans away from the other one
    return P.done(m, v)


def lava_geyser():
    """Sheet: dark volcanic cone in 5 uneven steps, 2 purple-greys, open at the top; orange lava cracks 1 block
    wide run down every side; square lava jets in the crater, the middle one tallest, shorter ones all round;
    jets fade from orange at the bottom to pale yellow at the tips (part Lava, so it can pulse)."""
    R1, R2, OR, YE, PALE = "#3C2C3C", "#533C4E", "#FC6414", "#FDB324", "#FEF2AB"
    m = P.model("Prop_Volcano_LavaGeyser", 0.4); v = m.vox(); lv = m.vox()
    hs = (7, 6, 5, 4, 4)
    for i in range(5):
        h = hs[i]
        P.fill(v, -h, -h, 2 * i, h, h, 2 * i + 1, lambda x, y, z: R2 if _hsh(x // 2, y // 2, z // 2) % 3 == 0 else R1)
    v.carve(-3, -3, 8, 3, 3, 9); v.paint(-3, -3, 7, 3, 3, 7, OR)
    us = ((-2, -1, -1, 0, 1), (3, 2, 1, 1, 0), (-4, -3, -2, -2, -1), (1, 1, 2, 1, 1))
    for side in range(4):
        def put(u, d, z):
            x, y = ((u, -d), (d, u), (-u, d), (-d, -u))[side]
            v.set(x, y, z, OR)
        for i in range(5):
            h = hs[i]; u = us[side][i]
            put(u, h, 2 * i); put(u, h, 2 * i + 1)
            if i < 4:
                put(us[side][i + 1], h, 2 * i + 1)
    jet = lambda x, y, z: OR if z < 12 else YE if z < 16 else PALE
    for x in range(-3, 4):
        for y in range(-3, 4):
            r = max(abs(x), abs(y)); side = 0 if y == -r else 1 if x == r else 2 if y == r else 3
            if r <= 1:
                top = 19
            elif r == 2:
                top = (15, 16, 14, 13)[side] - (2 if abs(x) == abs(y) else 0)
            else:
                top = (11, 12, 10, 11)[side] - (2 if abs(x) == abs(y) else 0)
            for z in range(8, top + 1):
                lv.set(x, y, z, jet(x, y, z + (2 if z == top else 0)))
    v.fix_diagonals(); lv.fix_diagonals()
    m.part("Rock", v, (0.0, 0.0, 0.0)); m.part("Lava", lv, joint_cells=(0.5, 0.5, 8))
    return m


def obsidian_spire():
    """Sheet: about 12 square columns packed together, tallest in the middle toward the back, shorter ones in
    front and at the sides; dark violet, near black toward the back, lighter purple top block on each column;
    orange lava lines and yellow-orange blocks round the foot."""
    DK, MID, TOP, OR, YE = "#311C44", "#4A2C62", "#8346C3", "#FE620F", "#FEAD15"
    m = P.model("Prop_Volcano_ObsidianSpire", 0.55); v = m.vox()
    cols = ((-1, 0, 3, 22), (-3, -1, 2, 17), (2, -1, 2, 15), (-1, -3, 2, 13), (1, -3, 2, 9), (-3, -3, 2, 8), (-5, -1, 2, 10),
            (4, 0, 2, 7), (-4, 2, 2, 12), (2, 2, 2, 14), (-1, 3, 2, 16), (3, -4, 2, 5), (-5, -4, 2, 4), (4, 3, 2, 6),
            (-3, 4, 2, 9), (1, -5, 2, 4), (-2, -5, 2, 6))

    def best(x, y):
        return max([(c[3], i) for i, c in enumerate(cols) if c[0] <= x < c[0] + c[2] and c[1] <= y < c[1] + c[2]] or [(0, 0)])
    for x in range(-5, 6):
        for y in range(-5, 6):
            v.set(x, y, 0, YE if _hsh(x, y) % 3 == 0 else OR)
            h, i = best(x, y)
            for z in range(1, h):
                v.set(x, y, z, TOP if z == h - 1 else DK if (cols[i][1] >= 2 or i % 2) else MID)
    for x, z in ((-1, 1), (-1, 2), (0, 2), (0, 3), (3, 1), (-4, 1), (-4, 2)):
        P.front(v, x, z, OR)
    return P.done(m, v)


# ---------------------------------------------------------------------------------------------- spooky
def iron_gate():
    """Sheet: 2 square grey-purple pillars, darker foot and cap; orange lantern cube with a yellow window on each
    pillar; 2 closed dark gate wings, vertical bars, curved stepped top edge with a round knob at the inner end of
    each wing; left and right mirror each other. Parts: Pillars, GateL (+X), GateR."""
    DK, ST, OR, YE = "#34273D", "#816E91", "#FD852A", "#FEEC6D"
    m = P.model("Prop_Spooky_IronGate", 0.4); v = m.vox(); g = m.vox()
    for sx in (-1, 1):
        c = 10 * sx
        v.box(c - 3, -3, 0, c + 3, 3, 1, DK); v.box(c - 2, -2, 2, c + 2, 2, 15, ST); v.box(c - 3, -3, 16, c + 3, 3, 17, DK)
        v.box(c - 1, -1, 18, c + 1, 1, 20, OR)
        for x, y in ((c, -1), (c, 1), (c - 1, 0), (c + 1, 0)):
            v.set(x, y, 19, YE)
        v.box(c - 1, -1, 21, c + 1, 1, 21, DK); v.set(c, 0, 22, DK)
    g.box(1, 0, 1, 6, 0, 2, DK); g.box(1, 0, 12, 6, 0, 12, DK)
    for x in (1, 3, 5):
        g.box(x, 0, 1, x, 0, 18 - x, DK)
    g.box(6, 0, 1, 6, 0, 13, DK)
    for x in range(1, 7):
        g.box(x, 0, 18 - x, x, 0, 19 - x, DK)
    g.box(1, 0, 19, 2, 0, 20, DK)
    v.fix_diagonals(); g.fix_diagonals()
    m.part("Pillars", v, (0.0, 0.0, 0.0)); m.pair("GateL", "GateR", g, joint_cells=(7, 0.5, 1))
    return m


def jack_o_lantern():
    """Sheet: round pumpkin in steps, orange with darker vertical grooves; happy face on the front: 2 stepped
    triangle eyes, wide smile with 2 square teeth, warm yellow glow; crooked dark green stem, light green curly
    vine with one leaf."""
    OR, GRV, GLOW, VINE, STEM = "#F67B03", "#B44605", "#FEE83B", "#65AB16", "#355C1B"
    m = P.model("Prop_Spooky_JackOLantern", 0.25, odd=False); v = m.vox()
    groove = (-7, -3, 2, 6)
    for z0, z1, h in ((0, 1, 6), (2, 4, 8), (5, 14, 10), (15, 17, 8), (18, 19, 6)):
        cut = int(round(h * 0.4))
        for x in range(-h, h):
            for y in range(-h, h):
                ax = x if x >= 0 else -x - 1; ay = y if y >= 0 else -y - 1
                if (h - 1 - ax) + (h - 1 - ay) < cut:
                    continue
                g = (x in groove and ay >= h - 3) or (y in groove and ax >= h - 3)
                for z in range(z0, z1 + 1):
                    v.set(x, y, z, GRV if g else OR)
    face = [(x, 11) for x in range(-7, -2)] + [(x, 12) for x in range(-6, -3)] + [(-5, 13)]
    face += [(-1 - x, z) for x, z in list(face)]
    face += [(x, 6) for x in range(-5, 5)] + [(x, 7) for x in range(-7, 7) if x not in (-3, -2, 1, 2)]
    face += [(x, 8) for x in (-8, -7, 6, 7)]
    for x, z in face:
        P.front(v, x, z, GLOW)
    v.box(-1, -1, 20, 0, 0, 22, STEM); v.box(0, -1, 23, 1, 0, 24, STEM); v.box(1, -1, 25, 2, 0, 25, STEM)
    v.box(1, 0, 20, 4, 0, 20, VINE); v.box(4, 0, 21, 4, 0, 22, VINE); v.box(5, -1, 22, 7, 0, 23, VINE)
    return P.done(m, v)


def tombstone():
    """Sheet: rounded grey-lilac slab, 4 blocks thick, on a 2-step base; smiling ghost shape in relief on the
    front, 1 block deep, 2 square eyes and an open smile; dark crack lines on the front, chipped top corner;
    green moss on the top left and on the base; small purple mushroom at the front right; no writing, plain back."""
    ST, DK, LT, MOSS, PU = "#8C8BA6", "#5C5C75", "#B4B2CA", "#6BB131", "#8B57F0"
    m = P.model("Prop_Spooky_Tombstone", 0.3); v = m.vox()
    v.box(-7, -3, 0, 7, 3, 1, DK); v.box(-6, -2, 2, 6, 2, 2, DK)
    v.box(-5, -2, 3, 5, 1, 17, ST); v.box(-4, -2, 18, 4, 1, 18, ST); v.box(-3, -2, 19, 3, 1, 19, ST)
    v.carve(4, -2, 16, 5, 1, 18); v.carve(3, -2, 19, 3, 1, 19); v.carve(5, -2, 15, 5, 1, 15)   # chipped corner
    for x, z in ((-4, 15), (-4, 14), (-3, 14), (-3, 13), (4, 8), (3, 8), (3, 7), (3, 6), (4, 5)):
        v.paint(x, -2, z, x, -2, z, DK)                                       # cracks
    for z, a, b in ((6, 0, 0), (7, -2, 2), (8, -2, 2), (9, -2, 2), (10, -2, 2), (11, -2, 2), (12, -2, 2), (13, -2, 2), (14, -1, 1)):
        v.box(a, -3, z, b, -3, z, LT)
    v.set(-2, -3, 6, LT); v.set(2, -3, 6, LT)                                 # the ghost's 3 feet
    v.set(-1, -3, 12, DK); v.set(1, -3, 12, DK); v.box(-1, -3, 10, 1, -3, 10, DK); v.set(0, -3, 9, DK)
    v.box(-5, -2, 18, -5, 1, 18, MOSS); v.paint(-4, -2, 18, -2, 1, 18, MOSS); v.box(-4, -2, 19, -3, 1, 19, MOSS)
    v.paint(-5, -2, 16, -5, -2, 17, MOSS); v.paint(-4, -2, 17, -4, -2, 17, MOSS)
    v.paint(-7, -3, 1, -4, -3, 1, MOSS); v.paint(-7, -3, 0, -6, -3, 0, MOSS); v.paint(6, -3, 1, 7, 0, 1, MOSS)
    v.set(5, -3, 2, LT); v.box(4, -3, 3, 6, -3, 3, PU); v.set(5, -3, 4, PU)   # mushroom
    return P.done(m, v)


def dead_tree():
    """Sheet: thick dark purple trunk, a lighter purple band of bark winds round it; 4 crooked branches with
    short twigs, no leaves; knot hole on the front with a tiny glowing orange smile; small orange lantern on a
    lilac cord hangs from the left branch; 6 stepped roots all round."""
    PU, BAND, OR, LI, HOLE = "#55266B", "#8E4DBA", "#FD8514", "#AC67FA", "#2A1238"
    m = P.model("Prop_Spooky_TwistedDeadTree", 0.5); v = m.vox()

    def bark(x, y, z):
        a = (math.atan2(y, x) / (2 * math.pi)) % 1.0
        return BAND if ((z / 9.0 - a) % 1.0) < 0.2 else PU
    P.fill(v, -2, -2, 0, 2, 2, 7, bark); P.fill(v, -1, -1, 8, 1, 1, 15, bark)
    for x0, y0, x1, y1 in ((3, -1, 5, 0), (-5, 0, -3, 1), (-1, 3, 0, 5), (0, -5, 1, -3), (2, 3, 4, 4), (-4, -4, -2, -3)):
        v.box(x0, y0, 0, x1, y1, 0, PU)
    v.box(3, -1, 1, 3, 0, 1, PU); v.box(-3, 0, 1, -3, 1, 1, PU); v.box(0, -3, 1, 1, -3, 1, PU)
    v.box(-1, -2, 4, 1, -2, 6, HOLE)
    for x, z in ((-1, 6), (1, 6), (-1, 4), (0, 4), (1, 4)):
        v.set(x, -2, z, OR)
    v.box(-4, -1, 10, -2, 0, 11, PU); v.box(-5, -1, 11, -4, 0, 14, PU); v.box(-7, -1, 14, -5, 0, 15, PU)   # left
    v.box(-7, 0, 16, -7, 0, 18, PU); v.box(-5, 0, 16, -5, 0, 17, PU)
    v.box(2, -1, 12, 4, 0, 13, PU); v.box(4, -1, 13, 5, 0, 17, PU)                                          # right
    v.box(6, 0, 17, 7, 0, 17, PU); v.box(7, 0, 18, 7, 0, 19, PU); v.box(5, 0, 18, 5, 0, 20, PU)
    v.box(-1, -1, 16, 0, 0, 19, PU); v.box(-2, 0, 19, -2, 0, 21, PU); v.box(-3, 0, 21, -3, 0, 23, PU)       # top
    v.box(1, 0, 19, 1, 0, 20, PU); v.box(2, 0, 20, 2, 0, 22, PU)
    v.box(-1, 2, 11, 0, 4, 12, PU); v.box(-1, 4, 13, 0, 5, 16, PU); v.box(0, 6, 16, 0, 6, 18, PU)            # back
    v.box(-6, 0, 12, -6, 0, 13, LI); v.box(-7, -1, 9, -6, 0, 11, OR)                                        # lantern
    return P.done(m, v)


REGISTRY = {
    "Prop_Volcano_DinoRibcage": dino_ribcage, "Prop_Volcano_FernTree": fern_tree,
    "Prop_Volcano_LavaGeyser": lava_geyser, "Prop_Volcano_ObsidianSpire": obsidian_spire,
    "Prop_Spooky_IronGate": iron_gate, "Prop_Spooky_JackOLantern": jack_o_lantern,
    "Prop_Spooky_Tombstone": tombstone, "Prop_Spooky_TwistedDeadTree": dead_tree,
}
