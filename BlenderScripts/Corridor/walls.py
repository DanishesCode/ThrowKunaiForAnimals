"""Lane wall modules in the Throw Axe look (SA-4). Reference: MapReferences/ThrowAxe_Frames (99, 101, 143).

A module is 30 wide, 43 high (lane floor Y -28 to the plateau at Y 15) and 12 deep; its green top is the first
terrace of the rim. 4 fill one 120-stud biome side. Origin: bottom centre of the wall FACE; the face looks to -Y
(Roblox -Z), the frame and the grass stand 1 to 2 studs proud of it.
The checker is NOT geometry: Wall and Grass are stored white and carry the greyscale checker tile
(StudioBuilders/map/CheckerTile.png) as ColorMap of their Tint, 3-stud squares. Frame is tinted with the plain stud
tile. Cave is baked black.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv
from terrace import CAP, DRIPS, checker, cap

W, H, D = 30, 43, 12
FARM = {"Wall": "#854D33", "Grass": "#5CC61E", "Frame": "#75BCF3"}
LIGHT = "#FFFFFF"
FRAME_DARK = "#F2E2E6"
CAVE = "#06080D"


def _half_width(z):
    """Half width of the doorway at height z: 14 wide, 21 high, 4 steps toward the top (about half the wall,
    as in Throw Axe)."""
    if z < 0 or z > 20:
        return 0
    return 7 if z <= 12 else 6 if z <= 15 else 5 if z <= 17 else 4 if z <= 19 else 3


def _in_open(x, z):
    hw = _half_width(z)
    return hw > 0 and -hw <= x <= hw - 1


def _near_open(x, z, r):
    return any(_in_open(x + dx, z + dz) for dx in range(-r, r + 1) for dz in range(-r, r + 1))


def wall(id, arch=True):
    m = kv.Model(id, "Corridor", "wall", voxel=1.0, origin="custom", symmetric=None,
                 notes="Wall and Grass are white: tint them, ColorMap = CheckerTile.png; Frame: tint, stud tile; Cave black")
    wall_v, grass = checker(m.vox(), top=False), checker(m.vox(), top=False)
    frame = m.vox(); cave = m.vox()
    x0, x1 = -W // 2, W // 2 - 1
    top = H - CAP                                       # first grass row
    for x in range(x0, x1 + 1):
        for y in range(0, D):
            for z in range(0, top):
                if arch:
                    if y <= 3 and _in_open(x, z):
                        continue                        # the recess
                    if (y <= 3 and _near_open(x, z, 1)) or (y == 4 and _near_open(x, z, 1)):
                        cave.set(x, y, z, CAVE)         # black lining and back wall
                        continue
                wall_v.set(x, y, z, LIGHT)
    if arch:
        cave.box(-8, 0, -1, 7, 4, -1, CAVE)             # recess floor, 1 stud under the lane floor level
        for x in range(-11, 11):
            for z in range(0, 25):
                if not _in_open(x, z) and _near_open(x, z, 2):
                    frame.set(x, -1, z, FRAME_DARK if _near_open(x, z, 1) else LIGHT)
        for z, hw in ((21, 2), (22, 3), (23, 4), (24, 3), (25, 2)):  # stepped diamond keystone, 2 studs proud
            frame.box(-hw, -2, z, hw - 1, -1, z, LIGHT)
        frame.box(-1, -2, 23, 0, -2, 23, FRAME_DARK)
        m.meta["cave_anchor"] = [0.0, 2.0, 0.0]          # Blender x, y, z from the origin: centre of the recess floor
        m.meta["doorway"] = {"width": 14, "height": 21, "depth": 4}
    cap(grass, x0, x1, 0, D - 1, H, DRIPS[30])
    grass.uv_offset = (0.0, 0.0, -1.0)                  # 43 is not a multiple of 3: the green squares end at the top
    cave.flat = {CAVE}
    parts = [("Wall", wall_v), ("Grass", grass)] + ([("Frame", frame), ("Cave", cave)] if arch else [])
    for name, v in parts:
        m.part(name, v, joint=(0.0, 0.0, 0.0))
        if name in FARM:
            m.tints[name] = FARM[name]
    m.render_ground_z = 0.0
    m.meta.update(tile_width=W, face_plane="y = 0", body_depth=D, height=H,
                  checker={"parts": ["Wall", "Grass"], "tile_studs": 6, "square_studs": 3})
    return m


def pole():
    """Slim white pole that marks a biome border: one against each wall. 1.5 x 1.5 x 43, origin bottom centre."""
    m = kv.Model("Corridor_BiomeDivider_Pole", "Corridor", "prop", voxel=0.5, odd=True, origin="custom",
                 notes="untinted; baked white")
    v = m.vox()
    v.box(-1, -1, 0, 1, 1, 85, "#F4F6FA")
    v.flat = {"#F4F6FA"}
    m.part("Pole", v, (0.0, 0.0, 0.0))
    m.render_ground_z = 0.0
    m.meta.update(origin="bottom centre", use="X +-44.5 at every biome border, bottom Y -28")
    return m


REGISTRY = {
    "Corridor_Wall_SpawnArch": lambda: wall("Corridor_Wall_SpawnArch", True),
    "Corridor_Wall_Straight": lambda: wall("Corridor_Wall_Straight", False),
    "Corridor_BiomeDivider_Pole": pole,
}
