"""Hub_LaunchStrip_Platform (SA-4) in the Throw Axe look. Reference: MapReferences/ThrowAxe_Frames (99.4, 107).

One piece, 90 wide x 12 deep x 2 thick: an orange and yellow checker with 6-stud squares and big bumps, and one thin
white glowing line along the hub edge. No rail, no banners. Fills X -45..45, Z 0..12 with its top flush with the lawn.
Built in WORLD orientation: the glowing line is on the +Y side (Roblox +Z, the hub).
The two colours are baked into the vertex colours (no Tint). Origin: bottom centre of the slab.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv


def launch():
    ORANGE, YELLOW, WHITE = "#FF8418", "#FFC21C", "#FFFFFF"
    m = kv.Model("Hub_LaunchStrip_Platform", "Hub", "tile", voxel=1.0, origin="custom", symmetric=None)
    m.render_ground_z = 0
    slab, strip = m.vox(), m.vox()
    slab.fill_if(lambda x, y, z: True, -45, -6, 0, 44, 4, 1,
                 lambda x, y, z: ORANGE if ((x + 45) // 6 + (y + 6) // 6) % 2 == 0 else YELLOW)
    slab.uv_scale = 1.0 / 3.0                                  # big bumps, as on the lawn
    strip.box(-45, 5, 0, 44, 5, 1, WHITE)                      # the glowing line, hub side
    strip.flat = {WHITE}
    m.part("Slab", slab, (0.0, 0.0, 0.0)); m.part("Strip", strip, (0.0, 0.0, 0.0))
    m.meta.update(origin="bottom centre of the slab; the top is 2 studs above it",
                  orientation="glowing line on +Y (Roblox +Z, hub side)", neon=["Strip"], tint="none: colours are baked",
                  use="one piece at (0, -2, 6): top at Y 0, flush with the lawn")
    return m


REGISTRY = {"Hub_LaunchStrip_Platform": launch}
