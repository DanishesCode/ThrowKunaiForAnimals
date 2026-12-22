# Dressing (SA-4). Executed inside make_layout.py, so group / it / marker / HUB / PLAIN / BIO / TEMP are in scope.
# Rules, after the Throw Axe frames: the lawn stays open; flowers, mushrooms and bushes on the hub ledges; a thick
# tree line behind white picket fences on the terraces; logs, bushes and crates along the lane floor's sides, clear
# of the middle 60 % (|x| >= 30 on a 90-wide floor) and of the cave mouths (every 30 studs from z -15).
# Nothing on a rim hangs inward over the lane (everything on the rims stays at |x| >= 46).
P_ = "Hub_Perimeter_"
WF, WFP = "Prop_Farm_WhiteFence", "Prop_Farm_WhiteFence_Post"
TREE, PINE, PINK, BUSH = "Prop_Farm_BlockTree", "Prop_Forest_PineTree", "Prop_Forest_PinkTree", P_ + "Bush"
FLOWER, SHROOM, CRATE, CHEST, LOGS, HAY, MOSSLOG = ("Prop_Lane_Flowers", "Prop_Forest_SpottedMushroom", "Prop_Lane_Crate",
                                                   "Prop_Lane_Chest", "Prop_Lane_LogPile", "Prop_Farm_HayBale",
                                                   "Prop_Forest_MossLog")
BIG = [P_ + "Tree%d" % k for k in (1, 2, 3, 4, 5)]
SHADOW = set(BIG + [TREE, PINE, PINK, "Prop_Farm_RedBarnMini", "Prop_Farm_Silo", "Prop_Farm_Windmill"])


class _D:
    def __init__(self, shadow=False):
        self.items = []; self.n = {}; self.shadow = shadow

    def add(self, id, x, y, z, yaw=0, s=None, n=None):
        short = id.split("_")[-1]
        self.n[short] = self.n.get(short, 0) + 1
        kw = {"decor": True}
        # Only trees and buildings cast a shadow, and only in the hub: over the lane (z < -4) every prop has
        # CastShadow off, or the rim trees throw a jagged shadow band down the middle of the lane floor (lead).
        if id in SHADOW and self.shadow and z >= -4:
            kw["shadow"] = True
        if s:
            kw["s"] = s
        name = "%s_%d" % (short, self.n[short])
        self.items.append(it(id, (x, y, z), yaw=yaw, n=n, name=(name + "_%d") if n else name, **kw))


_sky = []
for n, (x, y, z, yaw) in enumerate(((-80, 95, 60, 0), (70, 105, 150, 90), (-40, 110, 200, 0), (130, 90, 190, 0),
                                    (0, 100, -60, 0), (-170, 100, 120, 90), (60, 98, -170, 0), (-70, 106, -280, 90))):
    _sky.append(it(P_ + "Cloud", (x, y, z), yaw=yaw, s=2, name="Cloud_%d" % (n + 1), decor=True))
group("Hub/Sky", PLAIN, _sky)

# ---- hub ledges: level 1 (Y 15) flowers, mushrooms, bushes; level 2 (Y 28) picket fence and round trees;
# ---- level 3 (Y 41) pines; the flats behind it a second, taller tree line
h = _D(shadow=True)
for k, x in enumerate(range(-138, 139, 12)):                       # back ledge
    h.add((FLOWER, SHROOM, FLOWER, BUSH)[k % 4], x, 15, 126 + (k % 3) - 1, yaw=(k * 90) % 360)
for k, z in enumerate(range(18, 115, 12)):                         # side ledges
    for sx in (-1, 1):
        h.add((FLOWER, BUSH, FLOWER, SHROOM)[k % 4], sx * 150, 15, z, yaw=(k * 90 + 45 * (sx > 0)) % 360)
for k, x in enumerate(range(66, 139, 12)):                         # front ledge, both sides of the lane mouth
    for sx in (-1, 1):
        h.add((FLOWER, SHROOM, FLOWER, BUSH)[k % 4], sx * x, 15, 6, yaw=(k * 90) % 360)
h.add(WF, 144, 28, 133.5, yaw=0, n=(48, -6, 0, 0)); h.add(WFP, -144, 28, 133.5)                 # level 2 fences
h.add(WF, -157.5, 28, 126, yaw=270, n=(20, 0, 0, -6)); h.add(WFP, -157.5, 28, 6)
h.add(WF, 157.5, 28, 6, yaw=90, n=(20, 0, 0, 6)); h.add(WFP, 157.5, 28, 126)
for k, x in enumerate(range(-150, 151, 15)):
    h.add(TREE if k % 2 == 0 else BUSH, x, 28, 139)
for k, z in enumerate(range(15, 121, 15)):
    for sx in (-1, 1):
        h.add(TREE if k % 2 == 0 else BUSH, sx * 163, 28, z)
for k, x in enumerate(range(-162, 163, 18)):
    h.add(PINE, x, 41, 150, s=1.4)
for k, z in enumerate(range(6, 139, 18)):
    for sx in (-1, 1):
        h.add(PINE, sx * 174, 41, z, s=1.4)
for sx in (-1, 1):
    for k, x in enumerate(range(102, 175, 18)):
        h.add(PINE, sx * x, 41, -18, s=1.4)
for k, x in enumerate(range(-170, 171, 17)):
    h.add(BIG[k % 5], x, 41, 163 + 10 * (k % 2), s=1.6, yaw=(k * 90) % 360)
for k, z in enumerate(range(-20, 151, 17)):
    for sx in (-1, 1):
        h.add(BIG[(k + (sx > 0) * 2) % 5], sx * (188 + 9 * (k % 2)), 41, z, s=1.6, yaw=(k * 90) % 360)
group("Dressing/Hub", PLAIN, h.items)


def _rims(d, round_tree, keep=lambda sx, z: True, fence=True):
    """One biome's rims, local z 0..-120. keep(sx, z) = False leaves a gap for a landmark."""
    if fence:
        d.add(WF, -47.5, 15, -3, yaw=270, n=(19, 0, 0, -6)); d.add(WFP, -47.5, 15, -117)
        d.add(WF, 47.5, 15, -117, yaw=90, n=(19, 0, 0, 6)); d.add(WFP, 47.5, 15, -3)
    for sx in (-1, 1):
        for k, z in enumerate(range(-12, -109, -16)):                # behind the fence
            d.add((FLOWER, BUSH, SHROOM)[k % 3], sx * 53, 15, z - 4 * (sx > 0), yaw=(k * 90) % 360)
        for k, z in enumerate(range(-6, -115, -12)):                 # level 2: round trees
            if keep(sx, z):
                d.add(round_tree if k % 3 else BUSH, sx * 63, 28, z)
        for k, z in enumerate(range(-12, -109, -12)):                # level 3: pines
            if keep(sx, z):
                d.add(PINE, sx * 75, 41, z, s=1.4)
        for k, z in enumerate(range(-8, -113, -16)):                 # the flats: two more rows, taller
            if keep(sx, z):
                d.add(BIG[(k + (sx > 0)) % 5], sx * 89, 41, z, s=1.6, yaw=(k * 90) % 360)
            d.add(PINE, sx * 105, 41, z - 8, s=1.8)


def _floor(d, clusters):
    """Lane floor dressing at Y -28: (id, x, z, yaw[, scale])."""
    for c in clusters:
        d.add(c[0], c[1], -28, c[2], yaw=c[3], s=c[4] if len(c) > 4 else None)


# ---- biome 1, Farm: picket fences, round trees, and the landmark: red barn and silo left, windmill right
f = _D()
_rims(f, TREE, keep=lambda sx, z: not ((sx < 0 and -84 <= z <= -28) or (sx > 0 and -82 <= z <= -50)))
f.add("Prop_Farm_RedBarnMini", -80, 41, -46, yaw=270, s=2.0)
f.add("Prop_Farm_Silo", -78, 41, -72, s=1.6)
f.add("Prop_Farm_Windmill", 79, 41, -66, yaw=90, s=1.8)
f.add(HAY, -66, 28, -40, yaw=270); f.add(HAY, -66, 28, -47, yaw=250); f.add(HAY, 65, 28, -60, yaw=90)
_floor(f, [
    (LOGS, -38, -30, 90), (FLOWER, -33, -27, 0), (BUSH, -40, -36, 0),
    (CRATE, 38, -29, 0), (CRATE, 35, -32, 20), (HAY, 40, -35, 90),
    (HAY, -39, -59, 80), (HAY, -36, -63, 100), (FLOWER, -32, -58, 90),
    (LOGS, 38, -61, 100), (BUSH, 34, -57, 0), (FLOWER, 40, -66, 180),
    (CHEST, -38, -90, 270), (CRATE, -35, -93, 15), (BUSH, -40, -86, 0),
    (CRATE, 39, -89, 0), (FLOWER, 34, -92, 270), (LOGS, 38, -95, 80),
    (BUSH, -39, -3, 0), (FLOWER, 37, -4, 0), (CRATE, -37, -117, 30), (HAY, 38, -116, 95),
])
f.add(CRATE, 39, -25, -89, yaw=25, s=0.8)                           # a smaller crate on top of the first
group("Dressing/Farm", [[0, 0, 0, 0, "NONE", 1]], f.items)

# ---- biome 2, Forest: no fence; pink trees, moss logs and mushrooms
g = _D()
_rims(g, PINK, fence=False)
for sx in (-1, 1):
    for k, z in enumerate(range(-10, -111, -25)):
        g.add(MOSSLOG if k % 2 == 0 else SHROOM, sx * 51, 15, z, yaw=(90 if sx > 0 else 270), s=1.3)
_floor(g, [
    (MOSSLOG, -38, -30, 100, 1.4), (SHROOM, -34, -26, 0), (FLOWER, -40, -35, 0),
    (SHROOM, 38, -29, 90, 1.3), (BUSH, 35, -33, 0), (LOGS, 40, -27, 80),
    (LOGS, -39, -60, 85), (BUSH, -35, -64, 0), (SHROOM, -33, -57, 180),
    (MOSSLOG, 38, -61, 260, 1.4), (FLOWER, 34, -57, 0), (SHROOM, 40, -66, 270),
    (SHROOM, -38, -90, 0, 1.5), (FLOWER, -34, -93, 90), (BUSH, -40, -86, 0),
    (LOGS, 39, -90, 95), (SHROOM, 35, -94, 45), (FLOWER, 38, -85, 180),
    (BUSH, -38, -3, 0), (SHROOM, 37, -4, 0), (MOSSLOG, -37, -116, 90, 1.2), (BUSH, 38, -117, 0),
])
group("Dressing/Forest", [[0, 0, -120, 0, "NONE", 2]], g.items)
