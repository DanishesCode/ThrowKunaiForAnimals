"""Hub stalls, boards, leaderboard, free gift and the two exclusive showcases in the Throw Axe look (SA-4).
References: MapReferences/ThrowAxe_Frames (31..96, 132..143), ThrowAxe_02, _03, _04.
0.5-stud voxels, 1 stud = 1 UV unit, colours baked (no Tint). Front = -Y (Roblox -Z). Origin: bottom centre.
Every Panel is its own flat, stud-free part whose front face (-Z) looks at the player: the UI draws on it.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv
from terrace import rune_cells

WOOD, WOOD_D, DARK, PANEL = "#8A5A33", "#6E4526", "#3F2717", "#1B1512"
RED, WHITE, GREEN, GOLD, GOLD_D, YEL = "#D8362B", "#F4EFE6", "#3FA63A", "#FFC928", "#D99A06", "#FFE23A"
STEEL, STEEL_L, GRIP, GREY, GREY_D = "#C2C6CC", "#E6E8EC", "#2E3242", "#9A9CA8", "#70727E"


def octo(v, x0, x1, z0, z1, y0, y1, cut, col):
    """Filled octagon in the XZ plane (upright), corners cut by `cut` cells."""
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if min(x - x0, x1 - x) + min(z - z0, z1 - z) >= cut:
                for y in range(y0, y1 + 1):
                    v.set(x, y, z, col)


def lantern(M, L, x0, y0, z0, w, h, frame, glow):
    """Hanging lantern on the +X side and its mirror: cap, 4 corner bars and a floor in M, the glowing body in L."""
    x1, y1 = x0 + w - 1, y0 + w - 1
    M.sbox(x0, y0, z0, x1, y1, z0, frame)
    M.sbox(x0, y0, z0 + h + 1, x1, y1, z0 + h + 1, frame)
    for (x, y) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        M.sbox(x, y, z0 + 1, x, y, z0 + h, frame)
    L.sbox(x0, y0, z0 + 1, x1, y1, z0 + h, glow)
    for c in [c for c in L.c if c in M.c]:
        del L.c[c]


def awning(S, x0, x1, y_front, z_top, a, b):
    """Striped awning in front of a roof edge: two steps down and a scalloped rim. Stripes 2 studs wide."""
    def stripe(x, y, z):
        return a if ((x - x0) // 4) % 2 == 0 else b
    S.fill_if(lambda x, y, z: True, x0, y_front - 2, z_top - 1, x1, y_front - 1, z_top, stripe)
    S.fill_if(lambda x, y, z: True, x0, y_front - 4, z_top - 2, x1, y_front - 3, z_top - 1, stripe)
    S.fill_if(lambda x, y, z: (x - x0) % 4 in (1, 2), x0, y_front - 4, z_top - 3, x1, y_front - 4, z_top - 3, stripe)
    return stripe


# --------------------------------------------------------------------------------------------- kunai shop
def kunai_stall():
    """Wide stall, 22 studs (33.5 with the log pile and the grindstone beside it), 9 deep, 18 high: plank deck,
    dark posts, counter, 7 kunais on the back wall, red and white scalloped awning, 2 glowing lanterns, and a big
    blank sign board on top. Parts Stall, Lantern (Neon), Panel (15 x 4, flat)."""
    m = kv.Model("Hub_KunaiShop_Stall", "Hub", "building", voxel=0.5, origin="custom", symmetric=None,
                 notes="untinted; Panel is the blank sign board, front face -Z; Lantern is Neon")
    m.render_ground_z = 0
    S, L, P = m.vox(), m.vox(), m.vox()
    S.box(-22, -9, 0, 21, 8, 1, WOOD)                                                # deck, 1 stud
    for y in (-9, -5, -1, 3, 7):
        S.paint(-22, y, 1, 21, y, 1, WOOD_D)
    S.paint(-22, -9, 0, 21, -9, 0, WOOD_D)
    S.box(-20, 6, 2, 19, 7, 21, WOOD)                                                # back wall
    for z in (6, 11, 16):
        S.paint(-20, 6, z, 19, 7, z, WOOD_D)
    S.sbox(19, -2, 2, 20, 5, 21, WOOD)                                               # side walls, back half
    for z in (6, 11, 16):
        S.spaint(19, -2, z, 20, 5, z, WOOD_D)
    S.sbox(19, -8, 2, 21, -6, 21, DARK); S.sbox(19, 6, 2, 21, 8, 21, DARK)           # corner posts
    S.box(-18, -8, 2, 17, -6, 6, WOOD); S.paint(-18, -8, 4, 17, -8, 4, WOOD_D)       # counter
    S.box(-18, -9, 7, 17, -5, 7, DARK)
    S.box(-17, 5, 19, 16, 5, 20, DARK)                                               # rack bar and 7 kunais
    for x0 in (-16, -11, -6, -1, 4, 9, 14):
        S.box(x0, 5, 17, x0 + 1, 5, 18, GRIP)
        S.box(x0, 5, 14, x0 + 1, 5, 16, RED)
        S.box(x0 - 1, 5, 13, x0 + 2, 5, 13, GRIP)
        S.box(x0, 5, 9, x0 + 1, 5, 12, STEEL); S.paint(x0, 5, 9, x0 + 1, 5, 9, STEEL_L)
    S.box(-22, -9, 22, 21, 8, 23, DARK)                                              # flat roof
    awning(S, -22, 21, -9, 23, RED, WHITE)
    S.sbox(11, -8, 24, 13, -7, 25, DARK)                                             # sign: 2 supports,
    S.box(-16, -8, 26, 15, -7, 35, DARK)                                             # frame 16 x 5,
    S.carve(-15, -8, 27, 14, -8, 34)                                                 # and the recess of the Panel
    for (x, z) in ((-16, 26), (15, 26), (-16, 35), (15, 35)):
        S.paint(x, -8, z, x, -8, z, GOLD)
    P.box(-15, -8, 27, 14, -8, 34, PANEL)
    P.flat = {PANEL}
    S.sbox(22, -8, 20, 24, -7, 20, DARK)                                             # lantern arms
    lantern(S, L, 22, -8, 14, 3, 4, DARK, YEL)
    L.flat = {YEL}
    # log pile beside it (+X in Blender = the keeper's left in Roblox)
    BARK, END = "#6E4526", "#D9B27A"
    for (x0, z0) in ((26, 0), (30, 0), (28, 3)):
        S.box(x0, -4, z0, x0 + 2, 5, z0 + 2, BARK)
        S.paint(x0, -4, z0, x0 + 2, -4, z0 + 2, END); S.paint(x0, 5, z0, x0 + 2, 5, z0 + 2, END)
        S.paint(x0 + 1, -4, z0 + 1, x0 + 1, -4, z0 + 1, BARK)
    # grindstone on the other side: base, two cheeks and the stone wheel
    S.box(-33, -3, 0, -27, 2, 1, WOOD_D)
    S.box(-31, -3, 2, -29, -3, 5, WOOD); S.box(-31, 2, 2, -29, 2, 5, WOOD)
    octo(S, -33, -27, 2, 8, -2, 1, 2, GREY)
    S.paint(-31, -2, 4, -29, 1, 6, GREY_D)
    S.paint(-30, -3, 5, -30, -3, 5, DARK); S.paint(-30, 2, 5, -30, 2, 5, DARK)
    m.part("Stall", S, (0.0, 0.0, 0.0)); m.part("Lantern", L, (0.0, 0.0, 0.0)); m.part("Panel", P, (0.0, -3.75, 15.5))
    m.meta.update(origin="bottom centre", front="-Y", neon=["Lantern"],
                  keeper={"stand": [0, 0.25, 1.0], "note": "on the deck behind the counter, facing -Y"},
                  counter={"top": 4.0, "front_y": -4.5}, panel={"width": 15, "height": 4})
    return m


# --------------------------------------------------------------------------------------------- sell stall
def sell_stall():
    """Small stall, 12 wide (15 with the crates), 7 deep, 17 high: deck, 4 posts, counter, green and white
    scalloped awning, a dark sign board with a gold coin on top, 3 crates beside it.
    Parts Stall, Panel (7 x 2, flat)."""
    m = kv.Model("Hub_SellAnimals_Stall", "Hub", "building", voxel=0.5, origin="custom", symmetric=None,
                 notes="untinted; Panel is the blank sign board under the coin, front face -Z")
    m.render_ground_z = 0
    S, P = m.vox(), m.vox()
    S.box(-12, -7, 0, 11, 6, 1, WOOD)
    for y in (-7, -3, 1, 5):
        S.paint(-12, y, 1, 11, y, 1, WOOD_D)
    S.paint(-12, -7, 0, 11, -7, 0, WOOD_D)
    S.sbox(9, -6, 2, 10, -5, 17, DARK); S.sbox(9, 4, 2, 10, 5, 17, DARK)             # posts
    S.box(-8, -6, 2, 7, -4, 6, WOOD); S.paint(-8, -6, 4, 7, -6, 4, WOOD_D)           # counter
    S.box(-8, -7, 7, 7, -3, 7, DARK)
    S.box(-12, -7, 18, 11, 6, 19, GREEN)                                             # roof, striped like the awning
    st = awning(S, -12, 11, -7, 19, GREEN, WHITE)
    S.paint_if(lambda x, y, z, old: z in (18, 19) and y >= -7, lambda x, y, z: st(x, y, z))
    S.sbox(4, -1, 20, 5, 0, 21, DARK)                                                # sign: 2 supports,
    S.box(-8, -1, 22, 7, 0, 27, DARK)                                                # board 8 x 3,
    S.carve(-7, -1, 23, 6, -1, 26)
    P.box(-7, -1, 23, 6, -1, 26, PANEL)
    P.flat = {PANEL}
    octo(S, -3, 2, 28, 33, -1, 0, 2, GOLD)                                           # the coin
    S.paint(-1, -1, 30, 0, 0, 31, GOLD_D)
    CR = "#A8733F"
    for (y0, z0) in ((-6, 0), (-1, 0), (-4, 4)):                                     # 3 crates beside the stall
        S.box(-19, y0, z0, -16, y0 + 3, z0 + 3, CR)
        for x in (-19, -16):
            for y in (y0, y0 + 3):
                S.paint(x, y, z0, x, y, z0 + 3, DARK)
    S.box(-19, -4, 8, -16, -1, 8, "#F3D25A")                                         # straw in the top crate
    m.part("Stall", S, (0.0, 0.0, 0.0)); m.part("Panel", P, (0.0, -0.25, 12.5))
    m.meta.update(origin="bottom centre", front="-Y", counter={"top": 4.0, "front_y": -3.5},
                  panel={"width": 7, "height": 2})
    return m


# --------------------------------------------------------------------------------------------- leaderboard
def leaderboard():
    """Leaderboard, 12.5 wide, 15.5 tall, 3 deep, on two posts: dark wooden board, gold cap, a title strip and a
    dark board. Parts Frame, Header (10 x 2), Panel (10 x 8); Header and Panel are flat, front face -Z."""
    m = kv.Model("Hub_Leaderboard_Frame", "Hub", "building", voxel=0.5, origin="custom",
                 notes="untinted; Header and Panel are blank and stud-free (SurfaceGui, Face = Front)")
    m.render_ground_z = 0
    F, H, P = m.vox(), m.vox(), m.vox()
    F.sbox(9, -3, 0, 12, 2, 1, GREY_D)                                               # feet
    F.sbox(10, -2, 2, 11, 1, 5, DARK)                                                # posts
    F.box(-12, -2, 6, 11, 1, 29, WOOD_D)                                             # the board
    F.sbox(10, -2, 6, 11, 1, 29, DARK)
    F.box(-13, -3, 30, 12, 2, 30, GOLD)
    F.carve(-10, -2, 25, 9, -2, 28); F.carve(-10, -2, 8, 9, -2, 23)
    HEAD, BOARD = "#FFC928", "#20263C"
    H.box(-10, -2, 25, 9, -2, 28, HEAD); P.box(-10, -2, 8, 9, -2, 23, BOARD)
    H.flat = {HEAD}; P.flat = {BOARD}
    m.part("Frame", F, (0.0, 0.0, 0.0)); m.part("Header", H, (0.0, -0.75, 13.5)); m.part("Panel", P, (0.0, -0.75, 8.0))
    m.meta.update(origin="bottom centre", front="-Y", header={"width": 10, "height": 2}, panel={"width": 10, "height": 8})
    return m


# --------------------------------------------------------------------------------------------- boards
def _board(id, frame, panel, studs=None):
    """Landscape board on short feet, 12.5 wide, 10.5 tall, 3 deep. Parts Board and Panel (11 x 7, flat)."""
    m = kv.Model(id, "Hub", "building", voxel=0.5, origin="custom",
                 notes="untinted; Panel is one flat part for header and screen, front face -Z")
    m.render_ground_z = 0
    F, P = m.vox(), m.vox()
    F.sbox(8, -3, 0, 11, 2, 0, DARK)                                                 # foot pads
    F.sbox(9, -2, 1, 10, 1, 3, DARK)                                                 # short legs
    F.box(-12, -2, 4, 11, 1, 19, frame)
    F.box(-13, -3, 20, 12, 2, 20, DARK)
    F.carve(-11, -2, 5, 10, -2, 18)
    if studs:
        for (x, z) in ((-12, 4), (11, 4), (-12, 19), (11, 19)):
            F.paint(x, -2, z, x, -2, z, studs)
    P.box(-11, -2, 5, 10, -2, 18, panel)
    P.flat = {panel}
    m.part("Board", F, (0.0, 0.0, 0.0)); m.part("Panel", P, (0.0, -0.75, 5.75))
    m.meta.update(origin="bottom centre", front="-Y", panel={"width": 11, "height": 7})
    return m


def weather_board():
    return _board("Hub_WeatherForecast_Board", "#5A3A24", "#2B62C8")


def update_board():
    return _board("Hub_UpdateCountdown_Board", "#3A2A22", "#0E0E12", studs=GOLD)


# --------------------------------------------------------------------------------------------- free gift
def gift():
    """Two wrapped boxes inside a glowing yellow ring: blue, 7 wide and 7 tall, and pink, 4 wide, each with one
    yellow ribbon and a bow. Parts BoxBig, BoxSmall, Ring (Neon, flat on the ground, 16 across)."""
    BLUE, BLUE_D, PINK, PINK_D, RIB = "#2F9BEF", "#2382D2", "#F0489A", "#D43A84", "#FFD21F"
    m = kv.Model("Hub_FreeGift_Chest", "Hub", "building", voxel=0.5, origin="custom", symmetric=None,
                 notes="untinted; Ring is Neon")
    m.render_ground_z = 0
    B, Sm = m.vox(), m.vox()
    R = m.vox(size=0.25)
    B.box(-4, -7, 0, 9, 6, 13, BLUE)
    B.paint(-4, -7, 10, 9, 6, 10, BLUE_D)                                            # the lid's shadow line
    B.paint_if(lambda x, y, z, old: x in (2, 3), RIB)                                # one ribbon round the box
    B.box(0, -1, 14, 1, 0, 15, RIB); B.box(4, -1, 14, 5, 0, 15, RIB); B.box(2, -1, 14, 3, 0, 14, RIB)   # bow
    Sm.box(-14, -10, 0, -7, -3, 7, PINK)
    Sm.paint(-14, -10, 5, -7, -3, 5, PINK_D)
    Sm.paint_if(lambda x, y, z, old: y in (-7, -6), RIB)
    Sm.box(-11, -9, 8, -10, -8, 9, RIB); Sm.box(-11, -5, 8, -10, -4, 9, RIB); Sm.box(-11, -7, 8, -10, -6, 8, RIB)

    def on(x, y, z):
        r2 = (x + .5 + 4) ** 2 + (y + .5 + 2) ** 2
        return 28 ** 2 <= r2 <= 32 ** 2
    R.fill_if(on, -40, -40, 0, 40, 40, 0, YEL)
    R.fix_diagonals()
    R.flat = {YEL}
    m.part("BoxBig", B, (1.5, 0.0, 0.0)); m.part("BoxSmall", Sm, (-5.25, -3.25, 0.0)); m.part("Ring", R, (-1.0, -0.5, 0.0))
    m.meta.update(origin="bottom centre", front="-Y", neon=["Ring"])
    return m


# --------------------------------------------------------------------------------------------- exclusives
def exclusive_kunai():
    """A big winged gold kunai, point down, floating over the dark rune disc: 8 across, 13.5 tall, no pedestal.
    Parts Disc, Glow (Neon), Item."""
    m = kv.Model("Hub_ExclusivePedestal_Kunai", "Hub", "building", voxel=0.5, origin="custom", symmetric=None,
                 notes="untinted; Glow is Neon; Item is the floating kunai (spin or bob it about its own centre)")
    m.render_ground_z = 0
    d, g = m.vox(), m.vox()
    rune_cells(d, g)
    k = m.vox(odd=True)
    BLADE, CORE, BLUE = "#FFC928", "#FFF4C2", "#3D5BD9"
    z0 = 6
    for i, h in enumerate([0, 0, 1, 1, 2, 2, 3, 3, 3, 2, 1]):                        # blade, from the tip up
        k.box(-h, 0, z0 + i, h, 0, z0 + i, BLADE)
        if h >= 2:
            k.paint(-(h - 2), 0, z0 + i, h - 2, 0, z0 + i, CORE)
    z = z0 + 11
    k.box(-2, -1, z, 2, 1, z, BLUE)                                                  # guard
    k.box(0, 0, z + 1, 0, 0, z + 4, BLUE); k.paint(0, 0, z + 2, 0, 0, z + 2, BLADE)  # handle
    k.box(-2, 0, z + 5, 2, 0, z + 9, BLADE); k.carve(-1, 0, z + 6, 1, 0, z + 8)      # ring
    W = "#FFFFFF"
    k.sbox(3, 0, z, 4, 0, z + 1, W); k.sbox(5, 0, z + 1, 6, 0, z + 2, W); k.sbox(7, 0, z + 2, 7, 0, z + 3, W)   # wings
    m.part("Disc", d, (0.0, 0.0, 0.0)); m.part("Glow", g, (0.0, 0.0, 0.5)); m.part("Item", k, (0.0, 0.0, 8.0))
    m.meta.update(origin="bottom centre", front="-Y", neon=["Glow"], item={"pivot": [0, 0, 8.0]})
    return m


def exclusive_egg():
    """A big winged egg floating over the dark rune disc: 8 across, 8 tall, no pedestal. Parts Disc, Glow, Item."""
    m = kv.Model("Hub_ExclusivePedestal_Egg", "Hub", "building", voxel=0.5, origin="custom", symmetric=None,
                 notes="untinted; Glow is Neon; Item is the floating egg")
    m.render_ground_z = 0
    d, g = m.vox(), m.vox()
    rune_cells(d, g)
    e = m.vox()
    SHELL, SPOT, W = "#FFF4DC", "#FFC928", "#FFFFFF"
    e.ellipsoid(0, 0, 11, 4, 4, 5, SHELL)
    e.paint_if(lambda x, y, z, old: ((x + 8) // 2 * 3 + (y + 8) // 2 * 5 + (z // 2) * 7) % 6 == 0, SPOT)
    e.sbox(4, -1, 10, 5, 0, 11, W); e.sbox(6, -1, 11, 7, 0, 12, W); e.sbox(8, -1, 12, 8, 0, 13, W)   # wings
    m.part("Disc", d, (0.0, 0.0, 0.0)); m.part("Glow", g, (0.0, 0.0, 0.5)); m.part("Item", e, (0.0, 0.0, 5.5))
    m.meta.update(origin="bottom centre", front="-Y", neon=["Glow"], item={"pivot": [0, 0, 5.5]})
    return m


REGISTRY = {
    "Hub_KunaiShop_Stall": kunai_stall, "Hub_SellAnimals_Stall": sell_stall, "Hub_Leaderboard_Frame": leaderboard,
    "Hub_WeatherForecast_Board": weather_board, "Hub_UpdateCountdown_Board": update_board,
    "Hub_FreeGift_Chest": gift, "Hub_ExclusivePedestal_Kunai": exclusive_kunai, "Hub_ExclusivePedestal_Egg": exclusive_egg,
}
