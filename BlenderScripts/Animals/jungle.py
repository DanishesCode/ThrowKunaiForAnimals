"""Biome 4 - Jungle animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Jungle_*_360.png + _spec.json.
Glowing eyes are plain bright cells (no separate Glow part). Collars, bands and wraps are painted flush."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"


def monkey():
    """Sheet: stands upright on 2 legs, long arms that hang to the knees; large round brown head with a tan
    heart-shaped face, wide grin with one row of white teeth, small dark nose; black square eyes with a glint;
    big round ears that stick out sideways, tan inside; tan belly panel, tan hands and feet; crown of 3 green
    leaf tufts on a yellow band; tail from the lower back that curls up in a square spiral."""
    BR, TAN, YE, GR, DK, WH = "#84421D", "#FABD76", "#FDCB05", "#4B9D0C", "#241E28", "#F6F6F4"
    r = A.Rig("Animal_Jungle_Monkey", voxel=0.27, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(1, 2, 1, 2, 3, 3, BR); lg.box(1, 0, 0, 2, 3, 0, TAN)
    r.j["LegF"] = (2, 3, 4)
    b.box(-2, 1, 4, 2, 4, 7, BR); b.paint(-1, 1, 4, 1, 1, 6, TAN)
    a = r.add("Arm", (3.5, 3, 7.5), "Body", pair=True)
    a.box(3, 2, 2, 3, 3, 7, BR); a.paint(3, 2, 2, 3, 3, 3, TAN)
    A.rbox(h, -3, 0, 8, 3, 5, 14, BR)
    h.paint(-2, 0, 9, 2, 0, 12, TAN); h.paint(0, 0, 12, 0, 0, 12, BR)        # heart-shaped face
    h.spaint(1, 0, 11, 2, 0, 12, BK); h.spaint(2, 0, 12, 2, 0, 12, WH)       # eyes
    h.paint(0, 0, 10, 0, 0, 10, "#5A2A12")                                   # nose
    h.paint(-1, 0, 9, 1, 0, 9, WH)                                           # grin: one row of teeth
    h.sbox(4, 2, 10, 5, 3, 12, BR); h.spaint(4, 2, 11, 5, 2, 11, TAN)        # ears
    h.box(-2, 1, 15, 2, 4, 15, YE)                                           # crown band ...
    h.box(0, 2, 16, 0, 3, 18, GR)                                            # ... and 3 leaf tufts
    h.sbox(2, 2, 16, 2, 3, 17, GR); h.sbox(3, 2, 17, 3, 3, 17, GR)
    t = r.tail = r.m.vox()                                                   # square spiral
    t.box(0, 5, 5, 0, 8, 5, BR); t.box(0, 8, 6, 0, 8, 9, BR); t.box(0, 6, 9, 0, 7, 9, BR); t.box(0, 6, 7, 0, 6, 8, BR)
    r.j.update(Body=(0.5, 2.5, 0), Head=(0.5, 2.5, 8), Tail=(0.5, 5, 5.5))
    return r.model()


def gorilla():
    """Sheet: leans on its knuckles: huge shoulders and arms, short back legs; charcoal body with a silver stepped
    patch across the back and a paler chest plate; small head with a tall stepped crest, heavy brow, grey face
    with a wide flat nose; small black eyes with a glint, small square ears; red cloth wraps with gold edges on
    both wrists; big grey fists on the ground, grey feet. Parts: Body, Head, ArmL, ArmR, LegL, LegR."""
    CH, DK, SI, GY, RED, GO = "#36364B", "#1D1E2D", "#7B809C", "#555A76", "#C52D26", "#FDCD3A"
    SIL = "#C9CBDA"
    r = A.Rig("Animal_Jungle_Gorilla", voxel=0.29, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(2, 8, 1, 4, 10, 4, CH); lg.box(2, 7, 0, 4, 10, 0, GY)
    r.j["LegF"] = (3.5, 9.5, 5)
    b.box(-4, 2, 8, 4, 7, 15, CH)                                            # shoulders
    b.box(-4, 5, 5, 4, 11, 11, CH); b.box(-4, 8, 12, 4, 9, 13, CH)           # hips, and the step between
    b.paint(-3, 4, 15, 3, 7, 15, SIL); b.paint(-3, 7, 14, 3, 7, 15, SIL)     # silver patch down the back
    b.paint(-3, 8, 13, 3, 9, 13, SIL); b.paint(-2, 9, 12, 2, 9, 13, SIL)
    b.paint(-2, 10, 11, 2, 11, 11, SIL); b.paint(-1, 11, 9, 1, 11, 11, SIL)
    b.paint(-3, 2, 10, 3, 2, 13, GY); b.paint(-1, 2, 8, 1, 2, 9, GY)         # chest plate
    b.paint(0, 2, 10, 0, 2, 13, CH)
    a = r.add("Arm", (6.5, 3, 13), "Body", pair=True)
    a.box(5, 1, 2, 7, 4, 14, CH); a.box(5, 0, 0, 7, 4, 1, SI)                # arm and fist
    a.paint(5, 1, 3, 7, 4, 6, RED); a.paint(5, 1, 3, 7, 4, 3, GO); a.paint(5, 1, 6, 7, 4, 6, GO)   # wrist wrap
    h.box(-2, -1, 11, 2, 3, 16, CH)
    h.paint(-2, -1, 11, 2, -1, 14, GY)                                       # grey face
    h.box(-2, -2, 15, 2, -2, 15, DK); h.paint(-2, -1, 15, 2, -1, 16, DK)     # heavy brow
    h.spaint(1, -1, 13, 2, -1, 14, BK); h.spaint(2, -1, 14, 2, -1, 14, A.WHITE)
    h.box(-1, -2, 11, 1, -2, 12, SI); h.spaint(1, -2, 12, 1, -2, 12, DK)     # wide flat nose
    h.sbox(3, 1, 13, 3, 1, 14, GY)                                           # ears
    h.box(-1, 0, 17, 1, 3, 18, DK); h.box(0, 1, 19, 0, 3, 19, DK)            # stepped crest
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 2, 12))
    return r.model()


def toucan():
    """Sheet: stands upright: black body, white bib from the chin to the middle of the chest; huge beak 4 wide:
    orange at the face, yellow in the middle, red tip; sky-blue square ring round each eye, black eyes with a
    glint; 2 folded black wings with blue tips, flat on the sides; 2 short blue legs, feet with toes in front;
    short square tail, black on top and red underneath. Even grid."""
    K, WH, OR, YE, RED, BLU = "#23222D", "#EBEBED", "#F4760D", "#FBC51B", "#DC2F1E", "#34B6F4"
    r = A.Rig("Animal_Jungle_Toucan", voxel=0.27, biped=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(1, 5, 1, 1, 6, 2, BLU); lg.box(1, 3, 0, 2, 6, 0, BLU)
    r.j["LegF"] = (1.5, 6, 3)
    A.rbox(b, -3, 3, 3, 2, 7, 10, K)
    b.paint(-2, 3, 6, 1, 3, 9, WH); b.paint(-1, 3, 4, 0, 3, 5, WH)           # bib
    h.box(-4, 2, 11, 3, 6, 16, K)
    h.spaint(2, 2, 12, 3, 2, 15, BLU); h.spaint(3, 3, 12, 3, 3, 15, BLU)     # blue ring ...
    h.spaint(2, 2, 13, 3, 2, 14, BK); h.spaint(3, 2, 14, 3, 2, 14, A.WHITE)  # ... round the eye
    h.box(-2, 0, 11, 1, 1, 14, OR); h.box(-2, -2, 11, 1, -1, 14, YE); h.box(-2, -4, 11, 1, -3, 13, RED)   # beak
    h.paint(-2, 0, 14, 1, 1, 14, YE)
    w = r.wing = r.m.vox()
    w.box(3, 4, 4, 3, 6, 9, K); w.paint(3, 4, 4, 3, 6, 5, BLU)
    r.j["Wing"] = (3, 5, 9.5)
    t = r.tail = r.m.vox()
    t.box(-2, 8, 4, 1, 9, 5, K); t.box(-2, 8, 3, 1, 9, 3, RED)
    r.j.update(Body=(0, 5.5, 0), Head=(0, 4.5, 11), Tail=(0, 8, 5))
    r.rig = "Fly"
    return r.model()


def treefrog():
    """Sheet: sits low: wide green body leaning up, big folded back legs in a darker green; pale yellow chin and
    belly, blue stripes down the flanks; very wide flat head, open smiling mouth, dark inside with a short
    orange-red tongue; 2 huge red-orange cube eyes on top of the head, black square pupils with a glint; 2 thin
    straight front legs; orange-red feet with 3 toe blocks each. No tail."""
    GR, DG, YL, OR, BLU, DK = "#5CCD11", "#3D9F0B", "#F6E684", "#F2540C", "#1364CC", "#1A1A1C"
    r = A.Rig("Animal_Jungle_TreeFrog", voxel=0.21, odd=True)
    b, h = r.body, r.head
    lf = r.legF = r.m.vox()
    lf.box(2, 1, 1, 2, 2, 5, GR); lf.box(1, 0, 0, 3, 2, 0, OR)
    r.j["LegF"] = (2.5, 2, 6)
    lb = r.legB = r.m.vox()
    lb.box(4, 5, 1, 6, 10, 5, DG); lb.box(4, 6, 6, 6, 9, 6, DG)
    lb.box(4, 3, 0, 6, 4, 0, OR); lb.box(4, 5, 0, 6, 10, 0, DG)
    r.j["LegB"] = (5, 8, 4)
    b.box(-3, 4, 1, 3, 10, 5, GR); b.box(-3, 2, 2, 3, 7, 8, GR); b.box(-3, 8, 6, 3, 9, 6, GR)
    b.paint(-2, 2, 2, 2, 2, 8, YL); b.paint(-2, 2, 2, 2, 3, 2, YL)           # belly
    b.spaint(3, 3, 3, 3, 4, 8, BLU)                                          # flank stripes ...
    b.spaint(2, 5, 8, 2, 7, 8, BLU); b.spaint(2, 7, 7, 2, 7, 7, BLU)         # ... and down the back
    b.spaint(2, 8, 6, 2, 9, 6, BLU); b.spaint(2, 10, 2, 2, 10, 5, BLU)
    h.box(-5, -1, 9, 5, 6, 12, GR)
    h.paint(-5, -1, 9, 5, 1, 9, YL)                                          # chin
    h.paint(-3, -1, 10, 3, -1, 10, DK); h.spaint(4, -1, 11, 4, -1, 11, DK)   # open smiling mouth
    h.paint(-1, -1, 10, 1, -1, 10, "#F0703A")                                # tongue
    h.sbox(2, 0, 13, 4, 2, 15, OR)                                           # eye cubes
    h.spaint(2, 0, 13, 3, 0, 14, DK); h.spaint(3, 0, 14, 3, 0, 14, A.WHITE)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 5, 9))
    return r.model()


def panther():
    """Sheet: long low midnight-purple body with lighter purple square spots; square head with short ears, black
    nose, 2 white whisker blocks on each side, 2 small white fangs; glowing mint green square eyes; gold collar
    with a square mint gem in front; gold band round each ankle, lighter purple paws; tail rises up behind and
    steps forward at the end."""
    DP, LP, MI, GO, WH = "#2F2344", "#5D4D84", "#55F1BA", "#FDCC1E", "#F5F5F5"
    r = A.Rig("Animal_Jungle_Panther", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 3, 6, 3, 13, lambda z: LP if z < 2 else GO if z == 2 else DP)
    b.box(-3, 3, 6, 3, 15, 10, DP)
    b.paint(-2, 3, 6, 2, 15, 6, LP); b.spaint(3, 6, 6, 3, 12, 6, LP)         # paler belly
    for y, z in ((7, 8), (9, 9), (11, 8), (13, 9), (14, 7), (6, 9)):
        b.spaint(3, y, z, 3, y, z, LP)                                       # spots
    for x, y in ((1, 8), (2, 11), (1, 14)):
        b.spaint(x, y, 10, x, y, 10, LP)
    b.paint(-3, 3, 10, 3, 5, 10, GO); b.paint(-1, 3, 9, 1, 3, 9, GO); b.paint(0, 3, 9, 0, 3, 9, MI)   # collar, gem
    h.box(-3, 1, 11, 3, 5, 16, DP)
    h.box(-2, 0, 11, 2, 0, 13, DP); h.paint(0, 0, 13, 0, 0, 13, BK)          # muzzle and nose
    h.sbox(3, 0, 11, 4, 0, 11, WH); h.sbox(3, 0, 13, 4, 0, 13, WH)           # whiskers
    h.sset(1, 0, 10, WH)                                                     # fangs
    h.spaint(2, 1, 14, 3, 1, 15, MI)                                         # eyes
    h.sbox(2, 3, 17, 3, 4, 18, DP); h.spaint(2, 3, 17, 2, 3, 17, LP)         # ears
    t = r.tail = r.m.vox()
    t.box(0, 16, 8, 0, 16, 9, DP); t.box(0, 17, 8, 0, 18, 15, DP); t.box(0, 15, 14, 0, 16, 15, DP)
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 4, 12), Tail=(0.5, 16, 9))
    return r.model()


def emerald_tiger():
    """Sheet: emerald green body with dark green stepped stripes 2 wide, the same on both sides, banded legs;
    white chest, cheeks and muzzle, dark nose, 2 white fangs 2 long; glowing yellow square eyes; round dark ears,
    white inside; gold band round the forehead with a square green gem; 3 pale mint crystal spikes in a row on
    the shoulders, tallest at the front; 4 thick legs with pale paws; tail straight back in green and dark bands
    with a white tip."""
    GR, DG, DD, WH, YE, MI, GO = "#04B46B", "#037445", "#02452D", "#E6F8E4", "#F2D525", "#94FCBC", "#F2B70C"
    r = A.Rig("Animal_Jungle_EmeraldTiger", voxel=0.27, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 3, 3, 6, 4, 13, lambda z: WH if z < 2 else DG if z in (3, 5) else GR)
    b.box(-3, 4, 6, 3, 15, 11, GR)
    b.paint(-2, 4, 6, 2, 15, 6, WH); b.spaint(3, 7, 6, 3, 12, 6, WH); b.paint(-2, 4, 6, 2, 4, 9, WH)
    for y0 in (7, 10, 13):                                                   # stepped stripes
        b.paint(-3, y0, 11, 3, y0 + 1, 11, DG); b.spaint(3, y0, 10, 3, y0 + 1, 10, DG)
        b.spaint(3, y0 + 1, 8, 3, y0 + 2, 9, DG)
    for y, top in ((7, 15), (10, 14), (13, 13)):                             # crystal spikes
        b.box(-1, y, 12, 1, y + 1, 12, MI); b.box(0, y, 13, 0, y + 1, top - 1, MI); b.set(0, y, top, MI)
    h.box(-4, 0, 10, 4, 5, 16, GR)
    h.paint(-4, 0, 10, 4, 0, 11, WH); h.spaint(4, 1, 10, 4, 2, 11, WH)       # cheeks
    h.box(-2, -1, 10, 2, -1, 12, WH); h.paint(-1, -1, 12, 1, -1, 12, DD)     # muzzle, nose
    h.sbox(2, -1, 8, 2, -1, 9, WH)                                           # fangs
    h.spaint(1, 0, 13, 4, 0, 14, DD); h.spaint(2, 0, 13, 3, 0, 14, YE)       # eyes in a dark mask
    h.paint(0, 1, 16, 0, 4, 16, DG); h.spaint(2, 2, 16, 3, 4, 16, DG)        # head stripes
    h.paint(-4, 0, 16, 4, 0, 16, GO); h.spaint(4, 0, 16, 4, 5, 16, GO); h.paint(-4, 5, 16, 4, 5, 16, GO)   # gold band
    h.paint(-1, 0, 15, 1, 0, 16, GO); h.paint(0, 0, 15, 0, 0, 15, GR)        # gem plate
    h.sbox(2, 2, 17, 4, 3, 18, DG); h.spaint(3, 2, 17, 3, 2, 17, WH)         # ears
    t = r.tail = r.m.vox()
    for y in range(16, 21):
        t.box(0, y, 9, 0, y, 10, WH if y >= 20 else DG if y % 2 else GR)
    r.j.update(Body=(0.5, 9.5, 0), Head=(0.5, 5, 11), Tail=(0.5, 16, 10))
    return r.model()


def _snake(r, neck, head_joint):
    """Common end of the two snakes: the head plugs into the neck, Head hangs on Neck, rig Snake."""
    A.plug(r.head, neck)
    r.rig = "Snake"
    m = r.model()
    m.meta["parents"]["Head"] = "Neck"
    return m


def jade_anaconda():
    """Sheet: no legs. 2 stacked rings of body lie flat on the ground, the lower one wider; the neck rises
    straight up from the front of the coil, 4 wide; wedge-shaped head that sticks out, widest at the back, with a
    small gold crest; glowing red square eyes with a paler glint; short forked red tongue; dark green patches
    along the coil (plain squares here, not plus shapes) and a dark stripe up the back of the neck; gold bands: 3
    on the neck and one every 5 to 6 blocks on the coil; pale mint belly on the front of the neck and coil; the
    tail tip sticks up at the back of the coil with a gold band. Parts: Body (coils), Neck, Head, Tail."""
    JA, DJ, MI, GO, DD, RED = "#44CB8C", "#178A59", "#C2F4C5", "#FCC414", "#0A533C", "#FA443D"
    r = A.Rig("Animal_Jungle_JadeAnaconda", voxel=0.22)
    b, h = r.body, r.head

    def ring(R, z0, bands, patches):
        def col(x, y, z):
            dx, dy = x + .5, y + .5 - 7
            th, rad = math.degrees(math.atan2(abs(dx), -dy)), math.hypot(dx, dy)
            if abs(dx) < 2 and dy < 0:
                return MI
            if any(abs(th - a) <= 6 for a in bands):
                return GO
            if rad > R - 1.7 and z in (z0 + 1, z0 + 2) and any(abs(th - a) <= 9 for a in patches):
                return DD
            return JA
        b.fill_if(lambda x, y, z: (x + .5) ** 2 + (y + .5 - 7) ** 2 <= R * R, -8, -1, z0, 7, 15, z0 + 3, col)
    ring(7.0, 0, (38, 90, 142), (64, 116, 168))
    ring(5.6, 4, (62, 122), (36, 92, 150))
    b.carve(-2, 7, 6, 1, 10, 7); b.paint(-2, 7, 5, 1, 10, 5, DJ)             # the middle of the upper ring
    b.fix_diagonals()
    n = r.add("Neck", (0, 4, 8), "Body")
    n.box(-2, 2, 8, 1, 5, 17, JA)
    n.paint(-2, 2, 8, 1, 2, 17, MI); n.paint(-1, 5, 8, 0, 5, 17, DD)         # belly, stripe up the back
    for z in (9, 12, 15):
        n.paint(-2, 2, z, 1, 5, z, GO)
    h.box(-4, 2, 18, 3, 6, 21, JA)
    h.box(-2, -3, 18, 1, 1, 20, JA); h.paint(-2, -3, 18, 1, 1, 18, MI)       # snout, pale jaw
    h.spaint(1, -3, 20, 1, -3, 20, DD)                                       # nostrils
    h.spaint(1, 2, 21, 3, 2, 21, DD)                                         # brow
    h.spaint(2, 2, 19, 3, 2, 20, RED); h.spaint(3, 2, 20, 3, 2, 20, "#FFB0A6")   # eyes
    h.paint(-1, 2, 21, 0, 6, 21, DD); h.paint(-1, -3, 20, 0, 1, 20, DJ)      # dark stripe over the head
    h.spaint(3, 5, 19, 3, 6, 20, GO)                                         # gold cheek plates
    h.box(-1, 4, 22, 0, 5, 22, GO)                                           # crest
    h.box(-1, -4, 18, 0, -4, 18, RED); h.box(-2, -4, 17, 1, -4, 17, RED); h.sset(1, -4, 16, RED)   # forked tongue
    t = r.tail = r.m.vox()
    t.box(-1, 11, 8, 0, 12, 12, JA); t.paint(-1, 11, 10, 0, 12, 10, GO); t.box(-1, 12, 13, 0, 12, 13, JA)
    r.j.update(Body=(0, 7, 0), Head=(0, 4, 18), Tail=(0, 12, 8))
    return _snake(r, n, None)


def feathered_serpent():
    """Sheet: no legs. One flat ring of teal body on the ground with gold blocks along the edge; thick neck that
    rises in an S curve, cream belly plates down the front; teal head with a gold square snout and 2 nostrils,
    gold cheek plates, glowing white eyes; gold brow band with a square purple gem; crest of 7 stepped feathers
    in a fan: purple in the middle, then orange, then red at the sides; 2 feather wings from behind the neck, up
    and outward: gold top edge, teal middle, red tips; the tail rises at the back and ends in a gold band and 3
    red feathers. Parts: Body, Neck, Head, WingL, WingR, Tail."""
    TE, DT, RED, GO, PU, WH, CR, OR = "#049B86", "#036464", "#DC2624", "#F6BB04", "#7B4BDA", "#FCFDFB", "#F4E9C8", "#F47A12"
    r = A.Rig("Animal_Jungle_FeatheredSerpent", voxel=0.31, odd=True)
    b, h = r.body, r.head

    def col(x, y, z):
        dx, dy = x, y + .5 - 7.5
        th, rad = math.degrees(math.atan2(abs(dx), -dy)), math.hypot(dx, dy)
        if abs(dx) < 1.5 and dy < 0:
            return CR
        if z == 2 and rad > 5.3 and int(th // 18) % 2 == 1:
            return GO
        return DT if z == 0 else TE
    b.fill_if(lambda x, y, z: x * x + (y + .5 - 7.5) ** 2 <= 6.5 ** 2 and (z == 0 or x * x + (y + .5 - 7.5) ** 2 > 3.4 ** 2),
              -7, 0, 0, 7, 15, 2, col)
    b.fix_diagonals()
    n = r.add("Neck", (0.5, 9.5, 1), "Body")
    for z0, y0 in ((1, 8), (5, 6), (9, 4), (13, 6)):                         # the S curve
        n.box(-2, y0, z0, 2, y0 + 3, z0 + 3, TE)
        n.paint(-1, y0, z0, 1, y0, z0 + 3, CR)
    n.paint(-1, 4, 9, 1, 5, 9, CR); n.paint(-1, 6, 5, 1, 7, 5, CR)           # belly plates under the steps
    h.box(-3, 3, 17, 3, 9, 22, TE)
    h.box(-2, 0, 17, 2, 2, 20, GO); h.spaint(1, 0, 19, 1, 0, 19, DT)         # snout, nostrils
    h.spaint(3, 4, 17, 3, 6, 19, GO)                                         # cheek plates
    h.spaint(2, 3, 21, 3, 3, 21, WH); h.spaint(3, 4, 21, 3, 4, 21, WH)       # eyes
    h.paint(-3, 3, 22, 3, 3, 22, GO); h.spaint(3, 3, 22, 3, 9, 22, GO)       # brow band ...
    h.box(-1, 2, 21, 1, 2, 23, GO); h.paint(0, 2, 22, 0, 2, 22, PU)          # ... and its gem
    for x, (z0, z1, c) in {0: (23, 27, PU), 1: (23, 26, PU), 2: (23, 26, OR), 3: (23, 25, OR),
                           4: (20, 24, RED), 5: (19, 23, RED), 6: (20, 21, RED)}.items():
        h.sbox(x, 6, z0, x, 7, z1, c)                                        # the fan of feathers
    w = r.wing = r.m.vox()
    for x, top, ln in ((3, 12, 3), (4, 13, 4), (5, 14, 5), (6, 15, 5), (7, 16, 5), (8, 17, 4)):
        for k in range(ln):
            w.box(x, 8, top - k, x, 9, top - k, GO if k == 0 else RED if k >= ln - 2 + (ln == 3) else TE)
    r.j["Wing"] = (3, 9, 11.5)
    t = r.tail = r.m.vox()
    t.box(-1, 12, 3, 1, 13, 5, TE); t.box(-1, 12, 6, 1, 13, 6, GO)
    t.box(0, 12, 7, 0, 13, 9, RED); t.sbox(1, 12, 7, 1, 13, 7, RED); t.sbox(2, 12, 7, 2, 13, 8, RED)
    r.j.update(Body=(0.5, 7.5, 0), Head=(0.5, 7, 17), Tail=(0.5, 13, 3))
    return _snake(r, n, None)


REGISTRY = {
    "Animal_Jungle_TreeFrog": A.dust(treefrog, "#5CCD11"),
    "Animal_Jungle_Monkey": A.dust(monkey, "#84421D"),
    "Animal_Jungle_Toucan": A.dust(toucan, "#23222D"),
    "Animal_Jungle_Panther": A.dust(panther, "#2F2344"),
    "Animal_Jungle_Gorilla": A.dust(gorilla, "#36364B"),
    "Animal_Jungle_EmeraldTiger": A.dust(emerald_tiger, "#04B46B"),
    "Animal_Jungle_JadeAnaconda": A.dust(jade_anaconda, "#44CB8C"),
    "Animal_Jungle_FeatheredSerpent": A.dust(feathered_serpent, "#049B86"),
}
