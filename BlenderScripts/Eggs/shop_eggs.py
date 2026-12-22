"""The four shop eggs (SA-4): Basic, Cosmic, Frost and Shinobi. Each is one solid mesh named "Egg", about
5 studs high, origin bottom centre, front = -Y, one bump per voxel, colours baked. Bands, plate, knot and snow cap
stand one voxel proud of the shell; spots, swirls, stars and the snowflake are flush.
The sheets ask for 16 to 17 blocks round; at that size a plain shell alone is close to the 1500 prop budget,
so the eggs are 11 to 13 blocks round with bigger blocks (0.26 to 0.29 studs)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

N6 = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
TAU = 2 * math.pi


def ang(x, y):
    """0..1 round the egg, 0 at the front (-Y), rising towards +X."""
    return (math.atan2(x, -y) / TAU) % 1.0


class Egg:
    def __init__(self, id, voxel, R, H, cz, base):
        self.m = kv.Model(id, "Eggs", "prop", voxel=voxel, odd=True, origin="bottom", symmetric=None, uv="voxel")
        self.m.render_ground_z = 0
        self.m.meta.update(origin="bottom centre", front="-Y")
        self.R, self.H, self.cz = R, H, cz
        n = int(R) + 1
        self.s = {(x, y, z) for x in range(-n, n + 1) for y in range(-n, n + 1) for z in range(H)
                  if self.inside(x, y, z)}
        self.surf = {c for c in self.s if any((c[0] + a, c[1] + b, c[2] + d) not in self.s for a, b, d in N6)}
        self.v = self.m.vox()
        for c in self.s:
            self.v.c[c] = base
        self.base = base

    def inside(self, x, y, z):
        dz = z + .5 - self.cz
        rz = (self.H - self.cz) if dz > 0 else self.cz
        return (x * x + y * y) / (self.R * self.R) + (dz / rz) ** 2 <= 1.0

    def paint(self, fn):
        """fn(x, y, z, a) -> colour or None, for every surface cell; a = angle 0..1."""
        for c in self.surf:
            col = fn(c[0], c[1], c[2], ang(c[0], c[1]))
            if col:
                self.v.c[c] = col

    def hit(self, deg, z):
        t = math.radians(deg)
        r = self.R + 2
        while r > 0:
            c = (int(round(r * math.sin(t))), int(round(-r * math.cos(t))), z)
            if c in self.s:
                return c
            r -= 0.25

    def spot(self, deg, z, size, col, only=None):
        """Flush square patch of about size x size cells, lower edge at z."""
        c = self.hit(deg, z + size // 2)
        if not c:
            return
        lo = -(size // 2); hi = lo + size - 1
        for q in self.surf:
            if lo <= q[0] - c[0] <= hi and lo <= q[1] - c[1] <= hi and z <= q[2] <= z + size - 1:
                if only is None or self.v.c[q] == only:
                    self.v.c[q] = col

    def face_cell(self, f, u, z):
        """Outermost cell of a column seen from face f (0 front, 1 right, 2 back, 3 left); u runs to the viewer's right."""
        if f in (0, 2):
            cs = [c for c in self.s if c[0] == (u if f == 0 else -u) and c[2] == z]
            return (min if f == 0 else max)(cs, key=lambda c: c[1]) if cs else None
        cs = [c for c in self.s if c[1] == (u if f == 1 else -u) and c[2] == z]
        return (max if f == 1 else min)(cs, key=lambda c: c[0]) if cs else None

    def patch(self, f, u0, u1, z0, z1, col):
        """Flush rectangle as seen straight on from face f."""
        for u in range(u0, u1 + 1):
            for z in range(z0, z1 + 1):
                c = self.face_cell(f, u, z)
                if c:
                    self.v.c[c] = col

    def ring(self, z0, z1, col):
        """Band one cell proud of the shell."""
        for z in range(z0, z1 + 1):
            for (x, y, zz) in [c for c in self.s if c[2] == z]:
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (x + a, y + b, z)
                    if q not in self.s:
                        self.v.c[q] = col

    def col_y(self, x, z, back=False):
        ys = [k[1] for k in self.v.c if k[0] == x and k[2] == z]
        return (max(ys) if back else min(ys)) if ys else None

    def slab(self, xs, zs, col, back=False, out=1):
        """Flat plate: from one common depth (out cells proud of the outermost column) back to the shell."""
        ys = [self.col_y(x, z, back) for x in xs for z in zs]
        ys = [y for y in ys if y is not None]
        edge = (max(ys) + out) if back else (min(ys) - out)
        for x in xs:
            for z in zs:
                y = self.col_y(x, z, back)
                if y is None:
                    continue
                for k in (range(y + 1, edge + 1) if back else range(edge, y)):
                    self.v.c[(x, k, z)] = col

    def done(self):
        self.v.fix_diagonals()
        self.m.part("Egg", self.v, (0.0, 0.0, 0.0))
        return self.m


def basic():
    CR, CRD, GN, BL, PK = "#FAEDD4", "#E2C395", "#73C51A", "#43ABF3", "#FC8BB5"
    e = Egg("Egg_Basic_Voxel", 0.29, 6.5, 17, 6.0, CR)
    def zig(x, y, z, a):
        zb = 7 + (int(a * 12) % 2)
        return CRD if zb <= z <= zb + 1 else None
    e.paint(zig)
    CEN, CUP = (GN, PK, BL, GN), (BL, GN, PK, PK)               # face centres and corners above the band
    LOW, CLO = (BL, GN, PK, BL), (PK, BL, GN, GN)               # and below it
    for f in range(4):
        up = 11 + f % 2
        e.patch(f, -1, 1, up, up + 2, CEN[f])
        e.patch(f, -1, 1, 2, 3, LOW[f])
        for z0, cols in ((10, CUP), (4, CLO)):                  # corner spots wrap round to the next face
            e.patch(f, 4, 5, z0, z0 + 1, cols[f])
            e.patch((f + 1) % 4, -5, -4, z0, z0 + 1, cols[f])
    return e.done()


def cosmic():
    VI, PK, CY, YE, WH = "#3B1D7D", "#FC73DD", "#63E4FD", "#FEE53B", "#F7F6F4"
    e = Egg("Egg_Cosmic_Mystery", 0.27, 5.5, 17, 6.0, VI)
    def swirl(x, y, z, a):
        if not 2 <= z <= 14:
            return None
        p = (a * 32 - 1.6 * z) % 16
        return PK if p < 2.5 else CY if p < 5 else None
    e.paint(swirl)
    for i in range(22):
        e.spot((i * 137.5) % 360, 1 + (i * 7) % 15, 2 if i % 5 == 0 else 1, YE if i % 2 else WH, only=VI)
    e.ring(8, 8, YE)
    for c in list(e.surf):
        if c[2] == 8:
            e.v.c[c] = YE
    e.v.box(-1, -1, 16, 1, 1, 17, YE)                            # glowing ball on the very top
    e.m.meta.update(glow="the 3 x 3 ball on top (the top 0.54 studs) is the Neon-ready bit")
    return e.done()


def frost():
    LB, MB, WH, DB, LI = "#7BDCF9", "#34ACED", "#F4F3F7", "#1B63C4", "#D1BDF9"
    e = Egg("Egg_Frost_Event", 0.29, 6.5, 16, 5.5, LB)
    e.paint(lambda x, y, z, a: DB if z < 3 else MB if z < 6 else None)
    DRIP = (0, 2, 0, 1, 0, 2, 0, 1)                              # drips on the diagonals only
    line = lambda x, y: 12 - DRIP[int(ang(x, y) * 8 + 0.5) % 8]
    n = int(e.R) + 2
    for x in range(-n, n + 1):                                   # snow cap, one cell thicker than the shell
        for y in range(-n, n + 1):
            for z in range(9, e.H + 1):
                c = (x, y, z)
                if z < line(x, y):
                    continue
                if c in e.s:
                    if c in e.surf:
                        e.v.c[c] = WH
                elif any((x + a, y + b, z + d) in e.s for a, b, d in N6):
                    e.v.c[c] = WH
    arms = [(0, 0)]
    for i in range(1, 4):
        arms += [(i, 0), (-i, 0), (0, i), (0, -i)]
    for i in range(1, 3):
        arms += [(i, i), (-i, i), (i, -i), (-i, -i)]
    for f in (0, 2):                                             # 8-armed snowflake, front and back, flush:
        for dx, dz in arms:                                      # a raised one costs 170 tris too many
            e.patch(f, dx, dx, 7 + dz, 7 + dz, WH)
    for sx in (-1, 1):                                           # 3 lilac crystals at each side of the foot
        for y, h in ((-1, 2), (0, 4), (1, 3)):
            for z in range(h):
                e.v.c[(sx * 5, y, z)] = LI
        e.v.c[(sx * 6, 0, 0)] = LI; e.v.c[(sx * 6, 0, 1)] = LI
    return e.done()


def shinobi():
    NV, RD, GO, WH, BK = "#25233D", "#D32C2A", "#F9B31A", "#E3E3E5", "#15141F"
    e = Egg("Egg_Shinobi_Exclusive", 0.28, 6.5, 18, 6.0, NV)
    for x in range(-4, 5):                                       # white eye band, front only
        for z in range(8, 12):
            if abs(x) == 4 and z in (8, 11):
                continue
            y = e.col_y(x, z)
            e.v.c[(x, y, z)] = BK if abs(x) in (2, 3) and z in (9, 10) else WH
    e.ring(12, 13, RD)                                           # headband
    e.ring(2, 2, GO)                                             # gold band near the bottom
    yb = min(e.col_y(x, 12) for x in range(-2, 3))               # plain gold plate, flush with the headband
    for x in range(-2, 3):
        for z in (12, 13, 14):
            for k in range(yb, e.col_y(x, z) + 1):
                e.v.c[(x, k, z)] = GO
    e.slab(range(-1, 2), (12, 13), RD, back=True, out=1)         # knot
    e.slab((-2, -1), (10, 11), RD, back=True, out=1)             # two short ends
    e.slab((1, 2), (10, 11), RD, back=True, out=1)
    return e.done()


REGISTRY = {"Egg_Basic_Voxel": basic, "Egg_Cosmic_Mystery": cosmic, "Egg_Frost_Event": frost,
            "Egg_Shinobi_Exclusive": shinobi}
