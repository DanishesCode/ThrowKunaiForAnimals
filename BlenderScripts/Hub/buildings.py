"""Hub buildings and boards (SA-4). Sheets: ConceptSheets/Hub/Hub_<...>. Map pieces: 0.5-stud voxels,
1 stud = 1 UV unit (the chest uses 0.25 voxels, one bump per voxel). Front = -Y. Origin: bottom centre.
Even grids: the mirror plane lies between cells -1 and 0, so a box from -n to n-1 is symmetric.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv


def octo(v, x0, x1, z0, z1, y0, y1, cut, col):
    """Filled octagon in the XZ plane (upright), corners cut by `cut` cells."""
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if min(x - x0, x1 - x) + min(z - z0, z1 - z) >= cut:
                for y in range(y0, y1 + 1):
                    v.set(x, y, z, col)


def octo_flat(v, x0, x1, y0, y1, z0, z1, cut, col):
    """Filled octagon in the XY plane (lying flat)."""
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            if min(x - x0, x1 - x) + min(y - y0, y1 - y) >= cut:
                for z in range(z0, z1 + 1):
                    v.set(x, y, z, col)


def move(src, dst, cells, col=None):
    """Take cells out of one grid and put them into another part (flush Neon or stud-free faces)."""
    for c in cells:
        if c in src.c:
            dst.c[c] = col or src.c[c]
            del src.c[c]


def lantern(M, L, x0, y0, z0, w, h, frame, glow):
    """Hanging lantern on the +X side and its mirror: cap, 4 corner bars and a floor in M, the glowing body in L.
    Occupies x0..x0+w-1, y0..y0+w-1, z0..z0+h+1."""
    x1, y1 = x0 + w - 1, y0 + w - 1
    M.sbox(x0, y0, z0, x1, y1, z0, frame)
    M.sbox(x0, y0, z0 + h + 1, x1, y1, z0 + h + 1, frame)
    for (x, y) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        M.sbox(x, y, z0 + 1, x, y, z0 + h, frame)
    L.sbox(x0, y0, z0 + 1, x1, y1, z0 + h, glow)
    for c in [c for c in L.c if c in M.c]:
        del L.c[c]


# --------------------------------------------------------------------------------------------- leaderboard
def leaderboard():
    """Sheet Hub_Leaderboard_Frame, made taller: the panel is 12 x 14 studs so ranks 4 to 10 read from 25 studs.
    Parts Frame, Header, Panel; Header and Panel are blank and stud-free on the front (SurfaceGui)."""
    GOLD, GOLD2, HEAD, WOOD, WOOD_D, NAVY, RED, GREY, GREY2, BRONZE = (
        "#F8AC06", "#FEDC54", "#FEDC54", "#7C3F1E", "#5C2C15", "#2A314A", "#E32324", "#8C8DA3", "#6F7088", "#C77A12")
    m = kv.Model("Hub_Leaderboard_Frame", "Hub", "building", voxel=0.5, origin="custom")
    m.render_ground_z = 0
    F, H, P = m.vox(), m.vox(), m.vox()
    F.sbox(13, -4, 0, 18, 3, 1, GREY2); F.sbox(14, -3, 2, 17, 2, 3, GREY)           # 2-step feet
    F.sbox(14, -2, 4, 17, 1, 49, WOOD_D)                                             # posts
    F.sbox(13, -3, 50, 18, 2, 51, GOLD); F.sbox(14, -2, 52, 17, 1, 52, GOLD2)        # caps
    F.box(-14, -1, 6, 13, 1, 47, WOOD)                                               # board
    for z in range(11, 47, 6):                                                       # plank lines on the back
        F.paint(-14, 1, z, 13, 1, z, WOOD_D)
    F.box(-14, 2, 25, 13, 2, 28, WOOD_D)                                             # crossbeam on the back
    for x in range(-14, 14):
        for z in range(6, 48):
            if x < -12 or x > 11 or z < 8 or z > 45 or z in (36, 37):
                F.set(x, -2, z, GOLD); F.set(x, -3, z, GOLD)                         # gold frame, 1 stud proud
            elif z >= 38:
                H.set(x, -2, z, HEAD)
            else:
                P.set(x, -2, z, NAVY)
    H.flat = {HEAD}; P.flat = {NAVY}
    F.box(-6, -2, 48, 5, 1, 49, BRONZE)                                              # crown
    F.box(-6, -2, 50, 5, 1, 52, GOLD)
    F.sbox(4, -2, 53, 5, 1, 55, GOLD); F.box(-1, -2, 53, 0, 1, 57, GOLD)
    F.paint(-1, -2, 51, 0, -2, 51, RED)
    F.sbox(15, -1, 53, 16, 0, 61, WOOD_D)                                            # pennant poles
    F.sbox(11, 0, 57, 14, 0, 60, RED); F.sbox(9, 0, 58, 10, 0, 59, RED)              # pennants point inward
    for name, v in (("Frame", F), ("Header", H), ("Panel", P)):
        m.part(name, v, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", front="-Y",
                  panel={"size": [12, 14], "centre": [0, -1.0, 11.0], "face": "-Y, stud-free"},
                  header={"size": [12, 4], "centre": [0, -1.0, 21.0], "face": "-Y, stud-free"})
    return m


# --------------------------------------------------------------------------------------------- small boards
def _legs(F, wood, dark, gold, top):
    F.sbox(4, -2, 0, 7, 1, 1, dark)
    F.sbox(5, -1, 2, 6, 0, top, wood)
    F.sbox(4, -2, 3, 7, 1, 3, gold)


def weather_board():
    """Sheet Hub_WeatherForecast_Board. Parts Frame, Panel (sky-blue, 7 x 6 studs, stud-free front). The sun sits
    behind the cloud's right side as seen from the front, so the model is not mirrored."""
    WOOD, DARK, GOLD, SKY, WHITE, PALE, SUN = "#8D4921", "#522A1C", "#FDC314", "#2AAEFD", "#F2F1F4", "#BDE3FD", "#FFD53A"
    m = kv.Model("Hub_WeatherForecast_Board", "Hub", "prop", voxel=0.5, origin="custom", symmetric=None)
    m.render_ground_z = 0
    F, P = m.vox(), m.vox()
    _legs(F, WOOD, DARK, GOLD, 5)
    F.box(-9, -1, 6, 8, 0, 21, WOOD)
    for x in range(-7, 7):
        for z in range(8, 20):
            del F.c[(x, -1, z)]
            P.set(x, -1, z, SKY)
    P.flat = {SKY}
    for z in (6, 20):                                                                # 4 gold corner blocks
        F.sbox(7, -2, z, 8, -1, z + 1, GOLD)
    F.box(-10, -2, 22, 9, 1, 23, DARK)                                               # header beam
    F.spaint(8, -2, 22, 9, 1, 23, GOLD)
    octo(F, 0, 6, 25, 31, 0, 1, 2, SUN)                                              # sun, behind the cloud
    F.box(-7, -1, 24, 3, 0, 26, WHITE); F.box(-5, -1, 27, 1, 0, 28, WHITE); F.box(-3, -1, 29, -1, 0, 29, WHITE)
    F.paint(-7, -1, 24, 3, 0, 24, PALE)
    m.part("Frame", F, (0.0, 0.0, 0.0)); m.part("Panel", P, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", front="-Y",
                  panel={"size": [7, 6], "centre": [0, -0.5, 7.0], "face": "-Y, stud-free"})
    return m


def update_board():
    """Sheet Hub_UpdateCountdown_Board. Parts Frame, Header (purple, 8 x 2 studs), Panel (near-black, 7 x 5.5
    studs); both blank and stud-free on the front. Gold hourglass with white sand on top."""
    WOOD, DARK, GOLD, BLACK, PURPLE, WHITE = "#834626", "#5E2F1D", "#F9BA1C", "#221D26", "#814EE2", "#F9F9F9"
    m = kv.Model("Hub_UpdateCountdown_Board", "Hub", "prop", voxel=0.5, origin="custom")
    m.render_ground_z = 0
    F, H, P = m.vox(), m.vox(), m.vox()
    _legs(F, WOOD, DARK, GOLD, 5)
    F.box(-9, -1, 6, 8, 0, 24, WOOD)
    for x in range(-7, 7):
        for z in range(7, 18):
            del F.c[(x, -1, z)]
            P.set(x, -1, z, BLACK)
    for x in range(-8, 8):
        for z in range(19, 23):
            H.set(x, -2, z, PURPLE)                                                  # header stands 1 block forward
    H.flat = {PURPLE}; P.flat = {BLACK}
    for z in (6, 23):
        F.sbox(8, -2, z, 9, -1, z + 1, GOLD)
    t = 25                                                                           # hourglass
    F.box(-4, -1, t, 3, 0, t, GOLD); F.box(-4, -1, t + 7, 3, 0, t + 7, GOLD)
    F.sbox(3, -1, t + 1, 3, 0, t + 6, GOLD)
    F.box(-2, -1, t + 1, 1, 0, t + 2, WHITE); F.box(-1, -1, t + 3, 0, 0, t + 4, WHITE)
    F.box(-2, -1, t + 5, 1, 0, t + 6, WHITE)
    for name, v in (("Frame", F), ("Header", H), ("Panel", P)):
        m.part(name, v, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", front="-Y",
                  panel={"size": [7, 5.5], "centre": [0, -0.5, 6.25], "face": "-Y, stud-free"},
                  header={"size": [8, 2], "centre": [0, -1.0, 10.5], "face": "-Y, stud-free"})
    return m


# --------------------------------------------------------------------------------------------- chest
def chest():
    """Sheet Hub_FreeGift_Chest. Parts Box and Lid; the Lid's joint is the hinge at the back top edge of the box."""
    WOOD, WOOD_D, GOLD, GOLD2, RED, RED_D, DARK = "#C55C12", "#853A0E", "#FDC31C", "#FDF59C", "#DC2C27", "#A81F1F", "#3A1D0C"
    m = kv.Model("Hub_FreeGift_Chest", "Hub", "prop", voxel=0.25, origin="custom", uv="voxel")
    m.render_ground_z = 0
    B, L = m.vox(), m.vox()
    B.box(-10, -7, 0, 9, 6, 11, WOOD)
    for z in (4, 8):
        B.paint(-10, -7, z, 9, 6, z, WOOD_D)                                         # plank lines
    B.paint(-10, -7, 0, 9, 6, 1, GOLD); B.paint(-10, -7, 10, 9, 6, 11, GOLD)         # rims
    for y in (-7, 5):
        B.spaint(8, y, 0, 9, y + 1, 11, GOLD)                                        # corner posts
    B.paint(-2, -7, 0, 1, 6, 11, RED)                                                # ribbon
    B.box(-3, -8, 6, 2, -8, 11, GOLD); B.paint(-3, -8, 6, 2, -8, 6, GOLD2)           # lock plate
    B.paint(-1, -8, 8, 0, -8, 9, DARK); B.paint(-1, -8, 7, 0, -8, 7, DARK)
    for (y0, y1, z0, z1) in ((-7, 6, 12, 14), (-6, 5, 15, 16), (-4, 3, 17, 18)):     # arched lid
        L.box(-10, y0, z0, 9, y1, z1, WOOD)
        L.spaint(8, y0, z0, 9, y1, z1, GOLD)
        L.paint(-2, y0, z0, 1, y1, z1, RED)
    L.paint_if(lambda x, y, z, old: z == 12 and old == WOOD, GOLD)
    L.paint_if(lambda x, y, z, old: z == 16 and old == WOOD, WOOD_D)
    L.box(-2, -2, 19, 1, 1, 21, RED)                                                 # bow: knot and 2 hollow loops
    L.sbox(2, -1, 19, 6, 0, 23, RED); L.scarve(3, -1, 20, 5, 0, 22)
    L.spaint(2, -1, 19, 6, 0, 19, RED_D)
    m.part("Box", B, (0.0, 0.0, 0.0))
    m.part("Lid", L, joint_cells=(0, 7, 12))
    m.meta.update(origin="bottom centre", front="-Y", hinge="Lid joint = back top edge of the Box; open by turning "
                  "the Lid about the X axis through its joint (top swings back)")
    return m


# --------------------------------------------------------------------------------------------- pedestals
def pedestal_kunai():
    """Sheet Hub_ExclusivePedestal_Kunai: 3-tier square plinth, gold corners and bands, glowing cyan line, tall
    upright gold ring on 2 feet, empty. Parts Pedestal, Glow (Neon). Bronze square studs replace the sheet's plus
    shapes, which read as crosses."""
    DARK, GREY, GOLD, BRONZE, CYAN = "#464D63", "#74778A", "#FDC224", "#DB7C04", "#5BECFB"
    m = kv.Model("Hub_ExclusivePedestal_Kunai", "Hub", "prop", voxel=0.5, origin="custom")
    m.render_ground_z = 0
    P, G = m.vox(), m.vox()
    P.box(-6, -4, 0, 5, 3, 1, DARK)
    for y in (-4, 2):
        P.spaint(4, y, 0, 5, y + 1, 1, GOLD)                                         # corner caps
    P.box(-5, -3, 2, 4, 2, 5, GREY)
    P.paint(-5, -3, 2, 4, 2, 2, GOLD); P.paint(-5, -3, 5, 4, 2, 5, GOLD)             # 2 gold bands
    move(P, G, [(x, y, 4) for x in range(-5, 5) for y in range(-3, 3) if x in (-5, 4) or y in (-3, 2)], CYAN)
    P.box(-4, -2, 6, 3, 1, 7, DARK)
    P.sbox(2, -1, 8, 3, 0, 8, GOLD)                                                  # 2 feet
    octo(P, -5, 4, 9, 18, -1, 0, 2, GOLD)                                            # ring, opening 6 x 6
    for x in range(-3, 3):
        for z in range(11, 17):
            if min(x + 3, 2 - x) + min(z - 11, 16 - z) >= 1:
                P.carve(x, -1, z, x, 0, z)
    for (x0, z0) in ((-1, 9), (-1, 17), (-5, 13), (3, 13)):                          # 4 bronze studs
        P.paint(x0, -1, z0, x0 + 1, 0, z0 + 1, BRONZE)
    m.part("Pedestal", P, (0.0, 0.0, 0.0)); m.part("Glow", G, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", front="-Y", neon=["Glow"],
                  display={"centre": [0, 0, 7.0], "note": "middle of the ring opening, 3 x 3 studs"})
    return m


def pedestal_egg():
    """Sheet Hub_ExclusivePedestal_Egg: 2-tier octagon base, gold trim, glowing pink line, gold cushion cup and
    4 identical gold claws a quarter turn apart. Parts Pedestal, Glow (Neon)."""
    DARK, LIGHT, GOLD, GOLD_D, PINK = "#6A4D9C", "#7454AC", "#FBBB0D", "#D99A06", "#FB8CF4"
    m = kv.Model("Hub_ExclusivePedestal_Egg", "Hub", "prop", voxel=0.5, origin="custom")
    m.render_ground_z = 0
    P, G = m.vox(), m.vox()
    octo_flat(P, -7, 6, -7, 6, 0, 2, 4, DARK)
    octo_flat(P, -7, 6, -7, 6, 3, 3, 4, GOLD)
    octo_flat(P, -6, 5, -6, 5, 4, 6, 3, LIGHT)
    ring = [(x, y, 5) for (x, y, z) in P.c if z == 5 and
            any((x + a, y + b, 5) not in P.c for a in (-1, 0, 1) for b in (-1, 0, 1))]
    move(P, G, ring, PINK)
    octo_flat(P, -4, 3, -4, 3, 7, 8, 2, GOLD)
    P.carve(-2, -2, 8, 1, 1, 8)                                                      # the cup's dish
    P.paint(-2, -2, 7, 1, 1, 7, GOLD_D)
    claw = m.vox()
    claw.box(4, -1, 7, 5, 0, 8, GOLD); claw.box(5, -1, 9, 6, 0, 12, GOLD)
    claw.box(4, -1, 13, 5, 0, 14, GOLD); claw.box(3, -1, 15, 4, 0, 15, GOLD_D)
    for k in range(4):
        P.add(claw.copy().rot90(k))
    m.part("Pedestal", P, (0.0, 0.0, 0.0)); m.part("Glow", G, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", front="-Y", neon=["Glow"],
                  display={"centre": [0, 0, 4.0], "note": "the egg stands in the cup, between the 4 claws"})
    return m


# --------------------------------------------------------------------------------------------- kunai stall
def kunai_stall():
    """Sheet Hub_KunaiShop_Stall: deck, dark corner posts, counter, striped awning with a scalloped edge, navy
    stepped roof, 2 red lanterns, back rack with 5 kunais, sign board with a kunai emblem. Closed back and sides.
    Parts Stall, Lantern (Neon). The emblem points left, so the model is not mirrored."""
    WOOD, WOOD_D, DARK, RED, CREAM, GOLD, NAVY, NAVY2, STEEL, STEEL_L, GRIP = (
        "#955226", "#753E1B", "#542A15", "#D62D22", "#FAECD4", "#FCC314", "#3D4253", "#2E3242", "#C2C3C6", "#E4E5E8",
        "#3A3A46")
    m = kv.Model("Hub_KunaiShop_Stall", "Hub", "building", voxel=0.5, origin="custom", symmetric=None)
    m.render_ground_z = 0
    S, L = m.vox(), m.vox()
    S.box(-14, -8, 0, 13, 7, 1, WOOD)                                                # deck
    for y in (-8, -4, 0, 4):
        S.paint(-14, y, 1, 13, y, 1, WOOD_D)
    S.paint(-14, -8, 0, 13, -8, 0, WOOD_D)
    S.box(-12, 5, 2, 11, 6, 21, WOOD)                                                # back wall
    for z in (6, 11, 16):
        S.paint(-12, 6, z, 11, 6, z, WOOD_D); S.paint(-12, 5, z, 11, 5, z, WOOD_D)
    S.sbox(11, -4, 2, 12, 4, 21, WOOD)                                               # side walls
    for z in (6, 11, 16):
        S.spaint(11, -4, z, 12, 4, z, WOOD_D)
    S.sbox(11, -7, 2, 13, -5, 21, DARK); S.sbox(11, 5, 2, 13, 7, 21, DARK)           # corner posts
    S.box(-10, -7, 2, 9, -5, 6, WOOD); S.paint(-10, -7, 4, 9, -7, 4, WOOD_D)         # counter
    S.box(-10, -8, 7, 9, -4, 7, DARK)
    S.box(-10, 3, 19, 9, 4, 20, DARK)                                                # rack bar and 5 kunais
    for x0 in (-10, -6, -1, 4, 8):
        S.box(x0, 4, 17, x0 + 1, 4, 18, GRIP)
        S.box(x0, 4, 14, x0 + 1, 4, 16, RED)
        S.box(x0 - 1, 4, 13, x0 + 2, 4, 13, GRIP)
        S.box(x0, 4, 9, x0 + 1, 4, 12, STEEL); S.paint(x0, 4, 9, x0 + 1, 4, 9, STEEL_L)
    S.box(-14, -8, 22, 13, 7, 23, NAVY)                                              # roof
    S.box(-13, -6, 24, 12, 6, 25, NAVY2); S.box(-12, -4, 26, 11, 5, 27, NAVY)
    S.box(-14, -1, 28, 13, 1, 29, NAVY2); S.sbox(12, -1, 30, 13, 1, 30, NAVY2)

    def stripe(x, y, z):
        return RED if ((x + 14) // 4) % 2 == 0 else CREAM
    S.fill_if(lambda x, y, z: True, -14, -10, 21, 13, -9, 22, stripe)                # awning, 2 steps down
    S.fill_if(lambda x, y, z: True, -14, -12, 20, 13, -11, 21, stripe)
    S.fill_if(lambda x, y, z: (x + 14) % 4 in (1, 2), -14, -12, 19, 13, -12, 19, stripe)   # scalloped edge
    S.box(-8, -9, 23, 7, -9, 30, WOOD)                                               # sign board
    for (x, z) in ((-8, 23), (6, 23), (-8, 29), (6, 29)):
        S.paint(x, -9, z, x + 1, -9, z + 1, GOLD)
    S.paint(3, -9, 25, 5, -9, 28, GRIP); S.paint(4, -9, 26, 4, -9, 27, WOOD)         # emblem: ring,
    S.paint(1, -9, 26, 2, -9, 27, RED)                                               # grip,
    S.paint(-1, -9, 25, 0, -9, 28, STEEL); S.paint(-4, -9, 26, -2, -9, 27, STEEL)    # blade pointing left
    S.paint(-5, -9, 26, -5, -9, 27, STEEL_L)
    S.sbox(14, -6, 22, 15, -5, 22, DARK)                                             # lantern arms
    lantern(S, L, 14, -7, 15, 3, 4, GOLD, RED)
    S.sbox(14, -6, 20, 15, -5, 21, DARK)
    m.part("Stall", S, (0.0, 0.0, 0.0)); m.part("Lantern", L, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", front="-Y", neon=["Lantern"],
                  keeper={"stand": [0, 0.25, 1.0], "note": "on the deck behind the counter, facing -Y"},
                  counter={"top": 4.0, "front_y": -4.0})
    return m


# --------------------------------------------------------------------------------------------- sell stall
def sell_stall():
    """Sheet Hub_SellAnimals_Stall: plank deck, 4 dark posts, 3-step red roof with white trim, gold paw medallion,
    counter with a gold scale, 3 straw crates on the left, green 2-rail gate on the right. Open sides."""
    WOOD, WOOD_D, DARK, RED, RED_D, WHITE, GOLD, GOLD_D, GREEN, GREEN_D, PAW, STRAW = (
        "#A35E2B", "#844A20", "#733C18", "#DD2B24", "#B92320", "#F6F3F2", "#FBBC17", "#D99A06", "#569512", "#437510",
        "#7A4420", "#F3D25A")
    m = kv.Model("Hub_SellAnimals_Stall", "Hub", "building", voxel=0.5, origin="custom", symmetric=None)
    m.render_ground_z = 0
    S = m.vox()
    S.box(-12, -6, 0, 11, 5, 1, WOOD)
    for y in (-6, -2, 2):
        S.paint(-12, y, 1, 11, y, 1, WOOD_D)
    S.paint(-12, -6, 0, 11, -6, 0, WOOD_D)
    S.sbox(9, -5, 2, 10, -4, 17, DARK); S.sbox(9, 3, 2, 10, 4, 17, DARK)             # posts
    S.box(-13, -7, 18, 12, 6, 19, RED); S.paint(-13, -7, 18, 12, 6, 18, RED_D)       # roof, 3 steps
    S.paint(-13, -7, 18, 12, -7, 19, WHITE)
    S.box(-11, -5, 20, 10, 4, 21, RED); S.paint(-11, -5, 20, 10, 4, 20, RED_D)
    S.box(-8, -3, 22, 7, 2, 23, RED); S.paint(-8, -3, 22, 7, 2, 22, RED_D)
    S.sbox(1, -1, 24, 2, 0, 25, DARK)                                                # medallion on 2 posts
    octo(S, -5, 4, 26, 35, -1, 0, 3, GOLD)
    S.box(-2, -2, 28, 1, -2, 30, PAW)                                                # paw: pad and 3 toes
    for x0, z0 in ((-4, 32), (-1, 33), (2, 32)):
        S.box(x0, -2, z0, x0 + 1, -2, z0 + 1, PAW)
    S.box(-3, -6, 2, 2, -4, 7, WOOD); S.paint(-3, -6, 4, 2, -6, 4, WOOD_D)           # counter
    S.box(-4, -6, 8, 3, -3, 8, DARK)
    S.box(-1, -5, 9, 0, -5, 13, GOLD); S.box(-4, -5, 13, 3, -5, 13, GOLD)            # scale
    S.set(-4, -5, 12, GOLD_D); S.set(3, -5, 12, GOLD_D)
    S.box(-5, -5, 11, -3, -5, 11, GOLD); S.box(2, -5, 11, 4, -5, 11, GOLD)
    for (y0, z0) in ((-5, 2), (-1, 2), (-3, 7)):                                     # 3 straw crates, on the left
        S.box(-8, y0, z0, -5, y0 + 3, z0 + 3, WOOD)
        for x in (-8, -5):
            for y in (y0, y0 + 3):
                S.paint(x, y, z0, x, y, z0 + 3, DARK)
        S.paint(-8, y0, z0, -5, y0 + 3, z0, DARK)
        S.box(-8, y0, z0 + 4, -5, y0 + 3, z0 + 4, STRAW)
    S.set(-8, -5, 7, STRAW); S.set(-6, -5, 7, STRAW); S.set(-8, 2, 7, STRAW); S.set(-6, 2, 7, STRAW)
    S.set(-8, -3, 12, STRAW); S.set(-6, -1, 12, STRAW)
    S.box(10, -3, 5, 10, 2, 6, GREEN); S.box(10, -3, 10, 10, 2, 11, GREEN)           # gate, on the right
    S.box(10, -1, 4, 10, 0, 12, GREEN_D)
    m.part("Stall", S, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", front="-Y", counter={"top": 4.5, "front_y": -3.0})
    return m


# --------------------------------------------------------------------------------------------- mutation forge
def portal():
    """Sheet Hub_MutationForge_Portal: dark blue arched shell with an alcove, gold stepped arch frame with 5 cyan
    blocks, big octagon gem in a gold ring, 2 side gems, gold finial and knobs, snow on the roof steps, ice
    crystals and snow piles at the sides, front platform with a glowing ring. Parts Portal, Glow (Neon)."""
    BLUE, BLUE_D, GOLD, GOLD_D, CYAN, ICE, ICE_L, SNOW = (
        "#1533AC", "#0D2484", "#FBC304", "#E6A402", "#7CF5FD", "#8FE6F5", "#D4ECFC", "#EEF6FF")
    m = kv.Model("Hub_MutationForge_Portal", "Hub", "building", voxel=0.5, origin="custom")
    m.render_ground_z = 0
    P, G = m.vox(), m.vox()
    P.box(-16, -8, 0, 15, 8, 1, BLUE_D)                                              # foot
    P.box(-14, -6, 2, 13, 7, 27, BLUE)                                               # shell, stepping in
    P.box(-12, -6, 28, 11, 7, 33, BLUE); P.box(-10, -6, 34, 9, 7, 37, BLUE)
    P.box(-7, -5, 38, 6, 6, 40, BLUE_D)
    P.box(-9, -14, 0, 8, -9, 1, BLUE_D)                                              # front platform
    P.paint(-9, -14, 1, 8, -14, 1, GOLD)

    def opening(x, z):
        a = x if x >= 0 else -1 - x
        return z >= 2 and ((a <= 6 and z <= 17) or (a <= 5 and z <= 19) or (a <= 3 and z <= 20))

    def outer(x, z):
        a = x if x >= 0 else -1 - x
        return z >= 2 and ((a <= 8 and z <= 19) or (a <= 7 and z <= 21) or (a <= 5 and z <= 22))
    for x in range(-9, 9):
        for z in range(2, 23):
            if opening(x, z):
                P.carve(x, -6, z, x, 1, z)                                           # alcove, 4 studs deep
            elif outer(x, z):
                P.set(x, -7, z, GOLD)                                                # arch frame, 1 block proud
    P.paint(-8, 2, 2, 7, 2, 21, BLUE_D)                                              # darker back wall
    for (x0, z0) in ((-1, 21), (4, 20), (-6, 20), (7, 10), (-9, 10)):               # 5 cyan blocks on the arch,
        G.box(x0, -8, z0, x0 + 1, -8, z0 + 1, CYAN)                                  # 1 block proud of the gold
    octo(P, -5, 4, 25, 34, -8, -7, 3, GOLD)                                          # big gem in a gold ring
    gem = []
    for x in range(-3, 3):
        for z in range(27, 33):
            if min(x + 3, 2 - x) + min(z - 27, 32 - z) >= 2:
                gem.append((x, -8, z))
    move(P, G, gem, CYAN)
    P.sbox(8, -7, 23, 11, -7, 26, GOLD)                                              # 2 side gems
    move(P, G, [(x, -7, z) for x in (9, 10, -11, -10) for z in (24, 25)], CYAN)
    P.sbox(12, -4, 28, 13, 7, 28, SNOW); P.sbox(10, -4, 34, 11, 7, 34, SNOW)         # snow on the steps
    P.sbox(7, -6, 38, 9, 7, 38, SNOW); P.box(-7, -5, 41, 6, 6, 41, SNOW)
    P.sbox(12, -6, 28, 13, -5, 29, GOLD); P.sbox(10, -6, 34, 11, -5, 35, GOLD)       # gold knobs
    P.box(-2, -1, 41, 1, 2, 43, GOLD); P.box(-1, 0, 44, 0, 1, 47, GOLD_D)            # finial
    for (x0, y0, z0, z1, col) in ((14, -5, 2, 13, ICE), (16, -4, 0, 8, ICE_L), (14, -7, 2, 7, ICE_L),
                                  (14, 1, 2, 10, ICE), (16, 2, 0, 5, ICE_L)):         # crystals
        P.sbox(x0, y0, z0, x0 + 1, y0 + 1, z1, col)
        P.spaint(x0, y0, z1, x0 + 1, y0 + 1, z1, SNOW)
    P.sbox(10, -11, 0, 14, -9, 0, SNOW); P.sbox(11, -10, 1, 13, -9, 1, SNOW)         # snow piles
    ring = [(x, y, 1) for x in range(-5, 5) for y in range(-13, -9) if x in (-5, 4) or y in (-13, -10)]
    move(P, G, ring, CYAN)                                                           # glowing ring on the platform
    P.paint(-2, -12, 1, 1, -11, 1, GOLD)
    m.part("Portal", P, (0.0, 0.0, 0.0)); m.part("Glow", G, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", front="-Y", neon=["Glow"],
                  alcove={"width": 7, "height": 9, "depth": 4, "floor": 1.0},
                  platform={"centre": [0, -5.75, 1.0], "size": [9, 3]})
    return m


# --------------------------------------------------------------------------------------------- torii
def torii():
    """Sheet Hub_AFKDojo_ToriiGate: opening 11 wide and 15 high, red pillars on 2-step black feet with a gold
    band, lower beam passing 2 studs beyond the pillars, upper beam with a black cap stepping up at the ends,
    blank gold-framed plaque on the front, straw rope with 3 white tags, a yellow lantern on each outer side.
    Parts Torii, Plaque (stud-free front), Lantern (Neon)."""
    RED, RED_D, GOLD, BLACK, CREAM, GLOW, STRAW = "#CC2E25", "#B4241D", "#FBBB0D", "#332C35", "#F7ECDD", "#FEF47D", "#E2C58A"
    m = kv.Model("Hub_AFKDojo_ToriiGate", "Hub", "building", voxel=0.5, origin="custom")
    m.render_ground_z = 0
    T, Q, L = m.vox(), m.vox(), m.vox()
    T.sbox(10, -4, 0, 17, 3, 1, BLACK); T.sbox(11, -3, 2, 16, 2, 3, BLACK)           # feet
    T.sbox(11, -3, 4, 16, 2, 5, GOLD)
    T.sbox(11, -3, 6, 16, 2, 37, RED)                                                # pillars
    T.box(-21, -2, 30, 20, 1, 33, RED_D)                                             # lower beam
    T.box(-3, -3, 34, 2, 2, 37, RED)                                                 # centre strut
    T.box(-22, -3, 38, 21, 2, 40, RED)                                               # upper beam
    T.box(-23, -4, 41, 22, 3, 42, BLACK)                                             # black cap, stepping up
    T.sbox(19, -4, 43, 22, 3, 43, BLACK); T.sbox(21, -4, 44, 22, 3, 44, BLACK)
    T.spaint(22, -4, 41, 22, 3, 44, GOLD)
    T.box(-4, -4, 31, 3, -3, 40, GOLD)                                               # plaque frame, front only
    move(T, Q, [(x, -4, z) for x in range(-3, 3) for z in range(32, 40)], CREAM)
    Q.flat = {CREAM}
    T.sbox(7, -1, 28, 10, 0, 29, STRAW); T.sbox(3, -1, 27, 6, 0, 28, STRAW)          # rope, sagging
    T.box(-3, -1, 26, 2, 0, 27, STRAW)
    T.box(-1, -1, 22, 0, -1, 25, CREAM)                                              # 3 tags
    T.sbox(4, -1, 25, 5, -1, 26, CREAM); T.sbox(5, -1, 23, 6, -1, 24, CREAM)
    T.sbox(18, -1, 29, 19, 0, 29, BLACK)                                             # lantern hangers
    lantern(T, L, 17, -2, 22, 4, 5, BLACK, GLOW)
    for name, v in (("Torii", T), ("Plaque", Q), ("Lantern", L)):
        m.part(name, v, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", front="-Y", neon=["Lantern"], opening={"width": 11, "height": 15},
                  plaque={"size": [3, 4], "centre": [0, -2.0, 18.0], "face": "-Y, stud-free"})
    return m


# The stalls, boards, leaderboard, gift and exclusives were restyled to the Throw Axe frames: see shops.py.
REGISTRY = {"Hub_MutationForge_Portal": portal, "Hub_AFKDojo_ToriiGate": torii}
