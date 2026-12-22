"""The five dice (SA-4). Sheets: ConceptSheets/Dice. 4-stud cubes of 23 x 23 x 23 blocks with 12 straight edges.
Made to read on a phone, where a die is about 2 studs across: big flush pips in strong contrast, the single
pip of the 1 the largest, every pip one block clear of the edge frame. Opposite faces add to 7.

Face layout (what the throw code expects): 1 on top, 2 in front, 3 on the right as seen from the front.
  Blender +Z top    = 1      Blender -Z bottom = 6
  Blender -Y front  = 2      Blender +Y back   = 5      (Roblox: front is -Z)
  Blender +X        = 3      Blender -X        = 4      (Roblox: 3 is on -X, 4 on +X)
Origin: centre of the cube."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

N = 23
H = N // 2
FACES = {  # name: (axis, side, pips)
    "top": (2, 1, 1), "bottom": (2, 0, 6), "front": (1, 0, 2), "back": (1, 1, 5), "right": (0, 1, 3), "left": (0, 0, 4)}
# pips per face: (first block u, first block v, width)
Z5 = (3, 9, 15)                                     # three 5-wide pips in a row: 2 frame + 1 clear + 5 + 1 + 5 + 1 + 5 ...
PIPS = {1: [(7, 7, 9)],
        2: [(3, 13, 7), (13, 3, 7)],
        3: [(Z5[k], Z5[k], 5) for k in range(3)],
        4: [(3, 3, 7), (3, 13, 7), (13, 3, 7), (13, 13, 7)],
        5: [(Z5[i], Z5[j], 5) for i, j in ((0, 0), (0, 2), (2, 0), (2, 2), (1, 1))],
        6: [(Z5[i], Z5[j], 5) for i in (0, 2) for j in range(3)]}
FREE = {1: (0, 2), 2: (1, 1), 3: (0, 2), 4: (1, 1), 5: (1, 0), 6: (1, 1)}   # a 5 x 5 zone no pip uses


def cell(axis, side, u, v):
    c = [0, 0, 0]
    c[axis] = (N - 1) if side else 0
    o = [a for a in (0, 1, 2) if a != axis]
    c[o[0]], c[o[1]] = u, v
    return (c[0] - H, c[1] - H, c[2] - H)


def pip_cells(n):
    out = set()
    for (u0, v0, w) in PIPS[n]:
        cut = (w - 3) // 2                          # 5 -> 1, 7 -> 2, 9 -> 3 blocks off each corner
        for du in range(w):
            for dv in range(w):
                if min(du, w - 1 - du) + min(dv, w - 1 - dv) < cut:
                    continue
                out.add((u0 + du, v0 + dv))
    return out


def die(id, frame, pip, body, deco=None, outline=None, notes="", blank=False):
    """body(u, v, face) -> hex of a face block; deco(face, n, pips) -> {(u, v): hex} painted over the face,
    never over a pip; outline = hex of a square tile behind every pip, one block larger (for busy faces).
    blank = no pips on any side (code puts Digit_0..9 meshes there); its origin is the exact centre of the cube."""
    m = kv.Model(id, "Dice", "die", voxel=4.0 / N, odd=True, origin="custom", symmetric=None, notes=notes)
    D = m.vox()
    for x in range(-H, H + 1):
        for y in range(-H, H + 1):
            for z in range(-H, H + 1):
                d = sorted((H - abs(x), H - abs(y), H - abs(z)))
                if d[0] + d[1] >= 1:                 # the 12 edges lose one row: straight, slightly soft
                    D.set(x, y, z, frame)
    for name, (axis, side, n) in FACES.items():
        pips = set() if blank else pip_cells(n)
        tiles = set() if blank else {(u, v) for (u0, v0, w) in PIPS[n]
                                     for u in range(u0 - 1, u0 + w + 1) for v in range(v0 - 1, v0 + w + 1)}
        extra = deco(name, n, pips) if deco else {}
        for u in range(2, N - 2):
            for v in range(2, N - 2):
                if (u, v) in pips:
                    col = pip
                elif outline and (u, v) in tiles:    # a dark square tile behind each pip (cheaper than a ring)
                    col = outline
                else:
                    col = extra.get((u, v)) or body(u, v, name)
                D.set(*cell(axis, side, u, v), col)
    # cells -11..11 span -11..12 cell corners on Y and Z (only X has the half-cell shift of an odd grid), so the
    # true centre of the cube is half a cell up and back. The five pip dice keep the old origin (they are uploaded).
    half = 0.5 * 4.0 / N
    m.part("Die", D, (0.0, half, half) if blank else (0.0, 0.0, 0.0))
    if blank:
        m.meta.update(origin="exact centre of the cube", pips="none: code places Digit_0..Digit_9 on the six sides",
                      digit_zone="the middle 3.2 x 2.2 studs of every side are plain body colour",
                      sides="all six sides are the same; side numbers are only the names of the Blender axes")
        return m
    m.meta.update(origin="centre", pips="flush, painted", faces={
        "top +Z": 1, "bottom -Z": 6, "front -Y (Roblox -Z)": 2, "back +Y (Roblox +Z)": 5,
        "Blender +X = Roblox -X (right, seen from the front)": 3, "Blender -X = Roblox +X": 4})
    return m


def normal_white():
    return die("Die_Normal_White", "#C4CADA", "#1C1C26", lambda u, v, f: "#E4E5EF")


def gold():
    SH = "#FDDB6D"

    def deco(face, n, pips):
        L = ((2, 20), (3, 20), (4, 20), (2, 19), (2, 18))
        return {c: SH for c in L + tuple((N - 1 - u, N - 1 - v) for u, v in L)}      # shine on 2 opposite corners
    return die("Die_Gold", "#E48B05", "#421F04", lambda u, v, f: "#FCB306", deco)


def glitch():
    PINK, WH = "#FB34AB", "#F5F5F5"

    def deco(face, n, pips):
        near = {(u + a, v + b) for (u, v) in pips for a in (-1, 0, 1) for b in (-1, 0, 1)}
        seed, out = n * 7 + 3, {}
        for k in range(2):                           # 2 short strip pairs per face, kept clear of the pips
            seed = (seed * 37 + 11) % 101
            row, length = 3 + seed % 16, 3 + (seed // 16) % 4
            for i in range(length):
                u = (2 + i) if k % 2 == 0 else (N - 3 - i)
                for dv, col in ((0, PINK), (1, WH)):
                    if (dv == 1 and i >= length - 2) or (u, row + dv) in near or row + dv > N - 3:
                        continue
                    out[(u, row + dv)] = col
        return out
    return die("Die_Glitch", "#036573", "#062A33", lambda u, v, f: "#04D6C4", deco,
               notes="Pips are dark, not white as on the sheet: dark on teal reads at 2 studs without a tile behind.")


def void():
    CRACK = "#882EDF"

    def deco(face, n, pips):
        i, j = FREE[n]
        u0, v0 = Z5[i], Z5[j] + 1
        steps = [(0, 0), (1, 0), (1, 1), (2, 1), (3, 1)] if n % 2 else [(0, 1), (1, 1), (2, 1), (2, 0), (3, 0)]
        return {(u0 + a, v0 + b): CRACK for a, b in steps}
    return die("Die_Void", "#441D6C", "#EA64FB", lambda u, v, f: "#1F1232", deco,
               notes="Pips are painted. For Neon pips they would have to be a second part (about 1,000 more tris).")


def rainbow():
    BANDS = ["#EC4B44", "#FA8D1B", "#FDDB2C", "#4BC655", "#3DACF5", "#955BEB"]

    def body(u, v, f):                               # six straight bands, red on top (calm behind the pips)
        return BANDS[min(5, (N - 3 - v) * 6 // 19)]
    return die("Die_Rainbow", "#ECECF1", "#241F38", body,
               notes="Pips are dark, not white as on the sheet: white is lost on the yellow band.")


# ---- blank versions: same frame, body and details, no pips. Details stay in the top and bottom 3 rows of a side,
# clear of the middle where the two digits sit (2 studs high, up to 2.8 wide).
def gold_blank():
    SH = "#FDDB6D"

    def deco(face, n, pips):
        L = ((2, 20), (3, 20), (4, 20), (2, 19), (2, 18))
        return {c: SH for c in L + tuple((N - 1 - u, N - 1 - v) for u, v in L)}
    return die("Die_Gold_Blank", "#E48B05", "#421F04", lambda u, v, f: "#FCB306", deco, blank=True)


def glitch_blank():
    PINK, WH = "#FB34AB", "#F5F5F5"

    def deco(face, n, pips):
        out = {}
        for k, row in ((0, 18), (1, 3)):             # one strip pair top left, one bottom right
            length = 4 + (n * 3 + k * 2) % 4
            for i in range(length):
                u = (2 + i) if k == 0 else (N - 3 - i)
                out[(u, row)] = PINK
                if i < length - 2:
                    out[(u, row + 1)] = WH
        return out
    return die("Die_Glitch_Blank", "#036573", "#062A33", lambda u, v, f: "#04D6C4", deco, blank=True)


def void_blank():
    CRACK = "#882EDF"

    def deco(face, n, pips):
        a = [(0, 0), (1, 0), (1, 1), (2, 1), (3, 1)]
        b = [(0, 1), (1, 1), (2, 1), (2, 0), (3, 0)]
        first, second = (a, b) if n % 2 else (b, a)
        out = {(3 + du, 18 + dv): CRACK for du, dv in first}
        out.update({(15 + du, 3 + dv): CRACK for du, dv in second})
        return out
    return die("Die_Void_Blank", "#441D6C", "#EA64FB", lambda u, v, f: "#1F1232", deco, blank=True)


def rainbow_blank():
    BANDS = ["#EC4B44", "#FA8D1B", "#FDDB2C", "#4BC655", "#3DACF5", "#955BEB"]
    return die("Die_Rainbow_Blank", "#ECECF1", "#241F38", lambda u, v, f: BANDS[min(5, (N - 3 - v) * 6 // 19)],
               blank=True)


REGISTRY = {"Die_Gold_Blank": gold_blank, "Die_Glitch_Blank": glitch_blank, "Die_Void_Blank": void_blank,
            "Die_Rainbow_Blank": rainbow_blank,
            "Die_Normal_White": normal_white, "Die_Gold": gold, "Die_Glitch": glitch, "Die_Void": void,
            "Die_Rainbow": rainbow}
