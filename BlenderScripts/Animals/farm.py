"""Biome 1 - Farm animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Farm_*_360.png + _spec.json."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv


def chick():
    """Sheet: boxy egg body 8 wide, amber belly, 3-step crown, red ninja headband with knot and tails,
    2-tall eyes with a glint, beak, flat amber wings, 2 legs with toes, tail nub. Voxel 0.3 (as drawn)."""
    Y, AM, O, RED = "#FED21C", "#EC9D11", "#FA6E15", "#D52326"
    r = A.Rig("Animal_Farm_Chick", voxel=0.3, biped=True, dedupe=False)
    b, h = r.body, r.head
    # body: rows z 2..4 (rounded bottom), 8 wide x 6 deep
    b.box(-3, 1, 2, 2, 4, 2, AM)
    b.box(-4, 0, 3, 3, 5, 3, AM)
    b.box(-4, 0, 4, 3, 5, 4, Y)
    r.j["Body"] = (0, 3, 0)
    # head: rows z 5..11
    h.box(-4, 0, 5, 3, 5, 7, Y)
    h.box(-4, 0, 8, 3, 5, 8, RED)                    # headband all the way round
    h.box(-3, 1, 9, 2, 4, 9, Y)                      # 3-step crown
    h.box(-2, 2, 10, 1, 3, 10, Y)
    h.box(-1, 2, 11, 0, 3, 11, Y)
    A.eyes_front(h, 0, 6, 1, h=2, w=2, white="in")   # 2 x 2 eyes with a glint at the top inner corner
    h.sbox(0, -1, 5, 0, -1, 5, O)                    # beak, sticks out 1
    h.sbox(0, 6, 8, 1, 6, 8, RED); h.sbox(0, 7, 8, 0, 7, 8, RED)       # knot
    for (x, y, z) in ((1, 6, 7), (2, 6, 7), (2, 6, 6), (2, 7, 6)):     # two tails, stepping down, out and back
        h.sset(x, y, z, RED)
    r.j["Head"] = (0, 3, 5)
    # wings: flat, 3 x 2, on the sides
    r.wing = r.m.vox(); r.wing.box(4, 2, 3, 4, 4, 4, AM)
    r.j["Wing"] = (4, 3, 5)
    # legs: 1 block thick with 2 toe blocks forward
    r.legF = r.m.vox(); r.legF.box(1, 3, 0, 1, 3, 1, O); r.legF.box(1, 2, 0, 2, 3, 0, O)
    r.j["LegF"] = (1.5, 3.5, 2)
    # tail nub low on the back
    r.tail = r.m.vox(); r.tail.sbox(0, 6, 3, 0, 6, 3, Y)
    r.j["Tail"] = (0, 6, 3.5)
    return r.model()


REGISTRY = {
    "Animal_Farm_Chick": chick,
}


def pig():
    """Sheet: square pink barrel, darker 5 x 3 snout with 2 nostrils, 2 x 2 eyes with a white inner-top block,
    stepped ears folding over the top corners, mud legs and a stepped mud line, square curl tail.
    Odd grid, 9 wide, so the snout and nostrils centre."""
    P, DP, MUD, BK = "#FD8AB9", "#EB4D85", "#653A27", "#211B29"
    r = A.Rig("Animal_Farm_Pig", voxel=0.31, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 3, 2, 2, 2, 1, 7, lambda z: MUD)
    h.box(-4, 0, 2, 4, 2, 10, P)                       # head = the front 3 rows of the barrel
    b.box(-4, 3, 2, 4, 8, 9, P); b.box(-3, 3, 10, 3, 7, 10, P)
    for v in (b, h):                                   # mud: bottom row, then a stepped peak on the flanks
        v.paint(-4, 0, 2, 4, 8, 2, MUD)
        v.paint(-4, 2, 3, 4, 7, 3, MUD)
        v.paint(-4, 4, 4, 4, 5, 4, MUD)
    h.paint(-2, 0, 3, 2, 0, 3, MUD); b.paint(-1, 8, 3, 1, 8, 3, MUD)
    h.box(-2, -2, 5, 2, -1, 7, DP)                     # snout 5 x 3
    h.spaint(1, -2, 6, 1, -2, 6, BK)                   # nostrils
    h.spaint(2, 0, 8, 3, 0, 9, BK); h.spaint(2, 0, 9, 2, 0, 9, A.WHITE)   # eyes
    h.sbox(2, 1, 11, 4, 2, 11, DP); h.sbox(2, 1, 12, 3, 2, 12, DP)       # ears: 3 wide, then 2
    h.spaint(3, 0, 10, 4, 0, 10, DP)                   # ... folding over the front top corner
    t = r.tail = r.m.vox()                             # square curl, seen from the side
    for (y, z) in ((9, 8), (10, 8), (11, 8), (11, 9), (11, 10), (10, 10), (9, 10)):
        t.set(0, y, z, DP)
    r.j.update(Body=(0.5, 5, 0), Head=(0.5, 3, 6), Tail=(0.5, 9, 8.5))
    return r.model()


def sheep():
    """Sheet: lumpy cream wool body, dark face 5 wide, white 2 x 2 eyes with the pupil inner-bottom, ears out
    sideways with pink inside, stepped wool cap, blue collar, gold bell, wool tail nub. Odd grid."""
    W_, W2, DK, PK, BL, GD = "#FDEBCB", "#E7CDA4", "#413742", "#FCAAB1", "#1E79E5", "#FDC315"
    r = A.Rig("Animal_Farm_Sheep", voxel=0.3, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 2, 3, 8, lambda z: DK)
    b.box(-3, 3, 2, 3, 9, 8, W_)                       # wool: sides
    b.box(-2, 2, 3, 2, 10, 8, W_)                      # front and back
    b.box(-2, 3, 9, 2, 9, 9, W_)                       # top
    b.sbox(4, 3, 4, 4, 6, 8, W_); b.sbox(4, 7, 3, 4, 9, 6, W_)   # side lumps
    b.box(-1, 4, 10, 1, 7, 10, W_)                     # lump on the back
    b.paint(-4, 2, 2, 4, 10, 3, W2)                    # darker underside
    b.box(-3, 1, 7, 3, 2, 7, BL)                       # blue collar
    b.box(-1, 0, 4, 1, 1, 6, GD)                       # bell 3 x 3 with a nub on each side
    b.box(0, 0, 3, 0, 1, 3, GD); b.box(0, 0, 7, 0, 0, 7, GD)
    h.box(-2, 0, 8, 2, 2, 11, DK)                      # dark face
    h.box(-2, 3, 8, 2, 3, 12, W_)                      # wool behind it
    h.box(-1, -1, 8, 1, -1, 9, DK)                     # muzzle
    h.spaint(1, 0, 10, 2, 0, 11, A.WHITE); h.spaint(1, 0, 10, 1, 0, 10, A.EYE)
    h.sbox(3, 0, 10, 4, 1, 11, DK); h.spaint(3, 0, 10, 4, 0, 10, PK)     # ears
    h.box(-2, 0, 12, 2, 3, 12, W_); h.box(-2, 1, 13, 2, 3, 13, W_); h.box(-1, 1, 14, 1, 2, 14, W_)    # cap
    t = r.tail = r.m.vox(); t.box(-1, 11, 6, 1, 11, 7, W_)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 3, 8), Tail=(0.5, 11, 7))
    return r.model()


def cow():
    """Sheet: white box body with 3 black patches a side, head raised on the front, black eye patches with a
    white 1 x 2 eye, pink 5 x 3 muzzle, cream horns, black ears with pink inside, udder, red strap with a gold
    bell, thin tail with a black tuft. Odd grid at 0.25 so the face details land on whole blocks."""
    W_, BK, PK, PD, CR, RED, GD = "#ECE6EB", "#342D3C", "#FB9EAA", "#E0717F", "#F9D5A3", "#CD332B", "#FEC60D"
    r = A.Rig("Animal_Farm_Cow", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 3, 2, 2, 5, 1, 10, lambda z: BK if z == 0 else W_)
    b.box(-4, 0, 5, 4, 11, 12, W_)
    for (y0, z0, y1, z1) in ((7, 10, 10, 12), (8, 9, 9, 9), (2, 5, 6, 7), (2, 8, 4, 8), (10, 5, 11, 8), (9, 5, 9, 6)):
        b.spaint(4, y0, z0, 4, y1, z1, BK)             # patches, stepped edges
    b.spaint(3, 7, 12, 3, 10, 12, BK)                  # the top one runs onto the back
    b.spaint(3, 0, 5, 4, 0, 8, BK); b.spaint(3, 11, 6, 4, 11, 10, BK)
    for (y, z) in ((4, 12), (3, 12), (3, 11), (2, 11), (1, 11), (1, 10), (0, 10)):
        b.spaint(4, y, z, 4, y, z, RED)                # red strap down each shoulder
    b.paint(-4, 4, 12, 4, 4, 12, RED); b.paint(-4, 0, 10, 4, 0, 10, RED)
    b.box(-1, -2, 6, 1, -1, 9, GD); b.box(0, -1, 10, 0, -1, 10, GD)      # bell
    b.box(-1, 5, 4, 1, 8, 4, PK)                       # udder and 4 teats
    for y in (5, 8):
        b.sbox(1, y, 3, 1, y, 3, PK)
    h.box(-3, -1, 11, 3, 3, 17, W_)
    h.box(-2, -3, 11, 2, -2, 13, PK)                   # muzzle
    h.spaint(1, -3, 12, 1, -3, 12, PD)                 # nostrils
    h.spaint(1, -1, 14, 3, -1, 17, BK); h.spaint(3, 0, 14, 3, 1, 17, BK)   # eye patches wrap the corners
    h.spaint(2, -1, 15, 2, -1, 16, A.WHITE)
    h.sbox(2, 1, 18, 2, 2, 19, CR)                     # horns
    h.sbox(4, 2, 15, 5, 3, 16, BK); h.spaint(4, 2, 15, 5, 2, 15, PK)     # ears
    t = r.tail = r.m.vox()
    t.box(0, 12, 12, 0, 12, 12, W_); t.box(0, 13, 8, 0, 13, 12, W_)
    t.box(-1, 13, 6, 1, 13, 7, BK); t.box(0, 14, 6, 0, 14, 7, BK)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 2, 12), Tail=(0.5, 12, 12.5))
    return r.model()


def goat():
    """Sheet: tan body 8 wide, head 6 wide and 6 tall, cream muzzle 4 x 3 with a 2-step beard, 2 x 2 eyes,
    dark horns sweeping up and back in steps with a hooked tip, drooping ears, teal scarf with a hanging end,
    cream chest and belly, short upright tail, black hooves."""
    T, C, BR, TEAL, BK = "#D1A26C", "#F1DDC3", "#5D3A26", "#5BA59D", "#252027"
    r = A.Rig("Animal_Farm_Goat", voxel=0.25)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 5, 1, 7, lambda z: BK if z == 0 else T)
    b.box(-4, 0, 5, 3, 8, 9, T)
    b.paint(-4, 3, 5, 3, 6, 5, C)                      # cream belly
    b.paint(-2, 0, 5, 1, 0, 8, C)                      # cream chest
    b.box(-3, -1, 10, 2, 3, 11, TEAL)                  # scarf round the neck
    b.box(-1, -1, 7, 0, -1, 9, TEAL)                   # its hanging end
    h.box(-3, -1, 12, 2, 3, 17, T)
    h.box(-2, -3, 12, 1, -2, 14, C)                    # muzzle
    h.box(-1, -3, 11, 0, -2, 11, C); h.box(-1, -3, 9, 0, -3, 10, C)      # beard
    h.spaint(1, -1, 15, 2, -1, 16, A.WHITE); h.spaint(1, -1, 15, 1, -1, 16, BK)   # eyes on the front corners
    horn = {18: range(0, 4), 19: (0, 1, 2, 3, 4, 7, 8), 20: range(2, 9), 21: range(4, 8)}
    for z, ys in horn.items():
        for y in ys:
            x0 = 1 if (z <= 19 and y <= 4) else 2      # splays outward as it sweeps back
            h.sbox(x0, y, z, x0 + 1, y, z, BR)
    e = r.add("Ear", (3, 2.5, 16), parent="Head", pair=True)             # drooping ears
    e.box(3, 1, 16, 3, 3, 16, T); e.box(3, 1, 15, 4, 3, 15, T); e.box(4, 1, 13, 4, 3, 14, T)
    t = r.tail = r.m.vox(); t.box(-1, 9, 9, 0, 9, 11, T)
    r.j.update(Body=(0, 4, 0), Head=(0, 1, 12), Tail=(0, 9, 9.5))
    return r.model()


def horse():
    """Sheet: tall legs with white socks and black hooves, short body, upright neck, long head with a cream
    muzzle, white plus star, eyes on the front corners, upright ears, cream forelock, mane and thick tail,
    blue saddle blanket with a cream edge. Odd grid at 0.25."""
    B, C, W_, BL, BK = "#8D3716", "#FDF2CB", "#EDEDF4", "#2C7BDD", "#231A25"
    r = A.Rig("Animal_Farm_Horse", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 3, 3, 10, 0, 9, lambda z: BK if z == 0 else W_ if z <= 3 else B)
    b.box(-3, 0, 10, 3, 11, 15, B)
    b.sbox(4, 3, 11, 4, 9, 15, C); b.box(-4, 3, 16, 4, 9, 16, C)         # blanket, 1 block proud: cream edge
    b.spaint(4, 4, 12, 4, 8, 15, BL); b.paint(-4, 4, 16, 4, 8, 16, BL)   # ... blue inside
    h.box(-2, 0, 16, 2, 4, 18, B)                      # neck
    h.box(-2, -1, 19, 2, 3, 24, B)                     # skull
    h.box(-1, -2, 19, 1, -2, 21, B)                    # snout
    h.box(-1, -4, 19, 1, -3, 21, C)                    # cream muzzle
    h.spaint(1, -4, 20, 1, -4, 20, kv.shade(C, 0.72))  # nostrils
    h.spaint(2, -1, 21, 2, 0, 22, BK); h.spaint(2, -1, 22, 2, -1, 22, W_)   # eyes
    h.spaint(2, -1, 23, 2, 0, 23, kv.shade(B, 0.6))    # dark brow
    h.spaint(0, -1, 22, 0, -1, 24, W_)                 # straight white stripe
    h.sbox(2, 1, 25, 2, 2, 26, B); h.sbox(2, 1, 27, 2, 1, 27, B)         # ears
    h.box(-1, -1, 25, 1, 3, 25, C)                     # forelock between the ears
    h.box(-1, 4, 19, 1, 5, 25, C)                      # mane down the back of the head ...
    h.box(-1, 5, 16, 1, 6, 18, C); h.box(-1, 7, 16, 1, 7, 17, C)         # ... and the neck, onto the withers
    t = r.tail = r.m.vox()
    t.box(-1, 12, 11, 1, 13, 15, C); t.box(-1, 13, 6, 1, 14, 11, C); t.box(0, 13, 5, 0, 14, 5, C)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 2.5, 16), Tail=(0.5, 12, 15))
    return r.model()


def bull():
    """Sheet: heavy charcoal body with a stepped hump, low head set into the front, beige muzzle, red eyes
    under a heavy brow, gold nose ring and forehead diamond, ivory horns going out then up with bronze tips,
    straw rope over the shoulders, white paper tags on the chest, gold bands above the hooves, thin tail with
    a tuft. Odd grid at 0.25, 15 wide."""
    CH, IV, BZ, GD, RED, MZ, HF, RG = "#463943", "#EDDABD", "#C69243", "#EBC375", "#D42A2E", "#B8A48F", "#2A2229", "#F3C63B"
    r = A.Rig("Animal_Farm_Bull", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 4, 4, 4, 2, 9, lambda z: HF if z <= 1 else GD)
    b.box(-7, 0, 4, 7, 13, 13, CH)
    for z, hw, y0, y1 in ((14, 6, 2, 13), (15, 5, 2, 12), (16, 5, 2, 11), (17, 4, 2, 10), (18, 3, 3, 9), (19, 2, 4, 8)):
        b.box(-hw, y0, z, hw, y1, z, CH)               # stepped hump
    b.paint_if(lambda x, y, z, old: 1 <= y <= 12 and abs(z - (8.63 + 0.684 * y)) <= 0.8, GD)   # straw rope
    b.spaint(6, 0, 9, 6, 0, 13, GD); b.paint(-5, 0, 8, 5, 0, 8, GD)      # ... looping under the muzzle
    b.box(0, -1, 5, 0, -1, 8, A.WHITE); b.sbox(3, -1, 6, 3, -1, 8, A.WHITE)              # paper tags
    h.box(-5, -1, 11, 5, 1, 17, CH); h.box(-3, -1, 18, 3, 1, 18, CH)     # skull
    h.box(-3, -3, 11, 3, -2, 13, MZ)                   # muzzle
    h.spaint(3, -1, 14, 3, -1, 14, RED)                # eyes
    h.sbox(2, -2, 15, 4, -2, 15, kv.shade(CH, 0.8))    # heavy brow
    h.spaint(0, -1, 16, 1, -1, 18, RG)                 # plain gold square, 3 x 3 (odd grid: 2 wide cannot be centred)
    h.sbox(1, -4, 9, 1, -4, 11, RG); h.box(0, -4, 9, 0, -4, 9, RG); h.box(0, -4, 11, 0, -4, 11, RG)   # nose ring
    h.sbox(6, -1, 17, 7, 1, 18, IV); h.sbox(5, -1, 18, 5, 1, 18, IV)     # horns: out ...
    h.sbox(6, -1, 19, 7, 0, 21, IV)                    # ... then up
    h.sbox(6, -1, 22, 7, 0, 23, BZ)                    # bronze tips
    t = r.tail = r.m.vox()
    t.box(0, 14, 12, 0, 14, 12, CH); t.box(0, 15, 7, 0, 15, 12, CH); t.box(-1, 15, 5, 1, 15, 6, CH)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 1.5, 13), Tail=(0.5, 14, 12.5))
    return r.model()


def golden_rooster():
    """Sheet: round golden body, cream ruff with a stepped bib, square head, crimson crown comb and wattle,
    orange beak, eyes on the front corners, folded wings with orange tips, fan of plumes (gold, orange, teal,
    orange, teal from the top), thin orange legs with 3 toes and a cream spur."""
    import math
    G, O, RED, TEAL, CR, BK = "#FABC06", "#E56305", "#CB2A2F", "#168572", "#FEF9BC", "#1D1B26"
    r = A.Rig("Animal_Farm_GoldenRooster", voxel=0.25, biped=True)
    b, h = r.body, r.head
    b.ellipsoid(0, 5, 9.5, 4.2, 5.2, 4.7, G)
    b.box(-4, 1, 12, 3, 6, 13, CR)                     # ruff, 1 block proud
    b.paint_if(lambda x, y, z, old: z >= 12, CR)
    b.paint_if(lambda x, y, z, old: y <= 2 and ((z == 11 and -3 <= x <= 2) or (z == 10 and -2 <= x <= 1)
                                               or (z == 9 and -1 <= x <= 0)), CR)   # stepped bib
    b.fix_diagonals()
    h.box(-3, 2, 14, 2, 5, 18, G)
    h.box(-1, 0, 16, 0, 1, 16, O)                      # beak
    h.box(-1, 1, 13, 0, 1, 15, RED)                    # wattle
    h.spaint(2, 2, 16, 2, 2, 17, BK); h.spaint(1, 2, 16, 1, 2, 16, BK); h.spaint(1, 2, 17, 1, 2, 17, A.WHITE)
    for y, top in ((1, 21), (2, 22), (3, 20), (4, 23), (5, 23), (6, 20), (7, 22)):
        h.box(-1, y, 19, 0, y, top, RED)               # comb: 3 points front to back ...
    h.sbox(1, 4, 19, 1, 5, 21, RED)                    # ... and a lower one each side
    w = r.wing = r.m.vox()                             # folded wings hug the body: gold shoulder, orange tip
    for z, (y0, y1, col) in {11: (4, 8, G), 10: (4, 9, G), 9: (4, 9, G), 8: (5, 9, O), 7: (6, 9, O), 6: (8, 9, O)}.items():
        for y in range(y0, y1 + 1):
            for x in range(2, 5):
                if (x, y, z) not in b.c:
                    w.set(x, y, z, col)
    w.box(5, 4, 9, 5, 8, 10, G)
    lg = r.legF = r.m.vox()                            # thin legs, 3 toes, cream spur
    lg.box(2, 5, 1, 2, 6, 5, O); lg.box(2, 3, 0, 2, 7, 0, O); lg.box(1, 4, 0, 3, 5, 0, O)
    lg.set(3, 6, 2, CR)
    t = r.tail = r.m.vox()                             # fan of plumes from the tail root
    y0, z0 = 8.0, 10.0

    def reach(th):
        rr = 10.5 - (min(th, 90) - 10) / 80 * 4.0 - max(0.0, th - 90) / 25 * 0.6
        if any(abs(th - e) < 4 for e in (37, 62, 87)):
            rr -= 1.2                                  # notch between two plumes
        return rr
    for y in range(7, 20):
        for z in range(3, 22):
            dy, dz = y + .5 - y0, z + .5 - z0
            rad, th = math.hypot(dy, dz), math.degrees(math.atan2(dy, dz))
            if not 6 <= th <= 116 or rad < 1.0:
                continue
            band = 0 if th < 37 else 1 if th < 62 else 2 if th < 87 else 3
            if rad <= reach(th):
                t.box(-1, y, z, 0, y, z, (G, TEAL, O, TEAL)[band])
            if rad <= reach(th) - 1.5:
                t.sbox(1, y, z, 2, y, z, (O, TEAL, O, TEAL)[band])
    for c in [c for c in t.c if c in b.c]:
        del t.c[c]
    t.fix_diagonals()
    r.j.update(Body=(0, 5, 0), Head=(0, 4, 14), Wing=(4, 4.5, 11), LegF=(2.5, 6, 6), Tail=(0, 8.5, 10))
    return r.model()


REGISTRY.update({
    "Animal_Farm_Pig": pig, "Animal_Farm_Sheep": sheep, "Animal_Farm_Cow": cow, "Animal_Farm_Goat": goat,
    "Animal_Farm_Horse": horse, "Animal_Farm_Bull": bull, "Animal_Farm_GoldenRooster": golden_rooster,
})
