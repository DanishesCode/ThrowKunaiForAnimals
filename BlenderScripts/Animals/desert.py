"""Biome 5 - Desert animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Desert_*_360.png + _spec.json.
Glowing eyes and the scorpion's bulb are plain bright cells (no separate Glow part). Part names are the ones
AnimalRigBuilder animates: the scorpion's claws are ArmL / ArmR, the scarab's shell halves WingL / WingR."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"


def fennec():
    """Sheet: small sandy body, cream chest strip; huge upright ears, taller than the head, pink inside, stepped
    outer edge; black square eyes with a glint in dark patches, cream muzzle, black nose, small pink tongue;
    turquoise scarf 1 block high round the neck, one end hangs on the chest; 4 short legs with cream paws; thick
    tail that rises behind in steps, dark tip. Not mirrored: the scarf end."""
    SA, S2, CR, PK, TQ, DK = "#FACA84", "#E4AB63", "#FDF0D3", "#FC92A5", "#2AC5C4", "#3B2F3D"
    r = A.Rig("Animal_Desert_FennecFox", voxel=0.22, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 3, 3, 8, lambda z: CR if z == 0 else SA)
    b.box(-2, 3, 3, 2, 9, 7, SA); b.paint(-1, 3, 3, 1, 3, 6, CR)
    b.box(-3, 2, 7, 3, 5, 7, TQ); b.box(1, 2, 4, 2, 2, 6, TQ)                # scarf and its end
    h.box(-3, 0, 8, 3, 5, 12, SA)
    h.paint(-2, 0, 8, 2, 0, 9, CR)
    h.spaint(2, 0, 10, 3, 0, 11, DK); h.spaint(2, 0, 11, 2, 0, 11, A.WHITE)  # eyes in dark patches
    h.box(-1, -2, 8, 1, -1, 9, CR); h.paint(0, -2, 9, 0, -2, 9, BK); h.paint(0, -2, 8, 0, -2, 8, PK)
    for x, (z0, z1) in {1: (13, 14), 2: (13, 16), 3: (13, 18), 4: (14, 18), 5: (16, 18)}.items():
        h.sbox(x, 2, z0, x, 3, z1, SA)                                       # ears
    h.spaint(2, 2, 14, 2, 2, 15, PK); h.spaint(3, 2, 14, 3, 2, 17, PK); h.spaint(4, 2, 15, 4, 2, 17, PK)
    t = r.tail = r.m.vox()
    t.box(-1, 10, 5, 1, 11, 8, SA); t.box(-1, 11, 9, 1, 12, 11, SA); t.paint(-1, 11, 10, 1, 12, 11, DK)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 4, 8), Tail=(0.5, 10, 6))
    r.m.symmetric = None
    return r.model()


def camel():
    """Sheet: tan body with one tall stepped hump; upright neck, cream muzzle that sticks out, thin brown smile
    line; black square eyes with a glint; small square ears, cream inside, dark brown hair tuft 2 high; red
    blanket with a gold border 1 block wide over the hump, 3 gold tassels on each side; 4 long legs with a cream
    band above the foot and wide cream feet; thin tail with a dark brown tuft. Even grid."""
    TAN, OR, CR, RED, GO, DBR = "#DBAE73", "#DE8D3B", "#F8D39A", "#D42928", "#FEC11B", "#5A3320"
    r = A.Rig("Animal_Desert_Camel", voxel=0.35)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 7, 4, 11, lambda z: CR if z in (0, 2) else OR)
    r.legF.box(1, 3, 0, 2, 6, 0, CR); r.legB.box(1, 10, 0, 2, 13, 0, CR)     # wide feet
    b.box(-3, 4, 7, 2, 12, 11, TAN)
    R = {(y, z) for z in (9, 10, 11) for y in range(5, 12)} | {(y, z) for z in (12, 13) for y in range(6, 11)} \
        | {(y, 14) for y in (7, 8, 9)}

    def bc(y, z):
        return GO if any(n not in R for n in ((y - 1, z), (y + 1, z), (y, z - 1))) else RED
    for y, z in R:
        if z <= 11:
            b.sbox(3, y, z, 3, y, z, bc(y, z))                               # blanket down the sides ...
        else:
            b.box(-4, y, z, 3, y, z, bc(y, z))                               # ... and over the hump
    for y in (6, 8, 10):
        b.sbox(3, y, 8, 3, y, 8, GO)                                         # tassels
    h.box(-2, 2, 10, 1, 4, 15, TAN)                                          # neck
    h.box(-3, 0, 14, 2, 4, 18, TAN)
    h.box(-2, -2, 14, 1, -1, 16, CR)                                         # muzzle
    h.paint(-1, -2, 14, 0, -2, 14, DBR); h.spaint(1, -2, 15, 1, -2, 15, DBR)   # smile line
    A.eyes_front(h, 0, 17, 1, col=BK, h=2, w=2, white="out")
    h.sbox(2, 3, 19, 2, 4, 20, TAN); h.spaint(2, 3, 19, 2, 3, 19, CR)        # ears
    h.box(-1, 1, 19, 0, 3, 20, DBR)                                          # hair tuft
    t = r.tail = r.m.vox()
    t.box(-1, 13, 8, 0, 13, 10, TAN); t.box(-1, 14, 6, 0, 14, 8, DBR)
    r.j.update(Body=(0, 8, 0), Head=(0, 3.5, 10), Tail=(0, 13, 10))
    return r.model()


def scorpion():
    """Sheet: wide low orange body in stepped plates with dark brown bands; friendly face at the front: black
    square eyes with a glint, small open smile, paler face plate; 2 big pincers held low in front, each with a
    square notch; 3 short legs on each side, black feet; tail of square segments, orange and brown in turn, that
    curves up over the back and forward and ends in a turquoise bulb (a plain cube here).
    Parts: Body, Head, ArmL, ArmR (the pincers), LegL, LegR (3 legs each), Tail, Tail2, Tail3."""
    OR, O2, PA, BR, TQ, DK = "#FB9B2D", "#E47C1C", "#FBBD5B", "#7C3A1A", "#5BE6CD", "#352B33"
    r = A.Rig("Animal_Desert_Scorpion", voxel=0.27, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(6, 5, 2, 6, 9, 2, O2)
    for y in (5, 7, 9):
        lg.box(6, y, 1, 6, y, 1, O2); lg.box(6, y, 0, 6, y, 0, DK)
    r.j["LegF"] = (6, 7.5, 2.5)
    b.box(-5, 4, 2, 5, 11, 3, OR); b.box(-4, 4, 4, 4, 11, 4, OR); b.box(-4, 4, 5, 4, 11, 5, BR)
    b.box(-3, 5, 6, 3, 10, 6, OR); b.box(-2, 6, 7, 2, 9, 7, BR)
    b.paint(-4, 11, 2, 4, 11, 2, PA)
    h.box(-3, 1, 2, 3, 3, 6, OR)
    h.paint(-2, 1, 2, 2, 1, 3, PA)                                           # face plate
    A.eyes_front(h, 1, 4, 2, col=BK, h=2, w=2, white="in")
    h.paint(0, 1, 3, 0, 1, 3, BR)                                            # smile
    c = r.add("Arm", (5, 3.5, 2), "Body", pair=True)
    c.box(3, -3, 0, 6, -1, 2, OR); c.carve(4, -3, 0, 5, -2, 2); c.box(4, 0, 1, 5, 3, 2, O2)
    t = r.tail = r.m.vox()
    t.box(-1, 11, 6, 1, 12, 7, OR); t.box(-1, 11, 8, 1, 12, 9, BR)
    t2 = r.add("Tail2", (0.5, 11.5, 10), "Tail")
    t2.box(-1, 11, 10, 1, 12, 11, OR); t2.box(-1, 11, 12, 1, 12, 13, BR)
    t3 = r.add("Tail3", (0.5, 11, 13), "Tail2")
    t3.box(-1, 9, 12, 1, 10, 13, OR); t3.box(-1, 6, 11, 1, 8, 13, TQ)
    r.j.update(Body=(0.5, 7.5, 0), Head=(0.5, 3, 4), Tail=(0.5, 11.5, 6))
    return r.model()


def scarab():
    """Sheet: tall rounded shell in 5 steps, 2 shades of turquoise, gold line down the middle; gold rim round
    the shell, gold stepped edge from the front corners upward; the shell splits at the gold line into two
    halves; small dark indigo head with a gold plate and 3 square points, light turquoise eyes with a glint,
    pink smile; 3 short dark legs on each side.
    Parts: Body, Head, WingL, WingR (the shell halves), LegL, LegR (3 legs each)."""
    TQ, T2, GO, DK, LT, PK = "#1CACAA", "#0E8483", "#F9AD05", "#312A49", "#5DE4DD", "#F27E9A"
    r = A.Rig("Animal_Desert_ScarabBeetle", voxel=0.26, biped=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(3, 4, 2, 4, 13, 2, DK)
    for y in (4, 8, 12):
        lg.box(3, y, 0, 4, y + 1, 1, DK)
    r.j["LegF"] = (4, 8.5, 3)
    b.box(-6, 3, 3, 5, 13, 3, DK)
    b.box(-7, 2, 4, 6, 14, 4, GO)                                            # the gold rim
    for x in (-7, 6):
        for y in (2, 14):
            b.c.pop((x, y, 4), None)
    s = r.wing = r.m.vox()
    for i, (z0, z1, xm, y0, y1) in enumerate(((5, 7, 5, 3, 13), (8, 9, 4, 4, 12), (10, 11, 3, 5, 11),
                                              (12, 12, 2, 6, 10), (13, 13, 1, 7, 9))):
        s.fill_if(lambda x, y, z: True, 0, y0, z0, xm, y1, z1, lambda x, y, z, xm=xm, y0=y0, i=i:
                  GO if x == 0 or (x == xm and y == y0) else (T2 if i % 2 else TQ))
    r.j["Wing"] = (1, 3, 5)
    h.box(-4, 0, 2, 3, 2, 6, DK)
    h.spaint(1, 0, 4, 2, 0, 5, LT); h.spaint(2, 0, 5, 2, 0, 5, A.WHITE)      # eyes
    h.paint(-1, 0, 3, 0, 0, 3, PK)                                           # smile
    h.box(-4, 0, 7, 3, 2, 7, GO); h.box(-1, 0, 8, 0, 1, 8, GO); h.sbox(3, 0, 8, 3, 1, 8, GO)   # plate, 3 points
    r.j.update(Body=(0, 8, 0), Head=(0, 2.5, 4))
    return r.model()


def sphinx_cat():
    """Sheet: slim sandy body, brown stripe along the back; tall ears with a stepped tip, brown inside; glowing
    turquoise square eyes in a black frame; small pink nose, thin dark mouth; headdress of blue and gold stripes,
    each 1 block high, that falls on both sides of the face; gold brow band with a turquoise square gem; wide
    collar in gold and blue with a turquoise gem; gold band on all 4 ankles, dark paws; thin brown tail that goes
    back 2 blocks, then straight up, gold end."""
    SA, BR, BLU, GO, TQ, DK, PK = "#F2C084", "#C39463", "#1E54AC", "#FDC30A", "#3CF7D5", "#302A32", "#F58A9B"
    r = A.Rig("Animal_Desert_SphinxCat", voxel=0.26, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 7, 4, 9, lambda z: DK if z == 0 else GO if z == 2 else SA)
    b.box(-2, 4, 7, 2, 10, 11, SA); b.paint(0, 4, 11, 0, 10, 11, BR)
    for x in range(-3, 4):
        for y in range(3, 7):
            if abs(x) == 3 or y == 3:
                b.set(x, y, 10, BLU); b.set(x, y, 11, GO)                    # collar
    b.box(-2, 3, 9, 2, 3, 9, GO); b.paint(0, 3, 10, 0, 3, 10, TQ)
    h.box(-3, 0, 12, 3, 5, 17, SA)
    for x in range(-4, 5):
        for y in range(0, 7):
            for z in range(12, 19):
                if (abs(x) == 4 or y == 6 or z == 18) and (abs(x) == 4) + (y == 6) + (z == 18) < 2 \
                        and (x, y, z) not in h.c:
                    h.set(x, y, z, GO if z % 2 else BLU)                     # headdress
    for z in (9, 10, 11):
        h.sbox(3, 0, z, 4, 2, z, GO if z % 2 else BLU)                       # its two falls
    h.spaint(1, 0, 14, 3, 0, 16, DK); h.spaint(2, 0, 14, 3, 0, 15, TQ)       # eyes in a black frame
    h.paint(-3, 0, 17, 3, 0, 17, GO)                                         # brow band ...
    h.box(-1, -1, 17, 1, -1, 19, GO); h.paint(0, -1, 18, 0, -1, 18, TQ)      # ... and its gem
    h.box(-1, -1, 12, 1, -1, 13, SA); h.paint(0, -1, 13, 0, -1, 13, PK); h.paint(0, -1, 12, 0, -1, 12, DK)
    h.sbox(2, 2, 19, 2, 3, 20, SA); h.sbox(3, 2, 19, 3, 3, 21, SA)           # ears
    h.spaint(2, 2, 19, 3, 2, 19, BR); h.spaint(3, 2, 20, 3, 2, 20, BR)
    t = r.tail = r.m.vox()
    t.box(0, 11, 10, 0, 12, 10, BR); t.box(0, 12, 11, 0, 12, 17, BR); t.box(0, 12, 18, 0, 12, 19, GO)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 4, 12), Tail=(0.5, 11, 10.5))
    return r.model()


def anubis():
    """Sheet: a slim dark navy jackal on 4 legs; very tall ears, gold inside; long thin muzzle that sticks out,
    white nose tip; glowing gold square eyes with a 2-block gold stripe under each; collar of gold, sky blue and
    gold bands; gold cape plate over the shoulders and along the back, stepped lower edge; gold ankle bands and
    white paws; tail that hangs down behind with gold bands and a gold tip."""
    NV, GO, BLU, WH = "#2B2A3D", "#FCBC22", "#3CA4D5", "#ECEBF1"
    r = A.Rig("Animal_Desert_AnubisJackal", voxel=0.26, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 7, 5, 12, lambda z: WH if z < 2 else GO if z == 2 else NV)
    b.box(-2, 5, 7, 2, 13, 11, NV); b.box(-2, 4, 9, 2, 7, 11, NV)
    for z, col in ((12, GO), (13, BLU), (14, GO)):
        b.box(-3, 3, z, 3, 8, z, col)                                        # collar
    b.paint(-2, 9, 11, 2, 13, 11, GO)                                        # cape along the back ...
    b.sbox(3, 5, 9, 3, 8, 11, GO); b.sbox(3, 9, 10, 3, 11, 11, GO); b.sbox(3, 12, 11, 3, 13, 11, GO)   # ... stepped
    h.box(-2, 2, 15, 2, 7, 19, NV)
    h.box(-1, -2, 15, 1, 1, 17, NV); h.paint(-1, -2, 16, 1, -2, 17, WH)      # muzzle, white nose tip
    h.spaint(2, 2, 16, 2, 2, 17, GO); h.spaint(2, 2, 18, 2, 2, 18, "#FFD95A")   # stripe under each eye, eyes
    for x, (z0, z1) in {1: (20, 22), 2: (20, 25), 3: (20, 23)}.items():
        h.sbox(x, 5, z0, x, 6, z1, NV)                                       # ears
    h.spaint(2, 5, 21, 2, 5, 24, GO)
    t = r.tail = r.m.vox()
    for y, z0, z1 in ((14, 9, 10), (15, 7, 9), (16, 5, 7), (17, 3, 5)):
        for z in range(z0, z1 + 1):
            t.set(0, y, z, GO if z in (8, 6, 4, 3) else NV)
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 5, 15), Tail=(0.5, 14, 10))
    return r.model()


def sand_viper():
    """Sheet: no legs. Low body coil on the ground, longer than it is wide; the neck rises from the front of the
    coil, cream belly plates down the front; wide flat head, 2 square horn blocks on top, bright green eyes with
    a black frame and a glint, cream jaw, pink forked tongue; brown square patches on the coil, wide brown stripe
    down the back of the neck; the tail tip stands up at the back with 2 brown bands.
    Parts: Body (coil), Neck, Head, Tail."""
    SA, S2, CR, BR, GN, DK, PK = "#F7BD62", "#E2A34B", "#FDE3B3", "#7C461B", "#5CC52D", "#342A2E", "#F58A9B"
    r = A.Rig("Animal_Desert_SandViper", voxel=0.25, odd=True)
    b, h = r.body, r.head

    def col(x, y, z):
        dy = y + .5 - 8
        th, nr = math.degrees(math.atan2(abs(x), -dy)), math.hypot(x / 4.5, dy / 5.0)
        if z < 2:
            if abs(x) <= 1 and dy < 0 and nr > 0.6:
                return CR
            return BR if int(th // 30) % 2 == 1 and nr > 0.62 else SA
        return BR if int(th // 45) % 2 == 0 and nr > 0.3 else S2
    b.fill_if(lambda x, y, z: (x / 4.5) ** 2 + ((y + .5 - 8) / 5.0) ** 2 <= 1.0, -5, 2, 0, 5, 13, 1, col)
    b.fill_if(lambda x, y, z: (x / 3.3) ** 2 + ((y + .5 - 8) / 3.8) ** 2 <= 1.0, -4, 3, 2, 4, 12, 2, col)
    b.fix_diagonals()
    n = r.add("Neck", (0.5, 5, 2), "Body")
    n.box(-1, 4, 2, 1, 6, 5, SA); n.box(-1, 3, 6, 1, 5, 8, SA)
    n.paint(-1, 4, 2, 1, 4, 5, CR); n.paint(-1, 3, 6, 1, 3, 8, CR)           # belly plates
    n.paint(-1, 6, 2, 1, 6, 5, BR); n.paint(-1, 5, 6, 1, 5, 8, BR)           # stripe down the back
    h.box(-3, 0, 9, 3, 6, 12, SA)
    h.box(-2, -2, 9, 2, -1, 10, SA)                                          # snout
    h.paint(-3, 0, 9, 3, 0, 9, CR); h.paint(-2, -2, 9, 2, -1, 9, CR)         # cream jaw
    h.spaint(1, 0, 10, 3, 0, 12, DK); h.spaint(2, 0, 10, 3, 0, 11, GN); h.spaint(3, 0, 11, 3, 0, 11, A.WHITE)
    h.paint(-1, 1, 12, 1, 6, 12, BR); h.paint(-1, 6, 9, 1, 6, 12, BR)        # brown stripe over the head
    h.sbox(2, 3, 13, 2, 4, 14, S2)                                           # horn blocks
    h.box(0, -3, 9, 0, -3, 9, PK); h.box(-1, -3, 8, 1, -3, 8, PK)            # small tongue
    t = r.tail = r.m.vox()
    for z in range(2, 7):
        t.box(0, 11, z, 0, 12, z, BR if z in (3, 5) else SA)
    r.j.update(Body=(0.5, 8, 0), Head=(0.5, 4, 9), Tail=(0.5, 11.5, 2))
    return A.snake(r, n)


def sandworm():
    """Sheet: no legs. Thick ringed body that rises out of a square ring of pale sand; bands of tan and dark
    brown, the body leans back and the head bends forward; round open mouth, coral pink inside, one ring of 8
    square cream teeth: a goofy yawn; 2 black cube eyes with a glint on top of the head; 5 gold cube spikes in a
    row down the back; small dark tail tip that pokes out of the sand at the back.
    Parts: Body (sand and the base of the trunk), Neck (the trunk), Head, Tail."""
    OR, DB, PA, SND, CO, GO = "#D3853E", "#955425", "#F3D293", "#FDEBBC", "#FC705A", "#FDBC19"
    r = A.Rig("Animal_Desert_Sandworm", voxel=0.33, odd=True)
    b, h = r.body, r.head
    band = lambda x, y, z: DB if z % 3 == 2 else PA
    b.box(-5, 2, 0, 5, 12, 0, SND)
    b.fill_if(lambda x, y, z: abs(x) >= 4 or y <= 3 or y >= 11, -5, 2, 1, 5, 12, 1, SND)
    b.fill_if(lambda x, y, z: not (abs(x) == 3 and y in (4, 10)), -3, 4, 1, 3, 10, 3, band)
    n = r.add("Neck", (0.5, 7, 4), "Body")
    for z0, y0 in ((4, 4), (8, 5), (12, 6)):                                 # the trunk leans back
        n.fill_if(lambda x, y, z, y0=y0: not (abs(x) == 3 and y in (y0, y0 + 6)), -3, y0, z0, 3, y0 + 6, z0 + 3, band)
    for y, z in ((11, 5), (12, 9), (13, 13)):
        n.box(0, y, z, 0, y, z + 1, GO)                                      # spikes down the back ...
    n.box(0, 11, 16, 0, 11, 17, GO)
    h.box(-4, 0, 15, 4, 9, 20, OR)
    h.carve(-2, 0, 16, 2, 0, 19); h.paint(-2, 1, 16, 2, 1, 19, CO)           # round open mouth
    for x, z in ((1, 20), (1, 15), (3, 16), (3, 19)):
        h.spaint(x, 0, z, x, 0, z, SND)                                      # 8 teeth round it
    h.paint(-4, 8, 15, 4, 9, 20, DB)                                         # dark band where the head joins
    for k in [k for k in h.c if abs(k[0]) == 4 and (k[1] in (0, 9) or k[2] in (15, 20))]:
        del h.c[k]                                                           # rounder head
    h.sbox(2, 1, 21, 3, 2, 22, BK); h.spaint(3, 1, 22, 3, 1, 22, A.WHITE)    # cube eyes
    h.box(0, 5, 21, 0, 6, 22, GO)                                            # ... and one on the head
    t = r.tail = r.m.vox()
    t.box(-1, 11, 2, 1, 12, 2, DB); t.box(0, 12, 3, 0, 12, 4, DB)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 8, 15), Tail=(0.5, 12, 2))
    return A.snake(r, n)


REGISTRY = {
    "Animal_Desert_FennecFox": A.dust(fennec, "#FACA84"),
    "Animal_Desert_Scorpion": A.dust(scorpion, "#FB9B2D"),
    "Animal_Desert_SandViper": A.dust(sand_viper, "#F7BD62"),
    "Animal_Desert_Camel": A.dust(camel, "#DBAE73"),
    "Animal_Desert_ScarabBeetle": A.dust(scarab, "#1CACAA"),
    "Animal_Desert_SphinxCat": A.dust(sphinx_cat, "#F2C084"),
    "Animal_Desert_AnubisJackal": A.dust(anubis, "#2B2A3D"),
    "Animal_Desert_Sandworm": A.dust(sandworm, "#D3853E"),
}
