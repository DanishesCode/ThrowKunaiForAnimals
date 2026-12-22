"""Corridor kit besides the walls (SA-4): biome gate, max-range emitter post, floor strip, rim tile.

Map pieces: voxels of 0.5 or 1 stud so that every stud bump sits on a voxel (1 stud = 1 UV unit = 2 x 2 bumps).
Origins are given in each model's meta["origin"]; layouts use them directly.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

LIGHT = "#FFFFFF"


def gate():
    """Sheet: Corridor_BiomeDivider_Gate. 90 wide, 34 high, opening 68 wide and 24 high. Origin: bottom centre."""
    ICE, ICE2, FOOT, BEAM, RED, GOLD, CREAM, GLOW = ("#95D1F9", "#5293DE", "#2B2735", "#424355", "#D9332C",
                                                     "#F9BA2B", "#F5E9C2", "#FEFDAC")
    m = kv.Model("Corridor_BiomeDivider_Gate", "Corridor", "building", voxel=1.0, origin="custom")
    m.render_ground_z = 0
    P, B, Q, G = m.vox(), m.vox(), m.vox(), m.vox()
    P.sbox(34, -4, 0, 44, 3, 2, FOOT)                          # dark stone feet
    P.sbox(36, -3, 3, 44, 2, 23, ICE)                          # pillars 9 wide, 6 deep
    for z0 in (6, 15):
        for y in (-3, 2):                                      # darker inset panels, front and back
            P.spaint(37, y, z0, 43, y, z0 + 6, ICE2)
            for dz, row in enumerate(("01110", "11111", "01110", "10001", "01010")):   # pale paw print
                for dx, on in enumerate(row):
                    if on == "1":
                        for sx in (1, -1):         # painted on both pillars; the paw itself is mirror-symmetric
                            xx = (38 + dx) if sx == 1 else -(38 + dx) - 1
                            if (xx, y, z0 + 1 + dz) in P.c:
                                P.c[(xx, y, z0 + 1 + dz)] = ICE
    P.sbox(34, -4, 24, 44, 3, 25, ICE2)                        # wider cap
    P.sbox(33, -1, 21, 35, 0, 21, FOOT); P.sbox(33, -1, 20, 33, 0, 20, FOOT)   # lantern bracket, inner side
    P.sbox(31, -2, 19, 34, 1, 19, GOLD); P.sbox(31, -2, 15, 34, 1, 15, GOLD)   # lantern top and bottom
    for (x, y) in ((31, -2), (34, -2), (31, 1), (34, 1)):
        P.sbox(x, y, 16, x, y, 18, GOLD)
    G.sbox(31, -2, 16, 34, 1, 18, GLOW)                        # glowing panes (Neon in Studio)
    for c in [c for c in G.c if c in P.c]:
        del G.c[c]
    B.box(-39, -2, 26, 38, 1, 28, BEAM)                        # dark beam
    B.box(-45, -3, 29, 44, 2, 30, RED)                         # red beam, stepping up at the ends like a torii
    B.sbox(39, -3, 31, 44, 2, 32, RED); B.sbox(42, -3, 33, 44, 2, 33, RED)
    B.box(-5, -4, 22, 4, 3, 31, GOLD)                          # gold plaque frame
    for y in (-4, 3):                                          # blank cream plaque, front and back, no studs
        for x in range(-4, 4):
            for z in range(23, 31):
                del B.c[(x, y, z)]
                Q.set(x, y, z, CREAM)
    Q.flat = {CREAM}
    for name, v in (("Pillars", P), ("Beam", B), ("Plaque", Q), ("Glow", G)):
        m.part(name, v, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre, on the corridor floor", opening={"width": 68, "height": 24},
                  plaque={"size": [8, 8], "centre": [0, 0, 27], "faces": "-Y and +Y, stud-free"},
                  neon=["Glow"])
    return m


def emitter():
    """Sheet: Corridor_MaxRange_EmitterPosts. One post, lens toward -Y. Origin: bottom centre."""
    DK, D2, ST, RED, PINK, YEL = "#34354B", "#252333", "#4D5473", "#FE4B3F", "#FE6C5C", "#F6B221"
    m = kv.Model("Corridor_MaxRange_EmitterPosts", "Corridor", "prop", voxel=0.5, odd=True, origin="custom")
    m.render_ground_z = 0
    S, G = m.vox(), m.vox()
    S.box(-6, -6, 0, 6, 6, 3, DK); S.paint(-6, -6, 0, 6, 6, 0, D2)       # foot, 2 steps
    S.spaint(4, -6, 1, 6, -4, 3, YEL); S.spaint(4, 4, 1, 6, 6, 3, YEL)   # yellow corner blocks
    S.box(-4, -4, 4, 4, 4, 5, DK)
    S.box(-2, -2, 6, 2, 2, 44, D2)                             # column
    bands = (14, 25, 36)
    for z0 in bands:
        S.box(-3, -3, z0, 3, 3, z0 + 1, ST)                    # steel bands
    S.box(-4, -4, 46, 4, 4, 55, DK); S.box(-3, -3, 45, 3, 3, 45, DK); S.box(-3, -3, 56, 3, 3, 56, DK)   # head
    S.sbox(5, -2, 48, 5, 2, 53, ST)                            # side plates
    for z in range(6, 45):                                     # red strip down the front
        if not any(z0 <= z <= z0 + 1 for z0 in bands):
            del S.c[(0, -2, z)]
            G.set(0, -2, z, RED)

    def lens(x, y, z):
        r = math.hypot(x, z - 50.5)
        return "#FFB9A6" if r < 1.2 else PINK if r < 2.3 else RED
    G.disc("y", -6, 0.5, 51.0, 3.2, lens, thick=2)             # round lens, 2 blocks proud
    G.sbox(3, -1, 57, 3, 1, 58, PINK); G.sbox(3, 0, 59, 3, 1, 59, PINK)  # fins
    m.part("Post", S, (0.0, 0.0, 0.0)); m.part("Glow", G, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre", neon=["Glow"], use="one each side of the corridor, lenses facing in")
    return m


def floor():
    """Lane floor strip: 90 wide (the whole lane) x 30 long x 1 thick. The two-tone checker (5-stud squares) is the
    greyscale checker tile: part Floor is white, tint it with the biome's floor colour, ColorMap = CheckerTile.png
    (1 tile = 10 studs). Origin: top centre (so it sits at the floor height)."""
    m = kv.Model("Corridor_Floor_Strip", "Corridor", "tile", voxel=1.0, origin="custom")
    m.render_ground_z = -1
    v = m.vox()
    v.box(-45, -15, -1, 44, 14, -1, LIGHT)
    v.tex = "checker"; v.uv_scale = 1.0 / 10.0
    m.part("Floor", v, (0.0, 0.0, 0.0))
    m.tints["Floor"] = "#7FD63F"
    m.meta.update(origin="top centre", checker={"parts": ["Floor"], "tile_studs": 10, "square_studs": 5},
                  second_tone="tint x 0.62", use="4 per biome along Z; the middle 50 studs stay clear")
    return m


def rim():
    """Rim tile for the hub-level strips beside the corridor: 34 wide x 30 long x 4 thick. Covers X 51..85 next to
    the wall tops (X 45..51). Parts: Grass (top stud layer) and Dirt, both tintable like the walls.
    Origin: top centre."""
    m = kv.Model("Corridor_Rim_Tile", "Corridor", "tile", voxel=1.0, origin="custom")
    m.render_ground_z = -4
    g, d = m.vox(), m.vox()

    def gtone(x, y, z):
        ax = min(x + 17, 16 - x) // 2
        return "#8AC9DE" if (ax * 7 + ((y + 15) // 2) * 13 + (ax * ((y + 15) // 2)) % 3) % 10 < 3 else LIGHT
    g.fill_if(lambda x, y, z: True, -17, -15, -1, 16, 14, -1, gtone)
    d.fill_if(lambda x, y, z: True, -17, -15, -4, 16, 14, -2,
              lambda x, y, z: LIGHT if (min(x + 17, 16 - x) // 3 + (y + 15) // 3) % 2 == 0 else "#A5A2BE")
    m.part("Grass", g, (0.0, 0.0, 0.0)); m.part("Dirt", d, (0.0, 0.0, 0.0))
    m.tints.update(Grass="#5CC61E", Dirt="#854D33")
    m.meta.update(origin="top centre", use="centre X = +-68, top Y = 0, 4 per biome side")
    return m


def edge_hill():
    """Low stepped grass hill that closes the outer edge of the rims and the hub's south side, so no void shows
    from the hub. 30 long, 10 deep, 7 to 9 high, about 150 tris. Front (-Y) faces the play area; the ends are
    flush and the heights mirror, so copies tile along a line. Parts Wall (dirt) and Grass, stored light and
    tinted per biome like the corridor walls. Origin: bottom centre of the footprint."""
    LIGHT = "#FFFFFF"
    m = kv.Model("Corridor_Edge_Hill", "Corridor", "wall", voxel=1.0, origin="custom",
                 notes="tinted parts: Wall, Grass (stored light)")
    m.render_ground_z = 0
    D, Gr = m.vox(), m.vox()
    tops = (7, 9, 8)                                           # back step height per 5-stud chunk, mirrored
    for x in range(-15, 15):
        a = x if x >= 0 else -1 - x
        for y in range(-5, 5):
            h = 3 if y <= -3 else (5 if y <= 0 else tops[2 - a // 5])
            for z in range(h):
                (Gr if z >= min(h - 3, 4) else D).set(x, y, z, LIGHT)   # grass steps overlap by a block
    m.part("Wall", D, (0.0, 0.0, 0.0)); m.part("Grass", Gr, (0.0, 0.0, 0.0))
    m.tints["Wall"] = "#854D33"; m.tints["Grass"] = "#5CC61E"
    m.meta.update(origin="bottom centre", front="-Y (the low step)", size=[30, 10, 9],
                  use="outer rim edge: X = +/-90, yaw 90 on the right and 270 on the left, every 30 studs")
    return m


REGISTRY = {"Corridor_BiomeDivider_Gate": gate, "Corridor_MaxRange_EmitterPosts": emitter,
            "Corridor_Floor_Strip": floor, "Corridor_Rim_Tile": rim, "Corridor_Edge_Hill": edge_hill}
