"""Biome 3 - Savanna animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Savanna_*_360.png + _spec.json.
Tails are short and step away from the body; cloths, bands and bows are flush or sit high on the neck."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"


def elephant():
    """Sheet: big blue-grey body on 4 square column legs, cream toenails; huge flat square ears 2 thick, pink on the
    front with a blue-grey edge; black square eyes with a glint; trunk 3 wide that hangs down in front and curls
    forward and up at the tip (straight, as the lead asked); 2 thick cream tusks that step forward and up; red
    cap on the forehead with a gold edge and one gold square jewel; red cloth over the back with a gold line and a
    gold fringe; thin tail with a small square end."""
    BL, PK, CR, RED, GO = "#7691BD", "#F6A5BB", "#FBEED4", "#C53131", "#FECA2B"
    r = A.Rig("Animal_Savanna_Elephant", voxel=0.37, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 5, 5, 12, lambda z: BL)
    for leg, y in ((r.legF, 5), (r.legB, 12)):
        leg.paint(2, y, 0, 2, y, 0, CR); leg.paint(4, y, 0, 4, y, 0, CR)     # toenails
    A.rbox(b, -5, 4, 5, 5, 15, 14, BL)
    b.paint(-4, 7, 14, 4, 12, 14, RED); b.spaint(5, 7, 10, 5, 12, 13, RED)   # cloth over the back
    b.paint(-4, 6, 14, 4, 6, 14, GO); b.paint(-4, 13, 14, 4, 13, 14, GO)     # gold border front and back
    b.spaint(5, 6, 10, 5, 6, 13, GO); b.spaint(5, 13, 10, 5, 13, 13, GO)
    b.spaint(5, 6, 9, 5, 13, 9, GO)                                          # gold line along the bottom
    for y in (7, 9, 11):
        b.spaint(5, y, 8, 5, y, 8, GO)                                       # fringe
    h.box(-4, 0, 9, 4, 4, 16, BL)
    A.eyes_front(h, 0, 12, 2, col=BK, h=2, w=2, white="out")
    h.paint(-2, 0, 15, 2, 0, 16, RED); h.paint(-3, 0, 14, 3, 0, 14, GO); h.paint(0, 0, 15, 0, 0, 15, GO)   # cap, jewel
    h.box(-2, 0, 17, 2, 3, 17, RED); h.spaint(2, 0, 17, 2, 3, 17, GO)        # cap plate on top
    h.sbox(5, 2, 9, 8, 3, 15, BL); h.spaint(5, 2, 10, 7, 2, 14, PK)          # ears
    h.box(-1, -2, 3, 1, -1, 11, BL)                                          # trunk ...
    h.box(-1, -4, 3, 1, -3, 3, BL); h.box(-1, -4, 4, 1, -4, 4, BL)           # ... the tip curls forward and up
    h.sbox(2, -2, 9, 3, -1, 10, CR); h.sbox(2, -3, 10, 3, -2, 11, CR)        # tusks
    t = r.tail = r.m.vox()
    t.box(0, 16, 7, 0, 16, 12, BL); t.box(-1, 16, 5, 1, 16, 6, BL)
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 4, 12), Tail=(0.5, 16, 12))
    return r.model()


def rhino():
    """Sheet: low heavy steel-grey body in stepped armour plates; long low head with 1 big stepped cream horn at
    the front and 1 small one behind it; black square eyes with a glint, low on the sides of the head; 2 small
    upright ears; red cloth with a 1-block gold border over the back, hanging to the middle of each side; 4 thick
    legs with cream toenails; thin grey tail."""
    GY, G2, CR, DG, RED, GO = "#8C95A4", "#6B7484", "#F3E2CA", "#4B525D", "#CC3A2D", "#FAB533"
    r = A.Rig("Animal_Savanna_Rhino", voxel=0.36, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 5, 6, 14, lambda z: G2)
    for leg, y in ((r.legF, 6), (r.legB, 14)):
        leg.paint(2, y, 0, 2, y, 0, CR); leg.paint(4, y, 0, 4, y, 0, CR)
    b.box(-5, 5, 5, 5, 17, 12, GY)
    b.box(-6, 5, 6, 6, 8, 11, G2); b.box(-5, 5, 13, 5, 8, 13, G2)            # shoulder plate
    b.box(-6, 14, 6, 6, 17, 11, G2); b.box(-5, 14, 13, 5, 17, 13, G2)        # hip plate
    b.box(-5, 9, 13, 5, 13, 13, RED); b.sbox(6, 9, 9, 6, 13, 11, RED)        # cloth
    b.paint(-5, 9, 13, 5, 9, 13, GO); b.paint(-5, 13, 13, 5, 13, 13, GO)     # gold border
    b.spaint(6, 9, 9, 6, 9, 11, GO); b.spaint(6, 13, 9, 6, 13, 11, GO); b.spaint(6, 9, 9, 6, 13, 9, GO)
    h.box(-3, -1, 5, 3, 4, 11, GY)
    h.box(-3, -4, 5, 3, -2, 9, GY)                                           # snout
    h.box(-1, -4, 10, 1, -3, 11, CR); h.box(0, -4, 12, 0, -4, 13, CR)        # big horn, stepped
    h.box(0, -1, 12, 0, -1, 12, CR)                                          # small horn
    h.spaint(2, -4, 6, 2, -4, 6, DG)                                         # nostrils
    A.eyes_side(h, 3, 0, 7, col=BK, h=2, w=2, white="front")
    h.sbox(2, 3, 12, 2, 4, 13, GY)                                           # ears
    t = r.tail = r.m.vox(); t.box(0, 18, 7, 0, 18, 11, GY)
    r.j.update(Body=(0.5, 11, 0), Head=(0.5, 4, 8), Tail=(0.5, 18, 11))
    return r.model()


def giraffe():
    """Sheet: very long straight neck 4 wide, about 40 percent of the height; golden yellow body and neck with
    square brown patches; small head, cream muzzle with 2 nostrils, sideways ears; black square eyes with a
    glint; 2 short horns with brown tips; brown mane down the back of the neck, notched; teal ribbon bow in the
    middle of the neck; 4 long thin legs with cream socks and brown hooves; thin tail with a brown tuft.
    Even grid (the neck is 4 wide). The neck belongs to the Head part, so it sways from the shoulders."""
    Y, BR, CR, DB, TL, NO = "#FEC53B", "#BD632E", "#FDE8B6", "#723B26", "#3ABFAB", "#E0A07C"
    r = A.Rig("Animal_Savanna_Giraffe", voxel=0.28)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 13, 2, 9, lambda z: DB if z == 0 else CR if z < 4 else Y)
    b.box(-3, 2, 13, 2, 10, 19, Y)
    for y0, z0, y1, z1 in ((3, 16, 4, 17), (6, 14, 7, 15), (8, 17, 9, 18), (6, 18, 6, 18), (3, 14, 3, 14)):
        b.spaint(2, y0, z0, 2, y1, z1, BR)                                   # patches on the sides
    b.spaint(1, 5, 19, 1, 6, 19, BR); b.spaint(0, 8, 19, 0, 9, 19, BR)       # on the back
    b.spaint(1, 10, 15, 1, 10, 16, BR)                                       # behind
    h.box(-2, 2, 20, 1, 5, 31, Y)                                            # neck
    for z in range(20, 32):
        if z % 3 != 1:
            h.box(-1, 6, z, 0, 6, z, DB)                                     # mane, notched
    for y0, z0, y1, z1 in ((3, 21, 4, 22), (2, 29, 3, 30), (4, 24, 5, 24)):
        h.spaint(1, y0, z0, 1, y1, z1, BR)
    h.spaint(0, 2, 22, 0, 2, 23, BR); h.spaint(0, 2, 29, 0, 2, 30, BR)
    h.paint(-2, 2, 26, 1, 5, 26, TL)                                         # ribbon round the neck ...
    h.sbox(1, 1, 25, 2, 1, 27, TL); h.box(-1, 1, 26, 0, 1, 26, TL)           # ... 2 loops and the knot ...
    h.sbox(0, 1, 24, 0, 1, 25, TL)                                           # ... and 2 short ends
    h.box(-3, 0, 32, 2, 5, 36, Y)                                            # head
    h.box(-2, -2, 32, 1, -1, 33, CR); h.spaint(0, -2, 33, 0, -2, 33, NO)     # muzzle, nostrils
    A.eyes_front(h, 0, 34, 1, col=BK, h=2, w=2, white="out")
    h.sbox(3, 3, 34, 4, 4, 35, Y)                                            # ears
    h.sbox(1, 3, 37, 1, 4, 37, Y); h.sbox(1, 3, 38, 1, 4, 38, DB)            # horns
    t = r.tail = r.m.vox()
    t.box(-1, 11, 17, 0, 11, 18, Y); t.box(-1, 12, 15, 0, 12, 17, DB)       # short, high on the rump
    r.j.update(Body=(0, 6, 0), Head=(0, 3.5, 20), Tail=(0, 11, 18))
    return r.model()


def zebra():
    """Sheet: white body with black horizontal stripes, striped legs; white head with a long black muzzle; black
    square eyes with a glint; white ears, pink inside; stiff mohawk mane in black and white bands from the
    forehead to the shoulders; neck band of pink and gold blocks; black hooves; thin banded tail with a black
    tuft."""
    K, W_, PK, GO = "#2A2533", "#EAE6EE", "#FB65A4", "#FDC53C"
    r = A.Rig("Animal_Savanna_Zebra", voxel=0.32, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 6, 3, 10, lambda z: K if z in (0, 2, 4) else W_)
    for z in range(6, 11):
        b.box(-3, 3, z, 3, 11, z, K if z in (6, 8, 10) else W_)              # stripes
    h.box(-2, 2, 11, 2, 5, 13, W_); h.paint(-2, 2, 13, 2, 5, 13, K)          # neck
    for x in range(-3, 4):
        for y in range(1, 7):
            if x in (-3, 3) or y in (1, 6):
                h.set(x, y, 11, PK if (x + y) % 2 == 0 else GO)              # neck band, pink and gold blocks
    h.box(-3, -1, 14, 3, 4, 19, W_)
    h.spaint(3, 1, 15, 3, 3, 15, K); h.spaint(3, 2, 17, 3, 4, 17, K)         # cheek stripes
    h.box(-2, -4, 14, 2, -2, 16, K)                                          # muzzle
    A.eyes_front(h, -1, 17, 2, col=K, h=2, w=2, white="out")
    h.sbox(2, 3, 20, 3, 4, 21, W_); h.spaint(2, 3, 20, 2, 3, 20, PK); h.spaint(3, 3, 20, 3, 3, 20, PK)   # ears
    for y in range(0, 5):
        h.box(-1, y, 20, 1, y, 20, K if y % 2 == 0 else W_)                  # mohawk over the head ...
    h.box(-1, 1, 21, 1, 3, 21, K)
    for z in range(14, 20):
        h.box(-1, 5, z, 1, 5, z, K if z % 2 == 0 else W_)                    # ... and down the back of it
    h.box(-1, 6, 12, 1, 6, 13, W_); h.paint(-1, 6, 13, 1, 6, 13, K)
    t = r.tail = r.m.vox()
    for z in range(7, 10):
        t.box(0, 12, z, 0, 12, z, K if z % 2 == 0 else W_)
    t.box(0, 13, 5, 0, 13, 7, K)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 3.5, 11), Tail=(0.5, 12, 9))
    return r.model()


def hippo():
    """Sheet: very round purple body on 4 short legs; huge pink muzzle, wider than the head, mouth open in a
    smile with a dark inside and 2 cream square lower teeth; 2 raised square nostrils on top of the muzzle; black
    square eyes high on the head with a glint; small ears, pink inside; green lily pad on the head with one pink
    flower, a plain square here; tail is a small stub."""
    PU, DP, PK, CR, GR, IN = "#89739D", "#5D4D72", "#F293C3", "#F7EAD1", "#55A51D", "#6A2E5C"
    r = A.Rig("Animal_Savanna_Hippo", voxel=0.29, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 5, 3, 9, lambda z: DP if z == 0 else PU)
    b.fill_if(lambda x, y, z: (x / 6.4) ** 2 + ((y - 7.5) / 5.6) ** 2 + ((z - 8) / 5.6) ** 2 <= 1.0,
              -7, 1, 2, 7, 14, 14, PU)
    b.fix_diagonals()
    h.box(-4, 0, 7, 4, 3, 13, PU)
    A.eyes_front(h, 0, 11, 2, col=BK, h=2, w=2, white="out")
    h.sbox(3, 1, 14, 4, 2, 14, PU); h.spaint(3, 1, 14, 3, 1, 14, PK)         # ears
    h.box(-2, 0, 14, 2, 3, 14, GR); h.box(-1, 1, 15, 1, 2, 15, PK)           # lily pad and its flower
    h.box(-5, -3, 4, 5, -1, 9, PK)                                           # muzzle
    h.paint(-4, -3, 5, 4, -3, 6, IN)                                         # open mouth
    h.spaint(2, -3, 5, 3, -3, 5, CR)                                         # 2 lower teeth
    h.sbox(2, -3, 10, 3, -2, 10, PK); h.spaint(2, -3, 10, 2, -3, 10, DP)     # raised nostrils
    t = r.tail = r.m.vox(); t.box(0, 14, 7, 0, 14, 8, PU)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 3, 9), Tail=(0.5, 14, 8))
    return r.model()


def lion():
    """Sheet: golden body, cream belly; huge round mane in 3 stepped rings, orange inside to dark brown outside;
    face set forward from the mane with a cream muzzle, dark nose; black square eyes with a glint; round ears set
    in the mane, cream inside; small gold crown with 3 points on top; thick legs with cream paws; tail rises up at
    the back and ends in a dark square tuft."""
    GD, OR, O2, DB, CR, CRN = "#FAAB32", "#BC4C19", "#96391A", "#742C15", "#FEE9BB", "#FEC521"
    r = A.Rig("Animal_Savanna_Lion", voxel=0.31, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 3, 5, 5, 9, lambda z: CR if z == 0 else GD)
    b.box(-3, 5, 5, 3, 11, 10, GD); b.paint(-2, 5, 5, 2, 11, 5, CR)
    for y0, y1, rad, col in ((2, 4, 6.3, DB), (0, 1, 5.3, O2), (-1, -1, 4.3, OR)):          # the mane: 3 rings
        h.fill_if(lambda x, y, z, rad=rad: x * x + (z - 11) ** 2 <= rad * rad, -7, y0, 4, 7, y1, 18, col)
    h.box(-3, -3, 8, 3, -2, 14, GD)                                          # face
    h.box(-2, -4, 8, 2, -4, 10, CR); h.paint(-1, -4, 10, 1, -4, 10, DB)      # muzzle and nose
    A.eyes_front(h, -3, 12, 2, col=BK, h=2, w=2, white="out")
    h.sbox(3, -2, 15, 4, -1, 16, GD); h.spaint(3, -2, 15, 3, -2, 15, CR)     # ears
    h.box(-2, 2, 18, 2, 3, 18, CRN)                                          # crown ...
    for x in (-2, 0, 2):
        h.box(x, 2, 19, x, 3, 19, CRN)                                       # ... with 3 points
    t = r.tail = r.m.vox()
    t.box(0, 12, 9, 0, 12, 9, GD); t.box(0, 13, 9, 0, 13, 13, GD); t.box(-1, 12, 14, 1, 14, 16, DB)
    r.j.update(Body=(0.5, 8, 0), Head=(0.5, 4, 10), Tail=(0.5, 12, 9.5))
    return r.model()


def hyena():
    """Sheet: sandy body that slopes down from tall shoulders to low hips; square brown spots on the body and
    legs, cream chest and belly; dark brown bristly mane from the forehead to the middle of the back; dark muzzle
    with a wide friendly grin: one row of white square teeth; black square eyes with a glint; large rounded ears,
    darker inside; dark paws; short tail with a dark tuft."""
    SA, BR, DK, NK, CR, WH = "#D29A5C", "#7B4E32", "#4C3229", "#34282A", "#EDD2A4", "#F2F2F3"
    r = A.Rig("Animal_Savanna_Hyena", voxel=0.28, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 5, 4, 11, lambda z: DK if z < 2 else BR if z == 3 else SA)
    for y0, y1, top in ((4, 6, 11), (7, 9, 10), (10, 11, 9), (12, 13, 8)):   # the back slopes down in steps
        b.box(-3, y0, 5, 3, y1, top, SA)
    b.paint(-2, 4, 5, 2, 13, 5, CR); b.paint(-2, 4, 5, 2, 4, 8, CR)          # belly and chest
    for y, z in ((5, 9), (7, 7), (8, 9), (10, 7), (11, 8), (12, 6), (6, 6)):
        b.spaint(3, y, z, 3, y, z, BR)                                       # spots
    b.box(-1, 4, 12, 1, 6, 12, DK); b.box(-1, 7, 11, 1, 9, 11, DK)           # mane to the middle of the back
    h.box(-3, 0, 9, 3, 3, 14, SA)
    h.box(-2, -4, 9, 2, -1, 11, DK)                                          # muzzle
    h.paint(-1, -4, 11, 1, -4, 11, NK)                                       # nose
    h.paint(-2, -4, 9, 2, -4, 9, WH); h.spaint(2, -3, 9, 2, -2, 9, WH)       # the grin: one row of teeth
    A.eyes_front(h, 0, 12, 2, col=BK, h=2, w=2, white="out")
    h.sbox(2, 2, 15, 4, 3, 16, SA); h.sbox(2, 2, 17, 3, 3, 17, SA); h.spaint(3, 2, 15, 3, 2, 16, BR)   # ears
    h.box(-1, 0, 15, 1, 3, 15, DK); h.box(-1, 2, 16, 1, 3, 16, DK)           # mane on the head
    t = r.tail = r.m.vox(); t.box(0, 14, 6, 0, 14, 8, SA); t.box(0, 15, 5, 0, 15, 6, DK)
    r.j.update(Body=(0.5, 8, 0), Head=(0.5, 3, 11), Tail=(0.5, 14, 8))
    return r.model()


def meerkat():
    """Sheet: stands upright on 2 short legs with long dark feet; tall sandy body with a cream belly strip and 4
    darker stripes across the back; square head, dark eye patches with black eyes and a glint, cream muzzle, dark
    nose that sticks out; round dark ears low on the sides of the head; 2 short arms held in front of the chest,
    dark paws; blue neck scarf with a point in front and a short end at the back; tail lies on the ground
    straight back, dark tip. Parts: Body, Head, ArmL, ArmR, LegL, LegR, Tail."""
    SA, S2, CR, DK, BLU, WH = "#DC974F", "#C48343", "#FDE1B5", "#462D26", "#3DA7EB", "#F9F9F9"
    r = A.Rig("Animal_Savanna_Meerkat", voxel=0.25, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(1, 2, 1, 2, 3, 2, SA); lg.box(1, 0, 0, 2, 3, 0, DK)               # short leg, long dark foot
    r.j["LegF"] = (2, 3, 3)
    b.box(-2, 1, 3, 2, 4, 11, SA)
    b.paint(-1, 1, 3, 1, 1, 10, CR)                                          # belly strip
    for z in (4, 6, 8, 10):
        b.paint(-2, 4, z, 2, 4, z, S2); b.spaint(2, 3, z, 2, 3, z, S2)       # stripes across the back
    for x in range(-3, 4):
        for y in range(0, 6):
            if x in (-3, 3) or y in (0, 5):
                b.set(x, y, 11, BLU)                                         # scarf
    b.box(-1, 0, 10, 1, 0, 10, BLU); b.box(0, 0, 9, 0, 0, 9, BLU)            # its point in front
    b.box(0, 5, 10, 0, 5, 10, BLU)                                           # short end at the back
    h.box(-3, 0, 12, 3, 4, 17, SA)
    h.spaint(1, 0, 14, 3, 0, 16, DK)                                         # eye patches
    h.spaint(1, 0, 14, 2, 0, 15, BK); h.spaint(2, 0, 15, 2, 0, 15, WH)       # eyes with a glint
    h.paint(-2, 0, 12, 2, 0, 13, CR); h.box(-1, -1, 12, 1, -1, 13, CR)       # muzzle
    h.box(0, -2, 13, 0, -2, 13, DK)                                          # nose
    h.sbox(4, 1, 15, 4, 2, 16, DK)                                           # ears
    a = r.add("Arm", (3.5, 2, 9.5), "Body", pair=True)
    a.box(3, 1, 8, 3, 2, 9, SA); a.box(3, 0, 8, 3, 0, 8, SA); a.box(3, -1, 7, 3, -1, 8, DK)
    t = r.tail = r.m.vox()
    t.box(0, 5, 1, 0, 5, 3, SA); t.box(0, 5, 0, 0, 8, 0, SA); t.box(0, 9, 0, 0, 10, 0, DK)
    r.j.update(Body=(0.5, 2.5, 0), Head=(0.5, 2.5, 12), Tail=(0.5, 5, 3))
    return r.model()


REGISTRY = {
    "Animal_Savanna_Meerkat": A.dust(meerkat, "#DC974F"),
    "Animal_Savanna_Hyena": A.dust(hyena, "#D29A5C"),
    "Animal_Savanna_Zebra": A.dust(zebra, "#EAE6EE"),
    "Animal_Savanna_Hippo": A.dust(hippo, "#89739D"),
    "Animal_Savanna_Lion": A.dust(lion, "#FAAB32"),
    "Animal_Savanna_Giraffe": A.dust(giraffe, "#FEC53B"),
    "Animal_Savanna_Rhino": A.dust(rhino, "#8C95A4"),
    "Animal_Savanna_Elephant": A.dust(elephant, "#7691BD"),
}
