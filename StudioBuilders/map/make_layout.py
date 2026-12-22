"""Map layout for Throw Kunai For Animals (SA-4). ONE source of truth for Studio and for the Blender preview.

Run:  python StudioBuilders/map/make_layout.py
Writes, next to this file:
  layout_rules.json     the rules below (small: frames + repeated items)
  layout_expanded.json  every placement in Roblox world coordinates (read by BlenderScripts/_tools/assemble_map.py)
  BuildMap.luau         the Studio builder with the same rules embedded; paste / send it with execute_luau (Edit mode)

Coordinates are CONTRACTS section 4 (studs, Y up, corridor toward -Z). yaw is degrees about +Y; a piece's front
(-Z) points to (-sin yaw, -cos yaw). Tints: each tinted MeshPart gets a child SurfaceAppearance "Tint" (ColorMap = stud tile,
Color = tint); recolour at run time with part.Tint.Color. Pieces are cloned from ServerStorage.BuildTools.MapKit.<Id> (pivot = the
origin stated in each piece's JSON meta). Missing ids are skipped and listed, so the builder can run early.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- tints per biome: MeshPart.Color by part name (parts are stored light and tinted) ----------------------
BIOMES = [  # name, Floor, Wall/Dirt, Grass, Frame
    ("Farm", "#7FD63F", "#854D33", "#5CC61E", "#75BCF3"),
    ("Forest", "#58C27A", "#6B4A34", "#3FA34D", "#F2A7D0"),
    ("Savanna", "#E8C95A", "#B5793A", "#D9B340", "#F28C3A"),
    ("Jungle", "#2FBF9B", "#3E6B4A", "#1F9E6E", "#F2D43A"),
    ("Desert", "#F0D58A", "#C98E55", "#E6C36A", "#4FC3E8"),
    ("Snow", "#E8F4FF", "#8FB8E0", "#FFFFFF", "#5AA8F0"),
    ("Swamp", "#7A9A4A", "#4E4A36", "#5E7F3A", "#B58AE0"),
    ("Ocean", "#3F8FE8", "#2B5FA8", "#3FC8D8", "#FF8FA8"),
    ("Dino", "#E8743A", "#4A3A3A", "#C8452A", "#FFC83A"),
    ("Spooky", "#8A5AC8", "#3A2E4A", "#6A3FA8", "#FF8A2A"),
    ("Sakura", "#FFB8D8", "#B56A7A", "#FF8FC0", "#FFFFFF"),
    ("Alien", "#9A5AF0", "#2E2A5A", "#3FE8C8", "#E83FE8"),
]
TINTS = {"B%02d" % (i + 1): {"Floor": f, "Wall": w, "Dirt": w, "Grass": g, "Frame": fr}
         for i, (_, f, w, g, fr) in enumerate(BIOMES)}
TINTS["HUB"] = dict(TINTS["B01"])

G = []   # groups


def group(path, frames, items):
    G.append({"path": path, "frames": frames, "items": items})


def it(id, p, yaw=0, n=None, name=None, **kw):
    d = {"id": id, "p": list(p), "yaw": yaw}
    if n:
        d["n"] = list(n)
    if name:
        d["name"] = name
    d.update(kw)
    return d


def marker(kind, name, p, yaw=0, size=None, **kw):
    """kind: att (Attachment under the part named kw['on']), part (invisible anchored part), spawn (SpawnLocation)."""
    d = {"k": kind, "name": name, "p": list(p), "yaw": yaw}
    if size:
        d["size"] = list(size)
    d.update(kw)
    return d


# ---- the Throw Axe layout (THROW_AXE_LAYOUT.md) --------------------------------------------------------------
# Lawn X -144..144, Z 12..120 at Y 0 (8 x 3 ground tiles of 36). Walls 15 high all round, then two more terraces,
# each 12 back and 13 higher (tops Y 15, 28, 41), then flat tops 24 deep. The lane walls are 43 high, so the lane
# rims sit on the same plateau (Y 15) and carry the same two terraces.
import sys
TEMP = "--temp" in sys.argv        # hub walls from the OLD kit (28-high straight wall, sunk), lane left as built
TINTS["HUB"] = {"Wall": "#4A3048", "Grass": "#36AD17", "Frame": "#75BCF3", "Floor": "#7FD63F"}
TINTS["HUBF"] = dict(TINTS["HUB"], Wall="#7A5038")      # lighter brown checker behind the shops (front wall)
HUB = [[0, 0, 0, 0, "HUB", 0]]
HUBF = [[0, 0, 0, 0, "HUBF", 0]]
PLAIN = [[0, 0, 0, 0, "NONE", 0]]   # no tint: buildings and props keep their own colours
S36, S12, S27, FLAT = "Hub_Wall_Step36", "Hub_Wall_Step12", "Hub_Wall_Step27", "Hub_Terrace_Flat"
X0, Z0, Z1 = 144, 12, 120           # lawn half width, front and back wall faces

group("Hub/Ground", PLAIN, [it("Hub_Ground_Tile", (-126, 0, 30), n=(8, 36, 0, 0, 3, 0, 0, 36), name="Ground_%d"),
                            marker("col", "Ground", (0, -2, 66), size=(312, 4, 132), path="Collision")])


def fill(a, b, lane_end=None):
    """Pieces that fill a..b: 36s in the middle, 12s toward the ends; lane_end="a" puts the 27 at a."""
    out = []
    if lane_end == "a":
        out.append((S27, a + 27)); a += 27        # the 27's pivot is its matching end, not its centre
    n36 = int((b - a) // 36)
    rest = (b - a) - 36 * n36
    assert rest % 12 == 0, (a, b, rest)
    lo = int(rest // 24) if lane_end is None else 0
    hi = int(rest // 12) - lo
    x = a
    for _ in range(lo):
        out.append((S12, x + 6)); x += 12
    for _ in range(n36):
        out.append((S36, x + 18)); x += 36
    for _ in range(hi):
        out.append((S12, x + 6)); x += 12
    return out


_walls, _front = [], []
for L in (1, 2, 3):
    o = 12 * (L - 1); y = 13 * (L - 1)
    for id_, x in fill(-(X0 + o + 12), X0 + o + 12):                      # back row, with both corners
        _walls.append(it(id_, (x, y, Z1 + o), yaw=0, name="Back%d_%d" % (L, len(_walls))))
    for id_, z in fill(Z0 - o, Z1 + o):                                   # side rows
        _walls.append(it(id_, (-(X0 + o), y, z), yaw=270, name="West%d_%d" % (L, len(_walls))))
        _walls.append(it(id_, (X0 + o, y, z), yaw=90, name="East%d_%d" % (L, len(_walls))))
    for id_, x in fill(45 + o, X0 + o + 12, lane_end="a"):                # front rows, from the lane to the corner
        tgt = _front if L == 1 else _walls
        # the 27 shows its back face on the west side, so its checker meets the next piece on both sides
        if id_ == S27:
            tgt.append(it(id_, (x, y, Z0 - o), yaw=180, name="FrontE%d_27" % L))
            tgt.append(it(id_, (-x, y, Z0 - o - 12), yaw=0, name="FrontW%d_27" % L))
        else:
            tgt.append(it(id_, (x, y, Z0 - o), yaw=180, name="FrontE%d_%d" % (L, len(tgt))))
            tgt.append(it(id_, (-x, y, Z0 - o), yaw=180, name="FrontW%d_%d" % (L, len(tgt))))
_flats = [it(FLAT, (-162, 41, Z1 + 48), n=(10, 36, 0, 0), name="FlatBack_%d")]
_flats += [it(FLAT, (sx * (X0 + 48), 41, -6), yaw=90, n=(5, 0, 0, 36), name="Flat%s_%%d" % t) for sx, t in ((-1, "West"), (1, "East"))]
_flats += [it(FLAT, (sx * 135, 41, -36), n=(2, sx * 36, 0, 0), name="FlatFront%s_%%d" % t) for sx, t in ((-1, "W"), (1, "E"))]
_wallcol = [
    marker("col", "WallW", (-(X0 + 6), 30, 66), size=(12, 60, 132), path="Collision"),
    marker("col", "WallE", (X0 + 6, 30, 66), size=(12, 60, 132), path="Collision"),
    marker("col", "WallN", (0, 30, Z1 + 6), size=(312, 60, 12), path="Collision"),
    marker("col", "WallSW", (-100.5, 30, 6), size=(111, 60, 12), path="Collision"),
    marker("col", "WallSE", (100.5, 30, 6), size=(111, 60, 12), path="Collision"),
]
if TEMP:      # old straight wall (30 wide, 28 high, 6 deep), sunk so 15 studs show
    OW = "Corridor_Wall_Straight"
    group("Hub/Walls", HUB, [
        it(OW, (-135, -13, Z1), yaw=0, n=(10, 30, 0, 0), name="Back_%d"),
        it(OW, (-X0, -13, 21), yaw=270, n=(4, 0, 0, 30), name="West_%d"),
        it(OW, (X0, -13, 21), yaw=90, n=(4, 0, 0, 30), name="East_%d"),
    ] + _wallcol)
    group("Hub/WallsFront", HUBF, [
        it(OW, (-150, -13, Z0), yaw=180, n=(4, 30, 0, 0), name="FrontW_%d"),
        it(OW, (60, -13, Z0), yaw=180, n=(4, 30, 0, 0), name="FrontE_%d"),
    ])
else:
    group("Hub/Walls", HUB, _walls + _flats + _wallcol)
    group("Hub/WallsFront", HUBF, _front)

if TEMP:      # the old strip: three 30-wide sections with the top at Y 0; rail and banners taken off
    _strip = [it("Hub_LaunchStrip_Platform", (-30, -2, 6), n=(3, 30, 0, 0), name="Section_%d", drop=["Rail", "Banners"])]
else:         # one piece, 90 x 12, top flush with the lawn, glowing line on the hub edge
    _strip = [it("Hub_LaunchStrip_Platform", (0, -2, 6), name="Section_1")]
group("Hub/LaunchStrip", PLAIN, _strip + [
    marker("col", "Slab", (0, -1, 6), size=(90, 2, 12), path="Collision"),
    # keeps characters on the strip; rays (kunai) pass through it
    marker("col", "RailStop", (0, 4, 0.5), size=(90, 6, 1), path="Collision", noquery=True),
])

# Front wall, about 6 studs in front of it, facing +Z (yaw 180). Left end wall X -144 faces +X (yaw 270), right
# end wall X 144 faces -X (yaw 90).
RING, DISC = "Hub_TrainingRing", "Hub_RuneDisc"
SHOP = {   # name: (x, z, yaw)
    "UpdateBoard": (-118, 16, 180), "SellStall": (-88, 17.5, 180), "ExclusiveKunai": (-56, 19, 180),
    "ExclusiveEgg": (56, 19, 180), "WeatherBoard": (80, 16, 180), "KunaiShop": (106, 19, 180),
    "FreeGift": (36, 46, 180),              # the page says X 27: moved 9 right, clear of Plot 3's dummy at (20, 47)
    "MutationForge": (-137.5, 40, 270), "MasterYeti": (-133, 27, 250), "AFKTorii": (-141, 66, 270),
    "BountyHunter": (-139, 92, 270),
    "TopMoney": (141, 34, 90), "BiggestRange": (141, 56, 90), "LuckiestCatch": (141, 78, 90),
}


def at(name, y=0.0):
    x, z, _ = SHOP[name]
    return (x, y, z)


group("Hub/Shops", PLAIN, [
    it("Hub_KunaiShop_Stall", at("KunaiShop"), yaw=180, name="KunaiShop"),
    it("Hub_NPC_KunaiBlacksmith", (106, 1, 18.75), yaw=180, name="KunaiBlacksmith", tag="NPC"),   # on the deck, behind the counter
    it(RING, (106, 0.05, 31), name="KunaiShopRing", decor=True),
    it("Hub_SellAnimals_Stall", at("SellStall"), yaw=180, name="SellStall"),
    it(RING, (-88, 0.05, 28), name="SellRing", decor=True),
    it("Hub_ExclusivePedestal_Kunai", at("ExclusiveKunai"), yaw=180, name="ExclusiveKunai"),
    it("Hub_ExclusivePedestal_Egg", at("ExclusiveEgg"), yaw=180, name="ExclusiveEgg"),
    it("Hub_FreeGift_Chest", at("FreeGift"), yaw=180, name="FreeGift"),
    it("Hub_MutationForge_Portal", at("MutationForge"), yaw=270, name="MutationForge"),
    it("Hub_NPC_MasterYeti", at("MasterYeti"), yaw=250, name="MasterYeti", tag="NPC"),
    it("Hub_NPC_BountyHunter", at("BountyHunter"), yaw=270, name="BountyHunter", tag="NPC"),
    it("Hub_AFKDojo_ToriiGate", at("AFKTorii"), yaw=270, name="AFKTorii"),
    it("Hub_WeatherForecast_Board", at("WeatherBoard"), yaw=180, name="WeatherBoard"),
    it("Hub_UpdateCountdown_Board", at("UpdateBoard"), yaw=180, name="UpdateBoard"),
    marker("col", "KunaiShop", (106, 6, 19), size=(22, 12, 9), path="Collision"),
    marker("col", "KunaiShopLogs", (120.75, 1.5, 19), size=(3.5, 3, 5), path="Collision"),
    marker("col", "KunaiShopGrindstone", (91, 2.25, 19), size=(3.5, 4.5, 3), path="Collision"),
    marker("col", "SellStall", (-88, 4, 17.5), size=(12, 8, 7), path="Collision"),
    marker("col", "SellStallCrates", (-96.75, 2, 17.75), size=(2, 4, 4.5), path="Collision"),
    marker("col", "ExclusiveKunai", (-56, 0.5, 19), size=(8, 1, 8), path="Collision"),
    marker("col", "ExclusiveEgg", (56, 0.5, 19), size=(8, 1, 8), path="Collision"),
    marker("col", "FreeGiftBig", (37.5, 3.5, 46), size=(7, 7, 7), path="Collision"),
    marker("col", "FreeGiftSmall", (30.75, 2, 49.25), size=(3.5, 4, 3.5), path="Collision"),
    marker("col", "MutationForge", (-137.5, 10, 40), size=(14, 20, 7), yaw=270, path="Collision"),
    marker("col", "ToriiL", (-141, 9.5, 73), size=(4, 19, 4), path="Collision"),
    marker("col", "ToriiR", (-141, 9.5, 59), size=(4, 19, 4), path="Collision"),
    marker("col", "WeatherBoard", (80, 5.25, 16), size=(13, 10.5, 2), path="Collision"),
    marker("col", "UpdateBoard", (-118, 5.25, 16), size=(13, 10.5, 2), path="Collision"),
    marker("col", "MasterYeti", (-133, 5, 27), size=(7, 10, 5), yaw=250, path="Collision"),
    marker("col", "BountyHunter", (-139, 3.25, 92), size=(4, 6.5, 3), yaw=270, path="Collision"),
])
_lb = ("TopMoney", "BiggestRange", "LuckiestCatch")
group("Hub/Leaderboards", PLAIN, [it("Hub_Leaderboard_Frame", at(n), yaw=90, name=n) for n in _lb]
      + [marker("col", n, at(n, 8), size=(13, 16, 3), yaw=90, path="Collision") for n in _lb])

# ---- plots: 5 in one row, centres X -110..110, Z 90, 48 x 48, front (-Z) at Z 66. Local frame = plot centre. ---
PLOTS = [[x, 0, 90, 0, "NONE", k + 1] for k, x in enumerate((-110, -55, 0, 55, 110))]
F = "Hub_PlotFence_Modular"      # 8 wide, its post at the start; the run points to (-cos yaw, sin yaw)
group("Plots/Plot%d", PLOTS, [
    it(F, (24, 0, -24), yaw=0, n=(2, -8, 0, 0), name="FenceF_%d", path="Fence"),      # front, +X half: x 24..8
    it("Hub_PlotGate_Pillar", (7, 0, -24), name="GatePillarR", path="Fence", alt="Hub_PlotFence_Post"),
    it("Hub_PlotGate_Pillar", (-7, 0, -24), name="GatePillarL", path="Fence", alt="Hub_PlotFence_Post"),
    it("Hub_PlotSign_Expand", (-12, 0, -24), name="SignExpand"),                      # in the fence line, x -16..-8
    it(F, (-16, 0, -24), yaw=0, name="FenceF_3", path="Fence"),                       # x -16..-24
    it(F, (-24, 0, -24), yaw=90, n=(6, 0, 0, 8), name="FenceL_%d", path="Fence"),     # toward +Z
    it(F, (-24, 0, 24), yaw=180, n=(6, 8, 0, 0), name="FenceB_%d", path="Fence"),     # toward +X
    it(F, (24, 0, 24), yaw=270, n=(6, 0, 0, -8), name="FenceR_%d", path="Fence"),     # toward -Z
    # outside the fence, on the hub lawn: training ring, dummy and its pad
    it(RING, (13, 0.05, -36), name="TrainingRing", decor=True),
    it("Hub_PlotSign_Dummy", (22, 0, -32), yaw=180, name="SignDummy"),
    marker("part", "DummyAnchor", (17.5, 0.5, -40.5), yaw=135, size=(6, 0.2, 6)),         # at rest beside the ring; it hops 4 studs back in training
    marker("part", "AnimalArea", (0, 0.1, 0), size=(42, 0.2, 42)),
    marker("part", "OwnerAnchor", (0, 9, -24), size=(1, 1, 1)),
    marker("part", "SpawnAnchor", (0, 3, -16), size=(1, 1, 1)),
    marker("col", "FenceBack", (0, 3.5, 24), size=(49.5, 7, 1.5), path="Collision"),
    marker("col", "FenceLeft", (-24, 3.5, 0), size=(1.5, 7, 48), path="Collision"),
    marker("col", "FenceRight", (24, 3.5, 0), size=(1.5, 7, 48), path="Collision"),
    marker("col", "FenceFrontL", (-15.1, 3.5, -24), size=(19.3, 7, 1.5), path="Collision"),   # gateway x -5.7..5.7
    marker("col", "FenceFrontR", (15.1, 3.5, -24), size=(19.3, 7, 1.5), path="Collision"),
])

# ---- corridor: one frame per biome at its hub-side edge -----------------------------------------------------
BIO = [[0, 0, -120 * i, 0, "B%02d" % (i + 1), i + 1] for i in range(12)]
W = "Corridor_Wall_SpawnArch"
if TEMP:      # as built from the old kit: 28-high walls, rims at Y 0, gates (not rebuilt in a --temp run)
    group("Corridor/Biome%02d", BIO, [
        it("Corridor_Floor_Strip", (0, -28, -15), n=(4, 0, 0, -30), name="Floor_%d"),
        it(W, (-45, -28, -15), yaw=270, n=(4, 0, 0, -30), name="WallL_%d"),
        it(W, (45, -28, -15), yaw=90, n=(4, 0, 0, -30), name="WallR_%d"),
        it("Corridor_Rim_Tile", (-68, 0, -15), n=(4, 0, 0, -30), name="RimL_%d"),
        it("Corridor_Rim_Tile", (68, 0, -15), n=(4, 0, 0, -30), name="RimR_%d"),
        it("Corridor_BiomeDivider_Gate", (0, -28, 0), name="Gate", min=2),
        marker("part", "Caves", (0, -28, -60), size=(1, 1, 1)),
        marker("att", "Cave_L%d", (-45, -26, -15), yaw=270, n=(4, 0, 0, -30), on="Caves"),
        marker("att", "Cave_R%d", (45, -26, -15), yaw=90, n=(4, 0, 0, -30), on="Caves"),
        marker("col", "Floor", (0, -30, -60), size=(90, 4, 120), path="Collision"),
        marker("col", "WallL", (-49, -14, -60), size=(8, 28, 120), path="Collision"),
        marker("col", "WallR", (49, -14, -60), size=(8, 28, 120), path="Collision"),
        marker("col", "RimL", (-69, -2, -60), size=(32, 4, 120), path="Collision"),
        marker("col", "RimR", (69, -2, -60), size=(32, 4, 120), path="Collision"),
    ])
else:         # 43-high walls (their 12-deep top is the first terrace), two more terraces, flats, slim white poles
    _lane = [it("Corridor_Floor_Strip", (0, -28, -15), n=(4, 0, 0, -30), name="Floor_%d")]
    for sx, t, yw in ((-1, "L", 270), (1, "R", 90)):
        _lane += [
            it(W, (sx * 45, -28, -15), yaw=yw, n=(4, 0, 0, -30), name="Wall%s_%%d" % t),
            # second terrace, face X 57: the hub's own front terraces cover Z 0..-12 in biome 1
            it(S12, (sx * 57, 13, -6), yaw=yw, name="Rim2%s_0" % t, min=2),
            it(S36, (sx * 57, 13, -30), yaw=yw, n=(3, 0, 0, -36), name="Rim2%s_%%d" % t),
            # third terrace, face X 69: Z 0..-24 belongs to the hub in biome 1
            it(S36, (sx * 69, 26, -18), yaw=yw, name="Rim3%s_1" % t, min=2),
            it(S12, (sx * 69, 26, -30), yaw=yw, name="Rim3%s_1" % t, max=1),
            it(S36, (sx * 69, 26, -54), yaw=yw, n=(2, 0, 0, -36), name="Rim3%s_2%%d" % t),
            it(S12, (sx * 69, 26, -114), yaw=yw, name="Rim3%s_4" % t),
            it(FLAT, (sx * 99, 41, -12), name="Flat%s_0" % t, min=2),
            it(FLAT, (sx * 99, 41, -36), n=(4, 0, 0, -24), name="Flat%s_%%d" % t),
            it("Corridor_BiomeDivider_Pole", (sx * 44.5, -28, 0), yaw=yw, name="Pole%s" % t, min=2),
        ]
    group("Corridor/Biome%02d", BIO, _lane + [
        marker("part", "Caves", (0, -28, -60), size=(1, 1, 1)),
        marker("att", "Cave_L%d", (-45, -26, -15), yaw=270, n=(4, 0, 0, -30), on="Caves"),   # wall meta.cave_anchor
        marker("att", "Cave_R%d", (45, -26, -15), yaw=90, n=(4, 0, 0, -30), on="Caves"),
        # collision is carried by a few invisible boxes; the meshes themselves do not collide (cheap on phones)
        marker("col", "Floor", (0, -30, -60), size=(90, 4, 120), path="Collision"),
        marker("col", "WallL", (-51, 6.5, -60), size=(12, 69, 120), path="Collision"),      # Y -28..41
        marker("col", "WallR", (51, 6.5, -60), size=(12, 69, 120), path="Collision"),
        marker("col", "RimL", (-87, 28, -60), size=(60, 26, 120), path="Collision"),        # terraces, Y 15..41
        marker("col", "RimR", (87, 28, -60), size=(60, 26, 120), path="Collision"),
    ])
OS = "Corridor_Wall_Straight"
if not TEMP:
    group("Corridor/Ends", [[0, 0, 0, 0, "B01", 0]], [      # under the strip: wall top at Y -2, the rest sunk
        it(OS, (-30, -45, 0), yaw=0, n=(3, 30, 0, 0), name="HubEnd_%d"),
        marker("col", "HubEnd", (0, -14, 6), size=(90, 28, 12), path="Collision"),
    ])
    group("Corridor/Ends", [[0, 0, -1440, 0, "B12", 0]], [
        it(OS, (-30, -28, 0), yaw=180, n=(3, 30, 0, 0), name="FarEnd_%d"),
        marker("col", "FarEnd", (0, -6.5, -6), size=(90, 43, 12), path="Collision"),
        marker("col", "FarEndStop", (0, 40, -1), size=(234, 80, 2), path="Collision"),
    ])

# ---- anchors and triggers: they move with their objects ------------------------------------------------------
group("Anchors", PLAIN, [marker("spawn", "Spawn", (0, 3, 40), size=(8, 1, 8))]
      + [marker("part", n, at(n), yaw=SHOP[n][2]) for n in ("KunaiShop", "SellStall", "ExclusiveKunai", "ExclusiveEgg", "FreeGift",
                                                           "MutationForge", "MasterYeti", "BountyHunter", "AFKTorii",
                                                           "WeatherBoard", "UpdateBoard")]
      + [marker("part", "Leaderboard" + n, at(n), yaw=90) for n in _lb]
      + [marker("part", "ThrowLine", (0, 1, 2))])
group("Triggers", PLAIN, [
    marker("trig", "LaunchStrip", (0, 6, 6), size=(90, 10, 12)),
    marker("trig", "AFKZone", (-139, 6, 66), size=(10, 12, 22)),
    marker("trig", "SellZone", (-88, 5, 28), size=(16, 10, 12)),
    marker("trig", "KunaiShopZone", (106, 5, 31), size=(18, 10, 12)),
])

exec(open(os.path.join(HERE, "dressing.py")).read()) if os.path.exists(os.path.join(HERE, "dressing.py")) else None

# Parts of these ids carry the greyscale checker (StudioBuilders/map/CheckerTile.png) as ColorMap of their Tint
# instead of the plain stud tile. "map" stays empty until the lead has uploaded it (never an invented id).
_ck = os.path.join(HERE, "checker_asset.txt")      # one line: the asset id the lead got for CheckerTile.png
CHECKER = {"map": open(_ck).read().strip() if os.path.exists(_ck) else "",
           "ids": [S36, S12, S27, FLAT, W, OS, "Corridor_Floor_Strip"]}

RULES = {"tints": TINTS, "groups": G, "checker": CHECKER, "kit": "ServerStorage.BuildTools.MapKit",
         "neon": ["Glow", "Strip", "Lantern", "Ring"], "noshadow": ["Banners", "Glow", "Lantern", "Plaque", "Strip", "Floor", "Ground", "Cave", "Ring", "Disc"]}


# ---- expansion (the Luau builder does exactly the same) ----------------------------------------------------
def rot(x, z, yaw):
    a = yaw % 360
    c, s = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}.get(a, (math.cos(math.radians(a)), math.sin(math.radians(a))))
    return x * c + z * s, -x * s + z * c


def expand(rules):
    out = []
    for g in rules["groups"]:
        for fx, fy, fz, fyaw, tint, idx in g["frames"]:
            base = g["path"] % idx if "%" in g["path"] else g["path"]
            for item in g["items"]:
                if idx < item.get("min", 0) or idx > item.get("max", 10 ** 9):
                    continue
                n = item.get("n") or [1, 0, 0, 0]
                n2 = n[4:] if len(n) > 4 else [1, 0, 0, 0]
                k = 0
                for j in range(n2[0]):
                    for i in range(n[0]):
                        k += 1
                        lx = item["p"][0] + n[1] * i + n2[1] * j
                        ly = item["p"][1] + n[2] * i + n2[2] * j
                        lz = item["p"][2] + n[3] * i + n2[3] * j
                        wx, wz = rot(lx, lz, fyaw)
                        name = item.get("name") or item.get("id")
                        name = name % k if "%" in name else name
                        path = base + ("/" + item["path"] if item.get("path") else "")
                        out.append({"k": item.get("k", "mesh"), "id": item.get("id"), "path": path, "name": name,
                                    "pos": [fx + wx, fy + ly, fz + wz], "yaw": (fyaw + item["yaw"]) % 360,
                                    "tint": tint, "size": item.get("size"), "on": item.get("on"),
                                    "tag": item.get("tag"), "s": item.get("s", 1), "noquery": item.get("noquery")})
    return out


LUAU = r'''--!nonstrict
-- GENERATED by StudioBuilders/map/make_layout.py. Do not edit: change the rules there and regenerate.
-- Run in Edit mode (execute_luau). Rebuilds Workspace.Map from ServerStorage.BuildTools.MapKit. Safe to re-run.
local HttpService = game:GetService("HttpService")
local CollectionService = game:GetService("CollectionService")
local R = HttpService:JSONDecode([==[__RULES__]==])
local kit = game:GetService("ServerStorage"):FindFirstChild("BuildTools")
kit = kit and kit:FindFirstChild("MapKit")
assert(kit, "ServerStorage.BuildTools.MapKit is missing")
local ONLY = __ONLY__   -- nil = everything; or a list of top folders to rebuild, e.g. {"Corridor"}

local map = workspace:FindFirstChild("Map") or Instance.new("Folder")
map.Name = "Map"; map.Parent = workspace
local function want(path)
	if not ONLY then return true end
	for _, p in ONLY do if string.sub(path, 1, #p) == p then return true end end
	return false
end
for _, top in {"Hub", "Corridor", "Plots", "Anchors", "Triggers"} do
	if not map:FindFirstChild(top) then local f = Instance.new("Folder"); f.Name = top; f.Parent = map end
end
-- Things other agents hang on map parts (badge and board SurfaceGuis, prompts) survive a rebuild: they are
-- lifted out before a folder is cleared and put back on the part with the same path afterwards.
local KEEP = {SurfaceGui = true, BillboardGui = true, ProximityPrompt = true}
local kept = {}
local function stash(root, base)
	for _, d in root:GetDescendants() do
		if KEEP[d.ClassName] and d.Parent and d.Parent:IsA("BasePart") then
			local segs, p = {}, d.Parent
			while p and p ~= root do table.insert(segs, 1, p.Name); p = p.Parent end
			table.insert(kept, {base = base, path = segs, inst = d})
		end
	end
	for _, k in kept do if k.base == base then k.inst.Parent = nil end end
end
local function restore()
	local left = {}
	for _, k in kept do
		local cur = map
		for _, seg in string.split(k.base, "/") do cur = cur and cur:FindFirstChild(seg) end
		for _, seg in k.path do cur = cur and cur:FindFirstChild(seg) end
		if cur and cur:IsA("BasePart") then k.inst.Parent = cur else table.insert(left, k) end
	end
	kept = left
end
local cleared = {}
local function clearOnce(path)   -- empty each rebuilt folder once
	if cleared[path] then return end
	cleared[path] = true
	local cur = map
	for _, seg in string.split(path, "/") do
		cur = cur:FindFirstChild(seg)
		if not cur then return end
	end
	stash(cur, path)
	cur:Destroy()
end
local function folder(path)
	local cur = map
	for _, seg in string.split(path, "/") do
		local nxt = cur:FindFirstChild(seg)
		if not nxt then nxt = Instance.new("Folder"); nxt.Name = seg; nxt.Parent = cur end
		cur = nxt
	end
	return cur
end
local EX = {[0] = {1, 0}, [90] = {0, 1}, [180] = {-1, 0}, [270] = {0, -1}}
local function rot(x, z, yaw)
	local a = yaw % 360
	local e = EX[a]
	local c, s = if e then e[1] else math.cos(math.rad(a)), if e then e[2] else math.sin(math.rad(a))
	return x * c + z * s, -x * s + z * c
end
local neon, noshadow, checker = {}, {}, {}
local CHECKERED = {Wall = true, Grass = true, Floor = true}   -- the Frame of a lane wall keeps the plain stud tile
for _, n in (R.checker and R.checker.ids or {}) do checker[n] = true end
for _, n in R.neon do neon[n] = true end
for _, n in R.noshadow do noshadow[n] = true end
local placed, missing, count, sum = {}, {}, 0, 0
local function invisible(p)
	p.Anchored = true; p.CanCollide = false; p.CanTouch = false; p.CanQuery = false
	p.Transparency = 1; p.CastShadow = false
end
for _, g in R.groups do
	for _, fr in g.frames do
		local fx, fy, fz, fyaw, tintKey, idx = fr[1], fr[2], fr[3], fr[4], fr[5], fr[6]
		local base = if string.find(g.path, "%%") then string.format(g.path, idx) else g.path
		if want(base) then
			clearOnce(base)
			local tint = R.tints[tintKey]
			for _, item in g.items do
				if idx >= (item.min or 0) and idx <= (item.max or math.huge) then
					local n = item.n or {1, 0, 0, 0}
					local n2 = if #n > 4 then {n[5], n[6], n[7], n[8]} else {1, 0, 0, 0}
					local k = 0
					for j = 0, n2[1] - 1 do
						for i = 0, n[1] - 1 do
							k += 1
							local lx = item.p[1] + n[2] * i + n2[2] * j
							local ly = item.p[2] + n[3] * i + n2[3] * j
							local lz = item.p[3] + n[4] * i + n2[4] * j
							local wx, wz = rot(lx, lz, fyaw)
							local pos = Vector3.new(fx + wx, fy + ly, fz + wz)
							local yaw = (fyaw + item.yaw) % 360
							local cf = CFrame.new(pos) * CFrame.Angles(0, math.rad(yaw), 0)
							local name = item.name or item.id
							if string.find(name, "%%") then name = string.format(name, k) end
							local parent = folder(if item.path then base .. "/" .. item.path else base)
							local kind = item.k or "mesh"
							count += 1; sum += pos.X + pos.Y + pos.Z + yaw
							if kind == "mesh" then
								local src = kit:FindFirstChild(item.id) or (item.alt and kit:FindFirstChild(item.alt))
								if not src then
									missing[item.id] = (missing[item.id] or 0) + 1
								else
									local m = src:Clone()
									m.Name = name
									if item.s and item.s ~= 1 and m:IsA("Model") then m:ScaleTo(item.s) end
									m:PivotTo(cf)
									-- a rig (hub NPC) keeps its Motor6Ds free: only Root is anchored, and it is never tinted
									local rig = m:FindFirstChildWhichIsA("AnimationController", true) ~= nil
									local root = rig and (m.PrimaryPart or m:FindFirstChild("Root"))
									if item.drop then
										for _, dn in item.drop do
											local dp = m:FindFirstChild(dn, true)
											if dp then dp:Destroy() end
										end
									end
									for _, d in m:GetDescendants() do
										if d:IsA("BasePart") then
											-- meshes never collide: invisible boxes ("col" items) carry collision and rays
											d.Anchored = (not rig) or d == root
											d.CanCollide = false; d.CanTouch = false; d.CanQuery = false
											if tint and tint[d.Name] and d:IsA("MeshPart") and not rig then
												-- MeshPart.Color does not tint a textured, vertex-coloured mesh (tested): a
												-- SurfaceAppearance with the stud tile as ColorMap and Color = tint does.
												local sa = Instance.new("SurfaceAppearance")
												sa.Name = "Tint"; sa.Color = Color3.fromHex(tint[d.Name])
												sa.ColorMap = if checker[src.Name] and CHECKERED[d.Name] and R.checker.map ~= "" then R.checker.map else d.TextureID
												sa.Parent = d
												d.Color = sa.Color
											end
											if neon[d.Name] then d.Material = Enum.Material.Neon; d.CastShadow = false end
											if noshadow[d.Name] or (item.decor and not item.shadow) then d.CastShadow = false end
											if d:IsA("MeshPart") then pcall(function() d.RenderFidelity = Enum.RenderFidelity.Automatic end) end
										end
									end
									if item.tag then CollectionService:AddTag(m, item.tag) end
									m.Parent = parent
									placed[item.id] = (placed[item.id] or 0) + 1
								end
							elseif kind == "att" then
								local host = parent:FindFirstChild(item.on)
								local a = Instance.new("Attachment")
								a.Name = name; a.Parent = host; a.WorldCFrame = cf
							else
								local p = Instance.new(if kind == "spawn" then "SpawnLocation" else "Part")
								p.Name = name
								p.Size = if item.size then Vector3.new(item.size[1], item.size[2], item.size[3]) else Vector3.new(1, 1, 1)
								p.CFrame = cf
								invisible(p)
								if kind == "spawn" then p.Neutral = true; p.Duration = 0 end
								if kind == "col" then p.CanCollide = true; p.CanQuery = not item.noquery end
								if kind == "trig" then p.CanTouch = true end
								p.Parent = parent
							end
						end
					end
				end
			end
			restore()
			task.wait()
		end
	end
end
restore()
-- GUIs whose part is gone (the gate badges, now that the gates are) are parked, not destroyed
local lost = #kept
if lost > 0 then
	local park = map:FindFirstChild("KeptGuis") or Instance.new("Folder")
	park.Name = "KeptGuis"; park.Parent = map
	for _, k in kept do
		k.inst.Name = string.gsub(k.base, "/", "_") .. "_" .. table.concat(k.path, "_") .. "_" .. k.inst.Name
		k.inst.Parent = park
	end
end
for _, plot in map.Plots:GetChildren() do
	local n = tonumber(string.match(plot.Name, "%d+"))
	if n then plot:SetAttribute("PlotId", n) end
end
if map.Hub:FindFirstChild("Ground") and map.Hub.Ground:FindFirstChild("Collision") then
	local bp = workspace:FindFirstChild("Baseplate"); if bp then bp:Destroy() end
end
if map.Anchors:FindFirstChild("Spawn") then
	for _, c in workspace:GetChildren() do if c:IsA("SpawnLocation") then c:Destroy() end end
end
local miss = {}
for id, c in missing do table.insert(miss, id .. " x" .. c) end
table.sort(miss)
local got = {}
for id, c in placed do table.insert(got, id .. " x" .. c) end
table.sort(got)
return string.format("placements=%d checksum=%.3f\nplaced: %s\nmissing in MapKit: %s\nGUIs parked in Map.KeptGuis (their part is gone): %d", count, sum,
	table.concat(got, ", "), if #miss > 0 then table.concat(miss, ", ") else "none", lost)
'''


def main():
    json.dump(RULES, open(os.path.join(HERE, "layout_rules.json"), "w"), separators=(",", ":"))
    ex = expand(RULES)
    json.dump(ex, open(os.path.join(HERE, "layout_expanded.json"), "w"), separators=(",", ":"))
    only = [a for a in sys.argv[1:] if not a.startswith("--")]      # e.g.  python make_layout.py Corridor Hub/LaunchStrip  -> BuildMap.luau rebuilds only those
    part = dict(RULES)
    if only:                 # a partial builder carries only the groups it rebuilds
        part["groups"] = [g for g in G if any(g["path"].startswith(o) or o.startswith(g["path"].split("%")[0]) for o in only)]
        used = {f[4] for g in part["groups"] for f in g["frames"]}
        part["tints"] = {k: v for k, v in TINTS.items() if k in used}
    luau = LUAU.replace("__RULES__", json.dumps(part, separators=(",", ":")))
    luau = luau.replace("__ONLY__", "{" + ", ".join(json.dumps(o) for o in only) + "}" if only else "nil")
    open(os.path.join(HERE, "BuildMap.luau"), "w", newline="\n").write(luau)
    # the same builder as a function kept in Studio between calls: shared.SA4_BuildMap(rulesJson, {"Hub", ...})
    fn = LUAU.replace("local R = HttpService:JSONDecode([==[__RULES__]==])", "local R = HttpService:JSONDecode(rulesJson)")
    fn = fn.replace("local ONLY = __ONLY__", "-- ONLY: nil = everything, or a list of path prefixes")
    assert "__RULES__" not in fn and "__ONLY__" not in fn
    fn = "shared.SA4_BuildMap = function(rulesJson, ONLY)\n" + fn.replace("--!nonstrict\n", "") + "\nend\nreturn 'builder set'\n"
    open(os.path.join(HERE, "SetBuilder.luau"), "w", newline="\n").write(fn)
    json.dump(part, open(os.path.join(HERE, "rules_part.json"), "w"), separators=(",", ":"))
    checksum = sum(p["pos"][0] + p["pos"][1] + p["pos"][2] + p["yaw"] for p in ex)
    ids = {}
    for p in ex:
        if p["k"] == "mesh":
            ids[p["id"]] = ids.get(p["id"], 0) + 1
    print("placements=%d checksum=%.3f luau_bytes=%d" % (len(ex), checksum, len(luau)))
    print(", ".join("%s x%d" % kv for kv in sorted(ids.items())))


if __name__ == "__main__":
    main()
