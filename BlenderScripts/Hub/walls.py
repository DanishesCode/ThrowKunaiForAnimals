"""Hub walls and terraces in the Throw Axe look (SA-4). Reference: MapReferences/ThrowAxe_Frames (5, 99, 107).

One step = a dark checker wall 15 high and 12 deep with a bright green checker cap that hangs over the face in
uneven squares. The same step is the hub wall (Y 0), the second terrace (Y 13) and the third (Y 26), and the lane
rims. The checker is NOT geometry: parts Wall and Grass are stored white and carry the greyscale checker tile
(StudioBuilders/map/CheckerTile.png) as the ColorMap of their Tint, 3-stud squares (1 tile = 6 studs).
Origin: bottom centre of the face; the face looks to -Y (Roblox -Z), the body runs 12 back.
Widths 36 and 12 fill any run; the 27 closes the front wall at the lane (99 = 27 + 36 + 36): it is finished on the
front, the back and its free end, so the same piece serves both sides of the lane (see make_layout.py).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

from terrace import CAP, DRIPS, END_DRIPS, PREVIEW, checker, cap

H, D = 15, 12


def step(width):
    id = "Hub_Wall_Step%d" % width
    m = kv.Model(id, "Hub", "wall", voxel=1.0, origin="custom", symmetric=None,
                 notes="parts Wall and Grass are white: tint them, ColorMap = CheckerTile.png (3-stud squares)")
    wall, grass = checker(m.vox()), checker(m.vox())
    if width == 27:        # authored from its matching end (x = 0), so the checker meets the next piece there
        x0, x1, jx = -27, -1, -13.5
        cap(grass, x0, x1, 0, D - 1, H, DRIPS[27], back=DRIPS[27][::-1], end=END_DRIPS)
    else:
        x0, x1, jx = -width // 2, width // 2 - 1, 0.0
        cap(grass, x0, x1, 0, D - 1, H, DRIPS[width])
    wall.box(x0, 0, 0, x1, D - 1, H - CAP - 1, "#FFFFFF")
    m.part("Wall", wall, (jx, 0.0, 0.0)); m.part("Grass", grass, (jx, 0.0, 0.0))
    m.tints.update(PREVIEW)
    m.render_ground_z = 0.0
    m.meta.update(origin="bottom centre of the face", face="-Y (Roblox -Z)", width=width, height=H, depth=D,
                  checker={"parts": ["Wall", "Grass"], "tile_studs": 6, "square_studs": 3},
                  use="hub wall at Y 0, terraces at Y 13 and Y 26, each 12 further back")
    if width == 27:
        m.meta["note"] = ("finished on the front, the back and the Roblox +X end; yaw 180 on the east side of the "
                          "lane, yaw 0 (back face showing) on the west side")
    return m


def flat():
    """Flat terrace top, 36 x 24 x 3: the green checker cap alone. Origin: top centre."""
    m = kv.Model("Hub_Terrace_Flat", "Hub", "tile", voxel=1.0, origin="custom", symmetric=None,
                 notes="part Grass is white: tint it, ColorMap = CheckerTile.png (3-stud squares)")
    g = checker(m.vox())
    g.box(-18, -12, -3, 17, 11, -1, "#FFFFFF")
    m.part("Grass", g, (0.0, 0.0, 0.0))
    m.tints["Grass"] = PREVIEW["Grass"]
    m.render_ground_z = -3
    m.meta.update(origin="top centre", checker={"parts": ["Grass"], "tile_studs": 6, "square_studs": 3},
                  use="behind the third terrace, top at Y 41")
    return m


REGISTRY = {"Hub_Wall_Step36": lambda: step(36), "Hub_Wall_Step12": lambda: step(12),
            "Hub_Wall_Step27": lambda: step(27), "Hub_Terrace_Flat": flat}
