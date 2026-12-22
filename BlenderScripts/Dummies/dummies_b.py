"""Training dummies 02 to 10 (SA-4). Sheets: ConceptSheets/Dummies. Same build as Dummy_01: parts Base, Post, Torso,
Head; front = -Y; the target stands one block proud of the chest; every joint sits where a part meets the one below.
Neon-ready details are separate parts named <Parent>Glow (BaseGlow, TorsoGlow, HeadGlow) that share the parent's
joint; meta.neon lists them and meta.parents says what each one rides on."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv


class Dm:
    def __init__(self, id, V):
        self.id = id; self.V = V
        self.m = kv.Model(id, "Dummies", "dummy", voxel=V, odd=True, origin="custom")
        self.base, self.post, self.torso, self.head = (self.m.vox() for _ in range(4))
        self.glows = {}

    def glow(self, parent):
        if parent not in self.glows:
            self.glows[parent] = self.m.vox()
        return self.glows[parent]

    def target(self, zc, y, cols, round_=False, glow=None):
        """Square rings, outer colour first, on the layer y (one block in front of the chest). glow = a colour
        whose rings go to TorsoGlow."""
        R = len(cols) - 1
        for x in range(-R, R + 1):
            for z in range(zc - R, zc + R + 1):
                r = max(abs(x), abs(z - zc))
                if round_ and abs(x) == R and abs(z - zc) == R:
                    continue
                col = cols[R - r]
                (self.glow("Torso") if col == glow else self.torso).set(x, y, z, col)
        self.m.meta["target"] = {"centre": [0, round(y * self.V, 4), round((zc + 0.5) * self.V, 4)],
                                 "size": round((2 * R + 1) * self.V, 4)}

    def done(self, post_z, torso_z, head_z):
        named = {"Base": self.base, "Post": self.post, "Torso": self.torso, "Head": self.head}
        glows = [(n + "Glow", g, n) for n, g in self.glows.items() if g.c]
        for n, g, _ in glows:
            g.fix_diagonals()
        taken = set()
        for v in [g for _, g, _ in glows] + [self.post, self.head, self.torso, self.base]:
            for c in list(v.c):
                if c in taken:
                    del v.c[c]
            taken |= set(v.c)
        jz = {"Base": 0, "Post": post_z, "Torso": torso_z, "Head": head_z}
        sym = True
        allc = {}
        for name in ("Base", "Post", "Torso", "Head"):
            v = named[name]
            before = set(v.c)
            if v.fix_diagonals():
                new = set(v.c) - before
                print("DUMMY_FIX %s %s +%d %s" % (self.id, name, len(new), sorted(new)[:8]))
                clash = [c for c in new if c in allc or any(c in g.c for _, g, _ in glows)]
                if clash:
                    print("DUMMY_OVERLAP %s %s %s" % (self.id, name, clash[:8]))
            for c in v.c:
                allc[c] = name
            self.m.part(name, v, joint_cells=(0.5, 0.5, jz[name]))
        for n, g, parent in glows:
            self.m.part(n, g, joint_cells=(0.5, 0.5, jz[parent]))
        for _, v, _, _ in self.m.parts:
            if any(v.c.get((-x, y, z)) != col for (x, y, z), col in v.c.items()):
                sym = False
        if not sym:
            self.m.symmetric = None
        self.m.meta.update(front="-Y", joints="Post on Base, Torso on Post (wobble pivot), Head on Torso")
        if glows:
            self.m.meta["neon"] = [n for n, _, _ in glows]
            self.m.meta["parents"] = {n: p for n, _, p in glows}
        return self.m


def front(v, x, z):
    ys = [c[1] for c in v.c if c[0] == x and c[2] == z]
    return min(ys) if ys else None


def back(v, x, z):
    ys = [c[1] for c in v.c if c[0] == x and c[2] == z]
    return max(ys) if ys else None


def fpaint(v, cells, col, sym=True, to=None):
    """Recolour the front-most block of each (x, z); to = a glow grid that takes the block instead."""
    for x, z in cells:
        for xx in ((x, -x) if sym and x else (x,)):
            y = front(v, xx, z)
            if y is not None:
                (to or v).set(xx, y, z, col)


def bpaint(v, cells, col, to=None):
    for x, z in cells:
        y = back(v, x, z)
        if y is not None:
            (to or v).set(x, y, z, col)


def rect(x0, z0, x1, z1):
    return [(x, z) for x in range(x0, x1 + 1) for z in range(z0, z1 + 1)]


def mottle(v, base, others, block=2):
    """Swap `base` for one of `others` in blocks, so rock reads as boulders, not noise."""
    for (x, y, z), col in list(v.c.items()):
        if col != base:
            continue
        k = ((x + 40) // block * 7 + (y + 40) // block * 13 + (z // block) * 5 + ((x + 40) // block) * (z // block)) % 7
        if k < len(others):
            v.c[(x, y, z)] = others[k]


# ---------------------------------------------------------------------------------------------- 02 Stone Golem
def stone_golem():
    """Sheet Dummy_02: square stone head with a heavy dark V brow, amber eyes 2 x 2 and a jaw one block proud; moss
    caps on the head, shoulders and base, dripping; light grey boulder torso split by dark crack channels; blocky
    stone arm stubs; amber and grey target; dark stone post on a 2-step stone base with moss."""
    L_, M_, D_, G1, G2, AM = "#7D8494", "#545C6B", "#3E4552", "#73AC24", "#4B8429", "#FDCA29"
    d = Dm("Dummy_02_StoneGolem", 0.28)
    b, p, t, h = d.base, d.post, d.torso, d.head
    b.box(-8, -5, 0, 8, 5, 1, M_); b.box(-6, -4, 2, 6, 4, 3, L_)
    b.sbox(3, -4, 4, 6, 4, 4, G1)
    for x, y in ((6, -4), (4, -4), (3, -4), (6, 1), (6, -2), (5, 4), (3, 4)):
        b.spaint(x, y, 3, x, y, 3, G2)
    p.box(-1, -1, 2, 1, 1, 8, D_)
    t.box(-2, -2, 8, 2, 2, 8, M_); t.box(-3, -3, 9, 3, 3, 9, M_); t.box(-4, -3, 10, 4, 3, 10, L_)
    t.box(-5, -3, 11, 5, 3, 18, L_)
    t.spaint(4, -3, 11, 4, 3, 18, D_); t.paint(-5, -3, 14, 5, 3, 14, D_); t.spaint(5, 0, 11, 5, 0, 18, D_)
    t.paint(-1, 3, 11, -1, 3, 18, D_); t.paint(2, 3, 14, 2, 3, 18, D_); t.paint(0, -3, 9, 0, -3, 10, D_)
    t.sbox(6, -1, 13, 8, 1, 16, M_)
    t.sbox(6, -1, 17, 8, 1, 17, G1); t.spaint(3, -3, 18, 5, 3, 18, G1)
    for x, y, z in ((5, -3, 17), (5, -3, 16), (4, -3, 17), (5, 3, 17), (5, 1, 17), (8, -1, 16), (6, 1, 16)):
        t.spaint(x, y, z, x, y, z, G2)
    d.target(14, -4, [AM, M_, D_, AM])
    h.box(-4, -3, 19, 4, 3, 25, L_)
    h.box(-3, -4, 19, 3, -4, 20, M_)
    h.spaint(2, -3, 21, 3, -3, 22, AM)
    h.sbox(2, -4, 24, 4, -4, 24, D_); h.sbox(1, -4, 23, 2, -4, 23, D_); h.set(0, -4, 23, D_)
    h.box(-4, -3, 26, 4, 3, 26, G1); h.carve(2, -3, 26, 4, -3, 26); h.carve(-4, 2, 26, -3, 3, 26)
    for x, y, z in ((-4, -3, 25), (-3, -3, 25), (-1, -3, 25), (-4, 0, 25), (4, 1, 25), (4, 2, 25), (0, 3, 25), (-4, -1, 24)):
        h.paint(x, y, z, x, y, z, G2)
    return d.done(2, 8, 19)


# ---------------------------------------------------------------------------------------------- 03 Iron Knight
def iron_knight():
    """Sheet Dummy_03: steel helmet with a dark visor opening, 2 white square eyes and a small nose guard; red plume
    on a gold base, stepping up and curling to the back; big pale steel shoulder plates with a gold lower edge,
    dark arm stubs; tapered blue-grey breastplate with a gold belt; red, white and gold target; dark steel post
    on a 2-step steel base with gold corner blocks."""
    P_, B_, D_, G_, R_, K_, W_ = "#D4DBE5", "#7C8CA5", "#4A556C", "#DEA31E", "#BC2226", "#1C1B2A", "#FFFFFF"
    d = Dm("Dummy_03_IronKnight", 0.26)
    b, p, t, h = d.base, d.post, d.torso, d.head
    b.box(-6, -4, 0, 6, 4, 1, B_); b.box(-4, -3, 2, 4, 3, 3, P_)
    for sy in (-4, 3):
        b.sbox(5, sy, 0, 6, sy + 1, 1, G_)
    p.box(-1, -1, 2, 1, 1, 8, D_)
    t.box(-2, -2, 8, 2, 2, 8, B_); t.box(-3, -3, 9, 3, 3, 9, B_); t.box(-4, -3, 10, 4, 3, 10, G_)
    t.box(-4, -3, 11, 4, 3, 18, B_)
    t.sbox(5, -2, 12, 6, 2, 15, D_)
    t.sbox(5, -3, 16, 7, 3, 18, P_); t.sbox(5, -3, 16, 7, 3, 16, G_)
    t.paint(-4, -3, 18, 4, 3, 18, P_)
    d.target(14, -4, [R_, W_, G_, R_])
    h.box(-3, -3, 19, 3, 3, 25, "#A9B4C6")
    h.paint(-3, -3, 19, 3, 3, 19, B_); h.paint(-3, -3, 25, 3, 3, 25, P_); h.paint(0, -3, 20, 0, 3, 25, P_)
    h.paint(-2, -3, 21, 2, -3, 23, K_)
    h.spaint(1, -3, 21, 1, -3, 22, W_)
    h.box(0, -4, 23, 0, -4, 25, P_)
    h.box(-1, -1, 26, 1, 1, 26, G_)
    h.box(-1, -2, 27, 1, 1, 28, R_); h.box(-1, -1, 29, 1, 3, 30, R_); h.box(-1, 2, 28, 1, 3, 28, R_)
    return d.done(2, 8, 19)


def veins(g, t, y, zc, R, top, bottom, sx_list=(-1, 1), off=2):
    """A frame of glowing lines round the target: down both sides from `top`, then stepping in to a point at
    `bottom`. Only blocks the torso already has are taken."""
    cells = []
    for sx in sx_list:
        x = R + off
        for z in range(top, zc - R, -1):
            cells.append((sx * x, z))
        z = zc - R
        while x > 0 and z >= bottom:
            cells.append((sx * x, z)); z -= 1
            if z < bottom:
                break
            cells.append((sx * x, z)); x -= 1
            cells.append((sx * x, z))
        for xx in range(0, x + 1):
            cells.append((sx * xx, max(z, bottom)))
    for x, z in cells:
        if (x, y, z) in t.c:
            g.set(x, y, z, t.c[(x, y, z)])


# ---------------------------------------------------------------------------------------------- 04 Magma Core
def magma_core():
    """Sheet Dummy_04: jagged dark volcanic rock head with 2 glowing yellow eyes 2 x 2, an orange zigzag grin and 2
    short rock horns; black-brown rock torso with glowing orange lava veins, stepped, front and back (TorsoGlow);
    chunky rock arm stubs; red, orange and yellow target; dark rock post in a square lava pool on a 2-step
    black rock base with redder corner blocks."""
    A, B, O, Y, R_, RC = "#2D1E26", "#542E35", "#FD6D05", "#FEB60C", "#C22C1D", "#6E2630"
    d = Dm("Dummy_04_MagmaCore", 0.26)
    b, p, t, h = d.base, d.post, d.torso, d.head
    b.box(-8, -5, 0, 8, 5, 2, A); b.box(-6, -4, 3, 6, 4, 4, B)
    for sy in (-5, 3):
        b.sbox(6, sy, 0, 8, sy + 2, 2, RC)
    bg = d.glow("Base")
    for x in range(-4, 5):
        for y in range(-2, 3):
            bg.set(x, y, 4, Y if abs(x) in (2, 3) and abs(y) <= 1 else O)
    p.box(-1, -1, 3, 1, 1, 9, A)
    t.box(-2, -2, 9, 2, 2, 9, A); t.box(-4, -3, 10, 4, 3, 10, A); t.box(-5, -4, 11, 5, 4, 19, A)
    t.box(-4, -3, 20, 4, 3, 20, A)
    t.sbox(6, -2, 14, 9, 1, 17, A)
    mottle(t, A, [B, B])
    tg = d.glow("Torso")
    veins(tg, t, -4, 15, 3, 19, 11)
    for x, z in [(x, 18) for x in range(-4, 4)] + [(3, 17), (2, 17), (2, 16), (1, 16), (1, 15), (0, 15), (0, 14),
                                                    (-1, 14), (-1, 13), (-2, 13), (-2, 12), (-3, 12), (-4, 12)]:
        if (x, 4, z) in t.c:
            tg.set(x, 4, z, O)
    for sx in (-1, 1):                                            # the veins run on over the shoulders
        for x in (6, 7):
            if (sx * x, -2, 17) in t.c:
                tg.set(sx * x, -2, 17, O)
    for c in tg.c:
        tg.c[c] = O
    d.target(15, -5, [R_, O, Y, O])
    h.box(-4, -3, 21, 4, 3, 27, A); h.box(-1, -2, 28, 1, 2, 28, A)
    h.sbox(3, -1, 28, 4, 1, 29, B); h.scarve(4, 3, 27, 4, 3, 27); h.scarve(4, -3, 21, 4, -3, 21)
    mottle(h, A, [B])
    hg = d.glow("Head")
    for x, z in rect(2, 25, 3, 26):
        hg.set(x, -3, z, Y); hg.set(-x, -3, z, Y)
    for x in range(-3, 4):
        hg.set(x, -3, 23, O)
    for x in (-2, 0, 2):
        hg.set(x, -3, 22, O)
    return d.done(3, 9, 21)


# ---------------------------------------------------------------------------------------------- 05 Ice Crystal
def ice_crystal():
    """Sheet Dummy_05: pale blue square ice head with 2 square deep blue eyes 2 x 2 and no mouth; crown of ice
    crystals, a tall pale one in the middle and 2 shorter blue ones on each side; white snow collar on the
    shoulders, dripping; mid-blue ice torso in layers narrowing to the post; arms of bright blue crystals with
    white icicles under each; deep blue and white target; deep blue post on a 2-step ice base with snow."""
    I_, M_, L_, D_, W_, BR = "#7DDCFC", "#4BB6F4", "#A5EDFD", "#0C62D2", "#E3F2FA", "#3FC4FF"
    d = Dm("Dummy_05_IceCrystal", 0.25)
    b, p, t, h = d.base, d.post, d.torso, d.head
    b.box(-7, -4, 0, 7, 4, 1, M_); b.box(-7, -4, 2, 7, 4, 2, W_)
    b.box(-5, -3, 3, 5, 3, 3, M_); b.box(-5, -3, 4, 5, 3, 4, W_)
    for x, y in ((6, -4), (2, -4), (4, 4), (0, -4), (7, 1), (7, -2), (1, 4)):
        b.spaint(x, y, 1, x, y, 1, W_)
    for x, y in ((4, -3), (1, -3), (5, 0), (3, 3)):
        b.spaint(x, y, 3, x, y, 3, W_)
    p.box(-1, -1, 3, 1, 1, 9, D_)
    t.box(-2, -2, 9, 2, 2, 9, M_); t.box(-3, -2, 10, 3, 2, 10, I_); t.box(-4, -3, 11, 4, 3, 11, M_)
    for z in range(12, 19):
        t.box(-5, -3, z, 5, 3, z, M_ if (z // 2) % 2 == 0 else I_)
    t.box(-6, -4, 19, 6, 4, 20, W_)
    for x, y, z in ((5, -3, 18), (5, -3, 17), (4, -3, 18), (5, 3, 18), (2, 3, 18), (2, 3, 17), (5, 1, 18), (5, -1, 18), (5, -1, 17)):
        t.spaint(x, y, z, x, y, z, W_)
    t.sbox(6, -1, 14, 7, 1, 17, BR); t.sbox(8, 0, 15, 9, 0, 16, BR); t.sbox(8, 0, 17, 8, 0, 18, L_)
    t.sbox(6, -1, 18, 6, 1, 18, BR)
    t.sbox(6, 0, 12, 6, 0, 13, W_); t.sbox(8, 0, 13, 8, 0, 14, W_)
    d.target(15, -4, [D_, W_, D_, W_])
    h.box(-3, -3, 21, 3, 3, 27, I_)
    h.spaint(1, -3, 24, 2, -3, 25, D_)
    h.paint(-3, -3, 21, 3, 3, 21, M_)
    h.box(-1, -1, 28, 1, 1, 30, L_); h.box(0, 0, 31, 0, 0, 32, L_)
    h.sbox(2, -1, 28, 3, 1, 29, BR); h.sbox(3, 0, 30, 3, 0, 30, BR); h.sbox(2, -1, 29, 2, 1, 29, M_)
    return d.done(3, 9, 21)


# ---------------------------------------------------------------------------------------------- 06 Samurai Shogun
def samurai_shogun():
    """Sheet Dummy_06: dark helmet with a gold front plate and 2 tall gold horns curving up like a crescent; stepped
    crimson and gold neck guard on the sides and back; black face with 2 white square eyes and a gold
    moustache; crimson plate torso with gold edge lines, layered shoulder plates, dark arm stubs; crimson and
    cream target; plain flat gold rope belt band, no knot and no hanging ends; dark wood post on a 2-step wood base with
    gold corner blocks."""
    C_, DC, G_, G2, K_, CR, W_, WD, WD2 = "#B41E21", "#74151D", "#FDB415", "#D98E0A", "#2E232C", "#FCDEAA", "#FFFFFF", "#6B3B1E", "#4E2A16"
    d = Dm("Dummy_06_SamuraiShogun", 0.27)
    b, p, t, h = d.base, d.post, d.torso, d.head
    b.box(-6, -4, 0, 6, 4, 1, WD2); b.box(-4, -3, 2, 4, 3, 3, WD)
    for sy in (-4, 3):
        b.sbox(5, sy, 0, 6, sy + 1, 1, G_)
    p.box(-1, -1, 2, 1, 1, 9, WD2)
    t.box(-2, -2, 9, 2, 2, 9, DC); t.box(-3, -3, 10, 3, 3, 10, C_); t.box(-4, -3, 11, 4, 3, 11, G_)
    t.fill_if(lambda x, y, z: True, -4, -3, 12, 4, 3, 13, lambda x, y, z: G_ if (x + y + z) % 2 == 0 else G2)   # flat belt band, flush
    t.box(-4, -3, 14, 4, 3, 20, C_)
    t.sbox(5, -2, 15, 6, 2, 17, K_)
    t.sbox(5, -3, 18, 8, 3, 20, C_); t.sbox(5, -3, 18, 8, 3, 18, G_); t.sbox(7, -3, 20, 8, 3, 20, G_)
    t.spaint(4, -3, 14, 4, 3, 20, G_)
    d.target(17, -4, [C_, CR, C_, CR])
    h.box(-3, -3, 21, 3, 3, 25, K_)
    h.sset(2, -3, 24, W_)
    h.box(-2, -4, 22, 2, -4, 22, G_); h.sset(2, -4, 21, G_); h.set(0, -4, 23, G_)
    h.sbox(4, -1, 23, 4, 3, 25, C_); h.sbox(5, -1, 23, 5, 3, 23, G_); h.spaint(4, -1, 24, 4, 3, 24, G_)
    h.box(-4, 4, 23, 4, 4, 25, C_); h.paint(-4, 4, 24, 4, 4, 24, G_); h.box(-5, 4, 23, 5, 4, 23, G_)
    h.box(-4, -4, 26, 4, 4, 27, K_); h.box(-3, -3, 28, 3, 3, 28, K_)
    h.paint(-4, -4, 26, 4, 4, 26, DC)
    h.box(-1, -5, 26, 1, -5, 28, G_); h.box(-2, -4, 28, 2, -4, 28, K_)
    for x, z in ((2, 28), (3, 28), (3, 29), (4, 29), (4, 30), (5, 30), (5, 31), (5, 32), (4, 32), (4, 33)):
        h.sset(x, -4, z, G_)
    return d.done(2, 9, 21)


# ---------------------------------------------------------------------------------------------- 07 Cyber Mecha
def cyber_mecha():
    """Sheet Dummy_07: square steel head with blue side plates, one wide glowing cyan visor bar in a dark frame and
    2 dark antennae with cyan tips; blue and steel armoured torso with small cyan light blocks and 3 cyan bars
    down the back; round blue shoulders with a grey bolt, arm stubs with a cyan cuff; cyan and hot pink target;
    steel piston post with dark collars; 2-step base with cut corners and cyan light panels. All cyan is Glow."""
    BL, CY, DK, ST, PK, GR = "#2353E3", "#3CEAF6", "#333E56", "#D2DBF4", "#ED349B", "#8E99B5"
    d = Dm("Dummy_07_CyberMecha", 0.28)
    b, p, t, h = d.base, d.post, d.torso, d.head
    b.box(-7, -4, 0, 7, 4, 2, DK); b.box(-5, -3, 3, 5, 3, 3, ST)
    for sy in (-1, 1):
        b.scarve(7, sy * 4, 0, 7, sy * 3, 2); b.scarve(6, sy * 4, 0, 6, sy * 4, 2)
        b.scarve(5, sy * 3, 3, 5, sy * 3, 3)
    bg = d.glow("Base")
    for x in range(-2, 3):
        bg.set(x, -4, 1, CY); bg.set(x, 4, 1, CY)
    for y in range(-1, 2):
        bg.set(7, y, 1, CY); bg.set(-7, y, 1, CY)
    p.box(-1, -1, 3, 1, 1, 10, ST); p.box(-2, -2, 4, 2, 2, 4, DK); p.box(-2, -2, 9, 2, 2, 9, DK)
    t.box(-2, -2, 10, 2, 2, 10, DK); t.box(-3, -3, 11, 3, 3, 11, GR); t.box(-4, -3, 12, 4, 3, 12, BL)
    t.box(-5, -3, 13, 5, 3, 20, BL); t.box(-4, -3, 21, 4, 3, 21, ST)
    t.paint(-2, -3, 13, 2, 3, 20, GR)
    t.sbox(6, -2, 17, 8, 2, 20, BL); t.scarve(8, -2, 20, 8, 2, 20); t.scarve(8, -2, 17, 8, 2, 17)
    t.sbox(7, -3, 18, 7, -3, 19, GR)
    t.sbox(6, -1, 14, 7, 1, 16, DK)
    tg = d.glow("Torso")
    for sx in (-1, 1):
        for y in range(-1, 2):
            for x in (6, 7):
                tg.set(sx * x, y, 14, CY)
        tg.set(sx * 4, -3, 18, CY); tg.set(sx * 4, -3, 19, CY)
        tg.set(sx * 5, 0, 14, CY); tg.set(sx * 5, 0, 15, CY)
    for x in (-2, 0, 2):
        for z in range(14, 20):
            tg.set(x, 3, z, CY)
    d.target(16, -4, [CY, PK, BL, PK], round_=True, glow=CY)
    h.box(-3, -3, 22, 3, 3, 28, ST)
    h.sbox(4, -2, 23, 4, 2, 27, BL)
    h.paint(-3, -3, 24, 3, -3, 27, DK)
    hg = d.glow("Head")
    for x in range(-2, 3):
        for z in (25, 26):
            hg.set(x, -3, z, CY)
    h.sbox(2, 0, 29, 2, 0, 30, DK)
    hg.set(2, 0, 31, CY); hg.set(-2, 0, 31, CY)
    return d.done(3, 10, 22)


# ---------------------------------------------------------------------------------------------- 08 Obsidian Demon
def obsidian_demon():
    """Sheet Dummy_08: friendly cartoon monster. Dark violet square head with 2 big purple horns curving up, pink
    square eyes and a wide pink grin with 2 short fangs; dark violet torso with thick glowing purple rune lines,
    stepped, front and back (TorsoGlow); 2 small bat wings on the back, purple inside; stone arm stubs with 3
    pink block fingers; violet, pink and red target; dark violet 2-step base with small pink-red stepped points."""
    DV, PU, PK, RD, V2, W_ = "#361552", "#992BE3", "#ED8BF7", "#E51765", "#4A2070", "#FFFFFF"
    d = Dm("Dummy_08_ObsidianDemon", 0.27)
    b, p, t, h = d.base, d.post, d.torso, d.head
    b.box(-8, -5, 0, 8, 5, 1, DV); b.box(-6, -4, 2, 6, 4, 3, V2)
    for sy in (-5, 5):
        for cx in (-6, 0, 6):
            b.box(cx - 1, sy, 2, cx + 1, sy, 2, RD); b.set(cx, sy, 3, RD)
    for sx in (-7, 7):
        b.box(sx, -1, 2, sx, 1, 2, RD); b.set(sx, 0, 3, RD)
    p.box(-1, -1, 2, 1, 1, 9, DV)
    t.box(-2, -2, 9, 2, 2, 9, DV); t.box(-3, -3, 10, 3, 3, 10, DV); t.box(-4, -3, 11, 4, 3, 11, DV)
    t.box(-5, -3, 12, 5, 3, 12, DV); t.box(-6, -3, 13, 6, 3, 21, DV); t.box(-5, -3, 22, 5, 3, 22, DV)
    t.sbox(7, -2, 15, 9, 1, 18, V2)
    for x, y in ((7, -1), (9, -1), (8, 1)):
        t.sbox(x, y, 13, x, y, 14, PK)
    for sx in (-1, 1):                                            # bat wings, one block behind the back
        for z, x0, x1 in ((23, 5, 11), (22, 4, 11), (21, 4, 10), (20, 5, 9)):
            for x in range(x0, x1 + 1):
                rim = x in (x0, x1) or z == 23
                t.set(sx * x, 4, z, DV if rim else PU)
        t.set(sx * 6, 4, 19, DV); t.set(sx * 8, 4, 19, DV)
    tg = d.glow("Torso")
    veins(tg, t, -3, 17, 3, 21, 12, off=1)
    for x, z in [(x, 20) for x in range(-4, 5)] + [(0, z) for z in range(13, 20)] + [(x, 16) for x in range(-3, 4)] + \
                [(-3, 15), (-3, 14), (3, 15), (3, 14)]:
        if (x, 3, z) in t.c:
            tg.set(x, 3, z, PU)
    for c in tg.c:
        tg.c[c] = PU
    d.target(17, -4, [PU, PK, RD, PK], round_=True)
    h.box(-4, -3, 23, 4, 3, 29, DV)
    h.spaint(2, -3, 26, 3, -3, 27, PK)
    h.paint(-3, -3, 24, 3, -3, 24, PK); h.spaint(3, -3, 25, 3, -3, 25, PK)
    h.spaint(1, -3, 23, 1, -3, 23, W_)
    for x, z in ((4, 30), (5, 30), (5, 31), (6, 31), (6, 32), (6, 33), (5, 33), (5, 34)):
        h.sbox(x, -1, z, x, 1, z, PU)
    return d.done(2, 9, 23)


# ---------------------------------------------------------------------------------------------- 09 Black Hole
def black_hole():
    """Sheet Dummy_09 (redrawn without crosses): big jet-black stepped sphere head with 2 small white square eyes;
    1 glowing ring round the head, white with a pale orange edge, flat (HeadGlow); dark indigo torso with a few
    white stars, each ONE square block; a purple swirl band low on the front and sides that ends in a spiral on
    the back; lilac rock arm stubs; white and purple target; post with a purple stepped spiral; round 3-step
    dark base with a glowing white band round the lowest step (BaseGlow)."""
    K_, IN, W_, PO, PU, PU2, LI = "#1B1524", "#2F2363", "#FDFCFD", "#FECC84", "#8B52F2", "#5B35B3", "#826CC5"
    d = Dm("Dummy_09_BlackHole", 0.24)
    b, p, t, h = d.base, d.post, d.torso, d.head
    bg = d.glow("Base")

    def disc(v, z0, z1, rx, ry, col):
        for x in range(-12, 13):
            for y in range(-12, 13):
                if (x / rx) ** 2 + (y / ry) ** 2 <= 1.0:
                    for z in range(z0, z1 + 1):
                        v.set(x, y, z, col)
    disc(b, 0, 1, 9.3, 7.3, K_); disc(b, 2, 3, 7.3, 5.6, IN); disc(b, 4, 4, 5.3, 4.2, K_)
    for (x, y, z) in list(b.c):
        if z == 1 and any((x + dx, y + dy, 1) not in b.c for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            bg.set(x, y, 1, W_)
    p.box(-1, -1, 4, 1, 1, 12, IN)
    ring = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
    for (x, y, z) in list(p.c):
        if (x, y) in ring and (z + ring.index((x, y)) // 2) % 4 == 0:
            p.c[(x, y, z)] = PU
    prof = {12: (2, 2), 13: (3, 3), 14: (5, 4), 15: (6, 4), 16: (6, 4), 24: (6, 4), 25: (5, 3), 26: (3, 3)}
    for z in range(12, 27):
        hw, hd = prof.get(z, (7, 4))
        t.box(-hw, -hd, z, hw, hd, z, IN)
    for x, z in ((-5, 23), (5, 20), (-6, 17), (4, 15), (-2, 14), (6, 23)):
        fpaint(t, [(x, z)], W_, sym=False)
    for x, z in ((-4, 22), (3, 14), (5, 17)):
        bpaint(t, [(x, z)], W_)
    for (x, y, z) in list(t.c):                                   # the swirl band: rises from left to right
        hw, hd = prof.get(z, (7, 4))
        zb = 14 + (x + 7) * 3 // 14
        if (y == -hd and z in (zb, zb + 1)) or (x == hw and z in (17, 18)) or (x == -hw and z in (14, 15)):
            t.c[(x, y, z)] = PU
    spiral = [(x, 21) for x in range(-4, 5)] + [(-4, z) for z in range(16, 21)] + [(x, 16) for x in range(-4, 3)] + \
             [(2, z) for z in range(16, 20)] + [(x, 19) for x in range(-2, 3)] + [(-2, 18)] + \
             [(x, 21) for x in range(5, 8)] + [(7, 20), (7, 19), (7, 18)]
    bpaint(t, spiral, PU)
    t.sbox(8, -2, 19, 10, 1, 22, LI)
    d.target(19, -5, [W_, PU, W_, PU2], round_=True)
    h.ellipsoid(0, 0, 32, 5.6, 5.6, 5.6, K_)
    h.box(-2, -2, 26, 2, 2, 27, K_)
    fpaint(h, [(2, 33)], W_)
    hg = d.glow("Head")
    for x in range(-12, 13):
        for y in range(-9, 10):
            o = (x / 11.4) ** 2 + (y / 7.9) ** 2
            i = (x / 8.6) ** 2 + (y / 6.6) ** 2
            if o <= 1.0 and i > 1.0:
                edge = ((abs(x) + 1) / 11.4) ** 2 + (y / 7.9) ** 2 > 1.0 or (x / 11.4) ** 2 + ((abs(y) + 1) / 7.9) ** 2 > 1.0
                hg.set(x, y, 31, PO if edge else W_); hg.set(x, y, 32, PO if edge else W_)
    return d.done(4, 12, 26)


# ---------------------------------------------------------------------------------------------- 10 Rainbow Celestial
def rainbow_celestial():
    """Sheet Dummy_10: head is one big golden five-point star with stepped edges and only 2 square black dot eyes;
    its 2 lower points rest on the body with a short red neck between them; barrel torso of 6 clean bands, red,
    orange, yellow, green, blue, purple; short round white arm stubs; white and gold target; gold square post;
    white stepped cloud base."""
    RD, OR, YE, GN, BL, PU, W_, GO, GO2, K_ = "#FC3B6A", "#FD8B2A", "#FEE851", "#3DCC71", "#52B1FD", "#9E5AFC", "#FCFAFD", "#FDC513", "#E9A90C", "#1B1524"
    d = Dm("Dummy_10_RainbowCelestial", 0.31)
    b, p, t, h = d.base, d.post, d.torso, d.head
    b.box(-6, -3, 0, 6, 3, 1, W_); b.box(-4, -2, 2, 4, 2, 2, W_); b.box(-2, -2, 3, 2, 2, 3, W_)
    b.sbox(5, -1, 2, 5, 1, 2, W_); b.scarve(6, -3, 1, 6, -3, 1); b.scarve(6, 3, 1, 6, 3, 1)
    p.box(-1, -1, 3, 1, 1, 8, GO)
    bands = {8: PU, 9: PU, 10: BL, 11: BL, 12: GN, 13: GN, 14: YE, 15: YE, 16: OR, 17: OR, 18: RD, 19: RD}
    prof = {8: (2, 2), 9: (3, 2), 10: (4, 3), 11: (4, 3), 18: (5, 3), 19: (4, 3)}
    for z in range(8, 20):
        hw, hd = prof.get(z, (5, 3))
        t.box(-hw, -hd, z, hw, hd, z, bands[z])
    t.sbox(6, -1, 14, 7, 1, 16, W_)
    t.box(-1, -1, 20, 1, 1, 21, RD)
    d.target(14, -4, [W_, GO, W_, GO], round_=True)
    star = {31: (0, 0), 30: (0, 1), 29: (0, 1), 28: (0, 2), 27: (0, 6), 26: (0, 6), 25: (0, 5), 24: (0, 4),
            23: (0, 3), 22: (0, 4), 21: (2, 5), 20: (4, 5)}
    for z, (x0, x1) in star.items():
        for x in range(x0, x1 + 1):
            h.sbox(x, -2, z, x, 2, z, GO)
    for (x, y, z) in list(h.c):                                   # a darker gold rim so the star reads from far
        if abs(y) == 2 and any((x + dx, y, z + dz) not in h.c for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            h.c[(x, y, z)] = GO2
    h.spaint(2, -2, 25, 2, -2, 26, K_)
    return d.done(3, 8, 20)


REGISTRY = {
    "Dummy_02_StoneGolem": stone_golem,
    "Dummy_03_IronKnight": iron_knight,
    "Dummy_04_MagmaCore": magma_core,
    "Dummy_05_IceCrystal": ice_crystal,
    "Dummy_06_SamuraiShogun": samurai_shogun,
    "Dummy_07_CyberMecha": cyber_mecha,
    "Dummy_08_ObsidianDemon": obsidian_demon,
    "Dummy_09_BlackHole": black_hole,
    "Dummy_10_RainbowCelestial": rainbow_celestial,
}
