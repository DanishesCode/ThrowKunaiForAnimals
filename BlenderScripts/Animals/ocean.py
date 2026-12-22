"""Biome 8 - Ocean animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Ocean_*_360.png + _spec.json.
Part names are the ones AnimalRigBuilder animates: fins and flippers are WingL / WingR (or the four legs for the
turtle), arms are ArmL / ArmR or legs. Glowing cells are plain bright cells."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"


def clownfish():
    """Sheet: chubby orange fish, taller than it is long; 3 white bands with thin black edges round the body;
    black eyes with a glint, small smile; top fin in steps, yellow with a black edge, small one at the bottom;
    yellow side fins with a black edge; yellow tail fin with a notch and a black edge. Rig: Swim."""
    OR, WH, DK, YL = "#FC7213", "#F8F3F5", "#332933", "#FDB62B"
    r = A.Rig("Animal_Ocean_Clownfish", voxel=0.2, odd=True)
    b, h = r.body, r.head
    band = {3: DK, 4: WH, 5: WH, 6: DK, 8: DK, 9: WH, 10: DK, 12: WH}
    s = r.m.vox()
    A.blob(s, -4, 0, 2, 4, 12, 14, lambda x, y, z: band.get(y, OR), p=4.0)
    for z in (9, 10):
        for x in (2, 3):
            A.front(s, x, z, DK)
    A.front(s, 2, 10, WH)
    for x in (-1, 0, 1):
        A.front(s, x, 6, DK, sym=False)
    A.front(s, 2, 7, DK)
    A.split(s, h, b, 2)
    for y, top in ((4, 15), (5, 16), (6, 17), (7, 17), (8, 16), (9, 15)):
        for z in range(15, top + 1):
            b.set(0, y, z, DK if z == top else YL)                           # top fin
    b.box(0, 5, 1, 0, 8, 1, YL); b.box(0, 6, 0, 0, 7, 0, DK)                 # bottom fin
    w = r.wing = r.m.vox()
    w.box(5, 4, 5, 6, 7, 8, YL); w.paint(5, 7, 5, 6, 7, 8, DK); w.paint(6, 4, 5, 6, 7, 5, DK)
    r.j["Wing"] = (5, 5, 7)
    t = r.tail = r.m.vox()
    t.box(0, 13, 7, 0, 13, 10, YL); t.box(0, 14, 6, 0, 14, 11, YL); t.box(0, 15, 5, 0, 15, 12, YL)
    t.set(0, 15, 5, DK); t.set(0, 15, 12, DK)
    t.box(0, 16, 4, 0, 16, 7, DK); t.box(0, 16, 10, 0, 16, 13, DK)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 3, 8), Tail=(0.5, 13, 8.5))
    r.rig = "Swim"
    return r.model()


def sea_turtle():
    """Sheet: stepped shell with brown and gold square plates in turn, pale lime rim that sticks out; teal-green
    head with pale yellow spots, black eyes with a glint, wide smile; pink spiral seashell on top of the shell;
    2 long front flippers out to the sides and down, pale yellow spots; 2 short back flippers; short pointed
    tail. Parts: Body, Head, LegFL, LegFR, LegBL, LegBR (the flippers), Tail. Rig: Walk."""
    TE, DT, LI, BR, GO, PK, DPK = "#3DB384", "#057D5C", "#DEEA83", "#8E5424", "#FAC253", "#F29AC0", "#D65A93"
    r = A.Rig("Animal_Ocean_SeaTurtle", voxel=0.2, odd=True)
    b, h = r.body, r.head
    k = lambda d: 0 if d == 0 else 1 if d <= 2 else 2                        # plates: 1 wide in the middle, then 2, then 3
    plate = lambda x, y, z: BR if (k(abs(x)) + k(abs(y - 10)) + (z - 6) // 2) % 2 else GO
    b.box(-4, 5, 2, 4, 15, 3, LI)
    A.rbox(b, -6, 4, 4, 6, 16, 5, LI, top=False, bottom=False)               # the rim
    A.rbox(b, -5, 5, 6, 5, 15, 7, plate, top=False, bottom=False)
    A.rbox(b, -4, 6, 8, 4, 14, 9, plate, top=False, bottom=False)
    A.rbox(b, -3, 7, 10, 3, 13, 10, plate, top=False, bottom=False)
    spiral = ((9, 14), (10, 14), (11, 14), (11, 13), (11, 12), (10, 12), (9, 12))
    for y in range(8, 13):                                                   # seashell: the spiral faces the side
        for z in range(11, 16):
            if y in (8, 12) and z in (11, 15):
                continue
            wide = 2 if 9 <= y <= 11 and 12 <= z <= 14 else 1
            b.box(-wide, y, z, wide, y, z, DPK if (y, z) in spiral else PK)
    h.box(-2, 0, 4, 2, 4, 9, TE)
    h.spaint(1, 0, 7, 2, 0, 8, BK); h.spaint(2, 0, 8, 2, 0, 8, A.WHITE)
    h.paint(-1, 0, 5, 1, 0, 5, BK); h.spaint(2, 0, 6, 2, 0, 6, BK)           # wide smile
    h.spaint(2, 2, 5, 2, 2, 5, LI); h.spaint(2, 3, 8, 2, 3, 8, LI); h.spaint(1, 2, 9, 1, 2, 9, LI)
    lf = r.legF = r.m.vox()
    lf.box(5, 5, 2, 7, 8, 3, TE); lf.box(7, 5, 1, 9, 8, 2, TE); lf.box(9, 6, 0, 10, 9, 1, TE)
    lf.paint(6, 6, 3, 6, 6, 3, LI); lf.paint(8, 7, 2, 8, 7, 2, LI); lf.paint(10, 8, 1, 10, 8, 1, LI)
    lf.paint(10, 6, 0, 10, 6, 0, LI); lf.paint(8, 5, 1, 8, 5, 1, LI)
    r.j["LegF"] = (5, 6.5, 3.5)
    lb = r.legB = r.m.vox()
    lb.box(5, 13, 2, 6, 15, 3, TE); lb.box(6, 15, 0, 8, 17, 1, TE)
    lb.paint(7, 16, 1, 7, 16, 1, LI); lb.paint(8, 15, 0, 8, 15, 0, LI)
    r.j["LegB"] = (5, 14, 3.5)
    t = r.tail = r.m.vox()
    t.box(-1, 16, 2, 1, 16, 3, TE); t.box(0, 17, 2, 0, 18, 3, TE)
    r.j.update(Body=(0.5, 10, 0), Head=(0.5, 4, 6), Tail=(0.5, 16, 3))
    return r.model()


def octopus():
    """Sheet: big round pink head in steps, paler pink spots on top; black square eyes with a glint, open happy
    smile; small yellow cap with a white band; 8 thick arms all round: 2 in front, 2 at the back, 2 on each side,
    tips turned up; pale pink sucker blocks under each arm. As deep as wide.
    Parts: Body (core), Head, LegFL, LegFR (front arms), LegBL, LegBR (back arms), ArmL, ArmR (2 side arms each)."""
    PK, PA, YL, WH, DK = "#F54D8A", "#FCC5DB", "#FCCC36", "#ECECEE", "#23212A"
    r = A.Rig("Animal_Ocean_Octopus", voxel=0.27, odd=True)
    b, h = r.body, r.head
    b.box(-3, 5, 0, 3, 11, 4, PK)
    A.blob(h, -6, 2, 4, 6, 14, 14, PK, p=2.8)
    for z in (9, 10):
        for x in (2, 3):
            A.front(h, x, z, DK)
    A.front(h, 3, 10, WH)
    for x in range(-2, 3):
        A.front(h, x, 7, DK, sym=False)
    for x in (-1, 0, 1):
        A.front(h, x, 6, DK if x else PA, sym=False)
    for x, y in ((3, 5), (2, 11), (5, 8), (0, 12), (0, 4)):
        A.top(h, x, y, PA)                                                   # spots
    for y, z in ((9, 11), (12, 8), (6, 12)):
        A.side(h, y, z, PA)
    A.rbox(h, -2, 6, 15, 2, 10, 15, YL, top=False, bottom=False)             # cap
    h.box(-1, 7, 16, 1, 9, 16, WH); h.box(-1, 7, 17, 1, 9, 17, YL)
    lf = r.legF = r.m.vox()
    lf.box(1, 3, 0, 3, 4, 3, PK); lf.box(1, 1, 0, 3, 2, 1, PK); lf.box(1, 0, 0, 3, 0, 2, PK); lf.paint(1, 0, 0, 3, 1, 0, PA)
    r.j["LegF"] = (2.5, 5, 3)
    lb = r.legB = r.m.vox()
    lb.box(1, 12, 0, 3, 13, 3, PK); lb.box(1, 14, 0, 3, 15, 1, PK); lb.box(1, 16, 0, 3, 16, 2, PK); lb.paint(1, 15, 0, 3, 16, 0, PA)
    r.j["LegB"] = (2.5, 12, 3)
    a = r.add("Arm", (4, 8.5, 3), "Body", pair=True)
    a.box(4, 5, 0, 4, 11, 4, PK)                                             # joins the two side arms
    for y in (5, 9):
        a.box(5, y, 0, 6, y + 2, 3, PK); a.box(7, y, 0, 7, y + 2, 1, PK); a.box(8, y, 0, 8, y + 2, 2, PK)
        a.paint(7, y, 0, 8, y + 2, 0, PA)
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 8.5, 4))
    return r.model()


def hammerhead():
    """Sheet: wide flat hammer head 3 blocks high, one eye at each end: white with a black pupil; small grin
    with 3 white square teeth and a red tongue; red scarf round the neck, knot with 2 ends at the back; chubby
    blue body, white belly in steps, 3 dark gill stripes on each side; tall top fin behind the head, 1 fin on
    each side; tail bends up and ends in a 2-part fin, darker blue. Rig: Swim."""
    BL, DB, WH, RED, DK = "#5385C5", "#355C93", "#D5E4F3", "#EB534F", "#2E2B3A"
    r = A.Rig("Animal_Ocean_HammerheadShark", voxel=0.24, odd=True)
    b, h = r.body, r.head
    bcol = lambda x, y, z: WH if (y <= 3 and abs(x) <= 3) or (z <= 3 and y <= 6) else BL
    A.rbox(b, -4, 2, 2, 4, 10, 8, bcol, top=False)
    b.box(-3, 3, 1, 3, 9, 1, WH); b.box(-2, 4, 0, 2, 8, 0, WH)
    A.rbox(b, -5, 1, 9, 5, 11, 9, RED, top=False, bottom=False)              # scarf ...
    b.box(-2, 12, 9, 2, 12, 9, RED); b.sbox(1, 12, 6, 2, 12, 8, RED)         # ... knot and 2 ends
    for y in (5, 7, 9):
        b.spaint(4, y, 5, 4, y, 7, DK)                                       # gills
    b.box(0, 8, 10, 0, 10, 13, DB); b.box(0, 9, 14, 0, 10, 16, DB); b.box(0, 10, 17, 0, 10, 18, DB)   # top fin
    h.box(-4, 0, 10, 4, 7, 15, BL); h.sbox(5, 0, 13, 7, 4, 15, BL)           # head and hammer
    for x in range(-2, 3):
        h.paint(x, 0, 12, x, 0, 12, WH if x % 2 == 0 else DK)                # 3 teeth
    h.paint(-2, 0, 11, 2, 0, 11, DK); h.paint(-1, 0, 11, 1, 0, 11, RED)
    h.spaint(5, 0, 13, 7, 0, 15, WH); h.spaint(5, 0, 13, 6, 0, 14, DK)       # eyes, seen from the front ...
    h.spaint(7, 1, 13, 7, 2, 15, WH); h.spaint(7, 1, 13, 7, 2, 14, DK)       # ... and from the side
    w = r.wing = r.m.vox()
    w.box(5, 3, 3, 5, 6, 4, BL); w.box(6, 4, 2, 6, 7, 3, BL); w.box(7, 5, 1, 7, 7, 2, BL)
    r.j["Wing"] = (5, 4.5, 4)
    t = r.tail = r.m.vox()
    t.box(-2, 11, 2, 2, 12, 5, BL); t.box(-1, 13, 3, 1, 14, 8, BL)
    t.box(0, 14, 9, 0, 15, 10, DB); t.box(0, 15, 11, 0, 16, 12, DB); t.box(0, 15, 4, 0, 16, 6, DB)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 4, 10), Tail=(0.5, 11, 4))
    r.rig = "Swim"
    return r.model()


def orca():
    """Sheet: round dark navy body, white belly and chin; white square patch behind each eye, grey saddle on the
    back; light blue stepped wave stripe on each side; open smile with a pink tongue, black square eyes with a
    glint; top fin with a wide base that leans back (lower than on the sheet, so it makes no cross from the
    front); small gold crown with 3 points; wide paddle fin on each side; tail straight back, flat 2-part fin at
    body height. Rig: Swim."""
    NV, GR, WH, LB, GO, DK, PK = "#242B46", "#5B6286", "#EEEEF1", "#4CC2EC", "#FBC33C", "#131214", "#F58FA6"
    r = A.Rig("Animal_Ocean_Orca", voxel=0.24, odd=True)
    b, h = r.body, r.head
    s = r.m.vox()
    A.blob(s, -5, 0, 0, 5, 15, 10, lambda x, y, z: WH if z <= 4 and y <= 12 else NV, p=3.0)
    for x in range(-2, 3):
        A.front(s, x, 4, DK, sym=False)
    for x in (-1, 0, 1):
        A.front(s, x, 3, PK, sym=False)
    for z in (6, 7):
        for x in (2, 3):
            A.front(s, x, z, DK)
        for y in (3, 4, 5):
            A.side(s, y, z, WH)                                              # patch behind the eye
    for y in (3, 4, 5):
        A.side(s, y, 5, WH)
    A.front(s, 2, 7, WH)
    for y in range(6, 16):
        A.side(s, y, 5 + (y // 2) % 2, LB)                                   # wave stripe
    for y in range(11, 15):
        for x in range(0, 4):
            A.top(s, x, y, GR)                                               # saddle
    A.split(s, h, b, 5)
    h.box(-2, 3, 11, 2, 5, 11, GO)                                           # crown
    for x in (-2, 0, 2):
        h.set(x, 3, 12, GO); h.set(x, 5, 12, GO)
    h.set(0, 3, 13, GO)
    b.box(-1, 7, 11, 1, 12, 12, NV); b.box(-1, 9, 13, 1, 12, 13, NV)         # top fin: wide base, leans back
    b.box(0, 10, 14, 0, 13, 14, NV); b.box(0, 11, 15, 0, 13, 15, NV); b.box(0, 12, 16, 0, 13, 16, NV)
    w = r.wing = r.m.vox()
    w.box(6, 6, 2, 7, 10, 3, NV); w.box(8, 7, 1, 9, 11, 2, NV)
    r.j["Wing"] = (6, 8, 3)
    t = r.tail = r.m.vox()
    t.box(-2, 16, 3, 2, 17, 7, NV); t.box(-1, 18, 4, 1, 19, 6, NV)
    t.box(-4, 20, 5, 4, 21, 6, NV); t.carve(0, 21, 5, 0, 21, 6)              # flat flukes at body height
    r.j.update(Body=(0.5, 10, 0), Head=(0.5, 6, 5), Tail=(0.5, 16, 5))
    r.rig = "Swim"
    return r.model()


def angler():
    """Sheet: round dark indigo body; huge open mouth with a lighter blue rim, 4 square white teeth above and 3
    below: goofy, not scary; black eyes with a glint; dark rod from the forehead bends forward and holds a
    glowing yellow lantern cube in front of the face (part of Head); glowing cyan squares on each side and 3 down
    the back; small light indigo side fins and a top fin; tail fin in steps with cyan tips. Even grid. Rig: Swim."""
    IN, LI, YL, CY, WH, ROD, MO = "#2D326C", "#696CC5", "#FEE443", "#64F8F5", "#F9F5F5", "#20244F", "#15162E"
    r = A.Rig("Animal_Ocean_AbyssalAngler", voxel=0.24)
    b, h = r.body, r.head
    s = r.m.vox()
    A.blob(s, -8, 0, 0, 7, 14, 15, IN, p=3.2)
    up, low = (-6, -5, -3, -2, 1, 2, 4, 5), (-4, -3, -1, 0, 2, 3)
    for x in range(-7, 7):
        for z in range(2, 10):
            ys = [k[1] for k in s.c if k[0] == x and k[2] == z]
            if not ys:
                continue
            y = min(ys)
            if x in (-7, 6) or z in (2, 9):
                s.c[(x, y, z)] = LI                                          # rim
            elif (z in (7, 8) and x in up) or (z in (3, 4) and x in low):
                s.c[(x, y, z)] = WH                                          # teeth
            else:
                del s.c[(x, y, z)]; s.c[(x, y + 1, z)] = MO                  # the mouth is 1 block deep
    s.fix_diagonals()
    for x in (2, 3, 4):
        for z in (10, 11, 12):
            A.front(s, x, z, BK)
    A.front(s, 4, 12, WH)
    for y, z in ((6, 11), (9, 13), (11, 10), (12, 6), (9, 3)):
        A.side(s, y, z, CY)
    for z in (4, 5, 8, 9, 12, 13):
        A.back(s, 0, z, CY)
    A.split(s, h, b, 5)
    zt = A.topz(h, 0, 4)
    h.box(-1, 4, zt + 1, 0, 4, 20, ROD); h.box(-1, -3, 20, 0, 3, 20, ROD); h.box(-1, -3, 16, 0, -3, 19, ROD)
    h.box(-2, -4, 12, 1, -2, 15, YL)                                         # lantern
    b.box(-1, 7, 16, 0, 11, 16, LI); b.box(-1, 8, 17, 0, 11, 17, LI); b.box(-1, 9, 18, 0, 10, 18, LI)   # top fin
    w = r.wing = r.m.vox()
    w.box(8, 6, 4, 9, 10, 8, LI); w.box(10, 7, 5, 10, 9, 7, LI)
    r.j["Wing"] = (8, 8, 6)
    t = r.tail = r.m.vox()
    t.box(-1, 15, 6, 0, 15, 9, IN); t.box(-1, 16, 5, 0, 16, 10, LI)
    for z0 in (4, 7, 10):
        t.box(-1, 17, z0, 0, 17, z0 + 1, CY)
    r.j.update(Body=(0, 7.5, 0), Head=(0, 6, 8), Tail=(0, 15, 7.5))
    r.rig = "Swim"
    return r.model()


def kraken():
    """Sheet: tall square purple head that narrows to a point, 1 darker fin on each side near the top; gold band
    with 3 stepped shells on the front; glowing cyan square eyes under slanted dark brows, open cheeky smile with
    a pink tongue; 2 raised arms, one on each side, lilac square suckers; 6 arms on the ground: 2 in front, 1 on
    each side, 2 at the back, pale lilac tips. No tail.
    Parts: Body (base and the 2 side arms), Head, ArmL, ArmR (raised), LegFL, LegFR, LegBL, LegBR (ground arms)."""
    PU, DP, LIL, GO, GO2, CY, DK, PK = "#7C35BC", "#5B2596", "#C58CF3", "#FEAC13", "#FFCB52", "#65F9F6", "#231B3D", "#F58FA6"
    r = A.Rig("Animal_Ocean_Kraken", voxel=0.26, odd=True)
    b, h = r.body, r.head
    b.box(-4, 4, 0, 4, 12, 7, PU)
    b.sbox(5, 7, 0, 6, 9, 3, PU); b.sbox(7, 7, 0, 9, 9, 1, PU); b.spaint(9, 7, 0, 9, 9, 1, LIL)
    h.box(-4, 4, 8, 4, 12, 22, PU)
    h.box(-3, 5, 23, 3, 11, 25, PU); h.box(-2, 6, 26, 2, 10, 28, PU); h.box(-1, 7, 29, 1, 9, 30, PU)
    A.rbox(h, -5, 3, 15, 5, 13, 16, GO, top=False, bottom=False)             # band
    for cx in (-3, 0, 3):
        h.box(cx - 1, 3, 17, cx + 1, 3, 17, GO2); h.box(cx, 3, 18, cx, 3, 18, GO2)   # shells
    h.spaint(2, 4, 12, 3, 4, 13, CY)
    h.spaint(2, 4, 14, 3, 4, 14, DK); h.spaint(1, 4, 13, 1, 4, 13, DK)       # slanted brows
    h.paint(-2, 4, 10, 2, 4, 10, DK); h.paint(-1, 4, 9, 1, 4, 9, PK)
    h.sbox(5, 8, 19, 6, 9, 23, DP); h.sbox(7, 8, 21, 7, 9, 24, DP); h.spaint(5, 8, 20, 6, 8, 22, LIL)   # fins
    lf = r.legF = r.m.vox()
    lf.box(2, 2, 0, 4, 3, 3, PU); lf.box(2, 0, 0, 4, 1, 1, PU); lf.paint(2, 0, 0, 4, 0, 1, LIL)
    r.j["LegF"] = (3.5, 4, 3)
    lb = r.legB = r.m.vox()
    lb.box(2, 13, 0, 4, 14, 3, PU); lb.box(2, 15, 0, 4, 16, 1, PU); lb.paint(2, 16, 0, 4, 16, 1, LIL)
    r.j["LegB"] = (3.5, 13, 3)
    a = r.add("Arm", (5, 8.5, 6), "Body", pair=True)
    a.box(5, 7, 5, 7, 9, 7, PU); a.box(8, 7, 5, 10, 9, 12, PU); a.box(6, 7, 13, 10, 9, 14, PU)
    for z in (7, 9, 11):
        a.paint(9, 7, z, 9, 7, z, LIL); a.paint(10, 8, z, 10, 8, z, LIL)     # suckers
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 8.5, 8))
    return r.model()


def _fan(v, cols, y0, GO, PK, thick=2):
    """A fan fin that sweeps back as it goes out, so it shows from the side too. cols: (x, z0, z1)."""
    x_first, x_last = cols[0][0], cols[-1][0]
    mid = (min(c[1] for c in cols) + max(c[2] for c in cols)) // 2
    for x, z0, z1 in cols:
        y = y0 + (x - x_first + 1) // 2
        for z in range(z0, z1 + 1):
            c = GO if z in (z0, z1, mid) or x == x_last else PK
            v.box(x, y, z, x, y + thick - 1, z, c)


def sea_king():
    """Sheet: no legs. Flat turquoise coil on the ground with gold squares along the side; the body rises in an
    S, pale mint belly plates in front, gold square fins down the back; kind dragon head: square snout, black
    square eyes with a glint, pink tongue, gold whisker on each side; gold crown with points and pink gems; pink
    fan fins with gold ribs: 1 pair at the head like ears, 1 pair on the neck; the tail rises at the back and
    ends in a gold and pink fan. Parts: Body, Neck, Head, WingL, WingR (neck fans), Tail. Rig: Snake."""
    TQ, DT, GO, MI, PK, DK = "#05A4AD", "#04638A", "#FDC51C", "#CCF1DB", "#FC558B", "#1B1D2B"
    r = A.Rig("Animal_Ocean_SeaKing", voxel=0.26, odd=True)
    b, h = r.body, r.head
    rr = lambda x, y: x * x + (y + .5 - 10.5) ** 2

    def col(x, y, z):
        if abs(x) <= 1 and y < 10 and rr(x, y) > 16:
            return MI
        if z == 1 and rr(x, y) > 6.6 ** 2 and int(math.degrees(math.atan2(abs(x), -(y + .5 - 10.5))) // 15) % 2 == 1:
            return GO
        return DT if z == 0 else TQ
    b.fill_if(lambda x, y, z: rr(x, y) <= 8.3 ** 2 and (z == 0 or rr(x, y) > 3.5 ** 2), -8, 2, 0, 8, 18, 2, col)
    b.fix_diagonals()
    n = r.add("Neck", (0.5, 12.5, 1), "Body")
    for z0, z1, y0 in ((1, 7, 11), (8, 14, 9), (15, 22, 7)):
        n.box(-2, y0, z0, 2, y0 + 3, z1, TQ); n.paint(-1, y0, z0, 1, y0, z1, MI)
        for z in range(z0 + 1, z1 + 1, 2):
            n.box(0, y0 + 4, z, 0, y0 + 4, z, GO)                            # square fins down the back
    n.paint(-1, 9, 8, 1, 10, 8, MI); n.paint(-1, 7, 15, 1, 8, 15, MI)
    h.box(-3, 4, 23, 3, 10, 28, TQ)
    h.box(-2, 1, 23, 2, 3, 26, TQ); h.paint(-2, 1, 23, 2, 3, 23, MI)         # snout, pale jaw
    h.paint(-2, 1, 24, 2, 1, 24, DK); h.spaint(2, 2, 24, 2, 3, 24, DK); h.paint(-1, 1, 23, 1, 1, 23, PK)
    h.spaint(2, 4, 26, 3, 4, 27, DK); h.spaint(3, 5, 26, 3, 5, 27, DK); h.spaint(3, 4, 27, 3, 4, 27, A.WHITE)
    h.sbox(3, 2, 25, 4, 2, 25, GO); h.sbox(4, 2, 22, 4, 2, 24, GO)           # whiskers
    h.box(-2, 5, 29, 2, 9, 29, GO)                                           # crown
    for x in (-2, 0, 2):
        for y in (5, 7, 9):
            if x == 0 and y == 7:
                continue
            top = 31 if x == 0 else 30
            h.box(x, y, 30, x, y, top, GO); h.set(x, y, top + 1, PK)
    hf = r.m.vox(); _fan(hf, ((4, 25, 28), (5, 24, 29), (6, 24, 30), (7, 26, 30)), 7, GO, PK)
    for (x, y, z), c in hf.c.items():
        h.sset(x, y, z, c)                                                   # ear fans
    w = r.wing = r.m.vox()
    _fan(w, ((3, 13, 17), (4, 12, 18), (5, 11, 19), (6, 11, 20), (7, 12, 20), (8, 14, 19)), 10, GO, PK)
    r.j["Wing"] = (3, 11, 15)
    t = r.tail = r.m.vox()
    t.box(-1, 16, 3, 1, 18, 8, TQ)
    for z in range(9, 15):                                                   # tail fan, seen from the side
        for y in range(14, 21):
            if z in (9, 14) and y in (14, 20):
                continue
            t.box(-1, y, z, 1, y, z, GO if z in (9, 14) or y in (14, 17, 20) else PK)
    r.j.update(Body=(0.5, 10.5, 0), Head=(0.5, 8.5, 23), Tail=(0.5, 17, 3))
    return A.snake(r, n)


REGISTRY = {
    "Animal_Ocean_Clownfish": A.dust(clownfish, "#FC7213"),
    "Animal_Ocean_SeaTurtle": A.dust(sea_turtle, "#3DB384"),
    "Animal_Ocean_Octopus": A.dust(octopus, "#F54D8A"),
    "Animal_Ocean_HammerheadShark": A.dust(hammerhead, "#5385C5"),
    "Animal_Ocean_Orca": A.dust(orca, "#242B46"),
    "Animal_Ocean_AbyssalAngler": A.dust(angler, "#2D326C"),
    "Animal_Ocean_Kraken": A.dust(kraken, "#7C35BC"),
    "Animal_Ocean_SeaKing": A.dust(sea_king, "#05A4AD"),
}
