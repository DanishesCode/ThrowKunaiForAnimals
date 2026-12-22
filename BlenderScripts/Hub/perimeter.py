"""Hub perimeter props (SA-4). Sheet: ConceptSheets/Hub/Hub_PerimeterTrees_And_Rocks (10 separate props).
1-stud voxels so a tree line stays cheap (the lantern post uses 0.5). Origin: bottom centre. One part each,
named after the id, except the lantern post (Post, Lantern)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

G1, G2, LIME, LIME2, PINE, PINE_D = "#3CBD02", "#249B02", "#85D102", "#6FB802", "#1FA51A", "#127A12"
PINK, PINK_D, BROWN, BROWN_D, GREY, GREY_D, WHITE, YEL, BLUE, BLUE_L = (
    "#FDA3E4", "#EE82D2", "#9A5334", "#7C3F25", "#95969A", "#7C7D82", "#FCFBFB", "#F4CA04", "#95B1CE", "#B4CBE2")


def layer(v, half_x, half_y, z, cut, col):
    """One octagon layer centred on the origin: x -half_x..half_x-1, y -half_y..half_y-1."""
    for x in range(-half_x, half_x):
        for y in range(-half_y, half_y):
            if min(x + half_x, half_x - 1 - x) + min(y + half_y, half_y - 1 - y) >= cut:
                v.set(x, y, z, col)


def _model(id, symmetric="X", voxel=1.0):
    m = kv.Model("Hub_Perimeter_" + id, "Hub", "prop", voxel=voxel, origin="custom", symmetric=symmetric)
    m.render_ground_z = 0
    m.meta.update(origin="bottom centre", collision="none; add a box collider only where players walk")
    return m


def _trunk(v, top, col=BROWN, foot=BROWN_D):
    v.box(-2, -2, 0, 1, 1, 0, foot)
    v.box(-1, -1, 1, 0, 0, top, col)


def tree1():
    m = _model("Tree1"); v = m.vox()
    _trunk(v, 6)
    for z, (h, cut, col) in enumerate(((3, 1, G2), (4, 2, G2), (4, 1, G1), (4, 1, G1), (4, 1, G1), (4, 2, LIME),
                                      (3, 1, LIME), (2, 0, LIME)), start=6):
        layer(v, h, h, z, cut, col)
    m.single(v); return m


def tree2():
    m = _model("Tree2"); v = m.vox()
    _trunk(v, 4)
    z = 5
    for h in (5, 4, 3, 2):
        layer(v, h, h, z, 1 if h > 2 else 0, PINE); layer(v, h - 1, h - 1, z + 1, 0, PINE_D)
        z += 2
    layer(v, 1, 1, 13, 0, PINE); layer(v, 1, 1, 14, 0, PINE)
    m.single(v); return m


def tree3():
    m = _model("Tree3"); v = m.vox()
    _trunk(v, 6)
    v.box(-2, -2, 7, 1, 1, 7, BROWN)
    layer(v, 6, 6, 8, 2, G2); layer(v, 6, 6, 9, 1, G1); layer(v, 4, 4, 10, 1, LIME); layer(v, 2, 2, 11, 0, LIME)
    m.single(v); return m


def tree4():
    m = _model("Tree4", symmetric=None); v = m.vox()
    _trunk(v, 6, WHITE, WHITE)
    for c in ((-1, -1, 2), (0, -1, 4), (-1, -1, 5), (0, 0, 3)):
        v.set(*c, "#4A4A52")
    layer(v, 4, 4, 7, 1, PINK_D); layer(v, 4, 4, 8, 1, PINK); layer(v, 4, 4, 9, 1, PINK)
    layer(v, 3, 3, 10, 1, PINK); layer(v, 2, 2, 11, 0, PINK); layer(v, 2, 2, 12, 0, PINK)
    v.box(3, -2, 5, 5, 1, 7, PINK); v.paint(3, -2, 5, 5, 1, 5, PINK_D)          # lower lobe on the right
    m.single(v); return m


def tree5():
    m = _model("Tree5"); v = m.vox()
    _trunk(v, 3)
    layer(v, 3, 3, 4, 1, LIME2); layer(v, 3, 3, 5, 1, LIME); layer(v, 2, 2, 6, 0, LIME); layer(v, 2, 2, 7, 0, LIME)
    layer(v, 1, 1, 8, 0, LIME)
    m.single(v); return m


def bush():
    m = _model("Bush", symmetric=None); v = m.vox()
    layer(v, 4, 3, 0, 1, G2); layer(v, 4, 3, 1, 2, G1); layer(v, 3, 2, 2, 1, G1); layer(v, 1, 1, 3, 0, G1)
    for c in ((-3, -2, 1), (2, -2, 2), (-1, -1, 3)):
        v.set(*c, YEL)
    m.single(v); return m


def boulder():
    m = _model("Boulder"); v = m.vox()
    layer(v, 4, 3, 0, 1, GREY_D); layer(v, 4, 3, 1, 1, GREY); layer(v, 3, 3, 2, 1, GREY); layer(v, 3, 2, 3, 0, GREY)
    layer(v, 3, 2, 4, 0, GREY)
    layer(v, 3, 3, 5, 1, LIME); layer(v, 2, 2, 6, 0, LIME)
    v.sbox(1, -3, 4, 1, -3, 4, LIME); v.sbox(1, 2, 4, 1, 2, 4, LIME)             # grass hanging over the edge
    m.single(v); return m


def rocks():
    m = _model("Rocks", symmetric=None); v = m.vox()
    v.box(-3, 0, 0, -2, 1, 1, BLUE); v.box(-1, 0, 0, 0, 1, 2, BLUE); v.box(1, -1, 0, 2, 0, 1, BLUE)
    v.paint(-3, 0, 1, -2, 1, 1, BLUE_L); v.paint(-1, 0, 2, 0, 1, 2, BLUE_L); v.paint(1, -1, 1, 2, 0, 1, BLUE_L)
    m.single(v); return m


def lantern_post():
    DARK, DARK2, GLOW = "#6B3A22", "#4E2A18", "#FFD84A"
    m = _model("LanternPost", symmetric=None, voxel=0.5)
    P, L = m.vox(), m.vox()
    P.box(-2, -2, 0, 1, 1, 1, DARK2); P.box(-1, -1, 2, 0, 0, 17, DARK)
    P.box(-3, -3, 18, 2, 2, 18, DARK2); P.box(-2, -2, 19, 1, 1, 19, DARK); P.box(-1, -1, 20, 0, 0, 20, DARK2)
    P.box(1, -1, 15, 5, 0, 16, DARK)                                             # side arm
    P.box(3, -1, 14, 4, 0, 14, DARK2)
    P.box(2, -2, 13, 5, 1, 13, DARK2); P.box(2, -2, 8, 5, 1, 8, DARK2)           # lantern cap and floor
    for (x, y) in ((2, -2), (5, -2), (2, 1), (5, 1)):
        P.box(x, y, 9, x, y, 12, DARK2)
    L.box(2, -2, 9, 5, 1, 12, GLOW)
    for c in [c for c in L.c if c in P.c]:
        del L.c[c]
    m.part("Post", P, (0.0, 0.0, 0.0)); m.part("Lantern", L, (0.0, 0.0, 0.0))
    m.meta["neon"] = ["Lantern"]
    return m


def cloud():
    m = _model("Cloud"); v = m.vox()
    layer(v, 6, 2, 0, 1, "#E6EDF7"); layer(v, 5, 2, 1, 0, WHITE); layer(v, 3, 2, 2, 0, WHITE)
    layer(v, 3, 2, 3, 1, WHITE); layer(v, 2, 1, 4, 0, WHITE)
    m.single(v)
    m.meta["origin"] = "bottom centre (flat underside); place it in the air"
    return m


REGISTRY = {"Hub_Perimeter_Tree1": tree1, "Hub_Perimeter_Tree2": tree2, "Hub_Perimeter_Tree3": tree3,
            "Hub_Perimeter_Tree4": tree4, "Hub_Perimeter_Tree5": tree5, "Hub_Perimeter_Bush": bush,
            "Hub_Perimeter_Boulder": boulder, "Hub_Perimeter_Rocks": rocks,
            "Hub_Perimeter_LanternPost": lantern_post, "Hub_Perimeter_Cloud": cloud}
