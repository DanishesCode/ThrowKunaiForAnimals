"""Farm and Forest props and the lane dressing (SA-4). Sheets: ConceptSheets/Props/Prop_Farm_*, Prop_Forest_*.
The windmill, silo, crate, chest, log pile and flowers have no sheet: they follow the Throw Axe frames
(MapReferences/ThrowAxe_Frames). 0.5-stud voxels unless noted, colours baked, front = -Y, origin bottom centre.
No plus shapes: barn doors carry one diagonal brace each, the back window has one bar, the windmill sails are
offset paddles (a pinwheel)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv


def _model(id, cls="prop", symmetric=None, voxel=0.5):
    m = kv.Model(id, "Props", cls, voxel=voxel, origin="custom", symmetric=symmetric)
    m.render_ground_z = 0
    m.meta.update(origin="bottom centre", front="-Y")
    return m


def sq(v, h, z0, z1, col):
    """Square slab centred on the origin, 2h cells wide."""
    v.box(-h, -h, z0, h - 1, h - 1, z1, col)


def octl(v, h, z0, z1, cut, col):
    for x in range(-h, h):
        for y in range(-h, h):
            if min(x + h, h - 1 - x) + min(y + h, h - 1 - y) >= cut:
                for z in range(z0, z1 + 1):
                    v.set(x, y, z, col)


# ------------------------------------------------------------------------------------------------ farm
def block_tree():
    """Sheet Prop_Farm_BlockTree: 3 square canopy slabs, trunk on a 2-step root foot, 4 apples, 1 side leaf."""
    G, GD, GL, BR, BRD, RED = "#6EC409", "#4C9D0A", "#9DEA2A", "#A3501A", "#733513", "#E42916"
    m = _model("Prop_Farm_BlockTree"); v = m.vox()
    sq(v, 4, 0, 1, BRD); sq(v, 3, 2, 3, BR); sq(v, 2, 4, 14, BR)
    sq(v, 3, 14, 14, GD)                                                # dark underside
    sq(v, 7, 15, 18, G); sq(v, 5, 19, 21, G); sq(v, 3, 22, 23, GL)
    v.paint(-5, -5, 21, 4, 4, 21, GL)
    for sx in (-6, 4):
        for sy in (-6, 4):
            v.box(sx, sy, 13, sx + 1, sy + 1, 14, RED)                  # apples under the corners
    v.box(-4, -1, 9, -3, 0, 10, BR); v.box(-6, -1, 10, -5, 0, 11, GL)   # side branch and its leaf
    v.box(-4, -1, 10, -3, 0, 10, BR)
    m.single(v); return m


def hay_bale():
    """Sheet Prop_Farm_HayBale: straw rows, 2 red rope bands, loose straw blocks."""
    Y, YD, YDD, RED = "#FBC505", "#DE8B02", "#C47202", "#D22A1D"
    m = _model("Prop_Farm_HayBale"); v = m.vox()
    v.fill_if(lambda x, y, z: True, -4, -2, 0, 4, 2, 5, lambda x, y, z: (Y, YD, Y, YDD, Y, YD)[z])
    v.paint_if(lambda x, y, z, old: x in (-2, 2), RED)
    for (x, y, z) in ((-3, 0, 6), (0, -1, 6), (3, 1, 6)):
        v.set(x, y, z, Y)
    v.set(-5, 0, 2, YD); v.set(5, -1, 3, YD)
    m.single(v); return m


def red_barn():
    """Sheet Prop_Farm_RedBarnMini: red walls, white corner posts, gambrel roof in 5 steps with a white gable
    edge, white cupola. One diagonal brace per door leaf and a one-bar back window (no X, no plus)."""
    RED, WHITE, BR, BRD, GOLD, DARK = "#CD281E", "#EFEDED", "#845743", "#6A4332", "#F9BB32", "#2B1A14"
    m = _model("Prop_Farm_RedBarnMini", cls="building"); v = m.vox()
    v.box(-10, -8, 0, 9, 7, 11, RED)
    roof = ((11, 12, 13), (10, 14, 15), (9, 16, 17), (7, 18, 18), (4, 19, 19))
    R = set()
    for hw, z0, z1 in roof:
        v.box(-hw, -8, z0, hw - 1, 7, z1, BR if z0 < 18 else BRD)
        for x in range(-hw, hw):
            for z in range(z0, z1 + 1):
                R.add((x, z))
    edge = {c for c in R if any(n not in R for n in ((c[0] - 1, c[1]), (c[0] + 1, c[1]), (c[0], c[1] + 1)))}
    for (x, z) in R - edge:                                              # the two gable faces
        near = any(n in edge for n in ((x - 1, z), (x + 1, z), (x, z + 1)))
        for y in (-8, 7):
            v.set(x, y, z, WHITE if near else RED)
    for x in (-10, 9):
        for y in (-8, 7):
            v.paint(x, y, 0, x, y, 11, WHITE)
    # front: double door
    v.paint(-7, -8, 0, 6, -8, 9, WHITE); v.paint(-6, -8, 0, -2, -8, 8, RED); v.paint(1, -8, 0, 5, -8, 8, RED)
    for k in range(5):
        v.paint(-6 + k, -8, 1 + k + (k > 1), -6 + k, -8, 2 + k + (k > 1), WHITE)      # brace, left leaf
        v.paint(5 - k, -8, 1 + k + (k > 1), 5 - k, -8, 2 + k + (k > 1), WHITE)        # mirrored on the right leaf
    v.paint(-3, -8, 12, 2, -8, 16, WHITE); v.paint(-2, -8, 13, 1, -8, 15, DARK)        # loft window and hay
    v.paint(-2, -8, 13, 1, -8, 13, GOLD); v.paint(-1, -8, 14, 0, -8, 14, GOLD)
    # back: window with one bar
    v.paint(-3, 7, 4, 2, 7, 9, WHITE); v.paint(-2, 7, 5, -1, 7, 8, DARK); v.paint(0, 7, 5, 1, 7, 8, DARK)
    v.paint(-1, 7, 5, 0, 7, 8, WHITE); v.paint(-2, 7, 5, -2, 7, 8, DARK); v.paint(1, 7, 5, 1, 7, 8, DARK)
    sq(v, 2, 20, 22, WHITE); sq(v, 3, 23, 23, BRD); sq(v, 2, 24, 24, BRD)               # cupola
    m.single(v); return m


def _white_fence(id, run):
    """Sheet Prop_Farm_WhiteFence at 0.25 voxels: a 1-stud post with a stepped cap; with run=True also 2 rails and
    4 pointed pickets up to the next post, 6 studs on (toward Blender +X). Chain modules, end with the post."""
    W, G = "#EAEBEE", "#C2C9D5"
    m = _model(id, voxel=0.25); v = m.vox()
    v.box(-2, -2, 0, 1, 1, 13, W)
    for z in (3, 9):
        v.paint(-2, -2, z, 1, 1, z, G)
    v.box(-3, -3, 14, 2, 2, 14, W); v.box(-2, -2, 15, 1, 1, 15, W); v.box(-1, -1, 16, 0, 0, 16, W)
    if run:
        v.box(2, -1, 4, 21, 0, 5, G); v.box(2, -1, 9, 21, 0, 10, G)
        for x0 in (3, 8, 13, 18):
            v.box(x0, -2, 0, x0 + 2, -2, 11, W); v.box(x0 + 1, -2, 12, x0 + 1, -2, 12, W)
    m.single(v)
    m.meta.update(pitch=6.0, run="+X (Blender) = -X in Roblox at yaw 0")
    return m


def windmill():
    """Farm landmark after the Throw Axe frames: cream tower in 3 steps, brown door, red cap, and 4 offset paddle
    sails on a hub. Parts Tower and Sails; Sails turns about its own centre on the front-back axis."""
    CREAM, CREAM_D, BR, RED, RED_D, SAIL, ARM, BLUE = (
        "#F2E6C8", "#DCCDA8", "#6A4332", "#CD281E", "#A81F18", "#FBF6EA", "#845743", "#35507A")
    m = _model("Prop_Farm_Windmill", cls="building")
    T, S = m.vox(), m.vox()
    octl(T, 6, 0, 1, 2, "#9A9CA8")
    octl(T, 5, 2, 9, 2, CREAM); octl(T, 4, 10, 17, 1, CREAM); octl(T, 3, 18, 25, 1, CREAM)
    for z in (9, 17):
        T.paint_if(lambda x, y, zz, old: zz == z, CREAM_D)
    T.paint(-2, -5, 2, 1, -5, 7, BR); T.paint(-1, -5, 8, 0, -5, 8, BR)
    T.paint(-1, -4, 13, 0, -4, 14, BLUE)
    octl(T, 4, 26, 26, 1, RED_D); octl(T, 3, 27, 27, 1, RED); sq(T, 2, 28, 28, RED); sq(T, 1, 29, 29, RED)
    T.box(-1, -4, 22, 0, -4, 23, ARM)                                    # the shaft
    cx, cz = 0, 23
    base = [(i, k, ARM) for i in (-1, 0) for k in range(2, 14)] + [(i, k, SAIL) for i in (1, 2, 3) for k in range(5, 14)]
    for i in range(-2, 2):
        for k in range(-2, 2):
            S.set(cx + i, -6, cz + k, ARM); S.set(cx + i, -5, cz + k, ARM)
    for q in range(4):
        for (i, k, col) in base:
            S.set(cx + i, -6, cz + k, col)
        base = [(k, -i - 1, col) for (i, k, col) in base]
    m.part("Tower", T, (0.0, 0.0, 0.0)); m.part("Sails", S, (0.0, -2.75, 11.5))
    m.meta.update(sails={"pivot": [0, -2.75, 11.5], "axis": "Y (Blender) = Z of the part in Roblox", "radius": 7.0})
    return m


def silo():
    """Farm silo after the Throw Axe frames: pale round tower with darker hoops and a red stepped dome."""
    BODY, HOOP, RED, RED_D = "#D5D9E0", "#AEB5C2", "#CD281E", "#A81F18"
    m = _model("Prop_Farm_Silo", cls="building"); v = m.vox()
    for z in range(0, 26):
        v.disc("z", z, 0, 0, 5, HOOP if z % 6 == 5 else BODY)
    for z, r in ((26, 5.6), (27, 5), (28, 4), (29, 3), (30, 1.5)):
        v.disc("z", z, 0, 0, r, RED_D if z == 26 else RED)
    m.single(v); return m


# ------------------------------------------------------------------------------------------------ lane dressing
def crate():
    WOOD, DARK = "#B7813F", "#7A4E22"
    m = _model("Prop_Lane_Crate"); v = m.vox()
    v.box(-3, -3, 0, 2, 2, 5, WOOD)
    v.paint_if(lambda x, y, z, old: sum((x in (-3, 2), y in (-3, 2), z in (0, 5))) >= 2, DARK)
    for k in range(1, 5):                                                # one stepped brace on each side face
        for (x, y) in ((-3 + k, -3), (2 - k, 2)):
            v.paint(x, y, k, x, y, min(k + 1, 4), DARK)
        for (x, y) in ((-3, 2 - k), (2, -3 + k)):
            v.paint(x, y, k, x, y, min(k + 1, 4), DARK)
    m.single(v); return m


def chest():
    WOOD, DARK, GOLD = "#8A5A33", "#5E3B1F", "#FFC928"
    m = _model("Prop_Lane_Chest"); v = m.vox()
    v.box(-4, -3, 0, 3, 2, 5, WOOD); v.box(-4, -2, 6, 3, 1, 6, WOOD)
    v.paint_if(lambda x, y, z, old: z == 3, DARK)
    v.paint_if(lambda x, y, z, old: x in (-3, 2), GOLD)
    v.paint(-1, -3, 2, 0, -3, 4, GOLD)
    m.single(v); return m


def log_pile():
    BARK, BARK_D, END = "#7B4B27", "#5F381C", "#E3AD6D"
    m = _model("Prop_Lane_LogPile"); v = m.vox()
    for (y0, z0) in ((-4, 0), (0, 0), (-2, 4)):
        v.box(-5, y0, z0, 4, y0 + 3, z0 + 3, BARK)
        v.paint(-5, y0, z0 + 3, 4, y0 + 3, z0 + 3, BARK_D)
        for x in (-5, 4):
            v.paint(x, y0 + 1, z0 + 1, x, y0 + 2, z0 + 2, END)
    m.single(v); return m


def flowers():
    G, GD = "#4CB82A", "#3A9A20"
    m = _model("Prop_Lane_Flowers"); v = m.vox()
    for (x, y, h, col) in ((-3, -2, 2, "#F2443B"), (0, -3, 1, "#FFD21F"), (2, -1, 2, "#FFFFFF"), (-2, 1, 1, "#F58AD0"),
                           (1, 2, 2, "#F2443B"), (3, 1, 1, "#FFD21F"), (-4, 3, 1, "#FFFFFF")):
        v.box(x, y, 0, x, y, h - 1, G if h > 1 else GD)
        v.set(x, y, h, col)
    m.single(v); return m


# ------------------------------------------------------------------------------------------------ forest
def pine_tree():
    """Sheet Prop_Forest_PineTree at 0.75 voxels: 4 notched tiers with a light top row, a single tip, square trunk."""
    G, GD, GL, BR, BRD = "#1A9633", "#07541B", "#23B040", "#834A1E", "#542E16"
    m = _model("Prop_Forest_PineTree", symmetric="X", voxel=0.75); v = m.vox()
    v.box(-1, -1, 0, 0, 0, 1, BRD); v.box(-1, -1, 2, 0, 0, 6, BR)
    z = 6
    for h in (5, 4, 3, 2):
        sq(v, h, z + 1, z + 3, G)
        v.paint(-h, -h, z + 1, h - 1, h - 1, z + 1, GD); v.paint(-h, -h, z + 3, h - 1, h - 1, z + 3, GL)
        for (x, y) in ((-h, -h), (h - 1, -h), (-h, h - 1), (h - 1, h - 1), (-1, -h), (0, -h), (-1, h - 1), (0, h - 1),
                       (-h, -1), (-h, 0), (h - 1, -1), (h - 1, 0)):
            v.set(x, y, z, GD)                                           # corners and middles hang down
        z += 3
    v.box(-1, -1, z + 1, 0, 0, z + 1, G)
    m.single(v); return m


def pink_tree():
    """Sheet Prop_Forest_PinkTree: 5 square slabs alternating mid and dark pink with a light top edge, built square."""
    P, PD, PL, BR, BRD = "#F156A6", "#CF3A89", "#FEABDB", "#A44D1F", "#7B3515"
    m = _model("Prop_Forest_PinkTree", symmetric="X"); v = m.vox()
    sq(v, 4, 0, 0, BRD); sq(v, 3, 1, 1, BRD); sq(v, 2, 2, 9, BR)
    z = 10
    for k, h in enumerate((7, 6, 5, 3, 2)):
        sq(v, h, z, z + 2, P if k % 2 == 0 else PD)
        v.paint(-h, -h, z + 2, h - 1, h - 1, z + 2, PL)
        z += 3
    m.single(v); return m


def moss_log():
    """Sheet Prop_Forest_MossLog: hollow log front to back, open cream front end, mossy top with drips, a branch
    stub, 2 small red mushrooms low on one side."""
    BARK, BARK_D, END, MOSS, MOSS_D, RED = "#7B4B27", "#5F381C", "#E3AD6D", "#6EB323", "#3E842B", "#DC3426"
    m = _model("Prop_Forest_MossLog"); v = m.vox()
    v.box(-3, -5, 0, 2, 4, 5, BARK)
    for x in (-3, 0):
        v.paint(x, -5, 0, x, 4, 0, BARK_D)
    v.paint(-3, -5, 0, 2, -5, 5, END); v.paint(-3, 4, 0, 2, 4, 5, END)
    v.carve(-2, -5, 1, 1, -3, 4)                                         # the hollow
    v.paint(-1, 4, 2, 0, 4, 3, BARK)                                     # growth ring on the closed end
    v.box(-3, -4, 6, 2, 3, 6, MOSS)
    for (y, d) in ((-3, 2), (-1, 1), (1, 2), (3, 1)):
        for x in (-4, 3):
            v.box(x, y, 6 - d, x, y, 6, MOSS_D); v.set(x, y, 6, MOSS)
    v.box(-1, 1, 7, 0, 2, 8, BARK); v.paint(-1, 1, 8, 0, 2, 8, END)       # branch stub
    for y in (-2, 2):
        v.set(3, y, 0, END); v.set(3, y, 1, RED)
    v.fix_diagonals()
    m.single(v); return m


def mushroom():
    """Sheet Prop_Forest_SpottedMushroom: red stepped cap with white square spots, pale gills, cream stem with a
    tan ring, and a tiny second mushroom at the front right. Cap as deep as wide."""
    RED, RED_D, WHITE, CREAM, TAN = "#DC2723", "#AD1A1B", "#F3EEEA", "#F5DEBB", "#CDAC82"
    m = _model("Prop_Forest_SpottedMushroom"); v = m.vox()
    sq(v, 2, 0, 1, CREAM); sq(v, 1, 2, 6, CREAM); v.paint(-1, -1, 4, 0, 0, 4, TAN)
    sq(v, 3, 6, 6, CREAM)                                                # gills
    sq(v, 4, 7, 8, RED); sq(v, 3, 9, 9, RED); sq(v, 2, 10, 10, RED)
    v.paint(-4, -4, 7, 3, 3, 7, RED_D)
    v.paint(-1, -1, 10, 0, 0, 10, WHITE)
    for a in (-4, 3):
        v.paint(a, -1, 8, a, 0, 8, WHITE); v.paint(-1, a, 8, 0, a, 8, WHITE)
    v.box(-6, -6, 0, -6, -6, 1, CREAM); v.box(-7, -7, 2, -5, -5, 2, RED)  # the tiny one
    m.single(v); return m


REGISTRY = {
    "Prop_Farm_BlockTree": block_tree, "Prop_Farm_HayBale": hay_bale, "Prop_Farm_RedBarnMini": red_barn,
    "Prop_Farm_WhiteFence": lambda: _white_fence("Prop_Farm_WhiteFence", True),
    "Prop_Farm_WhiteFence_Post": lambda: _white_fence("Prop_Farm_WhiteFence_Post", False),
    "Prop_Farm_Windmill": windmill, "Prop_Farm_Silo": silo,
    "Prop_Lane_Crate": crate, "Prop_Lane_Chest": chest, "Prop_Lane_LogPile": log_pile, "Prop_Lane_Flowers": flowers,
    "Prop_Forest_PineTree": pine_tree, "Prop_Forest_PinkTree": pink_tree, "Prop_Forest_MossLog": moss_log,
    "Prop_Forest_SpottedMushroom": mushroom,
}
