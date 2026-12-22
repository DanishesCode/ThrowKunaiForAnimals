"""Shared helpers for the biome props (SA-4). Front = -Y, origin bottom centre, colours baked."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

YES = lambda x, y, z: True


def model(id, voxel, cls="prop", odd=True):
    m = kv.Model(id, "Props", cls, voxel=voxel, odd=odd, origin="custom", symmetric=None)
    m.render_ground_z = 0
    m.meta.update(origin="bottom centre", front="-Y")
    return m


def fill(v, x0, y0, z0, x1, y1, z1, col):
    """Box; col is a hex or col(x, y, z)."""
    if callable(col):
        v.fill_if(YES, x0, y0, z0, x1, y1, z1, col)
    else:
        v.box(x0, y0, z0, x1, y1, z1, col)


def cb(v, hx, hy, z0, z1, col):
    """Box centred on cell 0: 2h+1 cells wide."""
    fill(v, -hx, -hy, z0, hx, hy, z1, col)


def front(v, x, z, col, out=0):
    """Recolour the front-most cell of column (x, z); out=1 puts a new cell in front of it instead."""
    ys = [k[1] for k in v.c if k[0] == x and k[2] == z]
    if ys:
        v.set(x, min(ys) - out, z, col)


def back(v, x, z, col, out=0):
    ys = [k[1] for k in v.c if k[0] == x and k[2] == z]
    if ys:
        v.set(x, max(ys) + out, z, col)


def top(v, x, y, col, out=0):
    zs = [k[2] for k in v.c if k[0] == x and k[1] == y]
    if zs:
        v.set(x, y, max(zs) + out, col)


def heights(v, h, col):
    """Columns from a height map h(x, y) -> top z + 1 (0 = none); col(x, y, z, top)."""
    def run(x0, y0, x1, y1):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                n = h(x, y)
                for z in range(n):
                    v.set(x, y, z, col(x, y, z, n - 1))
    return run


def _norm(a):
    l = math.sqrt(sum(c * c for c in a)); return tuple(c / l for c in a)


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def petal(v, c, d, a, L, wmax, col, thick=2, pw=0.7):
    """A flat leaf or petal from c along d, L cells long, facing the axis a; col(t, s, e, k): t along, s across,
    e = distance to the edge, k = layer (0 = the face toward a)."""
    d = _norm(d); u = _norm(_cross(a, d)); n = _cross(d, u)
    best = {}
    t = 0.0
    while t <= L:
        w = wmax * math.sin(math.pi * (0.12 + 0.88 * t / L)) ** pw
        s = -w
        while s <= w:
            e = min(w - abs(s), L - t)
            for k in range(thick):
                p = tuple(int(round(c[i] + t * d[i] + s * u[i] - k * 0.95 * n[i])) for i in range(3))
                if p not in best or (-k, e) > (-best[p][3], best[p][0]):
                    best[p] = (e, t, s, k)
            s += 0.3
        t += 0.3
    for p, (e, t, s, k) in best.items():
        v.set(p[0], p[1], p[2], col(t, s, e, k))


def done(m, v):
    v.fix_diagonals(); m.single(v); return m


def crown(v, x0, y0, zt, nx, ny, nd, G, TIP, cap=None, drop=3, hang=2):
    """Palm crown round a 2 x 2 trunk at (x0..x0+1, y0..y0+1): a 4 x 4 core with its top at zt, 4 straight fronds
    nx / ny cells long and 4 diagonal ones nd blocks long. Fronds are 2 wide and 2 thick and bend down; the last
    block of each has the tip colour and hangs lower."""
    v.box(x0 - 1, y0 - 1, zt - 1, x0 + 2, y0 + 2, zt, G)
    if cap:
        v.box(x0, y0, zt + 1, x0 + 1, y0 + 1, zt + 1, cap)
    for sx, sy, n in ((1, 0, nx), (-1, 0, nx), (0, 1, ny), (0, -1, ny)):
        for i in range(n):
            t = zt - int(round(i * min(drop, n - 1) / max(1, n - 1)))
            last = i == n - 1
            z0 = t - hang if last else t - 1
            c = TIP if last else G
            if sx:
                x = x0 + 3 + i if sx > 0 else x0 - 2 - i
                v.box(x, y0, z0, x, y0 + 1, t, c)
            else:
                y = y0 + 3 + i if sy > 0 else y0 - 2 - i
                v.box(x0, y, z0, x0 + 1, y, t, c)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx = x0 + 2 if sx > 0 else x0 - 1; cy = y0 + 2 if sy > 0 else y0 - 1
            for i in range(1, nd + 1):
                xs = sorted((cx + sx * (i - 1), cx + sx * i)); ys = sorted((cy + sy * (i - 1), cy + sy * i))
                last = i == nd
                v.box(xs[0], ys[0], zt - i - (hang if last else 1), xs[1], ys[1], zt - i, TIP if last else G)
