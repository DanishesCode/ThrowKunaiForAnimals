"""Event animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Event_*_360.png + _spec.json.
Part names are the ones AnimalRigBuilder animates: the kitsune's 3 tails are Tail, Tail2, Tail3 and the moth's
lower wings are part of WingL / WingR. Lines, plates and badges are kept free of letter shapes; no muzzle has two
equally wide dark bars."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"
YES = lambda x, y, z: True


def blood_moon_wolf():
    """Sheet: wine-red body, rose neck ruff, cream-pink muzzle and chest, black nose, mouth closed; glowing
    coral square eyes with a glint; round coral full-moon disc on each side of the body, 5 blocks wide; one coral
    stepped line on each leg, dark paws; gold collar with a round coral gem; bushy tail curves up behind, coral
    tip."""
    WINE, ROSE, CORAL, CRM, DK, GO = "#74192E", "#AC3D4F", "#FE655A", "#FBCCB4", "#261523", "#FCBB32"
    r = A.Rig("Animal_Event_BloodMoonWolf", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 6, 5, 14, lambda z: DK if z < 1 else WINE)
    for leg, y in ((r.legF, 5), (r.legB, 14)):
        for dy, z in ((2, 5), (2, 4), (1, 4), (1, 3), (1, 2)):
            leg.paint(4, y + dy, z, 4, y + dy, z, CORAL)
    b.box(-4, 4, 6, 4, 17, 11, WINE)
    for dy in range(-2, 3):
        for dz in range(-2, 3):
            if abs(dy) + abs(dz) < 4:
                b.spaint(4, 11 + dy, 9 + dz, 4, 11 + dy, 9 + dz, CORAL)      # full moon
    b.paint(-4, 4, 9, 4, 6, 11, ROSE); b.sbox(5, 4, 8, 5, 8, 11, ROSE)       # ruff
    b.box(-3, 3, 6, 3, 3, 11, CRM)                                           # chest
    b.box(-5, 2, 12, 5, 7, 12, GO)                                           # collar
    b.box(-1, 2, 9, 1, 2, 11, CORAL)                                         # gem
    h.box(-4, -1, 13, 4, 6, 20, WINE)
    h.spaint(4, -1, 13, 4, 6, 15, ROSE); h.sbox(5, 1, 13, 5, 5, 16, ROSE)
    h.box(-2, -4, 13, 2, -2, 16, CRM); h.paint(-1, -4, 16, 1, -3, 16, BK)
    h.paint(-3, -1, 13, 3, -1, 14, CRM)
    h.spaint(2, -1, 17, 3, -1, 18, CORAL); h.spaint(3, -1, 18, 3, -1, 18, A.WHITE)
    h.sbox(2, 3, 21, 4, 5, 22, WINE); h.sbox(3, 3, 23, 3, 5, 23, WINE); h.spaint(3, 3, 21, 3, 3, 22, CRM)
    t = r.tail = r.m.vox()
    t.box(-1, 18, 8, 1, 19, 11, WINE)
    f = r.m.vox()
    A.blob(f, -2, 19, 9, 2, 23, 18, lambda x, y, z: CORAL if z >= 16 else WINE, p=2.4)
    t.c.update(f.c)
    r.j.update(Body=(0.5, 11, 0), Head=(0.5, 5, 13), Tail=(0.5, 18, 10))
    return r.model()


def celestial_kitsune():
    """Sheet: night-blue fox, cream muzzle, chest and belly, lilac paws; single small golden squares on the body
    and legs; tall ears, cream inside, golden tips; glowing golden square eyes with a glint; one golden square on
    the forehead; gold collar with a square lilac gem; 3 thick tails in a fan behind, each with a cream band and
    a golden tip. Nothing above the head.
    Parts: Body, Head, 4 legs, Tail (middle, highest), Tail2 (its left), Tail3 (its right)."""
    NVY, CRM, GO, LIL, PINK = "#34367C", "#FCECBC", "#F9BD1C", "#CDABFC", "#F58CA8"
    r = A.Rig("Animal_Event_CelestialKitsune", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 7, 5, 12, lambda z: LIL if z < 2 else NVY)
    for leg, y in ((r.legF, 5), (r.legB, 12)):
        leg.paint(3, y, 4, 3, y, 4, GO)
    b.box(-3, 4, 7, 3, 14, 12, NVY); b.paint(-2, 4, 7, 2, 14, 7, CRM)
    for y, z in ((6, 10), (9, 8), (12, 10), (10, 11)):
        b.spaint(3, y, z, 3, y, z, GO)
    b.box(-2, 3, 8, 2, 3, 12, CRM)                                           # chest
    b.box(-4, 2, 13, 4, 7, 13, GO); b.box(-1, 2, 10, 1, 2, 12, LIL)          # collar, gem
    h.box(-4, -1, 14, 4, 6, 20, NVY); h.paint(-4, -1, 14, 4, 0, 16, CRM)
    h.box(-1, -3, 14, 1, -2, 16, CRM); h.paint(0, -3, 16, 0, -3, 16, BK); h.paint(0, -3, 14, 0, -3, 14, PINK)
    h.spaint(2, -1, 17, 3, -1, 18, GO); h.spaint(3, -1, 18, 3, -1, 18, A.WHITE)
    h.paint(0, -1, 20, 0, -1, 20, GO)
    h.sbox(2, 3, 21, 4, 4, 23, NVY); h.sbox(3, 3, 24, 4, 4, 24, GO); h.sbox(3, 3, 25, 3, 4, 25, GO)
    h.spaint(3, 3, 21, 3, 3, 23, CRM)
    t = r.tail = r.m.vox()
    t.box(-1, 15, 10, 1, 17, 13, NVY); t.box(-1, 16, 14, 1, 18, 17, NVY)
    t.box(-1, 17, 18, 1, 19, 19, CRM); t.box(-1, 17, 20, 1, 19, 21, GO)
    t2 = r.m.vox()
    t2.box(2, 15, 9, 4, 17, 11, NVY); t2.box(3, 16, 12, 5, 18, 14, NVY)
    t2.box(4, 17, 15, 6, 19, 16, CRM); t2.box(4, 17, 17, 6, 19, 18, GO)
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 5, 14), Tail=(0.5, 15, 11.5))
    m = r.model()
    A.plug(t2, r.body); t2.fix_diagonals()
    m.pair("Tail2", "Tail3", t2, joint_cells=(3, 15, 10))
    m.meta["parents"].update(Tail2="Body", Tail3="Body")
    return m


def frost_moth():
    """Sheet: round fluffy white body in steps, short round tail end; sweet face: black square eyes with a glint,
    open smile, pale yellow cheeks; 2 white antennae, a stem with a bent tip; violet-blue fur collar; 2 big upper
    wings and 2 small lower wings: icy blue, white edge, a few white squares; 6 tiny white feet under the body.
    Parts: Body, Head, WingL, WingR (upper and lower wing of one side are one part). Rig: Fly."""
    PALE, ICE, WH, VB, YEL, MO = "#BDE3F3", "#6CC2F5", "#F2F3F6", "#7E9BF9", "#F9E6B3", "#E8697F"
    r = A.Rig("Animal_Event_FrostMoth", voxel=0.2, odd=True)
    b, h = r.body, r.head
    A.blob(b, -4, 3, 2, 4, 11, 10, WH, p=3.0)
    b.box(-1, 11, 3, 1, 12, 5, WH)                                           # tail end
    for y in (5, 7, 9):
        b.sbox(2, y, 0, 2, y, 3, WH)                                         # feet
    b.box(-5, 2, 9, 5, 10, 10, VB)                                           # collar
    for x, y in ((5, 2), (-5, 2), (5, 10), (-5, 10)):
        b.carve(x, y, 9, x, y, 10)
    b.fix_diagonals()
    A.blob(h, -5, 1, 11, 5, 10, 19, WH, p=2.8)
    for x in (2, 3):
        for z in (14, 15, 16):
            A.front(h, x, z, BK)
    A.front(h, 2, 16, A.WHITE, sym=False); A.front(h, -3, 16, A.WHITE, sym=False)   # both glints on the same side
    A.front(h, 4, 13, YEL)
    for x in (0, 1):
        for z in (12, 13):
            A.front(h, x, z, MO)                                             # open mouth, one plain patch
    for x, z in ((2, 20), (2, 21), (3, 21), (3, 22), (4, 22), (4, 23), (4, 24), (5, 24)):
        h.sbox(x, 5, z, x, 6, z, WH)                                         # antennae
    w = r.wing = r.m.vox()
    up = ((5, 10, 15), (6, 10, 17), (7, 11, 19), (8, 11, 20), (9, 11, 21), (10, 11, 21), (11, 12, 21), (12, 12, 20),
          (13, 13, 19), (14, 15, 17))
    lo = ((5, 5, 9), (6, 4, 9), (7, 3, 9), (8, 3, 9), (9, 3, 9), (10, 4, 9), (11, 5, 8))
    for cols, last in ((up, 14), (lo, 11)):
        for x, z0, z1 in cols:
            y = 6 + (x - 5) // 4
            for z in range(z0, z1 + 1):
                edge = z in (z0, z1) or x == last
                c = WH if edge or (x % 3 == 1 and z % 4 == 1) else PALE if x <= 6 else ICE
                w.box(x, y, z, x, y + 1, z, c)
    w.fix_diagonals()
    r.j["Wing"] = (5, 7, 10)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 6, 11))
    r.rig = "Fly"
    r.m.symmetric = None                                                     # the glints
    return r.model()


def glitch_axolotl():
    """Sheet: pink axolotl, darker pink underneath and on the feet; wide square head with a big smile, black
    square eyes with a glint; 3 cyan gill stalks with cube ends on each side of the head; glitch look: short
    white, violet and cyan strips 1 block high, a row shifted by 1 block; 4 short legs; flat tail with a tall
    cyan fin on top that breaks up at the end (the loose cubes sit on the tail, face to face). Not mirrored."""
    PK, DP, CY, VI, WH = "#FC84C9", "#BC2A7C", "#2BF5EB", "#862BCC", "#F5F5F5"
    r = A.Rig("Animal_Event_GlitchAxolotl", voxel=0.23, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 4, 6, 10, lambda z: DP if z < 2 else PK)
    b.box(-4, 5, 4, 4, 13, 8, PK); b.paint(-4, 5, 4, 4, 13, 4, DP)
    b.box(5, 8, 6, 5, 11, 6, PK); b.carve(-4, 8, 6, -4, 11, 6)               # one row shifted by 1 block
    for x0, x1, y0, y1, z, c in ((4, 4, 6, 7, 7, WH), (5, 5, 9, 10, 6, CY), (4, 4, 11, 12, 5, VI), (-4, -4, 6, 7, 5, VI),
                                 (-4, -4, 11, 12, 7, WH), (-2, 0, 8, 8, 8, VI), (1, 3, 11, 11, 8, WH), (-3, -2, 12, 12, 8, CY)):
        b.paint(x0, y0, z, x1, y1, z, c)
    h.box(-5, -2, 4, 5, 5, 11, PK); h.paint(-5, -2, 4, 5, 5, 4, DP)
    h.spaint(3, -2, 7, 4, -2, 9, BK); h.spaint(4, -2, 9, 4, -2, 9, A.WHITE)
    h.paint(-2, -2, 5, 2, -2, 5, BK); h.spaint(3, -2, 6, 3, -2, 6, BK)       # smile
    for x0, x1, y, z, c in ((-2, -1, -2, 10, WH), (1, 2, -2, 11, VI), (-4, -3, 5, 9, CY), (0, 2, 5, 7, WH)):
        h.paint(x0, y, z, x1, y, z, c)
    h.paint(-1, 1, 11, 1, 1, 11, VI); h.paint(2, 3, 11, 4, 3, 11, WH)
    for cells in (((6, 10), (7, 10), (7, 11), (8, 11), (8, 12), (9, 12), (9, 13), (8, 13)),      # gills
                  ((6, 8), (7, 8), (8, 8), (9, 8), (8, 7), (9, 7)),
                  ((6, 6), (7, 6), (7, 5), (8, 5), (8, 4), (9, 4), (9, 5))):
        for x, z in cells:
            h.sbox(x, 2, z, x, 3, z, CY)
    t = r.tail = r.m.vox()
    t.box(-1, 14, 4, 1, 19, 7, PK); t.paint(-1, 14, 4, 1, 19, 4, DP)
    t.paint(1, 15, 6, 1, 16, 6, WH); t.paint(-1, 17, 5, -1, 18, 5, CY)
    t.box(0, 14, 8, 0, 16, 10, CY); t.box(0, 14, 11, 0, 15, 11, CY)          # fin ...
    t.box(0, 17, 8, 0, 17, 9, CY); t.box(0, 18, 8, 0, 18, 8, CY); t.box(0, 19, 8, 0, 19, 9, CY)   # ... breaks up
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 5, 6), Tail=(0.5, 14, 6))
    r.m.symmetric = None
    return r.model()


def golden_tanuki():
    """Sheet: round golden body on 2 short legs, big pale gold belly; brown patches round black eyes with a
    glint, cream muzzle, black nose, wide open smile; round ears, cream inside, green leaf on top of the head; red
    cord round the neck with a big plain gold coin; 2 short arms, darker gold hands and feet; very thick upright
    tail with bands of gold and brown. Parts: Body, Head, ArmL, ArmR, LegL, LegR, Tail. Not mirrored: the leaf."""
    GOLD, DG, CRM, BRN, RED, GRN, MO = "#FDB20D", "#D48504", "#FDE5A3", "#8B4B12", "#C41B16", "#1B9E37", "#EE6A6A"
    r = A.Rig("Animal_Event_GoldenTanuki", voxel=0.25, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(1, 5, 0, 3, 8, 2, DG)
    r.j["LegF"] = (2.5, 6.5, 3)
    A.blob(b, -5, 2, 2, 5, 10, 11, GOLD, p=2.8)
    for x in range(0, 4):
        for z in range(3, 10):
            if not (x == 3 and z in (3, 9)):
                A.front(b, x, z, CRM)
    b.box(-4, 3, 11, 4, 9, 11, RED)                                          # cord
    yf = min(k[1] for k in b.c if k[0] == 0 and k[2] == 9)
    b.box(-1, yf - 1, 8, 1, yf - 1, 10, GOLD)                                # coin: plain
    b.fix_diagonals()
    A.rbox(h, -5, 2, 12, 5, 9, 19, GOLD)
    h.spaint(1, 2, 14, 4, 2, 17, BRN); h.spaint(2, 2, 15, 3, 2, 16, BK); h.spaint(3, 2, 16, 3, 2, 16, A.WHITE)
    h.box(-2, 0, 12, 2, 1, 15, CRM); h.paint(0, 0, 15, 0, 1, 15, BK)         # muzzle, small nose
    h.paint(-1, 0, 12, 1, 0, 13, MO)                                         # open mouth, one plain patch
    h.sbox(3, 5, 20, 5, 6, 21, GOLD); h.spaint(4, 5, 20, 4, 5, 20, CRM)      # ears
    h.box(-1, 4, 20, 1, 7, 20, GRN); h.box(0, 5, 21, 1, 7, 21, GRN)          # leaf
    a = r.add("Arm", (6, 6, 8.5), "Body", pair=True)
    a.box(6, 5, 5, 7, 7, 8, GOLD); a.paint(6, 5, 5, 7, 7, 5, DG)
    t = r.tail = r.m.vox()
    A.blob(t, -3, 9, 2, 3, 14, 12, lambda x, y, z: BRN if (z // 2) % 2 else DG, p=2.8)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 6, 12), Tail=(0.5, 10.5, 5))
    r.m.symmetric = None
    return r.model()


def _dragon_wing(w, frame, panel):
    for x, z0, z1 in ((5, 11, 15), (6, 11, 18), (7, 12, 20), (8, 12, 22), (9, 13, 24), (10, 14, 26),
                      (11, 15, 28), (12, 17, 30), (13, 20, 31), (14, 24, 32)):
        for z in range(z0, z1 + 1):
            w.box(x, 7 + x, z, x, 8 + x, z, frame if z >= z1 - 1 or x in (9, 14) else panel(x, z))


def omega_dragon():
    """Sheet: boss dragon in dark navy, glowing cyan belly plates and square eyes; red cloth mask over the
    snout, red headband with a plain gold plate and 2 long ends at the back (they stream straight back); 2 golden
    horns; black armour plates with gold edges on the shoulders and back, gold bands on the legs; 2 large wings,
    dark frame, crimson panels; 4 strong legs, white claws; armoured tail with gold bands, red cloth bow and a
    gold tip. No weapons. Parts: Body, Head (with the neck), 4 legs, Tail, WingL, WingR."""
    NV, RED, GO, CY, WH, BLK, R2, C2 = "#2D2944", "#BD1C2B", "#ECB425", "#4CF4F7", "#EBEAEB", "#17161F", "#9E1524", "#35C3DA"
    r = A.Rig("Animal_Event_OmegaShinobiDragon", voxel=0.27, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 7, 10, 18, lambda z: WH if z == 0 else GO if z == 3 else NV)
    b.box(-4, 9, 7, 4, 21, 13, NV)
    for y in range(9, 22):
        b.paint(-3, y, 7, 3, y, 7, CY if y % 2 else C2)
    b.box(-5, 9, 11, 5, 13, 14, BLK); b.paint(-5, 9, 11, 5, 13, 11, GO)      # shoulder armour
    b.box(-3, 14, 14, 3, 20, 14, BLK)
    for y in (15, 18):
        b.paint(-3, y, 14, 3, y, 14, GO)
    h.box(-2, 7, 12, 2, 10, 23, NV)                                          # neck
    for z in range(12, 23):
        h.paint(-1, 7, z, 1, 7, z, CY if z % 2 else C2)
    h.box(-3, 4, 23, 3, 10, 30, NV)
    h.box(-2, 0, 23, 2, 3, 26, RED); h.spaint(3, 4, 23, 3, 7, 26, RED); h.paint(-3, 4, 23, 3, 4, 26, RED)   # mask
    h.spaint(2, 4, 27, 3, 4, 28, CY); h.spaint(3, 5, 27, 3, 5, 28, CY)       # eyes
    h.paint(-3, 4, 29, 3, 10, 30, RED); h.paint(-1, 4, 29, 1, 4, 30, GO)     # headband, plain plate
    h.box(-1, 11, 28, 1, 11, 29, RED)                                        # knot ...
    h.sbox(1, 12, 28, 1, 14, 28, RED); h.sbox(1, 14, 29, 1, 16, 29, RED)     # ... and the 2 ends
    h.sbox(2, 8, 31, 2, 9, 32, GO); h.sbox(3, 8, 32, 3, 9, 34, GO)           # horns
    w = r.wing = r.m.vox()
    _dragon_wing(w, NV, lambda x, z: R2 if (x + z) % 4 == 0 else RED)
    r.j["Wing"] = (5, 13, 13)
    t = r.tail = r.m.vox()
    t.box(-2, 22, 9, 2, 24, 12, NV); t.box(-1, 25, 8, 1, 28, 10, NV); t.box(-1, 29, 7, 1, 31, 9, NV)
    t.paint(-2, 22, 9, 2, 24, 9, CY); t.paint(-1, 25, 8, 1, 28, 8, C2); t.paint(-1, 29, 7, 1, 31, 7, CY)
    t.paint(-2, 23, 10, 2, 23, 12, GO); t.paint(-1, 26, 9, 1, 26, 10, GO); t.paint(-1, 29, 8, 1, 29, 9, GO)
    t.box(-1, 32, 7, 1, 33, 9, RED); t.sbox(2, 32, 6, 3, 33, 10, RED); t.scarve(2, 32, 8, 2, 33, 8)   # bow
    t.box(-1, 34, 7, 1, 34, 9, GO); t.box(0, 35, 8, 0, 36, 8, GO)
    r.j.update(Body=(0.5, 15, 0), Head=(0.5, 9, 13), Tail=(0.5, 22, 11))
    return r.model()


def crystal_deer():
    """Sheet: snow-white body with a few pale blue squares, light blue chest strip; crystal antlers: a blue stem
    that forks into 2 points, white snow cube on each tip (the outer tips 2 blocks lower, so the 4 are no flat row); ears out to the sides, light blue inside; black square
    eyes with a glint, black nose, open smile with a pink tongue; plain violet-blue scarf 2 blocks high round the
    neck, nothing hangs from it; 4 slim legs with bright blue hooves; short white tail in steps, light blue
    underneath. Neck, scarf and antlers are part of Head."""
    WH, LB, BLU, VB, PINK = "#E9F2FD", "#95CCFA", "#4DCDFD", "#93AEFD", "#F58CA8"
    r = A.Rig("Animal_Event_SnowCrystalDeer", voxel=0.32, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 7, 4, 10, lambda z: BLU if z < 1 else WH)
    b.box(-2, 3, 7, 2, 12, 11, WH); b.paint(-1, 3, 7, 1, 3, 11, LB)
    for y, z in ((5, 9), (7, 8), (9, 10), (11, 8)):
        b.spaint(2, y, z, 2, y, z, LB)
    h.box(-1, 3, 12, 1, 5, 14, WH); h.box(-2, 2, 12, 2, 6, 13, VB)           # neck, scarf
    h.box(-3, -1, 14, 3, 5, 19, WH)
    h.box(-1, -2, 14, 1, -2, 16, WH); h.paint(0, -2, 16, 0, -2, 16, BK); h.paint(0, -2, 14, 0, -2, 14, PINK)
    h.spaint(2, -1, 16, 3, -1, 18, BK); h.spaint(3, 0, 16, 3, 0, 18, BK)
    h.paint(2, -1, 18, 2, -1, 18, A.WHITE); h.paint(-3, -1, 18, -3, -1, 18, A.WHITE)   # both glints on the same side
    h.sbox(4, 3, 17, 5, 4, 18, WH); h.spaint(4, 3, 17, 5, 3, 18, LB)         # ears
    for x, z in ((2, 20), (2, 21), (2, 22), (2, 23), (3, 21), (4, 21)):
        h.sbox(x, 3, z, x, 4, z, BLU)                                        # antlers: tall inner point, low outer one
    h.sbox(1, 3, 24, 2, 4, 25, WH); h.sbox(4, 3, 22, 5, 4, 23, WH)           # snow cubes, the outer pair 2 blocks lower
    t = r.tail = r.m.vox()
    t.box(-1, 13, 9, 1, 13, 11, WH); t.box(-1, 14, 10, 1, 14, 11, WH); t.paint(-1, 13, 9, 1, 13, 9, LB)
    t.paint(-1, 14, 10, 1, 14, 10, LB)
    r.j.update(Body=(0.5, 7.5, 0), Head=(0.5, 4.5, 12), Tail=(0.5, 13, 10.5))
    r.m.symmetric = None                                                     # the glints
    return r.model()


def solar_phoenix():
    """Sheet: bright orange bird, stands upright, golden yellow chest; crest of stepped flame feathers: red
    outside, yellow and pale yellow in the middle; short golden beak, black square eyes with a glint; plain round
    golden plate on the chest; 2 large open wings, layers from red on top through orange to yellow and pale yellow
    below; 2 golden legs with toes; 5 long tail feathers fan out and hang down behind: red outside, orange, pale
    yellow in the middle. Parts: Body, Head, WingL, WingR, LegL, LegR, Tail. Rig: Fly."""
    OR, RED, YE, PALE, CH = "#FD7C0A", "#EC342E", "#FED40A", "#FEF39D", "#FDA91F"
    r = A.Rig("Animal_Event_SolarPhoenix", voxel=0.26, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(1, 5, 0, 3, 8, 0, YE); lg.box(1, 7, 1, 2, 8, 5, YE)
    r.j["LegF"] = (2, 7.5, 6)
    b.box(-3, 5, 6, 3, 10, 16, OR); b.paint(-2, 5, 7, 2, 5, 15, CH)
    b.box(-1, 4, 10, 1, 4, 12, YE)                                           # chest plate: plain
    h.box(-3, 3, 17, 3, 9, 22, OR)
    h.box(-1, 1, 18, 1, 2, 19, YE); h.box(0, 0, 18, 0, 0, 18, YE)            # beak
    h.spaint(2, 3, 19, 3, 3, 21, BK); h.spaint(3, 4, 19, 3, 4, 21, BK)
    h.paint(2, 3, 21, 2, 3, 21, A.WHITE); h.paint(-3, 3, 21, -3, 3, 21, A.WHITE)   # both glints on the same side
    for x, top, c in ((0, 27, PALE), (1, 25, YE), (2, 26, RED), (3, 24, RED)):
        for z in range(23, top + 1):
            y = 5 + (z - 23) // 2                                            # the flames lean back
            h.sbox(x, y, z, x, y + 2, z, c)
    h.paint(0, 5, 23, 0, 9, 24, YE)
    w = r.wing = r.m.vox()
    for x, z0, z1 in ((4, 9, 15), (5, 8, 16), (6, 8, 16), (7, 9, 17), (8, 10, 17), (9, 11, 18), (10, 13, 18), (11, 15, 19)):
        y = 8 + (x - 4) // 3
        for z in range(z0, z1 + 1):
            d = z1 - z
            w.box(x, y, z, x, y + 1, z, RED if d < 2 else OR if d < 4 else YE if d < 6 else PALE)
    w.fix_diagonals()
    r.j["Wing"] = (4, 8.5, 14)
    t = r.tail = r.m.vox()
    feather = lambda x, y, z: (PALE, YE, OR, RED)[min(3, abs(x))]
    for hw, y0, z0, z1 in ((1, 11, 7, 9), (2, 13, 4, 8), (3, 15, 1, 5), (3, 17, 0, 2)):
        t.fill_if(YES, -hw, y0, z0, hw, y0 + 1, z1, feather)
    r.j.update(Body=(0.5, 7.5, 0), Head=(0.5, 6, 17), Tail=(0.5, 11, 8))
    r.rig = "Fly"
    r.m.symmetric = None                                                     # the glints
    return r.model()


REGISTRY = {
    "Animal_Event_BloodMoonWolf": A.dust(blood_moon_wolf, "#74192E"),
    "Animal_Event_CelestialKitsune": A.dust(celestial_kitsune, "#34367C"),
    "Animal_Event_FrostMoth": A.dust(frost_moth, "#F2F3F6"),
    "Animal_Event_GlitchAxolotl": A.dust(glitch_axolotl, "#FC84C9"),
    "Animal_Event_GoldenTanuki": A.dust(golden_tanuki, "#FDB20D"),
    "Animal_Event_OmegaShinobiDragon": A.dust(omega_dragon, "#2D2944"),
    "Animal_Event_SnowCrystalDeer": A.dust(crystal_deer, "#E9F2FD"),
    "Animal_Event_SolarPhoenix": A.dust(solar_phoenix, "#FD7C0A"),
}
