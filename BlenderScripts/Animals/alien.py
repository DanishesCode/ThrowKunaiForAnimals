"""Biome 12 - Alien animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Alien_*_360.png + _spec.json.
Part names are the ones AnimalRigBuilder animates: the slime's planet is Head, the crab's pincers are ArmL / ArmR
and its face (mouth plate and stalk eyes) is Head. Lines and badges are kept free of letter shapes."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"
YES = lambda x, y, z: True


def antenna_elk():
    """Sheet: turquoise body with single pale mint squares, pale mint strip down the chest; pink antennae in
    place of antlers, each splits in 3 stalks with a glowing yellow cube on every tip; white muzzle, pink nose,
    black square eyes with a glint; dark turquoise ears straight out to the sides; pink leaf collar in steps;
    4 long legs with a mint band and dark hooves; short tail with a yellow cube, held up.
    Neck and antennae are part of Head."""
    TQ, DT, MINT, PK, YE, WH = "#22C6B9", "#09767C", "#CCFDED", "#FD5C9E", "#FED535", "#F4F6F6"
    r = A.Rig("Animal_Alien_AntennaElk", voxel=0.33, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 7, 4, 9, lambda z: DT if z < 1 else MINT if z < 3 else TQ)
    b.box(-2, 3, 7, 2, 11, 11, TQ)
    b.paint(-1, 3, 7, 1, 3, 10, MINT)
    for y, z in ((5, 9), (7, 8), (9, 10), (10, 8)):
        b.spaint(2, y, z, 2, y, z, MINT)
    b.box(-3, 2, 11, 3, 6, 11, PK); b.box(-1, 2, 9, 1, 2, 10, PK); b.box(0, 2, 8, 0, 2, 8, PK)   # leaf collar
    h.box(-1, 3, 11, 1, 5, 15, TQ); h.paint(-1, 3, 12, 1, 3, 14, MINT)       # neck
    h.box(-2, 0, 15, 2, 5, 19, TQ)
    h.box(-1, -1, 15, 1, -1, 16, WH); h.paint(0, -1, 16, 0, -1, 16, PK)
    h.spaint(1, 0, 17, 2, 0, 18, BK); h.spaint(2, 1, 17, 2, 1, 18, BK); h.spaint(2, 0, 18, 2, 0, 18, A.WHITE)
    h.sbox(3, 3, 17, 4, 4, 18, DT)                                           # ears
    for x, y, z in ((2, 3, 20), (2, 3, 21), (3, 3, 21), (3, 3, 22), (4, 3, 22), (4, 3, 23),      # outer stalk
                    (2, 3, 22), (2, 3, 23), (1, 3, 23), (1, 3, 24),                              # upper stalk
                    (2, 4, 21), (2, 5, 21), (2, 6, 21), (2, 6, 22)):                             # rear stalk
        h.sbox(x, y, z, x, y, z, PK)
    h.sbox(4, 3, 24, 5, 4, 25, YE); h.sbox(1, 3, 25, 2, 4, 26, YE); h.sbox(2, 6, 23, 3, 7, 24, YE)
    t = r.tail = r.m.vox()
    t.box(0, 12, 10, 0, 12, 11, TQ); t.box(0, 13, 11, 0, 13, 12, TQ); t.box(-1, 14, 12, 1, 15, 13, YE)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 4.5, 11), Tail=(0.5, 12, 10.5))
    return r.model()


def astro_slime():
    """Sheet: no legs. Turquoise jelly blob in steps, wide at the bottom, pink band round the foot; single
    violet and pink squares on all sides; 2 black square eyes with a glint, open smile with a pink tongue; small
    violet planet with a flat pink ring on a short stalk on top. No tail.
    Parts: Body, Head (the planet and its stalk). Rig: Slide."""
    TQ, DQ, PK, VI, WH = "#05DAC4", "#02B2A3", "#FD6BC4", "#734DE5", "#F5F3F3"
    r = A.Rig("Animal_Alien_AstroSlime", voxel=0.23, odd=True)
    b, h = r.body, r.head
    HW = [9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 7, 7, 6, 6, 5, 4, 3]

    def inside(x, y, z):
        dx, dy = abs(x), abs(y - 9)
        return dx <= HW[z] and dy <= HW[z] and dx + dy <= HW[z] * 1.55

    def col(x, y, z):
        if z < 2:
            return PK
        k = (abs(x) * 7 + y * 13 + z * 5) % 31
        return VI if k == 0 else PK if k == 15 else TQ
    b.fill_if(inside, -9, 0, 0, 9, 18, 16, col)
    b.fix_diagonals()
    for x in range(0, 6):
        for z in range(3, 11):
            A.front(b, x, z, TQ)                                             # no spots on the face
    for x in (2, 3, 4):
        for z in (7, 8, 9):
            A.front(b, x, z, BK)
    A.front(b, 4, 9, WH)
    for x in (0, 1, 2):
        A.front(b, x, 5, BK)
    for x in (0, 1):
        A.front(b, x, 4, PK)
    h.box(-1, 8, 17, 1, 10, 17, DQ)                                          # stalk
    A.blob(h, -2, 7, 18, 2, 11, 22, VI, p=2.2)                               # planet
    ring = lambda x, y, z: max(abs(x), abs(y - 9)) <= 4 and abs(x) + abs(y - 9) <= 6 and (x, y, z) not in h.c
    h.fill_if(ring, -4, 5, 20, 4, 13, 20, PK)
    r.j.update(Body=(0.5, 9.5, 0), Head=(0.5, 9.5, 17))
    r.rig = "Slide"
    return r.model()


def cloud_dragon():
    """Sheet: long wavy body in light blue with a white edge, white cloud blocks along the back; friendly dragon
    head, black square eyes with a glint, open smile with a pink tongue, light blue whiskers; fluffy cloud mane in
    pink and lilac round the head; 2 golden antlers; cream belly plates on the neck; 4 short legs with white cloud
    feet, no wings; the tail curves up and ends in a round pink and lilac cloud.
    Neck, mane and antlers are part of Head."""
    WH, LB, PK, LI, GO, WB, CRE, MO = "#E4ECF8", "#A4D0FC", "#FC9DD2", "#B494F6", "#FCCB5C", "#7DD1FC", "#FBF0D2", "#55608F"
    r = A.Rig("Animal_Alien_CloudDragon", voxel=0.24, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 3, 2, 3, 3, 8, 22, lambda z: WH if z < 2 else LB)
    r.legF.box(3, 7, 0, 5, 10, 0, WH); r.legB.box(3, 21, 0, 5, 24, 0, WH)    # cloud feet
    for y in range(7, 26):
        z0 = 3 + int(round(1.5 * (1 + math.cos((y - 16) / 7 * math.pi))))
        b.box(-3, y, z0, 3, y, z0 + 4, LB); b.paint(-3, y, z0, 3, y, z0, WH); b.paint(-2, y, z0 + 4, 2, y, z0 + 4, WH)
        if y in (11, 12, 15, 16, 17, 20, 21):
            b.box(-1, y, z0 + 5, 1, y, z0 + 5, WH)                           # cloud blocks on the back
    b.fix_diagonals()
    cloud = lambda x, y, z: PK if z + abs(x) // 2 >= 19 else LI
    mane = r.m.vox()
    A.blob(mane, -5, 3, 12, 5, 11, 22, cloud, p=2.4)
    h.box(-2, 4, 5, 2, 7, 14, LB); h.paint(-1, 4, 5, 1, 4, 13, CRE)          # neck, belly plates
    for z in (7, 10):
        h.paint(-1, 4, z, 1, 4, z, WH)
    h.box(-3, 0, 14, 3, 7, 19, LB)
    h.box(-2, -3, 13, 2, -1, 16, LB); h.paint(-2, -3, 16, 2, -1, 16, WH)     # snout
    h.paint(-2, -3, 14, 2, -3, 14, MO); h.spaint(2, -2, 14, 2, -1, 14, MO); h.paint(-1, -3, 13, 1, -3, 13, PK)
    h.spaint(2, 0, 17, 3, 0, 18, BK); h.spaint(3, 1, 17, 3, 1, 18, BK); h.spaint(3, 0, 18, 3, 0, 18, A.WHITE)
    h.sbox(3, -2, 15, 4, -2, 15, WB); h.sbox(4, -2, 12, 4, -2, 14, WB)       # whiskers
    for k, c in mane.c.items():
        if k not in h.c:
            h.c[k] = c
    h.sbox(2, 5, 20, 2, 6, 26, GO); h.sbox(3, 5, 23, 4, 6, 23, GO); h.sbox(4, 5, 24, 4, 6, 25, GO)   # antlers
    h.sbox(2, 3, 24, 2, 4, 24, GO); h.sbox(2, 3, 25, 2, 3, 25, GO)
    t = r.tail = r.m.vox()
    t.box(-2, 26, 4, 2, 27, 8, LB); t.box(-1, 28, 5, 1, 29, 10, LB)
    f = r.m.vox()
    A.blob(f, -3, 26, 10, 3, 32, 16, lambda x, y, z: PK if z + abs(x) // 2 >= 14 else LI, p=2.4)
    t.c.update(f.c)
    r.j.update(Body=(0.5, 16, 0), Head=(0.5, 6, 6), Tail=(0.5, 26, 5.5))
    return r.model()


def thunder_dragon():
    """Sheet: deep violet body, glowing cyan belly plates from the chin to the tail; golden zigzag stripes on
    the sides, legs and tail, the same on both sides; single white squares; square snout, calm smile, glowing
    cyan square eyes; crown of 5 golden horns that lean backward, the middle one tallest; 2 huge wings: gold
    frames, panels that fade from violet to pink with white squares; 4 strong legs, white claws; long tail that
    curves up and holds a round cyan crystal ball between 2 gold spikes.
    Parts: Body, Head (with the neck), 4 legs, Tail, WingL, WingR."""
    VI, V2, GO, CY, PK, WH, C2, MID = "#352B8E", "#4638AE", "#FCDB24", "#53E5F3", "#EE5BE3", "#F6F5F5", "#35C3DA", "#9A48D0"
    DK = "#1E1858"
    r = A.Rig("Animal_Alien_CosmicThunderDragon", voxel=0.26, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 7, 10, 18, lambda z: WH if z == 0 else VI)
    for leg, y in ((r.legF, 10), (r.legB, 18)):
        for i in range(3):
            leg.paint(4, y + i, 5 - i, 4, y + i, 5 - i, GO)
    b.box(-4, 9, 7, 4, 21, 13, VI)
    for y in range(9, 22):
        b.paint(-3, y, 7, 3, y, 7, CY if y % 2 else C2)
        if 10 <= y <= 20:
            z = 9 + abs((y - 10) % 4 - 2)
            b.spaint(4, y, z, 4, y, z, GO)                                   # zigzag
    for y, z in ((11, 12), (15, 8), (19, 12)):
        b.spaint(4, y, z, 4, y, z, WH)
    h.box(-2, 7, 12, 2, 10, 23, VI)                                          # neck
    for z in range(12, 23):
        h.paint(-1, 7, z, 1, 7, z, CY if z % 2 else C2)
    h.box(-3, 4, 23, 3, 10, 28, VI)
    h.box(-2, 0, 23, 2, 3, 26, VI); h.paint(-2, 0, 23, 2, 3, 23, CY); h.paint(-1, 4, 23, 1, 6, 23, CY)
    h.paint(-2, 0, 24, 2, 0, 24, DK); h.spaint(2, 1, 24, 2, 2, 24, DK)       # calm smile
    h.spaint(1, 0, 26, 1, 0, 26, DK)
    h.spaint(2, 4, 26, 3, 4, 27, CY); h.spaint(3, 5, 26, 3, 5, 27, CY)       # eyes
    h.box(-1, 7, 29, 1, 8, 30, GO); h.box(0, 8, 31, 0, 9, 32, GO); h.box(0, 9, 33, 0, 10, 33, GO)    # horn crown
    h.sbox(3, 7, 29, 3, 8, 30, GO); h.sbox(3, 8, 31, 3, 9, 31, GO)
    h.sbox(4, 8, 26, 4, 9, 28, GO); h.sbox(4, 9, 29, 4, 10, 29, GO)
    w = r.wing = r.m.vox()
    for x, z0, z1 in ((5, 11, 15), (6, 11, 18), (7, 12, 20), (8, 12, 22), (9, 13, 24), (10, 14, 26),
                      (11, 15, 28), (12, 17, 30), (13, 20, 31), (14, 24, 32)):
        for z in range(z0, z1 + 1):
            f = (z - z0) / float(z1 - z0)
            c = GO if z >= z1 - 1 or z == z0 or x in (9, 14) else WH if (x * 3 + z * 5) % 13 == 0 else \
                PK if f < 0.35 else MID if f < 0.65 else V2
            w.box(x, 7 + x, z, x, 8 + x, z, c)
    r.j["Wing"] = (5, 13, 13)
    t = r.tail = r.m.vox()
    t.box(-2, 22, 9, 2, 24, 12, VI); t.box(-1, 25, 8, 1, 28, 10, VI); t.box(-1, 29, 7, 1, 31, 9, VI)
    t.box(-1, 32, 8, 1, 33, 11, VI)
    t.paint(-2, 22, 9, 2, 24, 9, CY); t.paint(-1, 25, 8, 1, 28, 8, C2); t.paint(-1, 29, 7, 1, 31, 7, CY)
    for y in range(22, 32):
        t.spaint(2 if y < 25 else 1, y, 10 - (y - 22) // 4 + (y % 2), 2 if y < 25 else 1, y, 10 - (y - 22) // 4 + (y % 2), GO)
    f = r.m.vox()
    A.blob(f, -2, 31, 12, 2, 35, 16, CY, p=2.2)
    t.c.update(f.c)
    t.sbox(3, 33, 12, 3, 33, 15, GO)                                         # the 2 spikes that hold the ball
    r.j.update(Body=(0.5, 15, 0), Head=(0.5, 9, 13), Tail=(0.5, 22, 11))
    return r.model()


def cyber_hound():
    """Sheet: friendly robot dog in dark blue plates; wide glowing pink visor instead of eyes, white muzzle,
    dark nose, open smile with a pink tongue; pointed ears, cyan inside; cyan lines on the head sides, back and
    legs; silver chest plate with one square cyan light; 4 legs with silver joints and paws; antenna tail:
    dark blue, silver, pink cube on top (it leans back in steps, not one straight post)."""
    NV, N2, CY, PK, SV, WH = "#2C365B", "#3C4C7C", "#55F7F5", "#FA5CD4", "#BDCAE0", "#D5DDEC"
    r = A.Rig("Animal_Alien_CyberHound", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 6, 5, 11, lambda z: SV if z < 2 or z == 4 else NV)
    b.box(-3, 4, 6, 3, 13, 10, NV); b.paint(-2, 4, 6, 2, 13, 6, N2)
    b.paint(-2, 4, 6, 2, 4, 9, SV); b.paint(0, 4, 8, 0, 4, 8, CY)            # chest plate, light
    for y, z in ((6, 9), (7, 9), (8, 9), (8, 8), (9, 8), (10, 8), (11, 8), (11, 9), (12, 9)):
        b.spaint(3, y, z, 3, y, z, CY)
    b.paint(0, 8, 10, 0, 12, 10, CY)
    h.box(-4, -1, 10, 4, 6, 17, NV)
    h.paint(-3, -1, 14, 3, -1, 15, PK); h.spaint(4, -1, 14, 4, 1, 15, PK)    # visor
    h.box(-2, -3, 10, 2, -2, 13, WH); h.paint(0, -3, 13, 0, -2, 13, NV)      # small nose, 1 wide
    h.paint(-1, -3, 10, 1, -3, 11, "#F28CC8")                                # open pink mouth, one plain patch
    h.spaint(4, 3, 11, 4, 3, 13, CY)
    h.sbox(2, 3, 18, 4, 5, 19, NV); h.sbox(3, 3, 20, 4, 5, 20, NV); h.sbox(3, 3, 21, 3, 5, 21, NV)
    h.spaint(3, 3, 18, 3, 3, 20, CY)
    t = r.tail = r.m.vox()
    t.box(0, 13, 11, 0, 13, 12, NV); t.box(0, 14, 12, 0, 14, 14, SV); t.box(0, 14, 15, 0, 15, 16, PK)
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 5, 10), Tail=(0.5, 13.5, 11))
    return r.model()


def mecha_crab():
    """Sheet: wide rounded orange-red shell in steps, dark steel edges; glowing cyan dome on top in a dark ring;
    2 eyes on short steel stalks, glowing yellow squares in dark frames; silver mouth plate with a smile; 2 big
    pincers held in front, orange with a dark edge; 3 legs on each side, silver joint and dark foot. No tail.
    Parts: Body, Head (mouth plate and stalk eyes), ArmL, ArmR (the pincers), LegL, LegR (3 legs each)."""
    OR, DR, DKS, SV, CY, YE = "#F4652E", "#BB3C22", "#434A62", "#BDCADD", "#64F4F6", "#FDEC64"
    r = A.Rig("Animal_Alien_MechaCrab", voxel=0.25, biped=True, odd=True)
    b, h = r.body, r.head
    s = r.m.vox()
    A.blob(s, -7, 4, -4, 7, 16, 14, OR, p=2.4)
    for k in s.c:
        if k[2] >= 5:
            b.c[k] = DKS if k[2] == 5 else DR if k[2] == 6 else OR
    b.box(-3, 7, 15, 3, 13, 15, DKS)                                         # ring
    for x, y in ((3, 7), (-3, 7), (3, 13), (-3, 13)):
        b.carve(x, y, 15, x, y, 15)
    b.box(-2, 8, 16, 2, 12, 16, CY); b.box(-1, 9, 17, 1, 11, 17, CY)         # dome
    for x, y in ((2, 8), (-2, 8), (2, 12), (-2, 12)):
        b.carve(x, y, 16, x, y, 16)
    b.fix_diagonals()
    lg = r.legF = r.m.vox()
    for y in (6, 10, 14):
        lg.box(4, y, 3, 5, y + 1, 4, SV); lg.box(5, y, 0, 6, y + 1, 2, DKS)
    r.j["LegF"] = (5, 10.5, 5)
    a = r.add("Arm", (7, 5, 8), "Body", pair=True)
    a.box(6, 4, 7, 7, 7, 8, SV)
    a.box(6, 0, 5, 10, 3, 10, OR); a.paint(6, 3, 5, 10, 3, 10, DKS)          # pincer: a round lump ...
    for x, z in ((6, 5), (10, 5), (6, 10), (10, 10)):
        a.carve(x, 0, z, x, 3, z)
    a.carve(6, 0, 8, 8, 2, 8); a.paint(6, 3, 8, 9, 3, 8, DKS); a.paint(9, 0, 8, 9, 2, 8, DKS)   # ... with one bite
    h.box(-3, 3, 6, 3, 4, 9, SV)                                             # mouth plate
    h.paint(-1, 3, 7, 1, 3, 7, DKS); h.spaint(2, 3, 8, 2, 3, 8, DKS)
    h.sbox(3, 3, 10, 3, 4, 11, SV)                                           # stalks
    h.sbox(2, 2, 12, 4, 4, 14, DKS); h.spaint(2, 2, 12, 3, 2, 13, YE)
    r.j.update(Body=(0.5, 10.5, 0), Head=(0.5, 4.5, 8))
    return r.model()


def plasma_beast():
    """Sheet: deep violet lion-like body, glowing pink lines on the sides and legs; mane of pink and pale pink
    blocks from the forehead round the neck to the chest; 4 glowing cyan square eyes in 2 rows, white muzzle,
    dark nose, open smile; 4 strong legs, cyan claws; the tail goes back and up, then splits in 2, a pink cube on
    each tip. The mane is part of Head."""
    VI, PK, PALE, CY, WH, DK, MO = "#431D94", "#FB44D6", "#FBACEC", "#42F8EB", "#EDE6F3", "#2A1160", "#F0508A"
    r = A.Rig("Animal_Alien_PlasmaBeast", voxel=0.27, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 6, 5, 14, lambda z: VI)
    for leg, y in ((r.legF, 5), (r.legB, 14)):
        leg.paint(2, y, 0, 4, y, 0, CY); leg.paint(4, y + 1, 1, 4, y + 1, 4, PK)
    b.box(-4, 4, 6, 4, 17, 12, VI)
    for y, z in ((9, 10), (10, 10), (10, 9), (10, 8), (11, 8), (12, 8), (13, 8), (13, 9), (13, 10), (14, 10), (15, 10), (16, 10)):
        b.spaint(4, y, z, 4, y, z, PK)
    mane = r.m.vox()
    A.blob(mane, -7, 1, 6, 7, 9, 23, lambda x, y, z: PK if ((abs(x) + z) // 2) % 2 == 0 else PALE, p=2.4)
    h.box(-4, -1, 10, 4, 6, 18, VI)
    h.box(-2, -3, 10, 2, -2, 13, WH); h.paint(-1, -3, 13, 1, -3, 13, DK); h.paint(-1, -3, 11, 1, -3, 11, MO)
    for z in (14, 16):
        h.spaint(2, -1, z, 3, -1, z, CY)
    for k, c in mane.c.items():
        if k not in h.c:
            h.c[k] = c
    t = r.tail = r.m.vox()
    t.box(0, 18, 9, 0, 20, 10, VI); t.box(0, 20, 11, 0, 21, 14, VI); t.box(-2, 20, 14, 2, 21, 14, VI)
    t.sbox(2, 20, 15, 2, 21, 16, VI); t.sbox(2, 20, 17, 3, 21, 18, PK)
    r.j.update(Body=(0.5, 11, 0), Head=(0.5, 5, 10), Tail=(0.5, 18, 9.5))
    return r.model()


def void_walker():
    """Sheet: dark indigo round body high up on 4 very long thin legs; round head with one big glowing cyan
    square eye with a glint, tiny smile with 2 small teeth; 2 violet horns that curve out and up; violet badge on
    the chest (a square ring with a dot, where the sheet has a spiral that would read as a letter), single white
    squares on the body; violet knee blocks, pink feet; the legs stand at the 4 corners and the front view shows
    all 4; thin violet tail in steps with a pink tip. Not mirrored: the glint."""
    IND, VI, PK, CY, WH = "#32235D", "#8952FB", "#FD8CEB", "#3CE8FA", "#F8F9FA"
    r = A.Rig("Animal_Alien_VoidWalker", voxel=0.3, odd=True)
    b, h = r.body, r.head

    def leg(x, y):
        v = r.m.vox()
        v.box(x, y, 0, x, y, 18, IND); v.paint(x, y, 7, x, y, 8, VI); v.paint(x, y, 0, x, y, 1, PK)
        v.box(x, y - 1, 0, x, y - 1, 0, PK)
        return v
    r.legF = leg(1, 3); r.j["LegF"] = (1.5, 3.5, 16)
    r.legB = leg(3, 8); r.j["LegB"] = (3.5, 8.5, 16)
    A.blob(b, -3, 2, 15, 3, 9, 22, IND, p=3.2)
    for x in (0, 1, 2):
        for z in range(16, 21):
            if x == 2 or z in (16, 20) or (x == 0 and z == 18):
                A.front(b, x, z, VI)
    for y, z in ((4, 20), (7, 17), (6, 21)):
        A.side(b, y, z, WH)
    A.back(b, 1, 20, WH); A.back(b, 2, 17, WH)
    b.box(-1, 4, 22, 1, 6, 22, IND); b.fix_diagonals()
    h.box(-1, 4, 23, 1, 6, 23, IND)
    A.blob(h, -3, 1, 23, 3, 8, 29, IND, p=2.6)
    for x in (0, 1):
        for z in (25, 26, 27):
            A.front(h, x, z, CY)
    A.front(h, 1, 27, WH, sym=False)
    A.front(h, 1, 24, WH)
    h.sbox(2, 4, 28, 4, 5, 28, VI); h.sbox(4, 4, 29, 4, 5, 30, VI); h.sbox(3, 4, 31, 4, 5, 31, VI)   # horns
    t = r.tail = r.m.vox()
    t.box(0, 10, 18, 0, 11, 18, VI); t.box(0, 11, 17, 0, 12, 17, VI); t.box(0, 12, 16, 0, 13, 16, VI)
    t.box(0, 14, 16, 0, 14, 16, PK)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 5, 23), Tail=(0.5, 10, 18))
    r.m.symmetric = None
    return r.model()


REGISTRY = {
    "Animal_Alien_AntennaElk": A.dust(antenna_elk, "#22C6B9"),
    "Animal_Alien_AstroSlime": A.dust(astro_slime, "#05DAC4"),
    "Animal_Alien_CloudDragon": A.dust(cloud_dragon, "#A4D0FC"),
    "Animal_Alien_CosmicThunderDragon": A.dust(thunder_dragon, "#352B8E"),
    "Animal_Alien_CyberHound": A.dust(cyber_hound, "#2C365B"),
    "Animal_Alien_MechaCrab": A.dust(mecha_crab, "#F4652E"),
    "Animal_Alien_PlasmaBeast": A.dust(plasma_beast, "#431D94"),
    "Animal_Alien_VoidWalker": A.dust(void_walker, "#32235D"),
}
