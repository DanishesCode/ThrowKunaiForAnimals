"""Biome 11 - Sakura animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Sakura_*_360.png + _spec.json.
Part names are the ones AnimalRigBuilder animates: the owl's key is part of Head, the kitsune's 9 tails are
Tail (middle 3), Tail2 (its left 3) and Tail3 (its right 3). Small flowers are plain squares or round lumps."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"


def shiba():
    """Sheet: golden orange body, cream belly, chest, cheeks and paws; black square eyes with a glint, cream
    eyebrow squares, black nose, open smile with a pink tongue; upright ears, cream inside; red collar with a
    gold bell; pink blossom with a yellow middle beside the ear on his left; tail curled over the back in a flat
    square spiral, orange and cream. Not mirrored: the blossom."""
    OR, DO, CR, PK, RED, GO, YE = "#F29234", "#D47423", "#FBE9D2", "#FE95BC", "#C52420", "#F7C52B", "#FBD534"
    r = A.Rig("Animal_Sakura_ShibaInu", voxel=0.23, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 5, 4, 11, lambda z: CR if z < 2 else OR)
    b.box(-4, 3, 5, 4, 14, 10, OR)
    b.paint(-3, 3, 5, 3, 14, 5, CR); b.paint(-3, 3, 5, 3, 3, 9, CR)          # belly, chest
    b.box(-5, 2, 10, 5, 7, 10, RED)                                          # collar
    b.box(-1, 2, 7, 1, 2, 9, GO); b.paint(0, 2, 7, 0, 2, 7, DO)              # bell
    h.box(-5, -1, 11, 5, 6, 18, OR)
    h.paint(-5, -1, 11, 5, 1, 13, CR)                                        # cheeks
    h.box(-2, -3, 11, 2, -2, 14, CR); h.paint(-1, -3, 14, 1, -3, 14, BK)     # muzzle, nose
    h.paint(-1, -3, 12, 1, -3, 12, BK); h.paint(0, -3, 11, 0, -3, 11, PK)    # smile, tongue
    h.spaint(2, -1, 15, 3, -1, 16, BK); h.spaint(3, -1, 16, 3, -1, 16, A.WHITE)
    h.spaint(2, -1, 17, 3, -1, 17, CR)                                       # eyebrows
    h.sbox(3, 2, 19, 5, 4, 19, OR); h.sbox(4, 2, 20, 5, 4, 20, OR); h.spaint(4, 2, 19, 4, 2, 20, CR)   # ears
    h.box(4, -2, 16, 6, -2, 18, PK); h.paint(5, -2, 17, 5, -2, 17, YE)       # blossom: a square, not a plus
    t = r.tail = r.m.vox()
    t.box(-1, 11, 11, 1, 15, 15, OR)
    for y, z in ((11, 11), (15, 11), (11, 15), (15, 15)):
        t.carve(-1, y, z, 1, y, z)
    for y, z in ((12, 14), (13, 14), (14, 14), (14, 13), (14, 12), (13, 12), (12, 12)):
        t.paint(-1, y, z, 1, y, z, CR)
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 5, 11), Tail=(0.5, 13, 11))
    r.m.symmetric = None
    return r.model()


def tanuki():
    """Sheet: round brown body, big cream belly; dark patches round black eyes with a glint, cream muzzle, black
    nose, open smile; wide straw hat with a stepped brim, the ears stick out through it, green leaf on the front;
    blue shoulder strap and a small blue bag on the belly; short arms with dark hands, 2 short dark legs; thick
    banded tail that covers the middle of the back view.
    Parts: Body, Head, ArmL, ArmR, LegL, LegR, Tail. Not mirrored: strap, bag, leaf."""
    BR, CR, DK, GRN, ST, BLU, SAL = "#A26338", "#F3D6AA", "#412A26", "#4BA32F", "#F5C355", "#3F86DE", "#E0705F"
    STD = "#DCA63C"
    r = A.Rig("Animal_Sakura_Tanuki", voxel=0.24, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(1, 5, 0, 3, 8, 2, DK)
    r.j["LegF"] = (2.5, 6.5, 3)
    A.blob(b, -5, 2, 2, 5, 10, 11, BR, p=2.8)
    for x in range(0, 4):
        for z in range(3, 10):
            if not (x == 3 and z in (3, 9)):
                A.front(b, x, z, CR)                                         # belly
    for x, z in ((-3, 10), (-2, 9), (-1, 8), (0, 7), (1, 6)):
        A.front(b, x, z, BLU, sym=False)                                     # strap
    for x, z in ((-3, 10), (-2, 9), (-1, 8), (0, 7), (1, 6), (2, 5)):
        A.back(b, x, z, BLU, sym=False)
    yf = min(k[1] for k in b.c if k[0] == 2 and k[2] == 4)
    b.box(1, yf - 1, 3, 3, yf - 1, 5, BLU)                                   # bag
    A.rbox(h, -5, 2, 11, 5, 9, 18, BR)
    h.paint(-4, 2, 12, 4, 2, 12, CR)
    h.spaint(1, 2, 13, 4, 2, 16, DK); h.spaint(2, 2, 14, 3, 2, 15, BK); h.spaint(3, 2, 15, 3, 2, 15, A.WHITE)
    h.box(-2, 0, 11, 2, 1, 14, CR); h.paint(-1, 0, 14, 1, 0, 14, BK); h.paint(-1, 0, 12, 1, 0, 12, SAL)
    h.box(-7, 0, 19, 7, 11, 19, STD)                                         # hat: brim ...
    for x, y in ((7, 0), (7, 11), (-7, 0), (-7, 11), (6, 0), (-6, 0), (7, 1), (-7, 1), (6, 11), (-6, 11), (7, 10), (-7, 10)):
        h.carve(x, y, 19, x, y, 19)
    h.box(-5, 2, 20, 5, 9, 20, ST); h.box(-3, 3, 21, 3, 8, 21, ST)           # ... crown
    h.sbox(3, 5, 20, 5, 6, 22, BR)                                           # ears through the hat
    h.box(-2, 1, 20, 0, 1, 20, GRN); h.box(-1, 1, 21, 1, 1, 21, GRN)         # leaf
    a = r.add("Arm", (6, 6, 8.5), "Body", pair=True)
    a.box(6, 5, 5, 7, 7, 8, BR); a.paint(6, 5, 5, 7, 7, 5, DK)
    t = r.tail = r.m.vox()
    A.blob(t, -3, 9, 2, 3, 14, 9, lambda x, y, z: DK if z % 3 == 0 else BR, p=2.8)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 6, 11), Tail=(0.5, 10.5, 5))
    r.m.symmetric = None
    return r.model()


def crane():
    """Sheet: slim white bird, stands upright; S-shaped neck, black in front and white behind; red cap in 2
    steps, black square eyes with a glint; long thin golden beak that sticks out 6 blocks; 2 folded wings: white,
    then a band of pink feathers, then black tips; 2 long thin black legs with flat feet; black tail feathers hang
    down behind in steps. The neck is part of Head. Parts: Body, Head, WingL, WingR, LegL, LegR, Tail."""
    WH, NV, RED, GO, PK = "#ECEDF6", "#292D43", "#DE2C2F", "#FDB52A", "#FC84C5"
    r = A.Rig("Animal_Sakura_Crane", voxel=0.24, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(2, 6, 0, 2, 7, 10, NV); lg.box(1, 4, 0, 3, 7, 0, NV)
    r.j["LegF"] = (2.5, 7, 11)
    A.blob(b, -3, 3, 10, 3, 12, 17, WH, p=2.8)
    b.box(-2, 3, 14, 2, 7, 17, WH); b.fix_diagonals()                        # chest under the neck
    for z0, z1, y0 in ((18, 19, 4), (20, 22, 5), (23, 24, 4)):               # neck
        h.box(-1, y0, z0, 1, y0 + 2, z1, WH); h.paint(-1, y0, z0, 1, y0 + 1, z1, NV)
    h.box(-2, 1, 24, 2, 6, 27, WH)
    h.box(-2, 2, 28, 2, 6, 28, RED); h.box(-1, 3, 29, 1, 5, 29, RED)         # cap
    h.spaint(2, 1, 25, 2, 2, 26, BK); h.spaint(2, 1, 26, 2, 1, 26, A.WHITE)
    h.box(0, -5, 25, 0, 0, 25, GO); h.box(0, -2, 24, 0, 0, 24, GO)           # beak
    w = r.wing = r.m.vox()
    w.fill_if(lambda x, y, z: True, 4, 4, 11, 4, 11, 16,
              lambda x, y, z: NV if y - z >= -5 else PK if y - z >= -8 else WH)
    w.box(4, 12, 10, 4, 13, 12, NV); w.carve(4, 4, 11, 4, 4, 11); w.carve(4, 4, 16, 4, 4, 16)
    r.j["Wing"] = (4, 6, 16)
    t = r.tail = r.m.vox()
    t.box(-2, 11, 10, 2, 13, 13, NV); t.box(-1, 13, 8, 1, 14, 10, NV)
    r.j.update(Body=(0.5, 7.5, 0), Head=(0.5, 5.5, 18), Tail=(0.5, 12, 13))
    return r.model()


def unicorn():
    """Sheet: white horse body, pale lilac shade on the belly and legs; stepped golden horn that leans forward;
    long mane in wide bands of pink, lilac and light blue on both sides of the neck; black square eyes with a
    glint and lashes, pink muzzle with a small smile; garland of pink blossoms with yellow middles round the
    neck; 4 legs with golden hooves; long tail in the same 3 colours, almost to the ground.
    Neck, mane, garland and horn are part of Head."""
    WH, LP, PK, LI, BL, GO, SH = "#F6F1F9", "#FDC3DD", "#FD6DBA", "#BA84FB", "#94E1FD", "#FDBD14", "#E6D8F6"
    r = A.Rig("Animal_Sakura_Unicorn", voxel=0.3, odd=True)
    b, h = r.body, r.head
    m = lambda x, y, z: (PK, LI, BL)[((z + y) // 3) % 3]
    A.legs4(r, 2, 2, 2, 8, 5, 11, lambda z: GO if z < 2 else SH if z < 5 else WH)
    b.box(-3, 4, 8, 3, 13, 13, WH); b.paint(-3, 4, 8, 3, 13, 8, SH)
    h.box(-2, 2, 11, 2, 6, 18, WH)                                           # neck
    h.box(-3, -1, 16, 3, 5, 22, WH)
    h.box(-2, -3, 16, 2, -2, 18, LP); h.spaint(1, -3, 18, 1, -3, 18, PK); h.paint(0, -3, 16, 0, -3, 16, BK)
    h.spaint(2, -1, 19, 3, -1, 21, BK); h.spaint(3, 0, 19, 3, 0, 21, BK); h.spaint(2, -1, 21, 2, -1, 21, A.WHITE)
    h.spaint(3, 1, 21, 3, 1, 21, BK)                                         # lashes, on the side
    h.sbox(3, 3, 23, 3, 4, 24, WH)                                           # ears
    h.box(-1, 0, 23, 1, 1, 24, GO); h.box(0, -1, 25, 0, 0, 26, GO); h.box(0, -2, 27, 0, -1, 27, GO)   # horn
    yes = lambda x, y, z: True
    h.fill_if(yes, -3, 6, 12, 3, 8, 22, m)                                   # mane: behind neck and head ...
    h.fill_if(yes, 4, 2, 14, 4, 7, 22, m); h.fill_if(yes, -4, 2, 14, -4, 7, 22, m)   # ... both sides ...
    h.fill_if(yes, -3, 2, 23, 3, 7, 23, m)                                   # ... and on top
    h.sbox(3, 3, 23, 3, 4, 24, WH)
    ring = lambda x, y, z: abs(x) == 3 or y == 1
    h.fill_if(ring, -3, 1, 13, 3, 5, 14, lambda x, y, z: GO if (abs(x) + y) % 3 == 0 and z == 14 else PK)   # garland
    t = r.tail = r.m.vox()
    for y, z0, z1 in ((14, 9, 13), (15, 5, 13), (16, 3, 10), (17, 2, 7)):
        t.fill_if(yes, -1, y, z0, 1, y, z1, m)
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 5, 12), Tail=(0.5, 14, 12))
    return r.model()


def clockwork_owl():
    """Sheet: copper and dark brown plated body with square rivets; 2 large lens eyes in gold rings, glowing
    turquoise; white face plate, small orange beak; square window on the belly: gold frame, turquoise glass,
    1 gold gear (a plain square); 2 folded wings of layered gold feathers; gold wind-up key on top of the head; 2 short gold
    legs, 3 gold tail feathers low at the back. The key is part of Head (no Key part in the rig).
    Parts: Body, Head, WingL, WingR, LegL, LegR, Tail."""
    CO, BRN, GO, TQ, DK, WHT, PL, BEAK, DG = "#FBAB5D", "#934E19", "#FBC937", "#0AD5D1", "#6B3B2A", "#EEEAE4", "#DE7F35", "#F07A30", "#E0A320"
    r = A.Rig("Animal_Sakura_ClockworkOwl", voxel=0.25, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(1, 4, 0, 3, 7, 0, GO); lg.box(1, 5, 1, 2, 6, 2, GO)
    r.j["LegF"] = (2, 6, 3)
    A.blob(b, -6, 2, 3, 6, 10, 12, lambda x, y, z: PL if y >= 8 and abs(x) <= 4 else BRN, p=2.8)
    for x in range(0, 4):
        for z in range(5, 12):
            A.front(b, x, z, GO if x == 3 or z in (5, 11) else TQ)           # window
    for x in (0, 1):
        for z in (7, 8, 9):
            A.front(b, x, z, GO)                                             # one gear: a plain square, glass all round
    for x in (1, 3):
        for z in (5, 8, 11):
            A.back(b, x, z, CO)                                              # rivets
    A.rbox(h, -6, 2, 13, 6, 10, 21, lambda x, y, z: PL if z >= 20 and abs(x) <= 3 else DK if z >= 18 else BRN)
    h.paint(-5, 2, 14, 5, 2, 16, WHT)                                        # face plate
    h.sbox(1, 1, 15, 5, 1, 19, GO); h.spaint(2, 1, 16, 4, 1, 18, TQ)         # lenses
    for x, z in ((1, 15), (5, 15), (1, 19), (5, 19)):
        h.scarve(x, 1, z, x, 1, z)
    h.spaint(3, 1, 18, 3, 1, 18, "#B9F6F2")
    h.box(0, 0, 14, 0, 1, 15, BEAK)
    h.sbox(4, 4, 22, 5, 8, 22, DK)                                           # tufts
    h.box(0, 5, 22, 0, 6, 23, GO); h.box(-3, 5, 24, 3, 6, 26, GO)            # key
    h.scarve(2, 5, 25, 2, 6, 25)
    w = r.wing = r.m.vox()
    w.box(7, 4, 6, 7, 8, 11, GO); w.box(7, 5, 4, 7, 7, 5, DG); w.box(8, 5, 7, 8, 7, 10, DG)
    r.j["Wing"] = (7, 6, 11)
    t = r.tail = r.m.vox()
    t.box(-2, 9, 5, 2, 10, 6, GO); t.box(-2, 11, 3, 2, 11, 5, GO)
    t.carve(-1, 11, 3, -1, 11, 3); t.carve(1, 11, 3, 1, 11, 3)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 6, 13), Tail=(0.5, 10, 6))
    return r.model()


def mecha_rex():
    """Sheet: robot T-rex that stands upright: white and steel-grey plates, crimson panels, gold edges; square
    white head, red helmet with a gold frame, glowing cyan visor, open jaw with square steel teeth; cyan light
    bars on the chest, 2 cyan thrusters on the back; 2 small arms with dark hands; 2 big armoured legs with
    light grey toes; tail of crimson segments with cyan and yellow joints, gold tip. No weapons.
    Parts: Body, Head, ArmL, ArmR, LegL, LegR, Tail."""
    WH, ST, RED, GO, CY, NV = "#CED4E3", "#949BB5", "#CB231E", "#F9C31B", "#64FBFC", "#2F3553"
    TO = "#E4E8F1"
    r = A.Rig("Animal_Sakura_MechaRex", voxel=0.3, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(2, 6, 2, 5, 10, 9, RED); lg.box(2, 4, 0, 5, 10, 1, NV)
    lg.paint(2, 4, 0, 5, 5, 1, TO); lg.paint(2, 6, 2, 5, 10, 2, GO); lg.paint(2, 6, 6, 5, 10, 6, GO)
    lg.paint(2, 6, 7, 5, 10, 9, WH)
    r.j["LegF"] = (4, 8.5, 9)
    b.box(-3, 5, 6, 3, 12, 17, WH); b.paint(-3, 5, 6, 3, 12, 8, ST)
    b.paint(-2, 5, 10, 2, 5, 16, GO); b.paint(-1, 5, 11, 1, 5, 15, ST)       # chest frame and light bars
    for z in (11, 13, 15):
        b.paint(-1, 5, z, 1, 5, z, CY)
    b.paint(-3, 12, 9, 3, 12, 17, RED)
    b.sbox(4, 6, 14, 5, 11, 17, RED); b.spaint(4, 6, 17, 5, 11, 17, GO)      # shoulders
    b.sbox(1, 13, 11, 3, 13, 13, GO); b.spaint(2, 13, 12, 2, 13, 12, CY)     # thrusters
    h.box(-4, 2, 18, 4, 9, 26, WH); h.box(-4, -2, 18, 4, 1, 22, WH)          # head, snout
    h.paint(-4, -2, 19, 4, -2, 20, NV); h.spaint(4, -1, 19, 4, 3, 20, NV)    # open jaw ...
    for x in (-3, -1, 1, 3):
        h.paint(x, -2, 20, x, -2, 20, TO)
    for x in (-2, 0, 2):
        h.paint(x, -2, 19, x, -2, 19, TO)
    h.spaint(4, 0, 20, 4, 0, 20, TO); h.spaint(4, 2, 20, 4, 2, 20, TO); h.spaint(4, 1, 19, 4, 1, 19, TO)
    h.spaint(2, -2, 22, 2, -2, 22, ST)                                       # nostrils
    h.paint(-3, 2, 23, 3, 2, 24, CY); h.spaint(4, 2, 23, 4, 5, 24, CY)       # visor
    h.paint(-4, 2, 25, 4, 2, 25, GO); h.spaint(4, 2, 25, 4, 6, 25, GO); h.spaint(4, 6, 23, 4, 6, 24, GO)
    h.paint(-4, 2, 26, 4, 9, 26, RED); h.paint(-4, 7, 22, 4, 9, 25, RED)     # helmet
    h.box(-1, 3, 27, 1, 9, 27, RED); h.paint(0, 3, 27, 0, 9, 27, GO)
    a = r.add("Arm", (4.5, 7, 12.5), "Body", pair=True)
    a.box(4, 6, 10, 5, 8, 12, WH); a.box(4, 3, 10, 5, 5, 11, WH); a.paint(4, 3, 10, 5, 3, 11, NV)
    t = r.tail = r.m.vox()
    t.box(-2, 13, 6, 2, 15, 10, RED); t.box(-1, 16, 7, 1, 18, 9, RED); t.box(0, 19, 8, 0, 20, 8, GO)
    t.paint(-2, 14, 6, 2, 14, 10, GO); t.paint(-1, 16, 7, 1, 16, 9, CY); t.paint(-1, 18, 7, 1, 18, 9, GO)
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 8, 18), Tail=(0.5, 13, 8))
    return r.model()


def kitsune():
    """Sheet: slim cream fox, orange-red paws and ear tips; 2 red stripe marks on each cheek, glowing gold
    square eyes with a glint, brown nose, open smile; red and gold beaded rope round the neck with a light blue
    gem in front; exactly 9 tails in a half-circle fan behind the body, each with an orange-red tip.
    Parts: Body, Head, LegFL, LegFR, LegBL, LegBR, Tail (the middle 3 tails), Tail2 (the 3 on its left),
    Tail3 (the 3 on its right)."""
    CR, OR, RED, GO, GEM, BRN = "#FDEBDA", "#FB6A2C", "#DB2C26", "#FDBC1D", "#9CE6FA", "#6B3A22"
    r = A.Rig("Animal_Sakura_NineTailKitsune", voxel=0.27, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 7, 4, 12, lambda z: OR if z < 2 else CR)
    b.box(-3, 3, 7, 3, 14, 12, CR)
    h.box(-4, -1, 12, 4, 6, 19, CR)
    h.box(-1, -3, 12, 1, -2, 14, CR); h.paint(0, -3, 14, 0, -3, 14, BRN); h.paint(0, -3, 12, 0, -3, 12, RED)
    h.spaint(2, -1, 16, 3, -1, 17, GO); h.spaint(3, -1, 17, 3, -1, 17, A.WHITE)
    for z in (12, 14):
        h.spaint(3, -1, z, 4, -1, z, RED); h.spaint(4, 0, z, 4, 1, z, RED)   # cheek marks
    h.sbox(2, 3, 20, 4, 4, 21, CR); h.sbox(3, 3, 22, 3, 4, 22, OR); h.spaint(2, 3, 21, 4, 4, 21, OR)   # ears
    h.fill_if(lambda x, y, z: True, -4, 2, 11, 4, 7, 11, lambda x, y, z: RED if (x + y) % 2 == 0 else GO)   # beads
    h.box(-1, 2, 9, 1, 2, 11, GEM)
    taken = set()

    def tails(v, angles, mirror=False):
        for ang in angles:
            s, c = math.sin(math.radians(ang)), math.cos(math.radians(ang))
            back = 1 if round(ang / 24) % 2 else 0                           # every other tail sits 1 block back
            for i in range(4, 25):
                rad = i * 0.5
                cx, cz, cy = rad * s, 10 + rad * c, 15 + int(rad * 0.5) + back
                wd = 1.45 if rad >= 9.5 else 1.0
                for x in range(int(round(cx)) - 2, int(round(cx)) + 3):
                    for z in range(int(round(cz)) - 2, int(round(cz)) + 3):
                        if (x - cx) ** 2 + (z - cz) ** 2 <= wd * wd:
                            for y in (cy, cy + 1):
                                if (x, y, z) not in taken:
                                    v.set(x, y, z, OR if rad >= 9.5 else CR)
        for _ in range(3):
            v.fix_diagonals()
            if mirror:
                for (x, y, z), col in list(v.c.items()):
                    v.c[(-x, y, z)] = col
        taken.update(v.c.keys())

    t = r.tail = r.m.vox()
    t.box(-1, 15, 9, 1, 16, 11, CR)
    tails(t, (0, 24), mirror=True)
    t2 = r.m.vox()
    tails(t2, (48, 72, 95))
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 5, 12), Tail=(0.5, 15, 10))
    m = r.model()
    A.plug(t2, r.body); t2.fix_diagonals()
    m.pair("Tail2", "Tail3", t2, joint_cells=(1.5, 15, 10))                  # one grid, mirrored: exact twins
    m.meta["parents"].update(Tail2="Body", Tail3="Body")
    return m


def wyvern():
    """Sheet: pink body, pale pink belly plates, magenta back plates; friendly dragon head with a magenta petal
    frill and 2 short golden horns, open smile, black square eyes with a glint; 2 large wings, purple frames,
    pale pink petal panels; 2 strong legs with golden claws, no arms; long tail that ends in a round pink
    blossom with a yellow middle. Neck is part of Head. Parts: Body, Head, WingL, WingR, LegL, LegR, Tail."""
    PK, MG, PALE, PUR, GO, LT, MO = "#FA73A2", "#C53A72", "#FEC1DA", "#74367D", "#FDC325", "#FEDDE7", "#8E2450"
    r = A.Rig("Animal_Sakura_Wyvern", voxel=0.26, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(2, 8, 1, 4, 11, 8, PK); lg.box(2, 6, 0, 4, 11, 0, PK); lg.paint(2, 6, 0, 4, 6, 0, GO)
    r.j["LegF"] = (3.5, 9.5, 8)
    b.box(-3, 7, 6, 3, 12, 16, PK); b.box(-2, 6, 7, 2, 6, 14, LT)            # belly plates stand out
    for z in (8, 11, 14):
        b.paint(-2, 6, z, 2, 6, z, PALE)
        b.box(0, 13, z, 0, 13, z + 1, MG)                                    # back plates
    h.box(-2, 6, 15, 2, 9, 18, PK); h.box(-2, 5, 19, 2, 8, 21, PK)           # neck, bends forward
    h.paint(-1, 6, 15, 1, 6, 18, LT); h.paint(-1, 5, 19, 1, 5, 20, LT)
    h.box(-3, 2, 21, 3, 9, 27, PK); h.box(-2, -1, 21, 2, 1, 24, PK)          # head, snout
    h.paint(-2, -1, 22, 2, -1, 22, MO); h.spaint(2, 0, 22, 2, 1, 22, MO)     # smile
    h.spaint(1, -1, 24, 1, -1, 24, MG)                                       # nostrils
    h.spaint(2, 2, 25, 3, 2, 26, BK); h.spaint(3, 3, 25, 3, 3, 26, BK); h.spaint(2, 2, 26, 2, 2, 26, A.WHITE)
    h.sbox(4, 6, 22, 4, 8, 26, MG); h.sbox(5, 7, 23, 5, 8, 25, MG)           # frill
    h.box(-2, 7, 28, 2, 9, 28, MG); h.box(0, 10, 22, 0, 10, 26, MG)
    h.sbox(2, 4, 28, 2, 5, 29, GO)                                           # horns
    w = r.wing = r.m.vox()
    for x, z0, z1 in ((4, 12, 18), (5, 11, 21), (6, 10, 23), (7, 10, 24), (8, 11, 25), (9, 12, 25), (10, 14, 24), (11, 17, 22)):
        y = 10 + (x - 4) // 3
        for z in range(z0, z1 + 1):
            rib = z - 13 - (x - 4) in (0, 1) or z - 13 == (x - 4) // 2       # 2 ribs make 3 petal panels
            w.box(x, y, z, x, y + 1, z, PUR if z in (z0, z1) or x == 11 or rib else PALE)
    w.fix_diagonals()
    r.j["Wing"] = (4, 10.5, 15)
    t = r.tail = r.m.vox()
    t.box(-1, 13, 6, 1, 16, 8, PK); t.box(-1, 17, 6, 1, 19, 7, PK); t.box(0, 14, 9, 0, 15, 9, MG)
    f = r.m.vox()
    A.blob(f, -2, 20, 4, 2, 24, 8, PALE, p=2.2)
    for k in f.c:
        t.c[k] = PK if (abs(k[0]) == 1 and abs(k[2] - 6) == 1) or (abs(k[1] - 22) == 1 and abs(k[2] - 6) == 1 and k[0] == 0) else PALE
    for k in ((2, 22, 6), (-2, 22, 6), (0, 24, 6), (0, 22, 8)):
        if k in t.c:
            t.c[k] = GO
    r.j.update(Body=(0.5, 9.5, 0), Head=(0.5, 8, 16), Tail=(0.5, 13, 7))
    return r.model()


REGISTRY = {
    "Animal_Sakura_ShibaInu": A.dust(shiba, "#F29234"),
    "Animal_Sakura_Tanuki": A.dust(tanuki, "#A26338"),
    "Animal_Sakura_Crane": A.dust(crane, "#ECEDF6"),
    "Animal_Sakura_Unicorn": A.dust(unicorn, "#F6F1F9"),
    "Animal_Sakura_ClockworkOwl": A.dust(clockwork_owl, "#934E19"),
    "Animal_Sakura_MechaRex": A.dust(mecha_rex, "#CED4E3"),
    "Animal_Sakura_NineTailKitsune": A.dust(kitsune, "#FDEBDA"),
    "Animal_Sakura_Wyvern": A.dust(wyvern, "#FA73A2"),
}
