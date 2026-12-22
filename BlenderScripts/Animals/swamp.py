"""Biome 7 - Swamp animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Swamp_*_360.png + _spec.json.
Part names are the ones AnimalRigBuilder animates. Glowing cells are plain bright cells."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"


def salamander():
    """Sheet: long purple body, darker underneath, lime squares in a row on each side of the back; wide head
    with a happy smile, black eyes with a glint; 3 pink gill stalks on each side of the head; 4 short legs with
    pink toes; long flat tail with a tall stepped pink fin on top."""
    PU, P2, PK, LI, DK = "#7B54BC", "#6542A4", "#FE9CE2", "#C1ED63", "#221B2E"
    r = A.Rig("Animal_Swamp_BogSalamander", voxel=0.2, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 4, 5, 11, lambda z: PK if z == 0 else P2)
    r.legF.box(1, 4, 0, 3, 6, 0, PK); r.legB.box(1, 10, 0, 3, 12, 0, PK)     # 3 toes wide
    b.box(-3, 5, 4, 3, 14, 8, PU); b.paint(-3, 5, 4, 3, 14, 4, P2)
    for y in (6, 8, 10, 12, 14):
        b.spaint(3, y, 8, 3, y, 8, LI)
    b.paint(0, 6, 8, 0, 14, 8, PK)
    h.box(-4, 0, 4, 4, 5, 9, PU); h.paint(-4, 0, 4, 4, 5, 4, P2)
    h.spaint(2, 0, 7, 3, 0, 8, DK); h.spaint(3, 0, 8, 3, 0, 8, A.WHITE)
    h.paint(-1, 0, 5, 1, 0, 5, DK); h.spaint(2, 0, 6, 2, 0, 6, DK)           # smile
    for z in (5, 7, 9):
        h.sbox(5, 3, z, 7, 3, z, PK)                                         # gill stalks
    t = r.tail = r.m.vox()
    t.box(-1, 15, 5, 1, 20, 7, PU); t.paint(-1, 15, 5, 1, 20, 5, P2)
    for y, top in ((15, 9), (16, 10), (17, 11), (18, 12), (19, 12), (20, 11)):
        t.box(0, y, 8, 0, y, top, PK)                                        # stepped fin
    r.j.update(Body=(0.5, 9.5, 0), Head=(0.5, 5, 6), Tail=(0.5, 15, 6.5))
    return r.model()


def turtle():
    """Sheet: high domed brown shell in 6 steps, rows of tan square knobs 2 x 2; green moss patches on the shell
    with short drips; 2 tiny orange mushrooms with cream stems on the shell; big green head low at the front,
    stern brow, tan hooked beak, black eyes with a glint; 4 thick green legs, 3 cream claws each; thick green tail
    in steps. Even grid. Not mirrored: the moss and mushrooms."""
    GR, DG, BR, B2, TAN, OR, CRM = "#577624", "#3F5A19", "#744422", "#5E351A", "#DCA952", "#EE651C", "#F3E6C4"
    r = A.Rig("Animal_Swamp_SnappingTurtle", voxel=0.24)
    b, h = r.body, r.head
    A.legs4(r, 3, 3, 3, 4, 4, 11, lambda z: GR)
    r.legF.paint(3, 4, 0, 5, 4, 0, CRM); r.legB.paint(3, 11, 0, 5, 11, 0, CRM)
    b.box(-6, 3, 4, 5, 14, 4, TAN)
    for z0, z1, xm, y0, y1, col in ((5, 6, 7, 2, 15, B2), (7, 8, 6, 3, 14, BR), (9, 10, 5, 4, 13, BR),
                                    (11, 12, 4, 5, 12, BR), (13, 14, 3, 6, 11, BR), (15, 15, 2, 7, 10, BR)):
        b.box(-xm, y0, z0, xm - 1, y1, z1, col)
    for y in (4, 8, 12):
        b.sbox(6, y, 7, 6, y + 1, 8, TAN)                                    # knobs, bottom row
    for y in (5, 8, 11):
        b.sbox(5, y, 9, 5, y + 1, 10, TAN)
    for y in (6, 10):
        b.sbox(3, y, 13, 3, y + 1, 14, TAN)
    b.box(-1, 3, 9, 0, 3, 10, TAN); b.box(-1, 14, 9, 0, 14, 10, TAN); b.box(-1, 8, 16, 0, 9, 16, TAN)
    b.paint(1, 5, 11, 3, 7, 12, GR); b.paint(4, 5, 9, 4, 6, 10, GR); b.paint(4, 4, 9, 4, 4, 9, GR)   # moss
    b.paint(-7, 11, 5, -7, 14, 6, GR); b.paint(-6, 12, 7, -6, 13, 8, GR); b.paint(-4, 9, 12, -3, 11, 14, GR)
    b.set(2, 7, 15, CRM); b.set(2, 7, 16, OR); b.set(-3, 10, 15, CRM); b.set(-3, 10, 16, OR)   # mushrooms
    h.box(-3, -2, 4, 2, 3, 9, GR)
    h.paint(-3, -2, 9, 2, -2, 9, DG)                                         # stern brow
    h.spaint(1, -2, 7, 2, -2, 8, BK); h.spaint(2, -2, 8, 2, -2, 8, A.WHITE)
    h.box(-1, -3, 5, 0, -3, 7, TAN); h.box(-1, -4, 5, 0, -4, 6, TAN)         # hooked beak
    t = r.tail = r.m.vox()
    t.box(-1, 16, 5, 0, 17, 6, GR); t.box(-1, 18, 4, 0, 18, 5, GR); t.box(-1, 16, 7, 0, 16, 7, DG)
    r.j.update(Body=(0, 8.5, 0), Head=(0, 3, 6), Tail=(0, 16, 6))
    r.m.symmetric = None
    return r.model()


def alligator():
    """Sheet: long low green body, pale yellow belly; darker green ridge plates down the back and tail; long wide
    flat snout, open grin: small square white teeth, orange inside, 2 dark nostrils; 2 raised eyes on top of the
    head, black with a glint; light green water lily leaf 1 block thick on the back; 4 short legs with pale
    feet; tail that tapers straight back. Even grid."""
    GR, DG, YL, WH, OR, DK, LEAF = "#619B2C", "#2C5C20", "#E3DB7D", "#ECEBE9", "#F3A523", "#1E1925", "#9BD635"
    r = A.Rig("Animal_Swamp_Alligator", voxel=0.24)
    b, h = r.body, r.head
    A.legs4(r, 4, 2, 3, 4, 9, 14, lambda z: YL if z == 0 else GR)
    b.box(-4, 8, 3, 3, 17, 8, GR); b.paint(-4, 8, 3, 3, 17, 3, YL)
    b.paint(-2, 8, 8, 1, 17, 8, DG)
    for y in (9, 16):
        b.box(-1, y, 9, 0, y, 9, DG)                                         # ridge plates
    b.box(-1, 12, 9, 0, 14, 9, DG)
    b.box(-2, 11, 10, 1, 14, 10, LEAF); b.c.pop((0, 11, 10)); b.c.pop((-1, 11, 10))   # lily leaf with its notch
    h.box(-4, 0, 3, 3, 4, 7, GR); h.box(-4, 5, 3, 3, 8, 8, GR)
    h.paint(-4, 0, 3, 3, 8, 3, YL)
    for x in range(-4, 4):
        h.paint(x, 0, 5, x, 0, 5, WH if x in (3, 1, -2, -4) else OR)         # the grin: teeth, orange inside
    for y in range(1, 5):
        h.spaint(3, y, 5, 3, y, 5, WH if y % 2 == 0 else OR)
    h.spaint(1, 0, 7, 1, 0, 7, DK)                                           # nostrils
    h.sbox(1, 6, 9, 2, 7, 10, GR); h.spaint(1, 6, 9, 2, 6, 10, BK); h.spaint(2, 6, 10, 2, 6, 10, A.WHITE)   # eyes
    t = r.tail = r.m.vox()
    t.box(-3, 18, 3, 2, 20, 7, GR); t.box(-2, 21, 3, 1, 23, 6, GR); t.box(-1, 24, 3, 0, 25, 5, GR)
    t.paint(-3, 18, 3, 2, 25, 3, YL)
    t.box(-1, 19, 8, 0, 19, 8, DG); t.box(-1, 22, 7, 0, 22, 7, DG); t.box(-1, 24, 6, 0, 24, 6, DG)
    r.j.update(Body=(0, 12.5, 0), Head=(0, 8, 5), Tail=(0, 18, 5))
    return r.model()


def toad_king():
    """Sheet: very wide low olive body, darker green square warts on the back and sides; pale yellow chin band
    and belly, very wide closed mouth; 2 black cube eyes with a glint on top of the head; gold crown with 3
    points, a purple square gem in each; 2 short front legs, 2 big folded back legs flat at the sides. No tail."""
    OL, DG, YL, GO, PU = "#82A426", "#5D7D14", "#F3E18D", "#FDC134", "#A44EBC"
    r = A.Rig("Animal_Swamp_ToadKing", voxel=0.33, odd=True)
    b, h = r.body, r.head
    lf = r.legF = r.m.vox(); lf.box(2, 0, 0, 3, 1, 2, OL)
    r.j["LegF"] = (3, 1.5, 3)
    lb = r.legB = r.m.vox(); lb.box(6, 4, 0, 6, 9, 3, OL); lb.box(6, 2, 0, 6, 3, 1, OL)
    lb.paint(6, 6, 2, 6, 6, 2, DG); lb.paint(6, 8, 1, 6, 8, 1, DG)
    r.j["LegB"] = (6.5, 7, 3)
    b.box(-5, 2, 0, 5, 9, 3, OL); b.box(-4, 2, 4, 4, 8, 6, OL)
    b.paint(-2, 2, 0, 2, 2, 4, YL)                                           # belly
    for x, y, z in ((2, 9, 2), (4, 9, 1), (0, 8, 5), (3, 8, 4), (5, 5, 2), (2, 7, 6), (5, 8, 3)):
        b.spaint(x, y, z, x, y, z, DG)                                       # warts
    h.box(-5, 1, 5, 5, 6, 9, OL)
    h.paint(-5, 1, 5, 5, 1, 6, YL); h.spaint(5, 2, 5, 5, 3, 6, YL); h.paint(-5, 1, 7, 5, 1, 7, DG)   # chin, mouth
    h.spaint(2, 6, 7, 2, 6, 7, DG); h.paint(0, 6, 8, 0, 6, 8, DG)
    h.sbox(3, 1, 8, 5, 3, 10, BK); h.spaint(4, 1, 10, 4, 1, 10, A.WHITE)     # cube eyes
    h.box(-2, 2, 10, 2, 5, 11, GO)                                           # crown ...
    for x in (-2, 0, 2):
        h.box(x, 2, 12, x, 5, 12 + (x == 0), GO); h.paint(x, 2, 11, x, 2, 11, PU)   # ... 3 points and gems
    r.j.update(Body=(0.5, 5.5, 0), Head=(0.5, 5, 6))
    return r.model()


def basilisk():
    """Sheet: purple body, pale lilac belly plates; lime green sail in steps, tall behind the head, lower toward
    the tail; crest of gold points on the head; glowing lime square eyes, long square snout with a wide smile;
    lime squares on all 4 legs, dark feet; tail that goes back, up, then hooks forward, lime square tip."""
    PU, P2, LI, LIL, GO, DK = "#8A35CC", "#5E2293", "#ABEC25", "#E2BBF9", "#FAC325", "#241A32"
    r = A.Rig("Animal_Swamp_VenomBasilisk", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 7, 8, 17, lambda z: DK if z < 2 else PU)
    for leg, y in ((r.legF, 8), (r.legB, 17)):
        leg.paint(4, y, 3, 4, y, 3, LI); leg.paint(4, y + 2, 4, 4, y + 2, 4, LI); leg.paint(4, y + 1, 6, 4, y + 1, 6, LI)
    b.box(-4, 7, 7, 4, 20, 12, PU)
    b.paint(-3, 7, 7, 3, 20, 7, LIL); b.spaint(4, 11, 7, 4, 16, 7, LIL); b.paint(-2, 7, 7, 2, 7, 10, LIL)
    for y0, top in ((9, 21), (11, 20), (13, 18), (15, 17), (17, 15), (19, 14)):
        b.box(-1, y0, 13, 1, y0 + 1, top, LI)                                # the sail
    h.box(-2, 5, 11, 2, 8, 16, PU); h.paint(-1, 5, 11, 1, 5, 14, LIL)        # neck
    h.box(-3, 2, 15, 3, 8, 20, PU)
    h.box(-2, -3, 15, 2, 1, 18, PU); h.paint(-2, -3, 15, 2, 1, 15, LIL)      # snout, pale chin
    h.paint(-2, -3, 16, 2, -3, 16, DK); h.spaint(2, -2, 16, 2, 0, 16, DK)    # wide smile
    h.spaint(3, 2, 18, 3, 3, 19, LI)                                         # eyes
    h.box(0, 4, 21, 0, 6, 23, GO); h.sbox(2, 4, 21, 2, 6, 22, GO)            # crest
    t = r.tail = r.m.vox()
    t.box(-1, 21, 8, 1, 25, 10, PU); t.box(-1, 24, 11, 1, 25, 16, PU); t.box(-1, 23, 15, 1, 23, 16, PU)
    t.box(-1, 21, 14, 1, 22, 16, LI)
    r.j.update(Body=(0.5, 13.5, 0), Head=(0.5, 8, 12), Tail=(0.5, 21, 9.5))
    return r.model()


def plague_serpent():
    """Sheet: no legs. Flat dark green coil on the ground; the neck rises in an S, cream belly plates; wide cobra
    hood in green and magenta with one glowing lime square on each side; square head with a closed smile, glowing
    lime eyes, 2 short cream horns; small lime mushrooms on the coil; the tail rises at the back and ends in 3
    stacked lime bulbs. Parts: Body (coil), Neck (with the hood), Head, Tail."""
    GR, DG, LI, MA, CR, DK = "#547D23", "#304C1F", "#D1F835", "#B450B4", "#EBDDA5", "#252624"
    r = A.Rig("Animal_Swamp_PlagueSerpent", voxel=0.27, odd=True)
    b, h = r.body, r.head
    rr = lambda x, y: x * x + (y + .5 - 9) ** 2

    def col(x, y, z):
        if abs(x) <= 1 and y < 9 and rr(x, y) > 16:
            return CR
        return DG if z == 0 else GR
    b.fill_if(lambda x, y, z: rr(x, y) <= 8.4 ** 2 and (z == 0 or rr(x, y) > 3.5 ** 2), -9, 0, 0, 9, 18, 2, col)
    b.fix_diagonals()
    for x, y in ((5, 5), (7, 10), (4, 15)):
        b.sset(x, y, 3, "#EEF9B0"); b.sset(x, y, 4, LI)                      # mushrooms
    n = r.add("Neck", (0.5, 10.5, 1), "Body")
    for z0, z1, y0 in ((1, 6, 9), (7, 12, 7), (13, 19, 5)):
        n.box(-2, y0, z0, 2, y0 + 3, z1, GR); n.paint(-1, y0, z0, 1, y0, z1, CR)
    n.paint(-1, 7, 7, 1, 8, 7, CR); n.paint(-1, 5, 13, 1, 6, 13, CR)
    hw = {13: 3, 14: 5, 15: 6, 16: 7, 17: 8, 18: 9, 19: 9, 20: 9, 21: 9, 22: 8, 23: 7, 24: 6, 25: 4}
    for z, w in hw.items():                                                  # the hood
        for x in range(-w, w + 1):
            rim = abs(x) >= w - 1 or abs(x) > hw.get(z + 1, 0) - 1 or abs(x) > hw.get(z - 1, 0) - 1
            n.box(x, 8, z, x, 9, z, DG if abs(x) <= 2 else GR if rim else MA)
    n.spaint(5, 8, 19, 6, 9, 20, LI)
    h.box(-3, 2, 20, 3, 7, 25, GR)
    h.box(-2, -1, 20, 2, 1, 23, GR); h.paint(-2, -1, 20, 2, 1, 20, CR)       # snout, pale jaw
    h.paint(-2, -1, 21, 2, -1, 21, DK); h.spaint(2, 0, 21, 2, 1, 21, DK)     # closed smile
    h.spaint(3, 2, 23, 3, 3, 24, LI); h.spaint(2, 2, 24, 2, 2, 24, LI)       # eyes
    h.sbox(2, 4, 26, 2, 5, 27, CR)                                           # horns
    t = r.tail = r.m.vox()
    t.box(0, 16, 3, 0, 17, 7, GR); t.box(-1, 16, 8, 1, 17, 9, LI); t.box(0, 16, 10, 0, 17, 11, LI)
    t.box(0, 16, 12, 0, 16, 12, LI)
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 6.5, 20), Tail=(0.5, 16.5, 3))
    return A.snake(r, n)


def slime():
    """Sheet: no legs. Big stepped jelly dome, bright green, square drips along the lower edge; black eyes with
    a glint, wide open smile with a pink tongue; 2 short square arm stubs at the sides; pale green shine patch on
    the upper left; a few darker green blotches (plain squares here); sprout with a stem and 2 leaves on top.
    As deep as it is wide. Parts: Body, Head (the sprout), ArmL, ArmR. Rig: Slide. Not mirrored: the shine."""
    GR, DG, PA, DD, WH, PK = "#7BDC1E", "#449B0B", "#CDFA6C", "#1C5409", "#F3F3F2", "#F68D9F"
    r = A.Rig("Animal_Swamp_SlimeBehemoth", voxel=0.33, odd=True)
    b, h = r.body, r.head

    def inside(x, y, z):
        dy = y + .5 - 8
        if z < 2 and (((x + 8) // 2) % 2 == 1 or (y // 2) % 2 == 1):
            return False                                                     # gaps between the drips
        rad = 7.6 if z <= 5 else 7.6 * math.sqrt(max(0.0, 1 - ((z + .5 - 5) / 8.6) ** 2))
        return x * x + dy * dy <= rad * rad
    b.fill_if(inside, -8, 0, 0, 8, 16, 14, GR)
    b.fix_diagonals()

    def front(x, z, col):
        ys = [k[1] for k in b.c if k[0] == x and k[2] == z]
        if ys:
            b.c[(x, min(ys), z)] = col

    def back(x, z, col):
        ys = [k[1] for k in b.c if k[0] == x and k[2] == z]
        if ys:
            b.c[(x, max(ys), z)] = col
    for sx in (1, -1):
        for x in (2, 3, 4):
            for z in (7, 8, 9):
                front(sx * x, z, DD)                                         # eyes
        front(sx * 4, 9, WH)
        for x in (5, 6):
            for z in (3, 4):
                front(sx * x, z, DG); back(sx * (x - 2), z + 3, DG)          # blotches
    for x in range(-3, 4):
        front(x, 5, DD)
    for x in range(-2, 3):
        front(x, 4, DD)
    for x in (-1, 0, 1):
        front(x, 4, PK); front(x, 3, PK)                                     # tongue
    for x, z in ((-5, 11), (-4, 11), (-4, 12), (-3, 12)):
        front(x, z, PA)                                                      # shine
    a = r.add("Arm", (8, 8, 6), "Body", pair=True)
    a.box(7, 7, 5, 9, 9, 7, GR)
    h.box(0, 7, 13, 0, 8, 17, DG)                                            # sprout: stem ...
    h.sbox(1, 7, 17, 2, 8, 17, DG); h.sbox(2, 7, 18, 3, 8, 18, DG)           # ... and 2 leaves
    r.j.update(Body=(0.5, 8, 0), Head=(0.5, 8, 14))
    r.rig = "Slide"
    r.m.symmetric = None
    return r.model()


def hydra():
    """Sheet: strong teal-green body, lighter green shoulder blocks, pale yellow belly; 3 long necks in a fan,
    the middle one a little taller, each with pale belly plates; 3 heads alike: square snout, small smile, yellow
    square eyes, orange fins on the outer sides; orange square plates down the back of each neck and along the
    back and tail; 4 thick legs with dark green feet; thick tail with orange plates.
    Parts: Body, Head (all 3 necks and heads in one part), 4 legs, Tail."""
    TE, DT, YL, OR, LG, DK, YE = "#329460", "#155437", "#D6E27D", "#FA991B", "#75F15B", "#142223", "#F6D92B"
    r = A.Rig("Animal_Swamp_SwampHydra", voxel=0.29, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 7, 8, 15, lambda z: DT if z < 2 else TE)
    b.box(-4, 7, 7, 4, 18, 12, TE)
    b.paint(-3, 7, 7, 3, 18, 7, YL); b.paint(-3, 7, 7, 3, 7, 10, YL); b.spaint(4, 11, 7, 4, 14, 7, YL)
    b.sbox(5, 7, 8, 5, 11, 12, LG); b.spaint(4, 7, 12, 4, 11, 12, LG)        # shoulder blocks
    for y in (12, 14, 16, 18):
        b.box(0, y, 13, 0, y, 13, OR)
    h.box(-1, 5, 11, 1, 7, 20, TE); h.paint(0, 5, 11, 0, 5, 20, YL)          # middle neck
    for z in (13, 15, 17, 19):
        h.box(0, 8, z, 0, 8, z, OR)
    for z0, x0 in ((11, 2), (13, 3), (15, 4), (17, 5)):                      # side necks lean outward
        h.sbox(x0, 6, z0, x0 + 2, 8, z0 + 1, TE); h.spaint(x0 + 1, 6, z0, x0 + 1, 6, z0 + 1, YL)
        h.sbox(x0 + 1, 9, z0 + 1, x0 + 1, 9, z0 + 1, OR)
    h.sbox(4, 4, 19, 8, 8, 22, TE); h.sbox(5, 1, 19, 7, 3, 21, TE)           # side heads
    h.spaint(5, 1, 20, 7, 1, 20, DK); h.spaint(5, 1, 19, 7, 3, 19, YL)
    h.spaint(4, 4, 21, 4, 4, 22, YE); h.spaint(8, 4, 21, 8, 4, 22, YE)
    h.sbox(9, 6, 20, 9, 7, 22, OR)                                           # fins
    h.box(-2, 3, 21, 2, 7, 24, TE); h.box(-1, 0, 21, 1, 2, 23, TE)           # middle head
    h.paint(-1, 0, 22, 1, 0, 22, DK); h.paint(-1, 0, 21, 1, 2, 21, YL)
    h.spaint(2, 3, 23, 2, 3, 24, YE)
    h.box(0, 6, 25, 0, 7, 25, OR)
    t = r.tail = r.m.vox()
    t.box(-2, 19, 7, 2, 21, 10, TE); t.box(-1, 22, 7, 1, 24, 9, TE); t.paint(-2, 19, 7, 2, 24, 7, YL)
    t.box(0, 20, 11, 0, 20, 11, OR); t.box(0, 23, 10, 0, 23, 10, OR)
    r.j.update(Body=(0.5, 12.5, 0), Head=(0.5, 7, 12), Tail=(0.5, 19, 9))
    return r.model()


REGISTRY = {
    "Animal_Swamp_BogSalamander": A.dust(salamander, "#7B54BC"),
    "Animal_Swamp_SnappingTurtle": A.dust(turtle, "#744422"),
    "Animal_Swamp_Alligator": A.dust(alligator, "#619B2C"),
    "Animal_Swamp_ToadKing": A.dust(toad_king, "#82A426"),
    "Animal_Swamp_VenomBasilisk": A.dust(basilisk, "#8A35CC"),
    "Animal_Swamp_PlagueSerpent": A.dust(plague_serpent, "#547D23"),
    "Animal_Swamp_SlimeBehemoth": A.dust(slime, "#7BDC1E"),
    "Animal_Swamp_SwampHydra": A.dust(hydra, "#329460"),
}
