"""Biome 10 - Spooky animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Spooky_*_360.png + _spec.json.
Part names are the ones AnimalRigBuilder animates. Glowing cells are plain bright cells. Friendly, nothing scary."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"


def black_cat():
    """Sheet: smooth black body, big square head; glowing lime square eyes with a glint; pink nose, 2 grey
    whisker blocks on each side, ears pink inside; purple pointed hat with an orange band and a brim, tip bent to
    one side; orange collar with a gold bell; 4 legs; the tail goes up behind and hooks at the end.
    Not mirrored: the hat tip."""
    BL, LIME, OR, PU, PK, GO, GY = "#33293B", "#ADF137", "#FE8D25", "#8A33D1", "#FC9DC3", "#FDD02C", "#B9B6C2"
    r = A.Rig("Animal_Spooky_BlackCat", voxel=0.22, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 4, 5, 10, lambda z: BL)
    b.box(-3, 4, 4, 3, 12, 8, BL)
    b.paint(-3, 4, 8, 3, 7, 8, OR); b.box(-1, 3, 6, 1, 3, 7, GO)             # collar, bell
    h.box(-4, 0, 9, 4, 7, 15, BL)
    h.spaint(2, 0, 11, 3, 0, 12, LIME); h.spaint(3, 0, 12, 3, 0, 12, A.WHITE)
    h.paint(0, 0, 10, 0, 0, 10, PK)
    h.sbox(5, 0, 9, 5, 0, 9, GY); h.sbox(5, 0, 11, 5, 0, 11, GY)             # whiskers
    h.sbox(3, 3, 16, 4, 4, 17, BL); h.sbox(4, 3, 18, 4, 4, 18, BL); h.spaint(3, 3, 16, 3, 3, 17, PK)   # ears
    h.box(-2, 1, 16, 2, 6, 16, PU); h.box(-1, 2, 17, 1, 5, 17, OR)           # hat: brim, band ...
    h.box(-1, 2, 18, 1, 5, 19, PU); h.box(0, 3, 20, 0, 4, 20, PU); h.box(0, 3, 21, 1, 4, 21, PU)   # ... bent tip
    t = r.tail = r.m.vox()
    for y, z in ((13, 4), (13, 5), (13, 6), (14, 6), (14, 7), (14, 8), (14, 9), (14, 10), (13, 10), (12, 10), (12, 9)):
        t.set(0, y, z, BL)
    r.j.update(Body=(0.5, 8, 0), Head=(0.5, 6, 9), Tail=(0.5, 13, 5))
    r.m.symmetric = None
    return r.model()


def bone_hound():
    """Sheet: playful cream-white toy puppy; big head with floppy ears, black square nose, wide open smile with
    a pink tongue; mint square eyes in black frames; wide cream bands round a dark purple middle; red bandana,
    triangle in front; 4 thick legs, tan paws; tail of 4 cream blocks that get smaller, held up, touching."""
    CR, TAN, DP, MINT, RED, DK, PK = "#F9E8CA", "#CBB693", "#54435C", "#7BF0C9", "#D44939", "#352D3B", "#F58FA6"
    r = A.Rig("Animal_Spooky_BoneHound", voxel=0.22, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 6, 5, 12, lambda z: TAN if z == 0 else CR)
    b.fill_if(lambda x, y, z: True, -4, 4, 6, 4, 15, 11, lambda x, y, z: DP if 6 <= y <= 14 and y % 2 == 0 else CR)
    for y in (7, 9, 11, 13):
        b.sbox(5, y, 6, 5, y, 11, CR); b.box(-5, y, 12, 5, y, 12, CR)        # the bands stand out 1 block
    for z, w in ((11, 4), (10, 3), (9, 2), (8, 1), (7, 0)):
        b.box(-w, 3, z, w, 3, z, RED)                                        # bandana
    b.paint(-4, 4, 11, 4, 6, 11, RED)
    h.box(-4, -1, 12, 4, 5, 20, CR)
    h.box(-2, -3, 12, 2, -2, 16, CR); h.paint(-1, -3, 16, 1, -3, 16, DK)     # muzzle, nose
    h.paint(-2, -3, 14, 2, -3, 14, DK); h.paint(-1, -3, 13, 1, -3, 13, PK)   # smile, tongue
    h.spaint(2, -1, 17, 4, -1, 19, DK); h.spaint(2, -1, 18, 3, -1, 19, MINT)
    h.sbox(5, 0, 13, 6, 3, 19, "#E6D2AC"); h.spaint(5, 0, 13, 6, 3, 13, TAN)  # floppy ears
    t = r.tail = r.m.vox()
    t.box(-1, 16, 9, 1, 17, 11, CR); t.box(0, 17, 12, 0, 18, 13, CR); t.box(0, 19, 13, 0, 19, 14, CR)
    t.box(0, 19, 15, 0, 19, 15, CR)
    r.j.update(Body=(0.5, 9.5, 0), Head=(0.5, 5, 12), Tail=(0.5, 16, 10))
    return r.model()


def pirate_parrot():
    """Sheet: upright mint green parrot, pale mint chest; big hooked golden beak, open smile, red inside; black
    eye patch with a strap over one eye, one big glowing white square eye; dark navy pirate hat with gold edges,
    gold button in front, red feather that leans to one side; red sash round the belly; 2 folded darker green
    wings in feather steps; short golden legs with toes; long tail of 3 stepped feathers down to the ground, pale
    mint in the middle. Parts: Body, Head, WingL, WingR, LegL, LegR, Tail. Not mirrored: patch, feather, sash."""
    MINT, DG, PALE, NV, GO, RED = "#6BF4BB", "#1B957C", "#D3FBEB", "#292C53", "#FCC423", "#DB2E2B"
    r = A.Rig("Animal_Spooky_GhostPirateParrot", voxel=0.24, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(1, 4, 0, 2, 7, 0, GO); lg.box(1, 6, 1, 2, 7, 2, GO)
    r.j["LegF"] = (2, 6.5, 3)
    A.rbox(b, -3, 4, 3, 3, 9, 11, MINT, top=False)
    b.paint(-2, 4, 4, 2, 4, 10, PALE)
    b.paint(-3, 4, 5, 3, 9, 6, RED); b.paint(1, 4, 4, 2, 4, 4, RED)          # sash, its end painted flush
    h.box(-3, 3, 12, 3, 9, 17, MINT)
    h.box(-1, 1, 13, 1, 2, 15, GO); h.box(-1, 0, 13, 1, 0, 14, GO)           # hooked beak
    h.box(-1, 1, 12, 1, 2, 12, RED)
    h.paint(2, 3, 15, 3, 3, 16, A.WHITE); h.paint(3, 4, 15, 3, 4, 16, A.WHITE)   # the glowing eye
    h.paint(-3, 3, 15, -2, 3, 16, BK); h.paint(-3, 4, 15, -3, 4, 15, BK)     # the patch and its strap
    h.paint(-3, 4, 16, -3, 9, 16, BK); h.paint(-3, 9, 16, 3, 9, 16, BK); h.paint(3, 5, 16, 3, 9, 16, BK)
    A.rbox(h, -5, 2, 18, 5, 10, 18, GO, top=False, bottom=False)             # hat
    h.box(-4, 3, 19, 4, 9, 20, NV); h.box(-2, 4, 21, 2, 8, 21, NV); h.paint(0, 3, 20, 0, 3, 20, GO)
    h.box(0, 5, 22, 1, 6, 22, RED); h.box(1, 6, 23, 2, 7, 23, RED); h.box(2, 7, 24, 3, 8, 24, RED)   # feather
    w = r.wing = r.m.vox()
    w.box(4, 4, 5, 4, 8, 10, DG); w.box(5, 5, 6, 5, 8, 9, DG); w.box(4, 6, 3, 4, 8, 4, DG)
    r.j["Wing"] = (4, 6, 10)
    t = r.tail = r.m.vox()
    for y, z0, z1 in ((10, 4, 7), (11, 2, 5), (12, 0, 3)):
        t.box(-1, y, z0, 1, y, z1, MINT); t.paint(0, y, z0, 0, y, z1, PALE)
    r.j.update(Body=(0.5, 6.5, 0), Head=(0.5, 6, 12), Tail=(0.5, 10, 6))
    r.m.symmetric = None
    return r.model()


def nightmare_steed():
    """Sheet: slim midnight purple horse, single lilac square dots spread evenly; pale lilac muzzle with 2
    nostrils; glowing turquoise square eyes; tall mane in slanted bands of turquoise and violet, from the
    forehead to the shoulders; violet saddle cloth with a plain gold edge; 4 legs, stepped turquoise hooves; big
    tail in the same bands. The neck and mane are part of Head."""
    DK, TQ, VI, PAL, GO = "#3C225A", "#33F2DB", "#9C63F6", "#E2CEF8", "#FBC425"
    r = A.Rig("Animal_Spooky_NightmareSteed", voxel=0.29, odd=True)
    b, h = r.body, r.head
    band = lambda y, z: TQ if ((y + z) // 2) % 2 == 0 else VI
    A.legs4(r, 2, 2, 2, 10, 5, 14, lambda z: TQ if z < 2 else DK)
    r.legF.box(2, 4, 0, 4, 7, 0, TQ); r.legB.box(2, 13, 0, 4, 16, 0, TQ)     # stepped hooves
    for leg, y in ((r.legF, 5), (r.legB, 14)):
        leg.paint(3, y, 5, 3, y, 5, VI); leg.paint(3, y + 1, 8, 3, y + 1, 8, VI)
    b.box(-3, 4, 10, 3, 16, 15, DK)
    for y, z in ((5, 11), (6, 14), (14, 14), (15, 11), (16, 13)):
        b.spaint(3, y, z, 3, y, z, VI)
    b.box(-3, 8, 16, 3, 12, 16, VI); b.paint(-3, 8, 12, 3, 12, 15, VI)       # saddle cloth, flush at the sides ...
    b.spaint(3, 8, 12, 3, 12, 12, GO)                                        # ... gold only on the lower hem
    h.box(-2, 3, 12, 2, 6, 19, DK); h.box(-2, 0, 18, 2, 5, 23, DK)           # neck, head
    h.box(-2, -2, 18, 2, -1, 20, PAL); h.spaint(1, -2, 19, 1, -2, 19, DK)    # muzzle, nostrils
    h.spaint(2, 0, 21, 2, 1, 22, TQ)
    h.sbox(2, 4, 24, 2, 5, 25, DK)                                           # ears
    h.spaint(2, 4, 15, 2, 4, 15, VI); h.spaint(2, 5, 18, 2, 5, 18, VI); h.spaint(2, 3, 20, 2, 3, 20, VI)
    for z in range(14, 24):                                                  # mane down the neck
        for y in range(7 if z < 20 else 6, 10 if z >= 16 else 9):
            h.box(-1, y, z, 1, y, z, band(y, z))
    for z, y0, y1 in ((24, 1, 7), (25, 2, 7), (26, 4, 7)):                   # and over the head
        for y in range(y0, y1 + 1):
            h.box(-1, y, z, 1, y, z, band(y, z))
    t = r.tail = r.m.vox()
    for y, z0, z1 in ((17, 11, 15), (18, 8, 15), (19, 6, 13), (20, 5, 10)):
        for z in range(z0, z1 + 1):
            t.box(-1, y, z, 1, y, z, band(y, z))
    r.j.update(Body=(0.5, 10, 0), Head=(0.5, 5, 13), Tail=(0.5, 17, 14))
    return r.model()


def phantom_stag():
    """Sheet: pale blue body that fades to violet and dark violet at the legs; white chest ruff, white muzzle,
    dark nose; glowing cyan square eyes; violet stepped mane over the neck and shoulders, like a small cape;
    pale branching antlers, 3 points per side, each tip a glowing cyan 2 x 2 cube; 4 long slim legs; short white
    tail in steps. Neck and antlers are part of Head."""
    LB, PB, W, VI, CY, DV, PALE = "#A4C6FC", "#839AF6", "#E3F2FD", "#8D63F3", "#6BF9FD", "#33226D", "#DCEBFB"
    r = A.Rig("Animal_Spooky_PhantomStag", voxel=0.3, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 8, 4, 11, lambda z: DV if z < 1 else VI if z < 3 else PB if z < 5 else LB)
    b.box(-3, 3, 8, 3, 13, 13, LB)
    b.box(-3, 2, 11, 3, 2, 13, W); b.box(-2, 2, 9, 2, 2, 10, W); b.box(-1, 2, 8, 1, 2, 8, W)   # chest ruff
    b.box(-4, 3, 11, 4, 6, 14, VI); b.box(-3, 7, 13, 3, 8, 14, VI); b.box(-2, 9, 14, 2, 10, 14, VI)   # cape
    h.box(-2, 2, 13, 2, 5, 18, LB); h.box(-2, 6, 14, 2, 6, 18, VI); h.paint(-2, 2, 13, 2, 2, 16, W)   # neck
    h.box(-3, 0, 17, 3, 5, 21, LB); h.paint(-3, 3, 17, 3, 5, 21, VI); h.paint(-3, 0, 21, 3, 5, 21, VI)
    h.box(-1, -2, 17, 1, -1, 19, W); h.paint(-1, -2, 19, 1, -2, 19, DV)      # muzzle, nose
    h.spaint(3, 0, 19, 3, 1, 20, CY)
    h.sbox(4, 3, 19, 5, 4, 20, VI)                                           # ears
    h.sbox(2, 3, 22, 2, 3, 25, PALE); h.sbox(2, 3, 26, 3, 4, 27, CY)         # antlers: stem and top point
    h.sbox(3, 3, 23, 5, 3, 23, PALE); h.sbox(5, 3, 24, 6, 4, 25, CY)         # side point
    h.sbox(2, 1, 23, 2, 2, 23, PALE); h.sbox(2, 0, 24, 3, 1, 25, CY)         # front point
    t = r.tail = r.m.vox()
    t.box(-1, 14, 10, 1, 14, 12, W); t.box(0, 15, 10, 0, 15, 11, W)
    r.j.update(Body=(0.5, 8, 0), Head=(0.5, 5, 14), Tail=(0.5, 14, 11))
    return r.model()


def pumpkin_owl():
    """Sheet: round orange pumpkin body with darker vertical grooves; 2 huge glowing yellow square eyes with a
    glint in brown square discs; small dark beak, 2 brown-orange feather tufts; green curly stem and one leaf on
    top; 2 folded brown wings flat on the sides; yellow feet; 3 short brown tail feathers low at the back.
    Head is the upper half. Parts: Body, Head, WingL, WingR, LegL, LegR, Tail. Not mirrored: the stem."""
    OR, DO, BR, YE, GRN, DK, BRO = "#FC7C0E", "#C4510A", "#7C4622", "#F6C61D", "#56A219", "#352931", "#B4571B"
    r = A.Rig("Animal_Spooky_PumpkinOwl", voxel=0.22, biped=True, odd=True)
    b, h = r.body, r.head
    s = r.m.vox()
    A.blob(s, -5, 1, 2, 5, 10, 17, lambda x, y, z: DO if abs(x) == 2 or (abs(x) >= 4 and y in (3, 8)) else OR, p=2.6)
    for x in range(0, 5):
        for z in range(9, 14):
            A.front(s, x, z, BR)                                             # the discs
    for x in (1, 2, 3):
        for z in (10, 11, 12):
            A.front(s, x, z, YE)
    A.front(s, 3, 12, A.WHITE)
    for k, c in s.c.items():
        (h if k[2] >= 8 else b).c[k] = c
    yb = min(k[1] for k in h.c if k[0] == 0 and k[2] == 9)
    h.box(0, yb - 1, 8, 0, yb - 1, 9, DK)                                    # beak
    h.sbox(4, 4, 14, 5, 5, 17, BRO); h.sbox(5, 4, 18, 5, 5, 18, BRO)         # tufts
    h.box(0, 5, 18, 0, 6, 19, GRN); h.box(-1, 5, 20, 0, 6, 20, GRN); h.box(-1, 5, 21, -1, 6, 21, GRN)   # stem
    h.box(1, 5, 18, 2, 6, 18, GRN)                                           # leaf
    w = r.wing = r.m.vox()
    w.box(6, 3, 6, 6, 8, 11, BR); w.carve(6, 3, 6, 6, 3, 6); w.carve(6, 8, 6, 6, 8, 6)
    r.j["Wing"] = (6, 5.5, 11)
    lg = r.legF = r.m.vox()
    lg.box(1, 3, 0, 2, 5, 0, YE); lg.box(1, 4, 1, 2, 5, 1, YE)
    r.j["LegF"] = (2, 4.5, 2)
    t = r.tail = r.m.vox()
    t.box(-1, 8, 4, 1, 11, 5, BR); t.box(0, 8, 3, 0, 12, 3, BR)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 6, 8), Tail=(0.5, 9.5, 5))
    r.m.symmetric = None
    return r.model()


def reaper_crow():
    """Sheet: plump dark indigo crow, stands upright; purple hood and cape, stepped ragged lower edge, the back
    reaches to the tail; big golden beak that sticks out 4 blocks; glowing violet square eyes; gold clasp at the
    neck, a small dark lantern with a violet glow on the chest; 2 folded wings with violet tips; 2 short golden
    legs with toes; fan of tail feathers with violet tips under the cape. Holds nothing.
    Parts: Body, Head, WingL, WingR, LegL, LegR, Tail."""
    IND, W2, PU, GO, GLOW, DKI, VT = "#2E234C", "#4D467A", "#8D3EE3", "#F9BB1D", "#F58CFD", "#241B3C", "#C86BF5"
    r = A.Rig("Animal_Spooky_ReaperCrow", voxel=0.24, biped=True, odd=True)
    b, h = r.body, r.head
    A.blob(b, -5, 3, 3, 5, 11, 15, lambda x, y, z: PU if z >= 12 or (y >= 8 and z >= 5 + (x & 1)) else IND, p=2.8)
    A.front(b, 0, 12, GO, sym=False); A.front(b, 0, 11, DKI, sym=False)      # clasp and chain
    y0 = min(k[1] for k in b.c if k[0] == 0 and k[2] == 9)
    b.box(-1, y0 - 1, 8, 1, y0 - 1, 10, DKI); b.set(0, y0 - 1, 9, GLOW)      # lantern
    A.blob(h, -4, 2, 14, 4, 10, 24, PU, p=2.8)
    for x in range(-2, 3):
        for z in range(17, 23):
            y = min(k[1] for k in h.c if k[0] == x and k[2] == z)
            del h.c[(x, y, z)]; h.c[(x, y + 1, z)] = DKI                     # the face sits 1 block inside the hood
    for z in (20, 21):
        A.front(h, 2, z, GLOW)
    yf = min(k[1] for k in h.c if k[0] == 0 and k[2] == 18)
    h.box(-1, yf - 4, 18, 1, yf - 1, 19, GO); h.box(-1, yf - 4, 17, 1, yf - 3, 17, GO)   # beak
    w = r.wing = r.m.vox()
    w.box(6, 5, 7, 6, 9, 13, W2); w.box(6, 6, 5, 6, 8, 6, W2); w.box(7, 6, 8, 7, 8, 12, W2)
    w.paint(6, 6, 5, 6, 8, 5, VT); w.paint(7, 6, 8, 7, 8, 8, VT)
    r.j["Wing"] = (6, 7, 13)
    lg = r.legF = r.m.vox()
    lg.box(1, 5, 0, 3, 8, 0, GO); lg.box(1, 6, 1, 2, 7, 2, GO)
    r.j["LegF"] = (2, 6.5, 3)
    t = r.tail = r.m.vox()
    t.box(-2, 9, 5, 2, 11, 6, DKI); t.box(-2, 12, 4, 2, 12, 6, DKI); t.box(-2, 13, 3, 2, 13, 5, VT)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 6.5, 15), Tail=(0.5, 10, 6))
    return r.model()


def shadow_bat():
    """Sheet: round purple body, no neck; very big ears, pink inside; glowing yellow square eyes with a glint;
    happy open smile with a pink tongue and 2 tiny white fangs; 2 stepped wings, dark edge and light purple
    panels, out to the sides; 2 tiny feet, short tail stub at the lower back. Head is the front half with the
    ears. Parts: Body, Head, WingL, WingR, LegL, LegR, Tail. Rig: Fly."""
    PU, DP, LP, PK, YE, WH = "#663B94", "#44266A", "#A26CE3", "#FB84CB", "#FDDD5B", "#ECECED"
    r = A.Rig("Animal_Spooky_ShadowBat", voxel=0.22, biped=True, odd=True)
    b, h = r.body, r.head
    s = r.m.vox()
    A.blob(s, -4, 1, 2, 4, 9, 10, PU, p=2.6)
    for x in (2, 3):
        for z in (6, 7):
            A.front(s, x, z, YE)
    A.front(s, 3, 7, WH)
    for x in range(-2, 3):
        A.front(s, x, 4, DP, sym=False)
    for x in (-1, 0, 1):
        A.front(s, x, 3, PK, sym=False)
    A.front(s, 2, 3, WH)
    A.split(s, h, b, 4)
    h.sbox(1, 3, 8, 4, 6, 11, DP); h.sbox(2, 3, 12, 4, 5, 13, DP); h.sbox(3, 3, 14, 4, 4, 15, DP)   # ears
    h.sbox(4, 3, 16, 4, 3, 16, DP)
    h.spaint(2, 3, 10, 3, 3, 12, PK); h.spaint(3, 3, 13, 3, 3, 14, PK)
    w = r.wing = r.m.vox()
    for x, z0, z1 in ((5, 4, 8), (6, 4, 9), (7, 3, 9), (8, 4, 9), (9, 5, 8), (10, 6, 8)):
        y = 5 + (x - 5) // 2                                                 # swept back a little
        for z in range(z0, z1 + 1):
            w.box(x, y, z, x, y + 1, z, DP if z in (z0, z1) or x == 10 else LP)
    r.j["Wing"] = (5, 6, 7)
    lg = r.legF = r.m.vox()
    lg.box(1, 4, 0, 2, 5, 1, DP)
    r.j["LegF"] = (2, 5, 2)
    t = r.tail = r.m.vox()
    t.box(0, 7, 3, 0, 10, 4, DP)
    r.j.update(Body=(0.5, 5.5, 0), Head=(0.5, 5, 6), Tail=(0.5, 9, 4))
    r.rig = "Fly"
    return r.model()


REGISTRY = {
    "Animal_Spooky_BlackCat": A.dust(black_cat, "#33293B"),
    "Animal_Spooky_BoneHound": A.dust(bone_hound, "#F9E8CA"),
    "Animal_Spooky_GhostPirateParrot": A.dust(pirate_parrot, "#6BF4BB"),
    "Animal_Spooky_NightmareSteed": A.dust(nightmare_steed, "#3C225A"),
    "Animal_Spooky_PhantomStag": A.dust(phantom_stag, "#A4C6FC"),
    "Animal_Spooky_PumpkinOwl": A.dust(pumpkin_owl, "#FC7C0E"),
    "Animal_Spooky_ReaperCrow": A.dust(reaper_crow, "#2E234C"),
    "Animal_Spooky_ShadowBat": A.dust(shadow_bat, "#663B94"),
}
