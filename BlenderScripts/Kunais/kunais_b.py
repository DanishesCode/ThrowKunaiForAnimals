"""Kunais 04 to 16 (SA-4), drawn as pixel maps of the sheet's FRONT view.

art(id, voxel, rows, legend): rows run from the tip (first) to the ring (last). A row is either the full width
or the left half including the centre column (it is then mirrored). Left in the map = Blender -X.
legend: char -> (hex, part, depth[, extra])
  depth 1   : the middle layer only (thin edge)
  depth 3   : the full thickness, z 0..2
  depth 5   : one block proud on the front and the back, z -1..3
  depth "F" : one block proud on the front only, z 0..3
  depth "G" : glow skin. Part "Glow" gets the front and back layer (z 0 and 2); the part named in `extra`
              keeps the middle layer, so that part stays in one piece. extra = (core_part[, core_hex])
  extra (for depth 3 / "F") = the back colour: the front layer(s) take `hex`, the rest takes the back colour,
              for faces that exist on the front only.
The model lies flat like the first three kunais: blade toward +Y, front = +Z (high z), origin at the grip centre.
Neon-ready stripes are the separate part "Glow" (meta.neon)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

T = 3


def art(id, voxel, rows, legend, post=None, notes="", order=("Blade", "Collar", "Handle", "Ring"), full=False):
    n = max(len(r) for r in rows)
    half = min(len(r) for r in rows)
    assert all(len(r) in (n, half) for r in rows), (id, [len(r) for r in rows])
    full_w = n if (full or half != n) else 2 * n - 1    # rows of one length are halves unless full=True
    assert half == n or full_w == 2 * half - 1, (id, full_w, half)
    cx = (full_w - 1) // 2
    m = kv.Model(id, "Kunais", "kunai", voxel=voxel, odd=True, origin="custom", notes=notes, symmetric="X",
                 render_rot=(math.radians(90), 0, 0))
    parts = {}

    def P(name):
        if name not in parts:
            parts[name] = m.vox()
        return parts[name]

    H = len(rows)
    for i, row in enumerate(rows):
        if len(row) != full_w:
            row = row + row[-2::-1]
        y = H - 1 - i
        for j, ch in enumerate(row):
            if ch == ".":
                continue
            x = j - cx
            e = legend[ch]
            col, part, depth = e[0], e[1], e[2]
            extra = e[3] if len(e) > 3 else None
            if depth == "G":
                core = extra if isinstance(extra, tuple) else (extra,)
                P(core[0]).set(x, y, 1, core[1] if len(core) > 1 else col)
                P("Glow").set(x, y, 0, col); P("Glow").set(x, y, 2, col)
                continue
            z0, z1 = {1: (1, 1), 3: (0, 2), 5: (-1, 3), "F": (0, 3)}[depth]
            for z in range(z0, z1 + 1):
                front = z >= 2
                P(part).set(x, y, z, col if (extra is None or front) else extra)
    if post:
        post(parts, H)
    hy = [c[1] for c in parts["Handle"].c]
    grip = (min(hy) + max(hy) + 1) / 2.0
    origin = (0.0, grip * voxel, 1.5 * voxel)
    allc = set()
    names = [p for p in order if p in parts] + sorted(p for p in parts if p not in order)
    for name in names:
        v = parts[name]
        if not v.c:
            continue
        before = set(v.c)
        added = v.fix_diagonals()
        if added:
            print("KUNAI_FIX %s %s +%d cells %s" % (id, name, added, sorted(set(v.c) - before)))
        both = allc & set(v.c)
        if both:
            print("KUNAI_OVERLAP %s %s %s" % (id, name, sorted(both)[:6]))
        allc |= set(v.c)
        if any(v.c.get((-x, y, z)) != col for (x, y, z), col in v.c.items()):
            m.symmetric = None                          # lopsided shape or colours: no mirror check
        m.part(name, v, joint=origin)
    if "Glow" in parts and parts["Glow"].c:
        m.meta["neon"] = ["Glow"]
    m.meta["grip_centre"] = "origin"; m.meta["blade_axis"] = "+Y in Blender"; m.meta["front"] = "+Z in Blender"
    m.meta["length_studs"] = H * voxel
    return m


def wrap(v, ca, cb, y0=None, y1=None, step=2, only=None):
    """Diagonal stepped wrap in two colours on the cells of v (rows y0..y1), running round the edges."""
    xs = [c[0] for c in v.c]
    hw = max(abs(x) for x in xs)
    for (x, y, z) in list(v.c):
        if (y0 is not None and y < y0) or (y1 is not None and y > y1):
            continue
        if only and v.c[(x, y, z)] != only:
            continue
        k = x + y + (z if abs(x) == hw else 0)
        v.c[(x, y, z)] = ca if (k // step) % 2 == 0 else cb


def helix(v, band, period, width=1, only=None, flip=False):
    """One band winding round the handle: recolours cells where (x + y) mod period < width."""
    hw = max(abs(c[0]) for c in v.c)
    for (x, y, z) in list(v.c):
        if only and v.c[(x, y, z)] != only:
            continue
        k = (-x if flip else x) + y + (z if abs(x) == hw else 0)
        if k % period < width:
            v.c[(x, y, z)] = band


# ---------------------------------------------------------------------------------------------- 04 Forest Leaf
def forest_leaf():
    """Sheet Kunai_04: one plump jade leaf with a darker stepped border, a pale centre vein and 3 pairs of stepped
    side veins raised a block; 2 bright green square curls as the collar; brown twig handle with one green vine
    winding round it; dark brown round ring."""
    G, D, V, C, C2, TW, RB, VINE = "#22AC53", "#127243", "#D2F7AB", "#93E345", "#5FBF2E", "#7B4B25", "#54311B", "#3DBB3A"
    L = {"d": (D, "Blade", 1), "g": (G, "Blade", 3), "v": (V, "Blade", 5),
         "c": (C, "Collar", 3), "C": (C2, "Collar", 5), "t": (TW, "Handle", 3), "r": (RB, "Ring", 3)}
    rows = [
        "......d",
        ".....dv",
        "....dgv",
        "...dggv",
        "..dvvgv",
        ".dggvvv",
        ".dggggv",
        "dgggggv",
        "dvvvggv",
        "dggvvvv",
        "dgggggv",
        ".dggggv",
        ".dvvvgv",
        "..dgvvv",
        "...dggv",
        "....dgv",
        ".....dv",
        "..ccccc",
        "..cCctt",
        "..ccctt",
        ".....tt", ".....tt", ".....tt", ".....tt", ".....tt", ".....tt",
        "....rrr",
        "...rr..",
        "...r...",
        "...r...",
        "...rr..",
        "....rrr",
    ]

    def post(p, H):
        helix(p["Handle"], VINE, 4, 1)
    return art("Kunai_04_ForestLeaf", 0.125, rows, L, post)


# ---------------------------------------------------------------------------------------------- 05 Desert Fang
def desert_fang():
    """Sheet Kunai_05: amber sandstone blade narrowing to the tip in big square saw steps, darker orange and pale
    sand bands; stepped sandstone collar with a square turquoise gem raised on both faces; dark brown handle
    with 2 turquoise bands; square amber ring with a square hole."""
    A, O, D, P_, TQ, BR = "#FDC54C", "#DC7B14", "#A3530A", "#FED57C", "#22BEB5", "#74391A"
    L = {"A": (A, "Blade", 3), "O": (O, "Blade", 3), "D": (D, "Blade", 3), "P": (P_, "Blade", 3),
         "a": (A, "Blade", 1), "o": (O, "Blade", 1), "d": (D, "Blade", 1), "p": (P_, "Blade", 1),
         "S": (A, "Collar", 3), "s": (O, "Collar", 3), "T": (TQ, "Collar", 5),
         "B": (BR, "Handle", 3), "t": (TQ, "Handle", 5), "R": (A, "Ring", 3), "r": (O, "Ring", 3)}
    rows = [
        ".....a",
        ".....a",
        "....aA",
        "....aA",
        "....oO",
        "...pPP",
        "...pPP",
        "...oOO",
        "...oOO",
        "..oOOO",
        "..dDDD",
        "..oOOO",
        "..aAAA",
        ".pPPPP",
        ".pPPPP",
        ".aAAAA",
        "oOOOOO",
        "dDDDDD",
        "oOOOOO",
        ".sssss",
        ".SSSTT",
        ".SSSTT",
        "..SSTT",
        "...sss",
        "....BB", "....tt", "....BB", "....BB", "....tt", "....BB",
        "...RRR",
        "...R..",
        "...R..",
        "...R..",
        "...rrr",
    ]
    return art("Kunai_05_DesertFang", 0.115, rows, L)


# ---------------------------------------------------------------------------------------------- 06 Viper Venom
def viper_venom():
    """Sheet Kunai_06: 2 lime prongs like a tuning fork with purple block tips and 3 plain yellow square scales
    each; friendly green snake head as the collar (yellow eyes, black pupils, white glint, lime snout with 2
    nostrils, front only); near-black handle with the green body winding round it twice as stepped bands, one
    plain yellow square on each coil; dark green ring with the lime tail tip over the hole."""
    GR, DG, YE, LI, PU, BK, WH = "#44BB23", "#146D29", "#FCE10A", "#A4E423", "#7B35AB", "#1E232C", "#FFFFFF"
    L = {"p": (PU, "Prongs", 3), "L": (LI, "Prongs", 3), "Y": (YE, "Prongs", 5),
         "G": (GR, "Head", 3), "E": (YE, "Head", 3, GR), "W": (WH, "Head", 3, GR), "k": (BK, "Head", 3, GR),
         "l": (LI, "Head", "F"), "N": (DG, "Head", 3, LI),
         "K": (BK, "Handle", 3), "S": (GR, "Handle", 5), "y": (YE, "Handle", 5),
         "D": (DG, "Ring", 3), "t": (LI, "Ring", 3)}
    rows = [
        "ppp...",
        "ppp...",
        "LLL...",
        "LYL...",
        "LLL...",
        "LLL...",
        "LYL...",
        "LLL...",
        "LLL...",
        "LYL...",
        "LLL...",
        "LLLL..",
        ".LLLL.",
        "..GGGG",
        "..WEGG",
        "..EkGG",
        "..Glll",
        "...lNl",
        "...lll",
        "....KKK....",
        "...SSyS....",
        "....SSSS...",
        "....KKK....",
        "....KKK....",
        "...SSyS....",
        "....SSSS...",
        "....KKK....",
        "....KKK....",
        "...DDD",
        "..DD.t",
        "..D...",
        "..D...",
        "..DD..",
        "...DDD",
    ]
    return art("Kunai_06_ViperVenom", 0.12, rows, L, order=("Prongs", "Head", "Handle", "Ring"))


# ---------------------------------------------------------------------------------------------- 07 Frost Shard
def frost_shard():
    """Sheet Kunai_07: tall pale blue ice crystal blade with a deeper blue stepped border and a white shine stripe
    down the left edge of the front; 2 short ice crystals with white tops growing up and out from the white
    frost collar; deep blue handle with darker diagonal wrap steps and a white frost cap; pale blue six-lobed
    snowflake ring."""
    I, B, W, DB, NV, GB = "#83E4FD", "#3BAAF4", "#F3F9FD", "#206DD5", "#173575", "#BDC9DC"
    L = {"B": (B, "Blade", 1), "I": (I, "Blade", 3),
         "w": (W, "Collar", 3), "i": (I, "Collar", 3), "q": (GB, "Collar", 3),
         "H": (DB, "Handle", 3), "c": (W, "Handle", 5), "R": (I, "Ring", 3)}
    rows = [
        "......B",
        "......B",
        ".....BI",
        ".....BI",
        "....BII",
        "....BII",
        "...BIII",
        "...BIII",
        "..BIIII", "..BIIII", "..BIIII", "..BIIII", "..BIIII",
        "w.BIIII",
        "wi.BIII",
        ".iiBIII",
        "..iiBII",
        "...iBII",
        "..wwwww",
        "...qqqq",
        ".....HH", ".....HH", ".....HH", ".....HH", ".....HH", ".....HH", ".....HH",
        "....ccc",
        "......R",
        "...RRRR",
        "....R..",
        "....R..",
        "...RRRR",
        "......R",
    ]

    def post(p, H):
        wrap(p["Handle"], DB, NV, only=DB)
        b = p["Blade"]
        for y in set(c[1] for c in b.c):                          # the shine: the leftmost thick column, front only
            xs = [x for (x, yy, z) in b.c if yy == y and z == 2]
            if len(xs) >= 5:
                b.c[(min(xs), y, 2)] = W
    return art("Kunai_07_FrostShard", 0.12, rows, L, post)


# ---------------------------------------------------------------------------------------------- 08 Tidal Trident
def tidal_trident():
    """Sheet Kunai_08: 3 sea-blue prongs, lighter at the top and darker at the base, the middle one tallest, a
    cream wave stripe across each; cream scallop shell collar with stepped ribs, pink lower edges and 1 gold
    pearl on the front; coral handle with 2 pairs of short upturned branches with pale tips; round ring, light
    blue on top, cream in the middle, dark blue below."""
    S, D, CO, PC, CR, CR2, GO = "#07A5DA", "#046AB4", "#FC7A65", "#F4BEA2", "#F2E8D2", "#DDCDB0", "#FCC634"
    L = {"S": (S, "Prongs", 3), "D": (D, "Prongs", 3), "M": (CR, "Prongs", 3), "e": (S, "Prongs", 1),
         "m": (CR, "Collar", 3), "n": (CR2, "Collar", 5), "g": (GO, "Collar", "F", CR), "k": (PC, "Collar", 3),
         "C": (CO, "Handle", 3), "P": (PC, "Handle", 3),
         "s": (S, "Ring", 3), "c": (CR, "Ring", 3), "d": (D, "Ring", 3)}
    rows = [
        "......e",
        "......S",
        ".....SS",
        ".....SS",
        ".....MM",
        ".....MM",
        "e....SS",
        "SS...SS",
        "SS...SS",
        "MM...DD",
        "MM...DD",
        "DD...DD",
        "DDD..DD",
        ".DDDDDD",
        "..DDDDD",
        "...DDDD",
        "...mmmm",
        "..mnmnm",
        "..mnmng",
        "...kmnm",
        "....kkk",
        ".....CC",
        "...P.CC",
        "...CCCC",
        ".....CC",
        "...P.CC",
        "...CCCC",
        ".....CC",
        ".....CC",
        "....sss",
        "...ss..",
        "...c...",
        "...d...",
        "...dd..",
        "....ddd",
    ]
    return art("Kunai_08_TidalTrident", 0.12, rows, L, order=("Prongs", "Collar", "Handle", "Ring"))


# ---------------------------------------------------------------------------------------------- 09 Storm Caller
def storm_caller():
    """Sheet Kunai_09: bronze blade shaped like a zigzag lightning bolt with a glowing cyan stripe along the whole
    bolt (Glow, both faces); 2 short yellow stepped forks at the collar; bronze collar with 1 square cyan gem;
    navy handle with 2 cyan bands; bronze ring with a square hole and 4 square cyan lights. Lopsided on purpose."""
    BZ, BZ2, CY, YE, NV = "#CB7C2A", "#8C4E19", "#14CCDC", "#FEDD23", "#2B3549"
    L = {"Z": (BZ, "Blade", 1), "C": (CY, "Glow", "G", ("Blade", BZ2)),
         "Y": (YE, "Collar", 3), "B": (BZ, "Collar", 3), "b": (BZ2, "Collar", 3), "g": (CY, "Glow", "G", ("Collar",)),
         "N": (NV, "Handle", 3), "c": (CY, "Glow", "G", ("Handle",)),
         "R": (BZ, "Ring", 3), "r": (CY, "Glow", "G", ("Ring",))}
    rows = [
        ".......Z...",
        "......ZCZ..",
        ".....ZCCZ..",
        "....ZCCZ...",
        "...ZCCZ....",
        "..ZCCCCCCZ.",
        "..ZZZZZCCZ.",
        ".....ZCCZ..",
        "....ZCCZ...",
        "...ZCCZ....",
        "..ZCCCCCZ..",
        "..ZZZZCCZ..",
        "....ZCCZ...",
        "YY..ZCZ..YY",
        ".YY.ZCZ.YY.",
        "..YBBBBBY..",
        "...BBgBB...",
        "....bbb....",
        "....NNN....",
        "....ccc....",
        "....NNN....",
        "....NNN....",
        "....ccc....",
        "....NNN....",
        "....NNN....",
        "..RRRrRRR..",
        "..R.....R..",
        "..R.....R..",
        "..r.....r..",
        "..R.....R..",
        "..R.....R..",
        "..RRRrRRR..",
    ]
    return art("Kunai_09_StormCaller", 0.13, rows, L, full=True)


# ---------------------------------------------------------------------------------------------- 10 Hex Shadow
def hex_shadow():
    """Sheet Kunai_10: 3 dark purple blades from one collar, the middle one tallest, the side ones half as tall
    and angled outward, each with a glowing violet-pink rune line down the middle (Glow); paler purple hexagon
    collar with a glowing pink gem; near-black handle with 5 wrap ridges; pale purple hexagon ring."""
    P_, D, PK, NK, NK2, LP = "#5A3E85", "#34135D", "#F1ABFE", "#1E122C", "#33214A", "#8C6EB9"
    L = {"D": (D, "Blades", 1), "P": (P_, "Blades", 3), "K": (PK, "Glow", "G", ("Blades", P_)),
         "L": (LP, "Collar", 3), "g": (PK, "Glow", "G", ("Collar",)),
         "N": (NK, "Handle", 3), "n": (NK2, "Handle", 5), "R": (LP, "Ring", 3)}
    rows = [
        ".......D",
        ".......D",
        "......DK",
        "......DK",
        ".....DPK", ".....DPK", ".....DPK", ".....DPK", ".....DPK",
        "D....DPK",
        "DD...DPK",
        "DKD..DPK",
        "DKD..DPK",
        "DKKD.DPK",
        ".DKD.DPK",
        ".DKKDDPK",
        "..DKDDPK",
        "..DKKDPK",
        "...DKDPK",
        "...DDDDD",
        ".....LLL",
        "....LLgg",
        "....LLgg",
        ".....LLL",
        "......nn", "......NN", "......nn", "......NN", "......nn", "......NN", "......nn", "......NN", "......nn",
        ".....RRR",
        "....RR..",
        "....R...",
        "....R...",
        "....RR..",
        ".....RRR",
    ]
    return art("Kunai_10_HexShadow", 0.115, rows, L, order=("Blades", "Collar", "Handle", "Ring"))


# ---------------------------------------------------------------------------------------------- 11 Overdrive Mecha
def overdrive_mecha():
    """Sheet Kunai_11: dark navy steel blade with 4 square steel teeth on each side like a machine belt and a neon
    cyan light strip down the middle to the tip (Glow); collar with 2 hot pink light blocks, a pale steel centre
    plate and a small square exhaust pipe on each side; dark handle with 3 raised yellow grip bars and pale
    steel caps; dark gear-shaped ring with notches."""
    NV, ST, CY, PK, YE, PS = "#2E324B", "#535F8A", "#1CEDFA", "#FA3594", "#FCDA45", "#D4DCED"
    L = {"N": (NV, "Blade", 3), "e": (ST, "Blade", 1), "S": (ST, "Blade", 3), "C": (CY, "Glow", "G", ("Blade", NV)),
         "M": (NV, "Collar", 3), "X": (PS, "Collar", 3), "k": (PK, "Glow", "G", ("Collar",)), "p": (PS, "Collar", 5),
         "q": (PS, "Handle", 5), "h": (NV, "Handle", 3), "y": (YE, "Handle", 5), "G": (NV, "Ring", 3)}
    rows = [
        ".....C",
        "....eC",
        "...eNC",
        "..eNNC",
        "SSNNNC", "SSNNNC", "..eNNC", "..eNNC",
        "SSNNNC", "SSNNNC", "..eNNC", "..eNNC",
        "SSNNNC", "SSNNNC", "..eNNC", "..eNNC",
        "SSNNNC", "SSNNNC", "..eNNC", "..eNNC",
        ".MMMMM",
        "XMkkpp",
        ".MMMMM",
        "....qq", "....hh", "....yy", "....hh", "....yy", "....hh", "....yy", "....hh", "....qq",
        "...GGG",
        "..GG..",
        "...G..",
        "..GG..",
        "...G..",
        "..GG..",
        "...GGG",
    ]
    return art("Kunai_11_OverdriveMecha", 0.115, rows, L)


# ---------------------------------------------------------------------------------------------- 12 Magma Core
def magma_core():
    """Sheet Kunai_12: broad black-brown volcanic rock blade in 3 dark shades with a branching glowing orange lava
    crack from the collar to near the tip and out to both edges (Glow, not mirrored); hot yellow square core in
    a red-orange plate at the blade's base, raised on both faces; black rock spikes on both sides of the
    collar; dark handle with 3 glowing orange bands; black rock ring with 4 orange seams."""
    A, B, M, OR, YE, RD = "#2F1E24", "#652E33", "#48252B", "#FD6D03", "#FECE06", "#CC2707"
    L = {"B": (B, "Blade", 3), "O": (OR, "Glow", "G", ("Blade", A)), "R": (RD, "Blade", 5), "Y": (YE, "Blade", 5),
         "S": (A, "Collar", 3), "h": (A, "Handle", 3), "o": (OR, "Glow", "G", ("Handle",)),
         "G": (A, "Ring", 3), "s": (OR, "Glow", "G", ("Ring",))}
    rows = [
        "......B......",
        ".....BBB.....",
        ".....BBB.....",
        "....BBBBB....",
        "...BBBOBBB...",
        "...BBOOBBB...",
        "..BBBOBBBBB..",
        ".BBBBOBBBBOO.",
        ".BBBBOOOOOOB.",
        "BBBBBOBBBBBBB",
        "BBBBBOOBBBBBB",
        "OOOBBBOBBBBBB",
        "BBOOOOOBBBBBB",
        "BBBBBBOBBBBBB",
        ".BBBBBOOBBBB.",
        ".BBBBBBOBBOO.",
        "..BBBBBOOOO..",
        "..BBBBOOBBB..",
        "...BRRRRRB...",
        "...BRYYYRB...",
        "....RYYYR....",
        "....RRRRR....",
        "SS.SSSSSSS.SS",
        ".SSSSSSSSSSS.",
        "...SSSSSSS...",
        ".....hhh.....", ".....ooo.....", ".....hhh.....", ".....hhh.....", ".....ooo.....",
        ".....hhh.....", ".....hhh.....", ".....ooo.....", ".....hhh.....",
        "...GGGsGGG...",
        "...GG...GG...",
        "...s.....s...",
        "...GG...GG...",
        "...GGGsGGG...",
    ]

    def post(p, H):
        b = p["Blade"]
        xs = {}
        for (x, y, z) in b.c:
            xs.setdefault(y, []).append(x)
        for (x, y, z), col in list(b.c.items()):                 # rock in 3 shades, in blocks of 2; thin at the rim
            if col != B:
                continue
            k = ((x + 20) // 2 * 7 + (y // 2) * 13 + ((x + 20) // 2) * (y // 2)) % 5
            b.c[(x, y, z)] = (A, B, M, A, M)[k]
        for (x, y, z) in list(b.c):
            if z != 1 and (x == min(xs[y]) or x == max(xs[y])) and b.c[(x, y, z)] in (A, B, M):
                del b.c[(x, y, z)]
        for v in (p["Collar"], p["Ring"]):
            for (x, y, z), col in list(v.c.items()):
                if col == A and (x * 3 + y * 5) % 4 == 0:
                    v.c[(x, y, z)] = M
    return art("Kunai_12_MagmaCore", 0.115, rows, L, post, full=True)


# ---------------------------------------------------------------------------------------------- 13 Dragonbone
def dragonbone():
    """Sheet Kunai_13: crimson blade like a stepped wavy flame with an orange inner stripe and a yellow tip; cream
    carved dragon head as the collar, a friendly cartoon carving with a heavy stepped brow, yellow eyes, short
    snout and an open dark red mouth with small square teeth (front only); 2 tan horns sweeping up and out;
    cream handle with 2 dark red wraps; tan curled dragon-tail ring, the tail tip bends into the hole."""
    CR, TN, RD, OR, DR, YE, BK = "#F4DBAC", "#CBA46A", "#CC2D27", "#FE8213", "#9C2320", "#FED02C", "#3A2320"
    L = {"y": (YE, "Blade", 1), "Y": (YE, "Blade", 3), "r": (RD, "Blade", 1), "R": (RD, "Blade", 3), "O": (OR, "Blade", 3),
         "T": (TN, "Collar", 3), "C": (CR, "Collar", 3), "b": (CR, "Collar", "F"), "E": (YE, "Collar", 3, CR),
         "p": (BK, "Collar", 3, CR), "M": (DR, "Collar", 3, CR), "t": ("#FFFFFF", "Collar", 3, CR),
         "B": (TN, "Collar", "F", CR), "n": (TN, "Collar", "F", CR),
         "h": (CR, "Handle", 3), "w": (DR, "Handle", 5), "G": (TN, "Ring", 3)}
    rows = [
        ".....y",
        ".....y",
        "....yY",
        "...rOO",
        "..rROO",
        "..rROO",
        "...rOO",
        "...rOO",
        "..rROO",
        ".rRROO",
        ".rRROO",
        "..rROO",
        "..rROO",
        ".rRROO",
        ".rRROO",
        "T.rROO",
        "TT.rOO",
        ".TTrOO",
        ".CCCCC",
        ".BBBCC",
        ".CEECC",
        ".CEpCC",
        "..bbnb",
        "..CtMM",
        "...CCC",
        "....hh", "....ww", "....hh", "....hh", "....hh", "....ww", "....hh",
        "...GGG",
        "..GGG..GG..",
        "..G...",
        "..G...",
        "..GG..",
        "...GGG",
    ]
    return art("Kunai_13_Dragonbone", 0.12, rows, L)


# ---------------------------------------------------------------------------------------------- 14 Void Reaper
def void_reaper():
    """Sheet Kunai_14: near-black crescent-moon blade on the left of the front view, curving over the top to the
    right, with a glowing violet and pink inner edge (Glow); 1 short dark point on the right; round violet orb
    with a pale square spiral on both faces, held by dark claws; handle in 2 purples wrapped in diagonal
    steps with a pale lilac band at both ends; near-black crescent ring, open at the bottom. Lopsided on purpose."""
    A, IN, VI, PK, LI = "#1E1434", "#391A7B", "#9C32F8", "#F88DFD", "#BD9AF1"
    L = {"V": (VI, "Orb", 5), "L": (LI, "Orb", 5), "c": (IN, "Collar", 5), "C": (IN, "Collar", 3),
         "b": (LI, "Handle", 5), "H": (VI, "Handle", 3), "R": (A, "Ring", 3)}
    rows = ["............."] * 15 + [
        "....VVVVV....",
        "...VLLLLLV...",
        "...VLVVVVV...",
        "...VLVLLVV...",
        ".c.VLVVLVV.c.",
        ".ccVLLLLVVcc.",
        "..ccVVcVVcc..",
        "...CCCCCCC...",
        "....CCCCC....",
        "....bbbbb....",
        "....HHHHH....", "....HHHHH....", "....HHHHH....", "....HHHHH....",
        "....HHHHH....", "....HHHHH....", "....HHHHH....", "....HHHHH....",
        "....bbbbb....",
        "....RRRRR....",
        "...RR...RR...",
        "...R.....R...",
        "...R.....R...",
        "...RR...RR...",
        "....RR.RR....",
    ]

    def post(p, H):
        wrap(p["Handle"], VI, IN, only=VI)
        b = kv.Vox(0.115, True); g = kv.Vox(0.115, True)
        ocx, ocr, R = 0.0, 7.5, 6.6                               # outer disc (x, row, radius)
        icx, icr, r = 2.6, 6.0, 5.2                               # the disc cut out of it
        for row in range(0, 15):
            y = H - 1 - row
            for x in range(-6, 7):
                do = math.hypot(x - ocx, row - ocr); di = math.hypot(x - icx, row - icr)
                if do <= R and di > r:
                    if di <= r + 1.25 and do <= R - 0.9:
                        b.set(x, y, 1, IN)
                        g.set(x, y, 0, PK if di <= r + 0.75 else VI); g.set(x, y, 2, PK if di <= r + 0.75 else VI)
                    else:
                        edge = do > R - 1.0
                        for z in ((1,) if edge else (0, 1, 2)):
                            b.set(x, y, z, A)
        for x, row in ((5, 10), (5, 11), (6, 9), (6, 10), (6, 11), (4, 12), (5, 12), (6, 12)):   # the short point
            y = H - 1 - row
            if (x, y, 1) not in b.c:
                b.set(x, y, 1, A)
        p["Blade"] = b; p["Glow"] = g
    return art("Kunai_14_VoidReaper", 0.115, rows, L, post, order=("Blade", "Orb", "Collar", "Handle", "Ring"), full=True)


# ---------------------------------------------------------------------------------------------- 15 Astral Sovereign
def astral_sovereign():
    """Sheet Kunai_15 (redrawn without crosses): broad crystal blade fading in steps from deep indigo at the base
    through violet to cyan at the tip, 3 white stars on each face, each ONE square block; 2 stepped crystal
    wings from the collar, cyan on top and at the ends, pink in the middle; gold crown collar with a raised
    point at each side and a plain white square gem; handle with violet and white spiral bands; gold ring with
    1 plain white square block on each side."""
    IN, VI, CY, PK, GO, WH, GO2 = "#2F2FA3", "#7452F2", "#2CC4FD", "#FD7EDC", "#FDC61B", "#F3F3F3", "#D99A0B"
    L = {"c": (CY, "Blade", 1), "C": (CY, "Blade", 3), "v": (VI, "Blade", 1), "V": (VI, "Blade", 3),
         "i": (IN, "Blade", 1), "I": (IN, "Blade", 3),
         "k": (CY, "Wings", 3), "p": (PK, "Wings", 3),
         "G": (GO, "Collar", 3), "g": (GO2, "Collar", 3), "W": (WH, "Collar", 5),
         "H": (VI, "Handle", 3), "R": (GO, "Ring", 3), "w": (WH, "Ring", 3)}
    rows = [
        ".......c",
        ".......c",
        "......cC",
        "......cC",
        ".....cCC",
        ".....cCC",
        "....cCCC",
        "....vVVV", "....vVVV", "....vVVV", "....vVVV", "....vVVV", "....vVVV",
        "....iIII", "....iIII", "....iIII", "....iIII",
        ".....iII",
        ".....iII",
        "......II",
        "kk..G.II",
        "kppkGGGG",
        ".kppGGGW",
        "..kkGGGG",
        ".....ggg",
        "......HH", "......HH", "......HH", "......HH", "......HH", "......HH", "......HH", "......HH",
        ".....RRR",
        ".....R..",
        "....wR..",
        ".....R..",
        ".....R..",
        ".....RRR",
    ]

    def post(p, H):
        wrap(p["Handle"], VI, WH, only=VI)
        b = p["Blade"]
        for x, row in ((1, 5), (-1, 10), (1, 15)):               # the stars: single blocks, a different place on
            b.set(x, H - 1 - row, 3, WH)                         # each face
        for x, row in ((-1, 6), (1, 11), (-1, 16)):
            b.set(x, H - 1 - row, -1, WH)
    return art("Kunai_15_AstralSovereign", 0.125, rows, L, post,
               order=("Blade", "Wings", "Collar", "Handle", "Ring"))


# ---------------------------------------------------------------------------------------------- 16 Celestial Angelic
def celestial_angelic():
    """Sheet Kunai_16: pearl-white leaf blade with a gold border, a gold centre line and pale blue shading on the
    outer lower part; pale gold halo lying flat round the blade below the tip, touching nothing; 2 large
    stepped feather wings from the collar with gold edges; plain square sky-blue gem in a round gold collar,
    one block proud on both faces (a square instead of the sheet's plus); white handle with a gold band
    winding round it; gold ring with 2 tiny white and gold wings."""
    PW, PB, GO, DG, SK, HG = "#F2F2F4", "#ADE4FB", "#FBB30C", "#C37402", "#85CCF6", "#FEF6BC"
    L = {"g": (GO, "Blade", 1), "W": (PW, "Blade", 3), "B": (PB, "Blade", 3), "G": (GO, "Blade", 5), "c": (GO, "Blade", 3),
         "e": (GO, "Collar", 1), "f": (PW, "Collar", 1), "O": (GO, "Collar", 3), "o": (DG, "Collar", 3),
         "S": (SK, "Collar", 5),
         "H": (PW, "Handle", 3), "R": (GO, "Ring", 3), "t": (PW, "Ring", 3), "u": (GO, "Ring", 3)}
    rows = [
        ".........g",
        ".........g",
        "........gc",
        "........gc",
        ".......gWc",
        ".......gWc",
        "......gWWc",
        "......gWWc",
        ".....gWWWG",
        "e....gWWWG",
        "ef...gWWWG",
        "eff..gBWWG",
        "eeff.gBWWG",
        ".efffgBBWG",
        ".eeffgBBWG",
        "..efffgBWG",
        "..eeffgBWG",
        "...effgBWG",
        "...eeffgWG",
        "....effgWG",
        "....eefgWG",
        ".....effgG",
        "......eOOO",
        "......OOSS",
        "......OOSS",
        "......OOSS",
        ".......ooo",
        "........HH", "........HH", "........HH", "........HH", "........HH", "........HH", "........HH", "........HH",
        ".......RRR",
        "....t.RR..",
        "....utR...",
        "......R...",
        "......RR..",
        ".......RRR",
    ]

    def post(p, H):
        helix(p["Handle"], GO, 3, 1)
        h = kv.Vox(0.12, True)
        y = H - 1 - 5                                             # the halo: a flat rounded ring, 11 x 7 blocks
        for x in range(-5, 6):
            for z in range(-2, 5):
                rim = abs(x) == 5 or z in (-2, 4)
                corner = abs(x) == 5 and z in (-2, 4)
                inner = abs(x) == 4 and z in (-1, 3)
                if (rim and not corner) or inner:
                    h.set(x, y, z, HG)
        p["Halo"] = h
    return art("Kunai_16_CelestialAngelic", 0.12, rows, L, post,
               order=("Blade", "Halo", "Collar", "Handle", "Ring"))


REGISTRY = {
    "Kunai_04_ForestLeaf": forest_leaf,
    "Kunai_05_DesertFang": desert_fang,
    "Kunai_06_ViperVenom": viper_venom,
    "Kunai_07_FrostShard": frost_shard,
    "Kunai_08_TidalTrident": tidal_trident,
    "Kunai_09_StormCaller": storm_caller,
    "Kunai_10_HexShadow": hex_shadow,
    "Kunai_11_OverdriveMecha": overdrive_mecha,
    "Kunai_12_MagmaCore": magma_core,
    "Kunai_13_Dragonbone": dragonbone,
    "Kunai_14_VoidReaper": void_reaper,
    "Kunai_15_AstralSovereign": astral_sovereign,
    "Kunai_16_CelestialAngelic": celestial_angelic,
}
