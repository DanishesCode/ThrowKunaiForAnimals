"""Eggs (SA-4). Egg_Mystery is the egg an animal turns into after the cut: about 3 studs high, two shell halves
with a stepped zigzag crack between them, closed when all parts sit at the model origin. 0.25-stud voxels, one
bump per voxel, origin bottom centre. The shell is 2 voxels thick: cream outside, dark navy inside.
Spots are plain 2 x 2 squares set flush into the shell, stored white so they can be tinted by rarity."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

N6 = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))


def egg_cells(rx, rz_top, rz_bottom, cz, cream, navy):
    """Hollow egg: {cell: colour} with a cream outer layer and a navy inner layer."""
    def inside(x, y, z, shrink):
        dz = z + .5 - cz
        rz = (rz_top if dz > 0 else rz_bottom) - shrink
        r = rx - shrink
        return ((x + .5) / r) ** 2 + ((y + .5) / r) ** 2 + (dz / rz) ** 2 <= 1.0
    n = int(rx) + 2
    solid = {(x, y, z) for x in range(-n, n) for y in range(-n, n) for z in range(0, int(cz + rz_top) + 2)
             if inside(x, y, z, 0)}
    out = {}
    for c in solid:
        if inside(*c, 2.0):
            continue                                   # the cavity
        outer = any((c[0] + a, c[1] + b, c[2] + d) not in solid for a, b, d in N6)
        out[c] = cream if outer or not inside(*c, 1.0) else navy
    return out


def mystery():
    CREAM, CREAM_D, NAVY, WHITE = "#FFF1D6", "#F1DDB8", "#1A2142", "#FFFFFF"
    m = kv.Model("Egg_Mystery", "Eggs", "prop", voxel=0.25, origin="custom", symmetric=None, uv="voxel",
                 notes="closed when every part sits at the model origin; SpotsTop / SpotsBottom are white: tint them")
    m.render_ground_z = 0
    cells = egg_cells(4.7, 7.2, 5.0, 5.0, CREAM, NAVY)
    for c in cells:
        if cells[c] == CREAM and c[2] <= 1:
            cells[c] = CREAM_D                          # a slightly darker foot

    def crack(x, y):
        """Height of the crack per column: 8 teeth round the egg, 2 voxels high."""
        k = int((math.degrees(math.atan2(y + .5, x + .5)) % 360) // 45)
        return 7 if k % 2 == 0 else 5
    # spots: plain 2 x 2 squares on flat side facets of the shell, well apart, never across the crack
    chosen = []
    for d in (0, 1):
        o = 1 - d
        for c in sorted(cells):
            side = 1 if c[d] >= 0 else -1
            if 3 <= c[2] <= 6 or c[2] < 1:
                continue
            patch = []
            for a in (0, 1):
                for b in (0, 1):
                    q = [0, 0, c[2] + b]; q[d] = c[d]; q[o] = c[o] + a
                    patch.append(tuple(q))
            def exposed(q):
                n = list(q); n[d] += side
                return q in cells and cells[q] == CREAM and tuple(n) not in cells
            if all(exposed(q) for q in patch) and (c[0] * 3 + c[1] * 5 + c[2] * 7) % 3 != 1 and \
                    all(max(abs(c[i] - k[0][i]) for i in range(3)) > 4 for k in chosen):
                chosen.append(patch)
    spot = {q for patch in chosen for q in patch}
    top, bot, stop, sbot = m.vox(), m.vox(), m.vox(), m.vox()
    for c, col in cells.items():
        upper = c[2] >= crack(c[0], c[1])
        if c in spot:
            (stop if upper else sbot).c[c] = WHITE
        else:
            (top if upper else bot).c[c] = col
    for v in (top, bot, stop, sbot):
        v.fix_diagonals()
    stop.flat = {WHITE}; sbot.flat = {WHITE}                 # plain, stud-free speckles
    m.part("ShellBottom", bot, (0.0, 0.0, 0.0)); m.part("ShellTop", top, (0.0, 0.0, 1.5))
    m.part("SpotsBottom", sbot, (0.0, 0.0, 0.0)); m.part("SpotsTop", stop, (0.0, 0.0, 1.5))
    m.tints = {"SpotsTop": "#FFC928", "SpotsBottom": "#FFC928"}
    m.meta.update(origin="bottom centre", crack_height=1.5, inside="#1A2142", spots=len(chosen),
                  parents={"SpotsTop": "ShellTop", "SpotsBottom": "ShellBottom"})
    return m


REGISTRY = {"Egg_Mystery": mystery}
