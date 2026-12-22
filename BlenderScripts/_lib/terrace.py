"""Shared by the hub walls and the lane walls (SA-4): the checker texture setup and the hanging grass cap."""
CAP = 3
PREVIEW = {"Wall": "#4A3048", "Grass": "#36AD17"}
# depth in 3-stud squares of the grass hanging over the face, per 3-stud column: mostly none or one square, so
# the wall stays dark with a green edge, as in the frames
DRIPS = {36: [1, 0, 0, 1, 0, 2, 0, 1, 0, 0, 1, 0], 12: [1, 0, 0, 1], 27: [0, 1, 0, 0, 1, 0, 2, 0, 1],
         30: [0] * 10}      # lane walls: a straight green band, as in frame 101
END_DRIPS = [0, 1, 0, 1]


def checker(v, top=True):
    v.tex = "checker"; v.uv_scale = 1.0 / 6.0
    if top:
        v.uv_top = (1.5, 1.5)      # top squares centred on the origin: a quarter turn of the piece keeps the checker
    return v


def cap(g, x0, x1, y0, y1, z_top, drips_front, back=None, end=None):
    """Grass cap CAP thick over x0..x1, y0..y1 with its top at z_top (exclusive), 1 proud on the finished faces,
    and squares of 3 hanging down. drips: depths in squares per 3-stud column, starting at x0."""
    zc = z_top - CAP
    W = "#FFFFFF"
    g.box(x0, y0 - 1, zc, x1, y1 + (1 if back else 0), z_top - 1, W)
    for k, d in enumerate(drips_front):
        if d:
            g.box(x0 + 3 * k, y0 - 1, zc - 3 * d, x0 + 3 * k + 2, y0 - 1, zc - 1, W)
    if back:
        for k, d in enumerate(back):
            if d:
                g.box(x0 + 3 * k, y1 + 1, zc - 3 * d, x0 + 3 * k + 2, y1 + 1, zc - 1, W)
    if end:                                           # the -x end, columns from y0
        g.box(x0 - 1, y0 - 1, zc, x0 - 1, y1 + (1 if back else 0), z_top - 1, W)
        for k, d in enumerate(end):
            if d:
                g.box(x0 - 1, y0 + 3 * k, zc - 3 * d, x0 - 1, y0 + 3 * k + 2, zc - 1, W)
        c1 = min(end[0], drips_front[0])              # corners, so the hanging squares meet face to face
        if c1:
            g.box(x0 - 1, y0 - 1, zc - 3 * c1, x0 - 1, y0 - 1, zc - 1, W)
        if back:
            c2 = min(end[-1], back[0])
            if c2:
                g.box(x0 - 1, y1 + 1, zc - 3 * c2, x0 - 1, y1 + 1, zc - 1, W)


def rune_cells(disc, glow, z=0):
    """A dark rune disc, 8 across (0.5 voxels): Disc one block thick at z, Glow one block proud on top of it."""
    NAVY, CYAN = "#141A3A", "#4FE3FF"
    disc.disc("z", z, 0, 0, 8, NAVY)

    def on(x, y, _z):
        cx, cy = x + .5, y + .5
        r = (cx * cx + cy * cy) ** 0.5
        l1 = abs(cx) + abs(cy)
        return 6.0 <= r <= 6.9 or (3.4 <= r <= 4.2 and min(abs(cx), abs(cy)) > 1.0) or r <= 1.2
    glow.fill_if(on, -8, -8, z + 1, 7, 7, z + 1, CYAN)
    glow.fix_diagonals()
    disc.flat = {NAVY}; glow.flat = {CYAN}
