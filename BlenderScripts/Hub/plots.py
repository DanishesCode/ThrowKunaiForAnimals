"""Player plot kit and hub ground (SA-4). Sheets: ConceptSheets/Hub/Hub_PlayerPlot_Base, Hub_PlotFence_Modular,
Hub_PlotSign_Expand, Hub_PlotSign_Dummy. Map pieces: 0.5 or 1 stud voxels, 1 stud = 1 UV unit.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv
from terrace import rune_cells

LIGHT = "#FFFFFF"


def plot_base():
    """48 x 48 x 1 lawn: 4-stud checker in two greens, 1-stud white line set in 1.5 studs, brown underside,
    dark 6 x 6 dummy pad in the front left corner (so it is not mirror symmetric, by design).
    Origin: top centre. Front = -Y."""
    G1, G2, BR, PAD1, PAD2, WH = "#5BD514", "#3CAC08", "#6D4325", "#532D16", "#63381C", "#FAFCFA"
    m = kv.Model("Hub_PlayerPlot_Base", "Hub", "tile", voxel=0.5, origin="custom", symmetric=None)
    m.render_ground_z = -1
    v = m.vox()

    def top(x, y, z):
        d = min(x + 48, 47 - x, y + 48, 47 - y)
        if 3 <= d < 5:
            return WH
        if -43 <= x <= -32 and -43 <= y <= -32:
            return PAD1 if ((x + 48) // 2 + (y + 48) // 2) % 2 == 0 else PAD2
        return G1 if ((x + 48) // 8 + (y + 48) // 8) % 2 == 0 else G2
    v.fill_if(lambda x, y, z: True, -48, -48, -1, 47, 47, -1, top)
    v.box(-48, -48, -2, 47, 47, -2, BR)
    m.part("Base", v, (0.0, 0.0, 0.0))
    m.meta.update(origin="top centre", front="-Y", dummy_pad={"centre_xy": [-18.75, -18.75], "size": 6},
                  inner_area={"half": 21.5, "note": "inside the white line"},
                  use="top 0.5 above the hub ground, front toward the avenue")
    return m


def ground():
    """Hub ground tile 36 x 36 x 2: a strong two-tone green checker with 6-stud squares and big bumps (1.5
    studs), as in Throw Axe (frames 5, 107). 6 x 6 squares, so copies tile in both directions without a flip.
    The two greens are baked into the vertex colours: a SurfaceAppearance tint would drop them, so this tile is
    placed without one. Origin: top centre."""
    m = kv.Model("Hub_Ground_Tile", "Hub", "tile", voxel=1.0, origin="custom")
    m.render_ground_z = -2
    v = m.vox()
    v.fill_if(lambda x, y, z: True, -18, -18, -2, 17, 17, -1,
              lambda x, y, z: "#36AD17" if ((x + 18) // 6 + (y + 18) // 6) % 2 == 0 else "#186806")
    v.uv_scale = 1.0 / 3.0
    m.part("Ground", v, (0.0, 0.0, 0.0))
    m.meta.update(origin="top centre", colours=["#36AD17", "#186806"], reads_in_studio="about #35B52C / #1B6E1A by day", squares=6, tint="none: colours are baked",
                  use="X centres -126..126 step 36, Z centres 30, 66, 102")
    return m


# ---- plot kit in the Throw Axe look (frames 136..143, ThrowAxe_01 and _04) ------------------------------------
WOOD, WOOD_D = "#4E2F1F", "#3A2216"
TAN = ("#8E5B43", "#80503B")       # plank colour of frame 107: a dull red-brown


def _post(v):
    """Plain post 1.5 x 1.5, 4.5 high with a flat cap 2 wide (0.25 voxels, centred on the origin)."""
    v.box(-3, -3, 0, 2, 2, 15, WOOD)
    v.box(-4, -4, 16, 3, 3, 17, WOOD_D)


def _fence(id, run=True):
    """Fence module, 8 studs pitch, 3.5 high: a plain post centred on the origin, then to +X (Roblox -X) two dark
    rails and five tan pickets with pointed tops, 1 stud wide, on the -Y (outer) side. The next module's post
    closes the run. run=False: the post alone."""
    m = kv.Model(id, "Hub", "prop", voxel=0.25, origin="custom", symmetric=None,
                 notes="untinted: colours are baked")
    v = m.vox()
    _post(v)
    if run:
        v.box(3, -1, 3, 28, 0, 4, WOOD); v.box(3, -1, 9, 28, 0, 10, WOOD)
        for k in range(5):
            x0 = 4 + 5 * k
            v.box(x0, -3, 0, x0 + 3, -2, 12, TAN[k % 2])
            v.box(x0 + 1, -3, 13, x0 + 2, -2, 13, TAN[k % 2])          # the point
    m.part("Fence" if run else "Post", v, (0.0, 0.0, 0.0))
    m.render_ground_z = 0
    m.meta.update(origin="bottom centre of the post", pitch=8, run="+X in Blender = Roblox -X at yaw 0",
                  outer_side="-Y (Roblox -Z at yaw 0)")
    return m


def fence():
    return _fence("Hub_PlotFence_Modular", True)


def fence_post():
    return _fence("Hub_PlotFence_Post", False)


def gate_pillar():
    """Gate pillar 2.5 x 2.5 (3.5 at the base and the roof), 7.5 high: thick dark brown pillar, one glowing yellow
    lantern block between four corner posts, a small roof. Parts Pillar and Lantern (Neon). Origin bottom centre."""
    m = kv.Model("Hub_PlotGate_Pillar", "Hub", "prop", voxel=0.5, odd=True, origin="custom",
                 notes="untinted; Lantern is the glowing block (Neon)")
    v, lan = m.vox(), m.vox()
    v.box(-3, -3, 0, 3, 3, 0, WOOD_D)
    v.box(-2, -2, 1, 2, 2, 8, WOOD)
    for sx in (-2, 2):
        for sy in (-2, 2):
            v.box(sx, sy, 9, sx, sy, 12, WOOD_D)
    v.box(-3, -3, 13, 3, 3, 13, WOOD_D); v.box(-2, -2, 14, 2, 2, 14, WOOD)
    YEL = "#FFE23A"
    lan.fill_if(lambda x, y, z: not (abs(x) == 2 and abs(y) == 2), -2, -2, 9, 2, 2, 12, YEL)
    lan.flat = {YEL}
    m.part("Pillar", v, (0.0, 0.0, 0.0)); m.part("Lantern", lan, (0.0, 0.0, 4.5))
    m.render_ground_z = 0
    m.meta.update(origin="bottom centre", neon=["Lantern"], use="one each side of a plot gate, centres 14 apart")
    return m


def sign_expand():
    """Expand sign, 8 wide (9 with the roof), 8 high, 2 deep: dark brown frame on two legs, a grass roof, and a
    dark stud-free Panel (6 x 4) set in the front (-Y, Roblox -Z). Stands in the fence line. Origin bottom centre."""
    m = kv.Model("Hub_PlotSign_Expand", "Hub", "prop", voxel=0.5, origin="custom", symmetric=None,
                 notes="untinted; Panel is its own flat part, front face -Z")
    v, pan = m.vox(), m.vox()
    v.box(-8, -2, 2, 7, 1, 13, WOOD)
    v.sbox(6, -2, 0, 7, 1, 1, WOOD_D)                      # legs
    v.box(-8, -2, 12, 7, 1, 13, WOOD_D)                    # top beam
    v.carve(-6, -2, 4, 5, -2, 11)                          # the recess the Panel sits in
    G1, G2 = "#3FB83A", "#2E9A2E"
    v.fill_if(lambda x, y, z: True, -9, -3, 14, 8, 2, 15, lambda x, y, z: G1 if ((x + 9) // 2 + (y + 3) // 2) % 2 == 0 else G2)
    for x0, x1 in ((-9, -8), (-3, -2), (4, 5)):            # grass hanging over the front
        v.box(x0, -3, 13, x1, -3, 13, G1)
    v.box(-3, -3, 12, -3, -3, 12, G1)
    PANEL = "#1B1512"
    pan.box(-6, -2, 4, 5, -2, 11, PANEL)
    pan.flat = {PANEL}
    m.part("Sign", v, (0.0, 0.0, 0.0)); m.part("Panel", pan, (0.0, -0.75, 4.0))
    m.render_ground_z = 0
    m.meta.update(origin="bottom centre", panel={"width": 6, "height": 4, "face": "-Y (Roblox -Z)"})
    return m


def sign_dummy():
    """Dummy pad: flat round stone disc, 7 across, 0.5 high, stud-free. Origin bottom centre."""
    m = kv.Model("Hub_PlotSign_Dummy", "Hub", "prop", voxel=0.5, origin="custom", notes="untinted")
    v = m.vox()
    STONE, EDGE = "#9AA0D0", "#8087BE"
    v.disc("z", 0, 0, 0, 7, STONE)
    v.flat = {STONE, EDGE}
    m.part("Pad", v, (0.0, 0.0, 0.0))
    m.render_ground_z = 0
    m.meta.update(origin="bottom centre", use="beside the dummy, outside the plot")
    return m


def training_ring():
    """Dashed ring on the ground, 9 across: 12 white dashes, 0.5 wide, 0.25 high. One flat part Ring (Neon)."""
    import math
    m = kv.Model("Hub_TrainingRing", "Hub", "prop", voxel=0.25, origin="custom", symmetric=None,
                 notes="untinted; Ring is Neon")
    v = m.vox()
    W = "#FFFFFF"

    def on(x, y, z):
        r2 = (x + .5) ** 2 + (y + .5) ** 2
        if not (16 ** 2 <= r2 <= 18 ** 2):
            return False
        return ((math.degrees(math.atan2(y + .5, x + .5)) + 9.0) % 30.0) < 18.0      # 12 dashes, 4-fold symmetric
    v.fill_if(on, -18, -18, 0, 17, 17, 0, W)
    v.fix_diagonals()
    v.flat = {W}
    m.part("Ring", v, (0.0, 0.0, 0.0))
    m.render_ground_z = 0
    m.meta.update(origin="bottom centre", neon=["Ring"], use="training spot beside each plot; in front of both stalls")
    return m


def rune_disc():
    m = kv.Model("Hub_RuneDisc", "Hub", "prop", voxel=0.5, origin="custom", symmetric=None,
                 notes="untinted; Glow is Neon")
    d, g = m.vox(), m.vox()
    rune_cells(d, g)
    m.part("Disc", d, (0.0, 0.0, 0.0)); m.part("Glow", g, (0.0, 0.0, 0.5))
    m.render_ground_z = 0
    m.meta.update(origin="bottom centre", neon=["Glow"], use="under the two exclusive showcases")
    return m


REGISTRY = {"Hub_Ground_Tile": ground, "Hub_PlotFence_Modular": fence, "Hub_PlotFence_Post": fence_post,
            "Hub_PlotGate_Pillar": gate_pillar, "Hub_PlotSign_Expand": sign_expand, "Hub_PlotSign_Dummy": sign_dummy,
            "Hub_TrainingRing": training_ring, "Hub_RuneDisc": rune_disc}
