"""kunai_voxel.py - shared voxel library for "Throw Kunai For Animals" (SA-4).

Every model script uses this. Verified on Blender 5.3.1 headless:
    blender -b --factory-startup --python BlenderScripts/build.py -- <Id> [<Id> ...]

What it does (CONTRACTS section 5):
    Vox            voxel grid (int cells -> hex colour), boxes / ellipsoids / carve / paint / mirror
    Model          named jointed parts (Body, Head, LegFL ...), each its own object with the origin at its joint
    mesh           watertight greedy meshing, flat shaded, vertex colours, box UVs at 1 stud = 1 UV unit
    gate           lf.gate() from fwjelaa-blender-modeling + voxel checks, with symmetry
    export         GLB (1 unit = 1 stud, vertex colours, no embedded texture) + a JSON manifest
    render         1024 px 3/4 EEVEE render with the shared stud tile multiplied over the vertex colour,
                   and a 4-view review sheet (front, side, back, 3/4)

Conventions:
    1 Blender unit = 1 stud. Z up. Models face -Y. X is the mirror axis.
    A cell (x, y, z) covers [x, x+1] * size on every axis ("even" grids, mirror plane at x = 0 between cells
    -1 and 0). "odd" grids are shifted half a cell on X so that cell x = 0 straddles the mirror plane.
    The stud texture is mapped from CELL coordinates, so bumps always line up with voxels.
"""
import bisect, bpy, bmesh, json, math, os, sys, time
from mathutils import Vector

SKILL_SCRIPTS = r"C:/Vaults/fwjelaa/skills/fwjelaa-blender-modeling/scripts"
if SKILL_SCRIPTS not in sys.path:
    sys.path.append(SKILL_SCRIPTS)
import fwjelaa_bpy as lf  # noqa: E402

LIB_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(LIB_DIR))
GLB_DIR = os.path.join(ROOT, "Exports", "GLB")
RENDER_DIR = os.path.join(ROOT, "Exports", "Renders")
STATS_DIR = os.path.join(ROOT, "BlenderScripts", "_stats")
REVIEW_DIR = os.path.join(ROOT, "BlenderScripts", "_review")
STUD_TILE = os.path.join(ROOT, "Exports", "Images", "Textures", "StudTile.png")   # SA-3 owns this
STUD_STANDIN = os.path.join(LIB_DIR, "StudTile_standin.png")

# CONTRACTS section 5 budgets (tris): (target, ceiling). Registered into lf.BUDGETS so lf.gate() enforces them.
BUDGETS = {
    "animal": (4000, 4000), "boss": (8000, 8000), "kunai": (2500, 2500), "dummy": (3000, 3000),
    "prop": (1500, 1500), "wall": (2000, 2000), "building": (10000, 10000), "die": (1500, 1500), "cut": (8000, 8000),
    "npc": (4000, 4000), "tile": (2000, 2000), "chunk": (60, 60),
}
for _k, _v in BUDGETS.items():
    lf.BUDGETS["kv_" + _k] = _v


# ------------------------------------------------------------------------------------------------ colour
def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def shade(h, f):
    """Lighter (f > 1) or darker (f < 1) version of a hex colour."""
    r, g, b = hex_rgb(h)
    if f >= 1:
        r, g, b = (1 - (1 - c) / f for c in (r, g, b))
    else:
        r, g, b = (c * f for c in (r, g, b))
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(c * 255))) for c in (r, g, b))


# ------------------------------------------------------------------------------------------------ grid
class Vox:
    """Sparse voxel grid. Coordinates are inclusive integer cells. Colours are hex strings."""

    def __init__(self, size=0.5, odd=False):
        self.s = float(size)
        self.odd = bool(odd)
        self.c = {}

    # -- basic edits
    def set(self, x, y, z, col):
        self.c[(x, y, z)] = col
        return self

    def sset(self, x, y, z, col):
        self.c[(x, y, z)] = col
        self.c[(self._mirror_x(x), y, z)] = col
        return self

    def get(self, x, y, z):
        return self.c.get((x, y, z))

    def box(self, x0, y0, z0, x1, y1, z1, col):
        xa, xb = sorted((x0, x1)); ya, yb = sorted((y0, y1)); za, zb = sorted((z0, z1))
        c = self.c
        for x in range(xa, xb + 1):
            for y in range(ya, yb + 1):
                for z in range(za, zb + 1):
                    c[(x, y, z)] = col
        return self

    def mx(self, x0, x1):
        """Mirror of the inclusive X range (x0, x1)."""
        return ((-x1, -x0) if self.odd else (-1 - x1, -1 - x0))

    def sbox(self, x0, y0, z0, x1, y1, z1, col):
        """Box plus its mirror image across the X mirror plane."""
        self.box(x0, y0, z0, x1, y1, z1, col)
        a, b = self.mx(*sorted((x0, x1)))
        return self.box(a, y0, z0, b, y1, z1, col)

    def carve(self, x0, y0, z0, x1, y1, z1):
        xa, xb = sorted((x0, x1)); ya, yb = sorted((y0, y1)); za, zb = sorted((z0, z1))
        for x in range(xa, xb + 1):
            for y in range(ya, yb + 1):
                for z in range(za, zb + 1):
                    self.c.pop((x, y, z), None)
        return self

    def scarve(self, x0, y0, z0, x1, y1, z1):
        self.carve(x0, y0, z0, x1, y1, z1)
        a, b = self.mx(*sorted((x0, x1)))
        return self.carve(a, y0, z0, b, y1, z1)

    def paint(self, x0, y0, z0, x1, y1, z1, col):
        """Recolour the filled cells inside the box (adds nothing)."""
        xa, xb = sorted((x0, x1)); ya, yb = sorted((y0, y1)); za, zb = sorted((z0, z1))
        for x in range(xa, xb + 1):
            for y in range(ya, yb + 1):
                for z in range(za, zb + 1):
                    if (x, y, z) in self.c:
                        self.c[(x, y, z)] = col
        return self

    def spaint(self, x0, y0, z0, x1, y1, z1, col):
        self.paint(x0, y0, z0, x1, y1, z1, col)
        a, b = self.mx(*sorted((x0, x1)))
        return self.paint(a, y0, z0, b, y1, z1, col)

    def paint_if(self, fn, col):
        """Recolour filled cells where fn(x, y, z, old) is true. col may be a function (x, y, z) -> hex."""
        for k, old in list(self.c.items()):
            if fn(k[0], k[1], k[2], old):
                self.c[k] = col(*k) if callable(col) else col
        return self

    def fill_if(self, fn, x0, y0, z0, x1, y1, z1, col):
        """Fill cells of the box where fn(x, y, z) is true. col may be a function (x, y, z) -> hex."""
        for x in range(min(x0, x1), max(x0, x1) + 1):
            for y in range(min(y0, y1), max(y0, y1) + 1):
                for z in range(min(z0, z1), max(z0, z1) + 1):
                    if fn(x, y, z):
                        self.c[(x, y, z)] = col(x, y, z) if callable(col) else col
        return self

    def ellipsoid(self, cx, cy, cz, rx, ry, rz, col):
        """Cells whose centre lies inside the ellipsoid. Centre in cell units (cell centres are at +0.5)."""
        for x in range(math.floor(cx - rx), math.ceil(cx + rx) + 1):
            for y in range(math.floor(cy - ry), math.ceil(cy + ry) + 1):
                for z in range(math.floor(cz - rz), math.ceil(cz + rz) + 1):
                    if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 + ((z + .5 - cz) / rz) ** 2 <= 1.0:
                        self.c[(x, y, z)] = col(x, y, z) if callable(col) else col
        return self

    def disc(self, axis, at, cu, cv, ru, col, thick=1, rv=None):
        """Filled circle / ellipse in the plane normal to `axis` ('x', 'y' or 'z'), `thick` cells deep from `at`.
        (cu, cv) are the in-plane centre in XYZ order of the two remaining axes."""
        d = "xyz".index(axis); u, v = [a for a in range(3) if a != d]
        rv = rv or ru
        for i in range(math.floor(cu - ru), math.ceil(cu + ru) + 1):
            for j in range(math.floor(cv - rv), math.ceil(cv + rv) + 1):
                if ((i + .5 - cu) / ru) ** 2 + ((j + .5 - cv) / rv) ** 2 <= 1.0:
                    for t in range(thick):
                        p = [0, 0, 0]; p[d] = at + t; p[u] = i; p[v] = j
                        self.c[tuple(p)] = col(*p) if callable(col) else col
        return self

    def add(self, other, dx=0, dy=0, dz=0):
        for (x, y, z), col in other.c.items():
            self.c[(x + dx, y + dy, z + dz)] = col
        return self

    def shift(self, dx=0, dy=0, dz=0):
        self.c = {(x + dx, y + dy, z + dz): col for (x, y, z), col in self.c.items()}
        return self

    def rot90(self, k=1):
        """Rotate k quarter turns about Z (counter-clockwise seen from above). Even grids only."""
        for _ in range(k % 4):
            self.c = {(-1 - y, x, z): col for (x, y, z), col in self.c.items()}
        return self

    def copy(self):
        v = Vox(self.s, self.odd); v.c = dict(self.c); return v

    # -- symmetry
    def _mirror_x(self, x):
        return -x if self.odd else -1 - x

    def mirror(self):
        """Copy the +X half onto the -X half (overwrites it)."""
        lo = 0
        half = {k: v for k, v in self.c.items() if k[0] >= lo}
        self.c = dict(half)
        for (x, y, z), col in half.items():
            self.c[(self._mirror_x(x), y, z)] = col
        return self

    def is_symmetric(self):
        return all(self.c.get((self._mirror_x(x), y, z)) == col for (x, y, z), col in self.c.items())

    # -- manifold safety: two cells that touch only along an edge give a non-manifold edge
    def diagonals(self):
        c = self.c; out = []
        for p in c:
            for a in range(3):
                for b in range(a + 1, 3):
                    for sb in (1, -1):
                        n = list(p); n[a] += 1; n[b] += sb
                        if tuple(n) in c:
                            s1 = list(p); s1[a] += 1
                            s2 = list(p); s2[b] += sb
                            if tuple(s1) not in c and tuple(s2) not in c:
                                out.append((p, tuple(n), tuple(s1), tuple(s2)))
        return out

    def fix_diagonals(self, max_rounds=8):
        """Fill one cell beside every edge-only contact (the lower one, then the one nearer the mirror plane).
        Symmetric grids stay symmetric because the choice is symmetric. Returns the number of cells added."""
        added = 0
        for _ in range(max_rounds):
            d = self.diagonals()
            if not d:
                break
            for p, n, s1, s2 in d:
                if s1 in self.c or s2 in self.c:
                    continue

                def key(q):
                    ax = abs(q[0]) if self.odd else abs(q[0] + 0.5)
                    return (q[2], ax, q[1])
                pick = min((s1, s2), key=key)
                self.c[pick] = self.c[p] if p[2] <= n[2] else self.c[n]
                added += 1
        return added

    # -- measures
    def bounds(self):
        xs, ys, zs = zip(*self.c.keys())
        return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))

    def xo(self):
        return -0.5 if self.odd else 0.0

    def to_studs(self, x, y, z):
        """Cell-corner coordinates -> studs."""
        return ((x + self.xo()) * self.s, y * self.s, z * self.s)


# ------------------------------------------------------------------------------------------------ meshing
def _greedy(cells, domain, skip=None, facecol=None):
    """Greedy rectangles for the visible faces of the cells in `domain` (a set of cells, subset of `cells`).
    Returns [(corners (4 int tuples, CCW seen from outside), colour, d)]. skip(d, side) -> drop that direction."""
    quads = []
    if not domain:
        return quads
    for d in range(3):
        u, v = (d + 1) % 3, (d + 2) % 3
        for side in (1, -1):
            if skip and skip(d, side):
                continue
            masks = {}
            for p in domain:
                n = list(p); n[d] += side
                if tuple(n) not in cells:
                    masks.setdefault(p[d], {})[(p[u], p[v])] = (facecol and facecol(p, d, side)) or cells[p]
            for s, mask in masks.items():
                used = set()
                for (i, j) in sorted(mask, key=lambda t: (t[1], t[0])):
                    if (i, j) in used:
                        continue
                    col = mask[(i, j)]
                    w = 1
                    while mask.get((i + w, j)) == col and (i + w, j) not in used:
                        w += 1
                    h = 1
                    while all(mask.get((i + k, j + h)) == col and (i + k, j + h) not in used for k in range(w)):
                        h += 1
                    for k in range(w):
                        for m in range(h):
                            used.add((i + k, j + m))
                    plane = s + 1 if side > 0 else s
                    corners = []
                    for du, dv in ((0, 0), (w, 0), (w, h), (0, h)):
                        c = [0, 0, 0]; c[d], c[u], c[v] = plane, i + du, j + dv
                        corners.append(tuple(c))
                    if side < 0:
                        corners.reverse()
                    quads.append((corners, col, d))
    return quads


def _mirror_quads(quads, odd):
    out = []
    for corners, col, d in quads:
        m = [((1 - x) if odd else -x, y, z) for (x, y, z) in corners]
        m.reverse()
        out.append((m, col, d))
    return out


def _recolour(quads, cells):
    """Give mirrored rectangles the colour of the cells they really cover. Returns None when a rectangle would
    cover more than one colour (the pattern is not mirror-compatible)."""
    out = []
    for corners, col, d in quads:
        u, v = [a for a in range(3) if a != d]
        p = corners[0][d]
        us = [c[u] for c in corners]; vs = [c[v] for c in corners]
        base = [0, 0, 0]; base[u] = min(us); base[v] = min(vs)
        a = list(base); a[d] = p - 1
        b = list(base); b[d] = p
        k = d if tuple(a) in cells and tuple(b) not in cells else None
        layer = p - 1 if k is not None else p
        seen = None
        for i in range(min(us), max(us)):
            for j in range(min(vs), max(vs)):
                c = [0, 0, 0]; c[d] = layer; c[u] = i; c[v] = j
                cc = cells.get(tuple(c))
                if cc is None or (seen is not None and cc != seen):
                    return None
                seen = cc
        out.append((corners, seen, d))
    return out


def greedy_quads(vox, symmetric=True):
    """All greedy rectangles of a grid. With symmetric=True and a grid whose SHAPE is mirror-symmetric, the +X
    half is meshed and mirrored, so the vertex set is exactly mirror-symmetric (lf.symmetry_error = 0).
    Colours may differ between the halves (a checkerboard) as long as mirrored rectangles stay one colour."""
    cells = vox.c
    fc = getattr(vox, "facecol", None)       # (cell, axis, side) -> colour or None: recolours single faces (cut caps)
    if fc:
        return _greedy(cells, set(cells), facecol=fc), False
    shape_sym = all((vox._mirror_x(x), y, z) in cells for (x, y, z) in cells)
    if not (symmetric and shape_sym):
        return _greedy(cells, set(cells)), False
    if not vox.odd:
        q = _greedy(cells, {p for p in cells if p[0] >= 0})
        m = _recolour(_mirror_quads(q, False), cells)
    else:
        q1 = _greedy(cells, {p for p in cells if p[0] >= 1})
        q0 = _greedy(cells, {p for p in cells if p[0] == 0}, skip=lambda d, side: d == 0 and side < 0)
        q0x = [x for x in q0 if x[2] == 0]
        q = q1 + q0
        m = _recolour(_mirror_quads(q1, True) + _mirror_quads(q0x, True), cells)
    if m is None:
        return _greedy(cells, set(cells)), False
    return q + m, True


def _triangulate(poly2d):
    """Ear clipping for a weakly convex polygon (collinear boundary points allowed). Returns index triples."""
    n = len(poly2d)
    idx = list(range(n))
    area2 = sum(poly2d[i][0] * poly2d[(i + 1) % n][1] - poly2d[(i + 1) % n][0] * poly2d[i][1] for i in range(n))
    sg = 1 if area2 > 0 else -1
    tris = []
    while len(idx) > 3:
        m = len(idx); done = False
        for k in range(m):
            a, b, c = idx[k - 1], idx[k], idx[(k + 1) % m]
            pa, pb, pc = poly2d[a], poly2d[b], poly2d[c]
            cr = ((pb[0] - pa[0]) * (pc[1] - pb[1]) - (pb[1] - pa[1]) * (pc[0] - pb[0])) * sg
            if cr <= 0:
                continue
            bad = False                      # no other vertex may lie on the new diagonal a-c
            for o in idx:
                if o == a or o == b or o == c:
                    continue
                po = poly2d[o]
                if (pc[0] - pa[0]) * (po[1] - pa[1]) - (pc[1] - pa[1]) * (po[0] - pa[0]) == 0:
                    if min(pa[0], pc[0]) <= po[0] <= max(pa[0], pc[0]) and min(pa[1], pc[1]) <= po[1] <= max(pa[1], pc[1]):
                        bad = True; break
            if bad:
                continue
            tris.append((a, b, c)); idx.pop(k); done = True
            break
        if not done:
            raise RuntimeError("triangulation failed")
    tris.append(tuple(idx))
    return tris


def build_mesh(vox, name, joint=(0.0, 0.0, 0.0), symmetric=True, flip=False, uv_per_cell=None):
    """Watertight greedy mesh of a grid as a new object whose origin sits at `joint` (studs, model space).
    Flat shaded, vertex colours in "Col" (corner domain), UVs in studs from cell coordinates.
    flip=True builds the X mirror image of the grid from the same rectangles (for the right-hand twin of a
    left-hand part, so the pair is exactly mirror-symmetric); pass the already mirrored joint.
    uv_per_cell: UV units per cell. None = cell size in studs (map pieces: 1 stud = 1 UV unit = 2 x 2 bumps);
    0.5 = one bump per voxel (animals, kunais, dummies and other small models)."""
    d = vox.diagonals()
    if d:
        raise ValueError(f"{name}: {len(d)} edge-only voxel contacts (non-manifold). First: {d[0][:2]}. "
                         f"Thicken the shape or call vox.fix_diagonals().")
    quads, was_sym = greedy_quads(vox, symmetric)
    if flip:
        quads = _mirror_quads(quads, vox.odd)
    # T-junction repair: index every corner by the three grid lines through it
    lines = {}
    for corners, _, _ in quads:
        for c in corners:
            for a in range(3):
                lines.setdefault((a, c[(a + 1) % 3], c[(a + 2) % 3]), set()).add(c[a])
    lines = {k: sorted(v) for k, v in lines.items()}
    s = vox.s; xo = vox.xo()
    us = s if uv_per_cell is None else uv_per_cell
    jx, jy, jz = joint
    verts = []; vidx = {}
    faces = []; fcols = []; fuvs = []

    def vid(c):
        i = vidx.get(c)
        if i is None:
            i = len(verts); vidx[c] = i
            verts.append(((c[0] + xo) * s - jx, c[1] * s - jy, c[2] * s - jz))
        return i

    flat = getattr(vox, "flat", None) or ()
    uvo = getattr(vox, "uv_offset", None) or (0.0, 0.0, 0.0)      # in cells, added before scaling
    uvt = getattr(vox, "uv_top", None) or (uvo[0], uvo[1])        # top and bottom faces only (x, y)
    for corners, col, dd in quads:
        poly = []
        for k in range(4):
            a, b = corners[k], corners[(k + 1) % 4]
            poly.append(a)
            ax = 0 if a[0] != b[0] else (1 if a[1] != b[1] else 2)
            arr = lines[(ax, a[(ax + 1) % 3], a[(ax + 2) % 3])]
            lo, hi = min(a[ax], b[ax]), max(a[ax], b[ax])
            mids = arr[bisect.bisect_right(arr, lo):bisect.bisect_left(arr, hi)]
            if a[ax] > b[ax]:
                mids = mids[::-1]
            for m in mids:
                p = list(a); p[ax] = m
                poly.append(tuple(p))
        u, v = [a for a in range(3) if a != dd]
        p2 = [(p[u], p[v]) for p in poly]
        tris = [(0, 1, 2), (0, 2, 3)] if len(poly) == 4 else _triangulate(p2)
        rgb = hex_rgb(col)
        lin = (srgb_to_lin(rgb[0]), srgb_to_lin(rgb[1]), srgb_to_lin(rgb[2]), 1.0)
        for t in tris:
            faces.append(tuple(vid(poly[i]) for i in t))
            fcols.append(lin)
            if col in flat:                          # no studs: every corner sits on the middle of a bump
                fuvs.append(((0.25, 0.25),) * 3)
            else:
                ou, ov = (uvt if dd == 2 else (uvo[u], uvo[v]))
                fuvs.append(tuple(((p2[i][0] + ou) * us, (p2[i][1] + ov) * us) for i in t))

    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ca = me.color_attributes.new("Col", "FLOAT_COLOR", "CORNER")
    uv = me.uv_layers.new(name="UVMap")
    cols = []; uvs = []
    for fi in range(len(faces)):
        for k in range(3):
            cols.extend(fcols[fi]); uvs.extend(fuvs[fi][k])
    ca.data.foreach_set("color", cols)
    uv.data.foreach_set("uv", uvs)
    me.color_attributes.active_color = ca
    me.color_attributes.render_color_index = 0
    for p in me.polygons:
        p.use_smooth = False
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = joint
    ob["kv_symmetric_mesh"] = was_sym
    ob["kv_voxel"] = s
    ob["kv_uv_per_stud"] = us / s
    ob["kv_flat"] = bool(flat)
    return ob


# ------------------------------------------------------------------------------------------------ materials
def stud_tile_path():
    if os.path.exists(STUD_TILE):
        return STUD_TILE
    if not os.path.exists(STUD_STANDIN):
        make_standin_tile(STUD_STANDIN)
    return STUD_STANDIN


def make_standin_tile(path, px=128):
    """Stand-in stud tile until SA-3 ships Exports/Images/Textures/StudTile.png.
    1 tile = 1 stud = 2 x 2 bumps, so a 0.5-stud voxel carries exactly one bump. Near-white, to be multiplied."""
    import numpy as np
    half = px // 2
    cell = np.full((half, half), 0.95, dtype=np.float32)
    cell[0, :] = cell[-1, :] = cell[:, 0] = cell[:, -1] = 0.80          # brick seam
    a, b = int(half * 0.24), int(half * 0.76)
    r = max(2, half // 16)
    cell[a - r:b - r, a + r:b + r] = 0.82                                # cast shadow (down-right)
    cell[a:b, a:b] = 1.0                                                 # bump face
    cell[b - r:b, a:b] = 1.0; cell[a:b, a:a + r] = 1.0                   # top / left rim light (row 0 = bottom)
    cell[a:a + r, a:b] = 0.72; cell[a:b, b - r:b] = 0.72                 # bottom / right rim shadow
    tile = np.tile(cell, (2, 2))
    rgba = np.dstack([tile, tile, tile, np.ones_like(tile)]).astype(np.float32)
    img = bpy.data.images.new("StudTile_standin", px, px, alpha=False)
    img.pixels.foreach_set(rgba.ravel())
    img.filepath_raw = path; img.file_format = "PNG"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save()
    bpy.data.images.remove(img)
    return path


CHECKER_TILE = os.path.join(ROOT, "StudioBuilders", "map", "CheckerTile.png")


def stud_material(checker=False):
    """Render material: vertex colour x stud tile (plus a little bump from the tile). One per file.
    checker=True: the greyscale checker tile instead (parts whose vox.tex == "checker")."""
    nm = "KV_Checker" if checker else "KV_Stud"
    m = bpy.data.materials.get(nm)
    if m:
        return m
    m = bpy.data.materials.new(nm)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    col = nt.nodes.new("ShaderNodeVertexColor"); col.layer_name = "Col"
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(CHECKER_TILE if checker else stud_tile_path(), check_existing=True)
    tex.image = img; tex.extension = "REPEAT"; tex.interpolation = "Linear"
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = 1.0
    nt.links.new(col.outputs["Color"], mix.inputs[6])
    nt.links.new(tex.outputs["Color"], mix.inputs[7])
    oi = nt.nodes.new("ShaderNodeObjectInfo")           # per-object tint (MeshPart.Color in Studio)
    mix2 = nt.nodes.new("ShaderNodeMix"); mix2.data_type = "RGBA"; mix2.blend_type = "MULTIPLY"
    mix2.inputs[0].default_value = 1.0
    nt.links.new(mix.outputs[2], mix2.inputs[6])
    nt.links.new(oi.outputs["Color"], mix2.inputs[7])
    nt.links.new(mix2.outputs[2], bsdf.inputs["Base Color"])
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.2
    nt.links.new(tex.outputs["Color"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    bsdf.inputs["Roughness"].default_value = 0.7
    bsdf.inputs["Specular IOR Level"].default_value = 0.12
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def export_material():
    """Export material: vertex colour only. The stud tile is applied in Studio as one shared TextureID."""
    m = bpy.data.materials.get("KV_VertexColor")
    if m:
        return m
    m = bpy.data.materials.new("KV_VertexColor")
    m.use_nodes = True
    nt = m.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    col = nt.nodes.new("ShaderNodeVertexColor"); col.layer_name = "Col"
    nt.links.new(col.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.6
    return m


def set_material(objs, mat):
    for o in objs:
        o.data.materials.clear()
        o.data.materials.append(mat)


# ------------------------------------------------------------------------------------------------ scene
def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    lf.setup_scene()
    return bpy.context.scene


def _world_bounds(objs):
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi


def joined_copy(objs, name="KV_Joined"):
    """A temporary single object holding every part (for whole-model symmetry and budget checks)."""
    bpy.context.view_layer.update()
    bm = bmesh.new()
    for o in objs:
        tm = o.data.copy()
        tm.transform(o.matrix_world)
        bm.from_mesh(tm)
        bpy.data.meshes.remove(tm)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


# ------------------------------------------------------------------------------------------------ gate
def gate(objs, cls, symmetric="X", surface_checks=True):
    """lf.gate() on every part and on the joined model, plus voxel checks.
    Waived on purpose: A8 "UVs outside 0-1" (the stud tile is a tiling texture: CONTRACTS section 5 asks for
    box UVs at 1 stud = 1 UV unit). Everything else in lf.gate() is enforced; the tri budget is checked on the
    whole model. Returns (passed, fails, report)."""
    fails = []; report = {"class": cls, "parts": {}}
    total = 0
    for o in objs:
        ok, f, r = lf.gate(o, "hero", symmetric=None, surface_checks=surface_checks)
        f = [x for x in f if "UVs outside 0-1" not in x]
        total += r["tris"]
        me = o.data
        if not len(me.color_attributes):
            f.append("K1 no vertex colour attribute")
        if any(p.use_smooth for p in me.polygons):
            f.append("K2 not flat shaded")
        tps = r.get("texel_px_per_stud")
        want = o.get("kv_uv_per_stud", 1.0)
        if o.get("kv_flat"):
            pass                                         # stud-free faces (boards, plaques) have no UV area
        elif tps is None or abs(tps / 1024.0 / want - 1.0) > 0.01:
            f.append(f"K3 UV scale is {tps / 1024.0 if tps else None} UV per stud, expected {want}")
        report["parts"][o.name] = {"tris": r["tris"], "dims": r["dimensions"], "fails": f}
        fails += [f"{o.name}: {x}" for x in f]
    target, ceiling = BUDGETS[cls]
    report["tris"] = total
    if total > ceiling:
        fails.append(f"A1 tris {total} > {cls} ceiling {ceiling}")
    j = joined_copy(objs)
    try:
        ok, f, r = lf.gate(j, "hero", symmetric=symmetric, surface_checks=False)
        f = [x for x in f if "UVs outside 0-1" not in x and not x.startswith("A10")]
        fails += [f"whole: {x}" for x in f]
        report["symmetry_error"] = r.get("symmetry_error")
        report["dimensions"] = r["dimensions"]
    finally:
        me = j.data
        bpy.data.objects.remove(j, do_unlink=True); bpy.data.meshes.remove(me)
    report["uv_tiling_waiver"] = "A8 0-1 range waived: tiling stud UVs by contract"
    return (not fails), fails, report


# ------------------------------------------------------------------------------------------------ render
VIEWS = {
    "three_quarter": Vector((0.80, -1.0, 0.55)),
    "front": Vector((0.0, -1.0, 0.12)),
    "side": Vector((-1.0, -0.001, 0.12)),          # the model's right side, front pointing right (as on the sheets)
    "back_flat": Vector((0.0, 1.0, 0.12)),
    "back": Vector((-0.55, 1.0, 0.45)),
    "top": Vector((0.001, -0.05, 1.0)),
}


def setup_render(size=1024, bg=(0.56, 0.66, 0.82), sun_dir=(-0.45, -0.75, 1.0), sun=2.3, aspect=1.0,
                 ambient=0.55):
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE"
    s.render.resolution_x = size
    s.render.resolution_y = int(round(size / aspect))
    s.render.resolution_percentage = 100
    s.render.film_transparent = False
    s.render.image_settings.file_format = "PNG"
    try:
        s.view_settings.view_transform = "Standard"
    except Exception:
        pass
    try:
        s.eevee.taa_render_samples = 24
    except Exception:
        pass
    w = bpy.data.worlds.get("KV_World")
    if w is None:
        w = bpy.data.worlds.new("KV_World")
        w.use_nodes = True
        nt = w.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        out = nt.nodes.new("ShaderNodeOutputWorld")
        amb = nt.nodes.new("ShaderNodeBackground"); amb.name = "KV_Amb"
        cam = nt.nodes.new("ShaderNodeBackground"); cam.name = "KV_Back"
        lp = nt.nodes.new("ShaderNodeLightPath")
        mx = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
        nt.links.new(amb.outputs[0], mx.inputs[1]); nt.links.new(cam.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], out.inputs["Surface"])
    w.node_tree.nodes["KV_Amb"].inputs[0].default_value = (1, 1, 1, 1)      # neutral light keeps hex colours true
    w.node_tree.nodes["KV_Amb"].inputs[1].default_value = ambient
    w.node_tree.nodes["KV_Back"].inputs[0].default_value = (*bg, 1.0)
    w.node_tree.nodes["KV_Back"].inputs[1].default_value = 1.0
    s.world = w
    so = bpy.data.objects.get("KV_Sun")
    if so is None:
        sd = bpy.data.lights.new("KV_Sun", "SUN"); sd.angle = math.radians(6)
        so = bpy.data.objects.new("KV_Sun", sd); s.collection.objects.link(so)
    so.data.energy = sun
    so.rotation_euler = Vector(sun_dir).to_track_quat("Z", "Y").to_euler()
    return s


def _ground(z, color=(0.26, 0.36, 0.58)):
    g = bpy.data.objects.get("KV_Ground")
    if g is None:
        me = bpy.data.meshes.new("KV_Ground")
        r = 400.0
        me.from_pydata([(-r, -r, 0), (r, -r, 0), (r, r, 0), (-r, r, 0)], [], [(0, 1, 2, 3)])
        g = bpy.data.objects.new("KV_Ground", me)
        bpy.context.scene.collection.objects.link(g)
        m = bpy.data.materials.new("KV_GroundMat"); m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value = (*color, 1.0); b.inputs["Roughness"].default_value = 1.0
        me.materials.append(m)
    g.location = (0, 0, z - 0.002)
    return g


def camera():
    s = bpy.context.scene
    cam = bpy.data.objects.get("KV_Cam")
    if cam is None:
        cd = bpy.data.cameras.new("KV_Cam")
        cam = bpy.data.objects.new("KV_Cam", cd); s.collection.objects.link(cam)
    cam.data.clip_start = 0.05; cam.data.clip_end = 5000
    s.camera = cam
    return cam


def render(objs, path, size=1024, view="three_quarter", ground=True, margin=1.10, lens=60, ground_z=None):
    """EEVEE render of the given objects with the stud material, framed to fill the picture. Returns the path."""
    s = setup_render(size)
    set_material([o for o in objs if not o.get("kv_checker")], stud_material())
    ck = [o for o in objs if o.get("kv_checker")]
    if ck:
        set_material(ck, stud_material(checker=True))
    lo, hi = _world_bounds(objs)
    ctr = (lo + hi) / 2
    g = _ground(lo.z if ground_z is None else ground_z) if ground else None
    cam = camera()
    cam.data.lens = lens
    d = (VIEWS[view] if isinstance(view, str) else Vector(view)).normalized()
    cam.location = ctr + d
    cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
    bpy.context.view_layer.update()
    rot = cam.rotation_euler.to_matrix()
    rx, ry = rot @ Vector((1, 0, 0)), rot @ Vector((0, 1, 0))
    t = 18.0 / lens                                  # tan(half fov), sensor 36 mm, square picture
    cs = [Vector((x, y, z)) - ctr for x in (lo.x, hi.x) for y in (lo.y, hi.y) for z in (lo.z, hi.z)]
    ext_u = max(abs(c.dot(ry)) for c in cs); ext_r = max(abs(c.dot(rx)) for c in cs)
    dist = max(c.dot(d) + max(abs(c.dot(rx)), abs(c.dot(ry))) / t for c in cs) * margin
    cam.location = ctr + d * dist
    hidden = [o for o in s.objects if o.type == "MESH" and o not in objs and o is not g and not o.hide_render]
    for o in hidden:
        o.hide_render = True
    os.makedirs(os.path.dirname(path), exist_ok=True)
    s.render.filepath = path
    bpy.ops.render.render(write_still=True)
    for o in hidden:
        o.hide_render = False
    return path


def concept_sheet(category, id):
    p = os.path.join(ROOT, "ConceptSheets", category, id + "_360.png")
    return p if os.path.exists(p) else None


def save_array(a, path):
    """Writes a float RGBA array (rows from the bottom) as a PNG."""
    a = a.copy(); a[..., 3] = 1.0
    out = bpy.data.images.new("KV_Out", a.shape[1], a.shape[0], alpha=False)
    out.pixels.foreach_set(a.ravel())
    out.filepath_raw = path; out.file_format = "PNG"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    out.save()
    bpy.data.images.remove(out)


def load_array(path, width=None):
    import numpy as np
    img = bpy.data.images.load(path)
    w, h = img.size
    if width and width != w:
        h = int(round(h * width / w)); w = width
        img.scale(w, h)
    a = np.empty(w * h * 4, dtype=np.float32)
    img.pixels.foreach_get(a)
    bpy.data.images.remove(img)
    return a.reshape(h, w, 4)


def render_compare(objs, path, sheet=None, size=512, ground_z=None):
    """One image: the concept sheet on top (if given), then this model from the sheet's own angles
    (front, right, back, 3/4) in a row underneath."""
    import numpy as np
    tmp = os.path.join(REVIEW_DIR, "_tmp_%d" % os.getpid())
    tiles = []
    for v in ("front", "side", "back_flat", "three_quarter"):
        p = render(objs, os.path.join(tmp, f"{v}.png"), size=size, view=v, ground_z=ground_z, lens=200,
                   margin=1.04)
        img = bpy.data.images.load(p)
        a = np.empty(size * size * 4, dtype=np.float32)
        img.pixels.foreach_get(a)
        tiles.append(a.reshape(size, size, 4))
        bpy.data.images.remove(img); os.remove(p)
    row = np.concatenate(tiles, axis=1)
    W = row.shape[1]
    save_array(row, path.replace("_compare.png", "_row.png"))
    parts = [row]
    if sheet:
        img = bpy.data.images.load(sheet)
        w, h = img.size
        nh = int(round(h * W / w))
        img.scale(W, nh)
        a = np.empty(W * nh * 4, dtype=np.float32)
        img.pixels.foreach_get(a)
        parts.append(a.reshape(nh, W, 4))                # rows start at the bottom, so the sheet goes on top
        bpy.data.images.remove(img)
    full = np.concatenate(parts, axis=0)
    full[..., 3] = 1.0
    out = bpy.data.images.new("KV_Compare", W, full.shape[0], alpha=False)
    out.pixels.foreach_set(full.ravel())
    out.filepath_raw = path; out.file_format = "PNG"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    out.save()
    bpy.data.images.remove(out)
    try:
        os.rmdir(tmp)
    except OSError:
        pass
    return path


def render_sheet(objs, path, size=512):
    """2 x 2 review sheet: front, side / back, 3/4. For comparing with the concept sheet."""
    import numpy as np
    tiles = []
    tmp = os.path.join(REVIEW_DIR, "_tmp_%d" % os.getpid())
    for v in ("front", "side", "back", "three_quarter"):
        p = render(objs, os.path.join(tmp, f"{v}.png"), size=size, view=v)
        img = bpy.data.images.load(p)
        a = np.empty(size * size * 4, dtype=np.float32)
        img.pixels.foreach_get(a)
        tiles.append(a.reshape(size, size, 4))
        bpy.data.images.remove(img)
        os.remove(p)
    top = np.concatenate([tiles[0], tiles[1]], axis=1)
    bot = np.concatenate([tiles[2], tiles[3]], axis=1)
    sheet = np.concatenate([bot, top], axis=0)       # image rows start at the bottom
    out = bpy.data.images.new("KV_Sheet", size * 2, size * 2, alpha=False)
    out.pixels.foreach_set(sheet.ravel())
    out.filepath_raw = path; out.file_format = "PNG"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    out.save()
    bpy.data.images.remove(out)
    try:
        os.rmdir(tmp)
    except OSError:
        pass
    return path


# ------------------------------------------------------------------------------------------------ export
# Studio reads COLOR_0 as sRGB (lead's import test, Animal_Farm_Chick): write sRGB-encoded values in the GLB.
EXPORT_VCOL_SRGB = True


def _encode_srgb(objs, back=False):
    import numpy as np
    seen = set()
    for o in objs:
        me = o.data
        if me.name in seen:
            continue
        seen.add(me.name)
        ca = me.color_attributes["Col"]
        a = np.empty(len(ca.data) * 4, dtype=np.float32)
        ca.data.foreach_get("color", a)
        a = a.reshape(-1, 4)
        rgb = a[:, :3]
        if back:
            a[:, :3] = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
        else:
            a[:, :3] = np.where(rgb <= 0.0031308, rgb * 12.92, 1.055 * np.power(rgb, 1 / 2.4) - 0.055)
        ca.data.foreach_set("color", a.ravel())


def export_glb(objs, path):
    """One GLB holding every part as its own node (origin at the joint). Vertex colours kept, no texture."""
    set_material(objs, export_material())
    if EXPORT_VCOL_SRGB:
        _encode_srgb(objs)
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", use_selection=True, export_apply=True,
                              export_yup=True, export_normals=True, export_texcoords=True,
                              export_vertex_color="ACTIVE", export_all_vertex_colors=False,
                              export_image_format="NONE", export_draco_mesh_compression_enable=False,
                              export_animations=False)
    if EXPORT_VCOL_SRGB:
        _encode_srgb(objs, back=True)
    return path


CUT_CAP = "#F6E3C4"      # the one plain colour of a cut face (pastel cream; never red or pink)


# ------------------------------------------------------------------------------------------------ model
class Model:
    """A model made of named parts. Single-part models use one part named after the id.

        m = kv.Model("Animal_Farm_Chick", "Animals", "animal", voxel=0.5)
        m.part("Body", vox, joint_cells=(0, 0, 2))    # joint in cell corners, or joint=(x, y, z) in studs
        m.finish()
    """

    SMALL = ("animal", "boss", "kunai", "dummy", "die", "npc", "chunk")

    def __init__(self, id, category, cls, voxel=0.5, odd=False, symmetric="X", origin="bottom", notes="",
                 uv=None, render_rot=None):
        """origin: "bottom" = stand on z 0, centred on Y (recentred for you); "custom" = keep the authored cells.
        uv: "voxel" (one bump per voxel) or "stud" (1 stud = 1 UV unit); default by class.
        render_rot: Euler (radians) applied to the whole model for the renders only (e.g. stand a kunai up)."""
        self.id = id; self.category = category; self.cls = cls
        self.voxel = voxel; self.odd = odd; self.symmetric = symmetric; self.origin = origin
        self.notes = notes
        self.uv = uv or ("voxel" if cls in self.SMALL else "stud")
        self.render_rot = render_rot
        self.render_ground_z = None   # ground height in the renders (default: the model's lowest point)
        self.tints = {}          # part name -> hex: MeshPart.Color to set in Studio (parts are stored light)
        self.parts = []          # [name, vox, joint]
        self.objs = []
        self.meta = {}

    def vox(self, odd=None, size=None):
        return Vox(size or self.voxel, self.odd if odd is None else odd)

    def part(self, name, vox, joint=None, joint_cells=None):
        if joint_cells is not None:
            joint = vox.to_studs(*joint_cells)
        self.parts.append([name, vox, tuple(joint or (0.0, 0.0, 0.0)), False])
        return vox

    def pair(self, name_left, name_right, vox, joint=None, joint_cells=None):
        """A left-hand part (+X side) and its exact mirror twin on the -X side."""
        if joint_cells is not None:
            joint = vox.to_studs(*joint_cells)
        self.parts.append([name_left, vox, tuple(joint), False])
        self.parts.append([name_right, vox, (-joint[0], joint[1], joint[2]), True])
        return vox

    def single(self, vox):
        return self.part(self.id, vox, (0.0, 0.0, 0.0))

    def cut_halves(self):
        """CutFront and CutBack: every part joined in the rest pose and cut by one vertical plane across the
        middle of the length (normal = the nose-to-tail axis, Y). Each half is closed by a flat, stud-free cap in
        one plain cream (a cut toy block: no layers, no other colour). Same origin and scale as the model, so a
        half placed at the model's pivot lines up with it. Returns [front, back] objects."""
        U = Vox(self.voxel, self.odd)
        for name, v, joint, flip in self.parts:
            if abs(v.s - self.voxel) > 1e-9:
                raise ValueError(f"{self.id}: part {name} has another voxel size; cut halves need one grid")
            for (x, y, z), col in v.c.items():
                U.c.setdefault((v._mirror_x(x) if flip else x, y, z), col)
        U.fix_diagonals()
        ys = [c[1] for c in U.c]
        mid = (min(ys) + max(ys) + 1) // 2
        full = dict(U.c)
        half = {"CutFront": {c for c in full if c[1] < mid}, "CutBack": {c for c in full if c[1] >= mid}}
        # a small piece that the plane cuts loose (a toe, a tail tip) stays with the half it grows from
        N = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
        for name, other in (("CutFront", "CutBack"), ("CutBack", "CutFront")):
            left = set(half[name]); comps = []
            while left:
                seed = left.pop(); comp = {seed}; todo = [seed]
                while todo:
                    c = todo.pop()
                    for dx, dy, dz in N:
                        n = (c[0] + dx, c[1] + dy, c[2] + dz)
                        if n in left:
                            left.remove(n); comp.add(n); todo.append(n)
                comps.append(comp)
            comps.sort(key=len, reverse=True)
            for comp in comps[1:]:
                touches = any((c[0], c[1] + dy, c[2]) in half[other] for c in comp for dy in (1, -1))
                if touches and len(comp) * 12 < len(comps[0]):
                    half[name] -= comp; half[other] |= comp
        objs = []
        for name, side, layer in (("CutFront", 1, mid - 1), ("CutBack", -1, mid)):
            h = Vox(self.voxel, self.odd)
            h.c = {c: full[c] for c in half[name]}
            h.fix_diagonals()
            h.flat = {CUT_CAP}

            def facecol(p, d, sd, side=side, layer=layer):
                if d == 1 and sd == side and p[1] == layer and (p[0], p[1] + side, p[2]) in full:
                    return CUT_CAP
                return None
            h.facecol = facecol
            objs.append(build_mesh(h, name, (0.0, 0.0, 0.0), symmetric=False,
                                   uv_per_cell=0.5 if self.uv == "voxel" else None))
        self.meta["cut_plane_y"] = round(mid * self.voxel, 4)
        return objs

    def recentre(self):
        """Shift every part so the model stands on z = 0 and is centred on Y (whole cells only)."""
        los = []; his = []
        for _, v, _, _ in self.parts:
            lo, hi = v.bounds(); los.append(lo); his.append(hi)
        ymin = min(l[1] for l in los); ymax = max(h[1] for h in his) + 1
        zmin = min(l[2] for l in los)
        dy = -((ymin + ymax) // 2); dz = -zmin
        seen = set()
        for p in self.parts:
            if id(p[1]) not in seen:
                p[1].shift(0, dy, dz); seen.add(id(p[1]))
            j = p[2]
            p[2] = (j[0], j[1] + dy * p[1].s, j[2] + dz * p[1].s)
        return self

    def build(self):
        self.objs = []
        for name, v, joint, flip in self.parts:
            # vox.uv_scale = UV units per stud for this part: 1/3 = big bumps of 1.5 studs (the stud tile holds
            # 2 x 2 bumps); 1/12 and 1/8 = the greyscale checker tile over 6-stud and 4-stud squares
            k = getattr(v, "uv_scale", None)
            o = build_mesh(v, name, joint, symmetric=bool(self.symmetric), flip=flip,
                           uv_per_cell=(v.s * k) if k else (0.5 if self.uv == "voxel" else None))
            if getattr(v, "tex", None) == "checker":       # Studio: ColorMap of the part's Tint = CheckerTile.png
                o["kv_checker"] = True
            if name in self.tints:
                r, g, b = hex_rgb(self.tints[name])
                o.color = (srgb_to_lin(r), srgb_to_lin(g), srgb_to_lin(b), 1.0)
            self.objs.append(o)
        return self.objs

    def finish(self, render_it=True, export=True, sheet=True, recentre=True):
        t0 = time.time()
        if recentre and self.origin == "bottom":
            self.recentre()
        self.build()
        ok, fails, rep = gate(self.objs, self.cls, symmetric=self.symmetric)
        lo, hi = _world_bounds(self.objs)
        size = [round(hi.x - lo.x, 3), round(hi.y - lo.y, 3), round(hi.z - lo.z, 3)]
        stats = {
            "id": self.id, "category": self.category, "class": self.cls, "voxel_studs": self.voxel,
            "tris": rep["tris"], "budget": BUDGETS[self.cls][1],
            "size_studs": {"w": size[0], "d": size[1], "h": size[2]},
            "bbox_min": [round(v, 3) for v in lo], "bbox_max": [round(v, 3) for v in hi],
            "gate": "PASS" if ok else "FAIL", "fails": fails, "symmetric": self.symmetric,
            "symmetry_error": rep.get("symmetry_error"),
            "parts": [{"name": o.name, "joint": [round(v, 4) for v in o.location],
                       "tris": rep["parts"][o.name]["tris"], "dims": rep["parts"][o.name]["dims"]} for o in self.objs],
            "front": "-Y in Blender (must be -Z in Roblox; verify on import)",
            "notes": self.notes, "meta": self.meta, "uv": self.uv, "tints": self.tints,
        }
        keys = ["id", "category", "class", "voxel_studs", "tris", "size_studs", "bbox_min", "bbox_max", "parts",
                "front", "meta", "uv", "tints"]
        if "rig" in self.meta:                       # animals: rig type and part parents, also at the top level
            par = self.meta.get("parents", {})
            stats["rig"] = self.meta["rig"]
            stats["parents"] = {o.name: par.get(o.name, par.get(o.name[:-1], "Body"))
                                for o in self.objs if o.name != "Body"}
            for pt in stats["parts"]:
                pt["parent"] = stats["parents"].get(pt["name"])
            keys += ["rig", "parents"]
        glb = os.path.join(GLB_DIR, self.category, self.id + ".glb")
        png = os.path.join(RENDER_DIR, self.category, self.id + ".png")
        cut = []
        if getattr(self, "cut", False):              # animals: two closed halves for the cut on landing
            cut = self.cut_halves()
            okc, fc, repc = gate(cut, "cut", symmetric=None)
            ok = ok and okc; fails += fc
            stats["gate"] = "PASS" if ok else "FAIL"; stats["fails"] = fails
            stats["cut"] = [o.name for o in cut]
            stats["cut_tris"] = {o.name: repc["parts"][o.name]["tris"] for o in cut}
            stats["cut_cap"] = CUT_CAP
            stats["cut_plane_y"] = self.meta["cut_plane_y"]
            keys += ["cut", "cut_tris", "cut_cap", "cut_plane_y"]
        if export and ok:
            export_glb(self.objs + cut, glb)
            stats["glb"] = os.path.relpath(glb, ROOT).replace("\\", "/")
            with open(os.path.join(GLB_DIR, self.category, self.id + ".json"), "w") as f:
                json.dump({k: stats[k] for k in keys}, f, indent=1)
        if cut:
            if render_it:                            # the halves pulled apart, seen from the front and from behind
                lo_c, hi_c = _world_bounds(cut)
                gap = max(1.0, (hi_c.y - lo_c.y) * 0.35)
                cut[0].location.y -= gap; cut[1].location.y += gap
                bpy.context.view_layer.update()
                d = os.path.join(RENDER_DIR, self.category, "_cut")
                render(cut, os.path.join(d, self.id + "_cut.png"), size=640, ground_z=self.render_ground_z)
                render(cut, os.path.join(d, self.id + "_cut_back.png"), size=640, view=(0.8, 1.0, 0.6),
                       ground_z=self.render_ground_z)
            for o in cut:
                bpy.data.objects.remove(o, do_unlink=True)
        if render_it:
            if self.render_rot is not None:
                from mathutils import Euler
                R = Euler(self.render_rot).to_matrix().to_4x4()
                for o in self.objs:
                    o.matrix_world = R @ o.matrix_world
                bpy.context.view_layer.update()
            render(self.objs, png, ground_z=self.render_ground_z)
            stats["render"] = os.path.relpath(png, ROOT).replace("\\", "/")
            if sheet:
                cs = concept_sheet(self.category, self.id)
                render_compare(self.objs, os.path.join(REVIEW_DIR, self.id + "_compare.png"), cs,
                               size=512 if cs else 384, ground_z=self.render_ground_z)
                stats["compare"] = "BlenderScripts/_review/" + self.id + "_compare.png"
        stats["seconds"] = round(time.time() - t0, 1)
        os.makedirs(STATS_DIR, exist_ok=True)
        with open(os.path.join(STATS_DIR, self.id + ".json"), "w") as f:
            json.dump(stats, f, indent=1)
        print(f"KV_RESULT {self.id} gate={stats['gate']} tris={stats['tris']}/{stats['budget']} "
              f"size={size} parts={len(self.objs)} t={stats['seconds']}s fails={fails}")
        return stats
