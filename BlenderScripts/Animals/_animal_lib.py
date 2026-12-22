"""Shared parametric builders for every animal family (SA-4).

Conventions (CONTRACTS section 5): the animal faces -Y, its left is +X. Parts: Body, Head, LegFL, LegFR, LegBL,
LegBR, Tail, WingL, WingR as they apply, each with its origin at its joint. Two-legged animals use LegL / LegR.
One stud bump per voxel; the voxel size comes from each sheet's spec.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

EYE = "#232429"
WHITE = "#F4F4F3"


class Rig:
    """Holds the grids of one animal while it is being decorated. Joints are in cell-corner coordinates."""

    def __init__(self, id, voxel=0.5, cls="animal", notes="", biped=False, odd=False, dedupe=True):
        self.m = kv.Model(id, "Animals", cls, voxel=voxel, notes=notes, odd=odd)
        self.biped = biped
        self.cx = 0.5 if odd else 0.0      # x of the mirror plane in cell-corner coordinates
        self.dedupe = dedupe               # no cell belongs to two parts (before the joint plugs are added)
        self.body = self.m.vox(); self.head = self.m.vox(); self.tail = None
        self.legF = None; self.legB = None; self.wing = None
        self.extra = []        # (name, vox, joint, parent, pair)
        self.rig = None        # "Walk2" | "Walk4" | "Fly" | "Swim" | "Slide" (default from the legs)
        self.j = {}

    def model(self):
        m = self.m
        if self.dedupe:
            # the head owns the cells it shares with the body; every other limb gives shared cells to its parent
            for c in self.head.c:
                self.body.c.pop(c, None)
            for limb in (self.legF, self.legB, self.wing, self.tail):
                if limb:
                    for c in [c for c in limb.c if c in self.body.c or c in self.head.c]:
                        del limb.c[c]
            for name, v, jn, parent, pair in self.extra:
                par = self.head if parent == "Head" else self.body
                for c in [c for c in v.c if c in par.c]:
                    del v.c[c]
        # every moving part runs one voxel into its parent at the joint, so no gap opens when it swings
        for limb in (self.legF, self.legB, self.wing, self.tail, self.head):
            if limb:
                plug(limb, self.body)
        for name, v, jn, parent, pair in self.extra:
            plug(v, self.head if parent == "Head" else self.body)
        for v in [self.legF, self.legB, self.wing, self.tail, self.head] + [e[1] for e in self.extra]:
            if v:
                v.fix_diagonals()
        m.cut = True                                # CutFront / CutBack ride along in every animal's GLB
        m.meta["rig"] = self.rig or "Walk"          # contract names: Walk, Fly, Swim, Slide (Npc for hub NPCs)
        m.part("Body", self.body, joint_cells=self.j.get("Body", (0, 0, 0)))
        m.part("Head", self.head, joint_cells=self.j["Head"])
        if self.legF:
            names = ("LegL", "LegR") if self.biped else ("LegFL", "LegFR")
            m.pair(names[0], names[1], self.legF, joint_cells=self.j["LegF"])
        if self.legB:
            m.pair("LegBL", "LegBR", self.legB, joint_cells=self.j["LegB"])
        if self.tail:
            m.part("Tail", self.tail, joint_cells=self.j["Tail"])
        if self.wing:
            m.pair("WingL", "WingR", self.wing, joint_cells=self.j["Wing"])
        for name, v, jn, parent, pair in self.extra:
            if pair:
                m.pair(name + "L", name + "R", v, joint_cells=jn)
            else:
                m.part(name, v, joint_cells=jn)
        m.meta["parents"] = dict({"Head": "Body", "Tail": "Body"}, **{n: p for n, _, _, p, _ in self.extra})
        return m

    def add(self, name, joint, parent="Body", pair=False):
        """Extra moving part (Jaw, Tail2, Ear ...). pair=True makes <name>L / <name>R from the +X grid."""
        v = self.m.vox()
        self.extra.append((name, v, joint, parent, pair))
        return v


def plug(limb, parent):
    """Grow `limb` one voxel into `parent` at the joint: every parent cell that touches the limb and is fully
    covered (each face meets the parent or the limb) is copied into the limb. Hidden at rest, it fills the gap
    when the limb swings. Returns the number of cells added."""
    N = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    add = {}
    for (x, y, z), col in limb.c.items():
        for dx, dy, dz in N:
            b = (x + dx, y + dy, z + dz)
            if b in parent.c and b not in limb.c and b not in add:
                if all((b[0] + ex, b[1] + ey, b[2] + ez) in parent.c or (b[0] + ex, b[1] + ey, b[2] + ez) in limb.c
                       for ex, ey, ez in N):
                    add[b] = col
    limb.c.update(add)
    return len(add)


def leg_box(v, x0, y0, w, d, h, col, hoof=None, hoof_h=1, z0=0):
    """A leg on the +X side: cells x0..x0+w-1, y0..y0+d-1, z0..z0+h-1. Returns its hip joint (top centre)."""
    v.box(x0, y0, z0, x0 + w - 1, y0 + d - 1, z0 + h - 1, col)
    if hoof:
        v.paint(x0, y0, z0, x0 + w - 1, y0 + d - 1, z0 + hoof_h - 1, hoof)
    return (x0 + w / 2, y0 + d / 2, z0 + h)


def legs4(r, x0, w, d, h, y_front, y_back, col):
    """Four box legs. The left ones span x0..x0+w-1; front legs start at y_front, back legs at y_back.
    col(z) -> hex gives the colour per row (hooves, socks, bands). Sets the hip joints (top centre)."""
    for name, y0 in (("legF", y_front), ("legB", y_back)):
        v = r.m.vox()
        for z in range(h):
            v.box(x0, y0, z, x0 + w - 1, y0 + d - 1, z, col(z))
        setattr(r, name, v)
        r.j["LegF" if name == "legF" else "LegB"] = (x0 + w / 2, y0 + d / 2, h)


def quadruped(id, body, leg, head, col, *, leg_col=None, hoof=None, hoof_h=1, leg_inset=0, leg_in_y=0,
              head_z=None, head_over=1, back_leg=None, voxel=0.5, cls="animal", notes=""):
    """Four-legged base. body = (w, l, h) cells, leg = (w, d, h), head = (w, l, h). Width values are even.
    The body spans y 0..l-1 (front at y = 0) and z leg_h..leg_h+h-1. The head box sits in front of the body,
    overlapping it by `head_over` cells, with its bottom at head_z (default: body bottom + 1).
    Returns a Rig; decorate rig.body / rig.head / rig.tail, then call rig.model()."""
    r = Rig(id, voxel, cls, notes)
    bw, bl, bh = body; lw, ld, lh = leg; hw, hl, hh = head
    bx = bw // 2
    r.body.box(-bx, 0, lh, bx - 1, bl - 1, lh + bh - 1, col)
    r.j["Body"] = (0, bl // 2, 0)
    lc = leg_col or col
    r.legF = r.m.vox()
    r.j["LegF"] = leg_box(r.legF, bx - lw - leg_inset, leg_in_y, lw, ld, lh, lc, hoof, hoof_h)
    blw, bld, blh = back_leg or leg
    r.legB = r.m.vox()
    r.j["LegB"] = leg_box(r.legB, bx - blw - leg_inset, bl - bld - leg_in_y, blw, bld, blh, lc, hoof, hoof_h)
    hz = lh + 1 if head_z is None else head_z
    hx = hw // 2
    yb = head_over - 1                 # back row of the head (inside the body when head_over >= 1)
    yf = yb - hl + 1
    r.head.box(-hx, yf, hz, hx - 1, yb, hz + hh - 1, col)
    r.hb = dict(hx=hx, yf=yf, yb=yb, z0=hz, z1=hz + hh - 1)
    r.j["Head"] = (0, yb + 1 - min(head_over, 1), hz + hh // 2)
    r.dim = dict(bx=bx, bl=bl, lh=lh, bh=bh, top=lh + bh - 1)
    return r


def eyes_front(v, y, z, x, col=EYE, h=1, w=1, white=None):
    """Eyes painted on the front face (row y): columns x..x+w-1 and the mirror, h cells tall from z.
    white = "in" / "out" paints one glint cell at the top inner / outer corner."""
    v.spaint(x, y, z, x + w - 1, y, z + h - 1, col)
    if white:
        gx = x if white == "in" else x + w - 1
        v.spaint(gx, y, z + h - 1, gx, y, z + h - 1, WHITE)


def eyes_side(v, x, y, z, col=EYE, h=1, w=1, white=None):
    """Eyes painted on the side faces (column x and its mirror): rows y..y+w-1, h cells tall from z.
    white = "front" / "back" paints one glint cell at the top corner on that end."""
    v.spaint(x, y, z, x, y + w - 1, z + h - 1, col)
    if white:
        gy = y if white == "front" else y + w - 1
        v.spaint(x, gy, z + h - 1, x, gy, z + h - 1, WHITE)


def dust(fn, hexcol):
    """Wrap a builder: meta.body_colour = the one body colour the hatch dust uses (Hatch.BODY)."""
    def build():
        m = fn()
        m.meta["body_colour"] = hexcol
        return m
    return build


def rbox(v, x0, y0, z0, x1, y1, z1, col, top=True, bottom=True):
    """A box without its 12 edges (one row off each): reads rounder than a plain box, stays manifold.
    top=False / bottom=False keeps the 4 edges of that face (a flat end that meets another box)."""
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            for z in range(z0, z1 + 1):
                if (x in (x0, x1)) + (y in (y0, y1)) + ((z == z0 and bottom) or (z == z1 and top)) < 2:
                    v.set(x, y, z, col(x, y, z) if callable(col) else col)
    return v


def snake(r, neck):
    """Finish a legless animal with Body, Neck, Head: the head plugs into the neck, Head hangs on Neck, rig Snake."""
    plug(r.head, neck)
    r.rig = "Snake"
    m = r.model()
    m.meta["parents"]["Head"] = "Neck"
    return m


def blob(v, x0, y0, z0, x1, y1, z1, col, p=2.6):
    """A rounded lump that fills the box: p = 2 is an ellipsoid, higher is boxier. col may be a function."""
    cx, cy, cz = (x0 + x1 + 1) / 2, (y0 + y1 + 1) / 2, (z0 + z1 + 1) / 2
    rx, ry, rz = (x1 - x0 + 1) / 2, (y1 - y0 + 1) / 2, (z1 - z0 + 1) / 2
    v.fill_if(lambda x, y, z: (abs(x + .5 - cx) / rx) ** p + (abs(y + .5 - cy) / ry) ** p
              + (abs(z + .5 - cz) / rz) ** p <= 1.0, x0, y0, z0, x1, y1, z1, col)
    v.fix_diagonals()
    return v


def _xs(v, x, sym):
    return {x, v._mirror_x(x)} if sym else {x}


def front(v, x, z, col, sym=True):
    """Paint the frontmost cell of column (x, z), and of its mirror column."""
    for xx in _xs(v, x, sym):
        ys = [k[1] for k in v.c if k[0] == xx and k[2] == z]
        if ys:
            v.c[(xx, min(ys), z)] = col


def back(v, x, z, col, sym=True):
    for xx in _xs(v, x, sym):
        ys = [k[1] for k in v.c if k[0] == xx and k[2] == z]
        if ys:
            v.c[(xx, max(ys), z)] = col


def side(v, y, z, col):
    """Paint the outermost cell of row (y, z) on both sides."""
    xs = [k[0] for k in v.c if k[1] == y and k[2] == z]
    if xs:
        v.c[(min(xs), y, z)] = col
        v.c[(max(xs), y, z)] = col


def top(v, x, y, col, sym=True):
    for xx in _xs(v, x, sym):
        zs = [k[2] for k in v.c if k[0] == xx and k[1] == y]
        if zs:
            v.c[(xx, y, max(zs))] = col


def topz(v, x, y):
    return max(k[2] for k in v.c if k[0] == x and k[1] == y)


def split(src, head, body, y_head):
    """Cells of `src` with y <= y_head go to the head, the rest to the body."""
    for k, c in src.c.items():
        (head if k[1] <= y_head else body).c[k] = c
