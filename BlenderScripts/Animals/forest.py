"""Biome 2 - Forest animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Forest_*_360.png + _spec.json.
Cross rule: every clover, blossom or cotton tail the sheets draw as a plus is one plain square here.
Buckles and pendants are painted flush on the body: nothing hangs or sticks out under the belly."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv


def boar():
    """Sheet: heavy brown body, highest at the shoulders; dark stepped mane ridge 3 wide from the forehead down the
    back; square pink-tan snout with 2 nostrils; 2 thick cream tusks in an L; pointed ears, pink-tan inside; black
    square eyes with a glint; 2 green leaves in the mane; dark hooves; short tail with a dark tuft."""
    BR, DK, TAN, CR, BK, GR = "#8B5234", "#4B2B21", "#DB8F63", "#F6E4C7", "#1E1D1D", "#63A315"
    r = A.Rig("Animal_Forest_Boar", voxel=0.29, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 3, 3, 9, lambda z: DK if z == 0 else BR)
    b.box(-4, 3, 3, 4, 11, 9, BR)
    b.box(-4, 3, 10, 4, 8, 10, BR); b.box(-3, 3, 11, 3, 6, 11, BR)          # the shoulders rise in two steps
    b.spaint(4, 5, 3, 4, 8, 3, TAN); b.paint(-3, 5, 3, 3, 8, 3, TAN)         # belly
    b.box(-1, 3, 12, 1, 5, 12, DK); b.box(-1, 3, 13, 1, 3, 13, DK)           # mane: peak behind the head ...
    b.box(-1, 7, 11, 1, 8, 11, DK); b.box(-1, 9, 10, 1, 10, 10, DK)          # ... stepping down the back
    b.paint(-1, 6, 11, 1, 6, 11, DK)
    b.box(0, 4, 13, 0, 5, 13, GR); b.box(0, 9, 11, 0, 9, 11, GR)             # 2 leaves
    h.box(-4, 0, 4, 4, 2, 11, BR)
    h.box(-2, -3, 4, 2, -1, 6, TAN)                                          # snout
    h.spaint(1, -3, 5, 1, -3, 5, DK)                                         # nostrils
    h.sbox(3, -2, 4, 3, -1, 5, CR); h.sbox(3, -2, 6, 3, -2, 7, CR)           # tusks: out of the cheek, then up
    A.eyes_front(h, 0, 8, 2, col=BK, h=2, w=2, white="out")
    h.box(-1, 0, 12, 1, 2, 13, DK)                                           # mane on the forehead
    h.sbox(3, 1, 12, 4, 2, 12, BR); h.sbox(4, 1, 13, 4, 2, 13, BR); h.spaint(3, 1, 12, 4, 1, 12, TAN)   # ears
    t = r.tail = r.m.vox()
    t.box(0, 12, 7, 0, 12, 8, BR); t.box(0, 13, 6, 0, 13, 7, BR); t.box(0, 13, 4, 0, 13, 5, DK)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 3, 7), Tail=(0.5, 12, 8))
    return r.model()


def bunny():
    """Sheet: sitting bunny. 2 tall upright ears 3 wide, pink inside, the tips fold forward; pear-shaped light brown
    body with a cream belly panel; cream cheeks that stick out; pink nose 2 wide, 2 white front teeth; big black
    square eyes with a glint; green clover on the forehead and white cotton tail, both plain squares here; cream
    feet. Even grid so the nose and teeth are 2 wide."""
    LB, LB2, CR, PK, GR, BK = "#CB915B", "#A57345", "#FCE6C5", "#FD9EB2", "#82B53B", "#2E2834"
    r = A.Rig("Animal_Forest_Bunny", voxel=0.22)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 2, 0, 5, lambda z: CR if z == 0 else LB)
    b.box(-3, 1, 2, 2, 6, 6, LB); b.box(-4, 3, 2, 3, 6, 4, LB)               # body and haunches
    b.paint(-2, 1, 2, 1, 1, 5, CR)                                           # belly
    h.box(-4, 0, 7, 3, 5, 11, LB)
    h.spaint(2, 0, 7, 3, 0, 8, CR); h.sbox(4, 0, 7, 4, 1, 8, CR)             # cheeks, one block out to the sides
    A.eyes_front(h, 0, 9, 1, col=BK, h=2, w=2, white="out")
    h.sbox(0, -1, 8, 0, -1, 8, PK)                                           # nose
    h.spaint(0, 0, 7, 0, 0, 7, A.WHITE)                                      # teeth
    h.sbox(1, 3, 12, 3, 4, 18, LB); h.spaint(2, 3, 12, 2, 3, 16, PK)         # ears, 7 tall
    h.sbox(1, 1, 18, 3, 2, 18, LB); h.sbox(1, 1, 17, 3, 1, 17, LB)           # tips fold forward 2 and dip 1
    h.box(-1, 1, 12, 0, 1, 13, GR)                                           # clover: one plain square
    t = r.tail = r.m.vox(); t.box(-1, 7, 3, 0, 8, 4, A.WHITE)
    r.j.update(Body=(0, 4, 0), Head=(0, 3, 7), Tail=(0, 7, 3.5))
    return r.model()


def fox():
    """Sheet: slim bright orange body with a cream chest; large pointed ears with black tips, cream inside; long
    narrow cream muzzle, black nose, wide cream cheeks that stick out; big black square eyes with a glint;
    leaf-green cape 1 block thick over the shoulders and back, closed under the chin; black socks 2 high; huge
    tail as wide as the head rising behind to ear height, cream top third."""
    OR, CR, BK, GR = "#EC6611", "#FCE2BE", "#2E232D", "#8ABA31"
    r = A.Rig("Animal_Forest_Fox", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 4, 2, 6, lambda z: BK if z < 2 else OR)
    b.box(-3, 2, 4, 3, 8, 9, OR)
    b.paint(-1, 2, 4, 1, 2, 6, CR); b.paint(0, 3, 4, 0, 3, 4, CR)            # chest
    b.box(-4, 3, 10, 4, 7, 10, GR); b.box(-3, 8, 10, 3, 8, 10, GR)           # cape over the back
    b.sbox(4, 2, 7, 4, 6, 9, GR); b.sbox(4, 7, 9, 4, 7, 9, GR); b.sbox(4, 3, 6, 4, 4, 6, GR)   # hangs down the sides
    b.paint(-3, 2, 7, 3, 2, 7, GR)                                           # closed under the chin
    h.box(-3, -1, 8, 3, 2, 13, OR)
    h.spaint(2, -1, 8, 3, -1, 9, CR); h.sbox(4, -1, 8, 4, 0, 9, CR)          # cheeks
    h.box(-1, -4, 8, 1, -2, 9, CR); h.paint(0, -4, 9, 0, -4, 9, BK)          # muzzle and nose
    A.eyes_front(h, -1, 10, 2, col=BK, h=2, w=2, white="out")
    h.sbox(2, 1, 14, 3, 2, 14, OR); h.spaint(2, 1, 14, 2, 1, 14, CR)         # ears
    h.sbox(2, 1, 15, 3, 2, 15, BK); h.sbox(3, 1, 16, 3, 2, 16, BK)
    t = r.tail = r.m.vox()
    t.box(-1, 9, 5, 1, 10, 7, OR); t.box(-2, 9, 8, 2, 11, 12, OR)
    t.box(-2, 9, 13, 2, 11, 14, CR); t.box(-1, 9, 15, 1, 10, 15, CR)
    r.j.update(Body=(0.5, 5, 0), Head=(0.5, 2, 9), Tail=(0.5, 9, 6))
    return r.model()


def raccoon():
    """Sheet: wide grey head with a black mask patch round each eye and round the sides, white brow blocks; white
    muzzle with a black nose and a small pink tongue; upright ears with white edges, black inside; chubby grey
    body with a white chest; brown satchel strap from his left shoulder across the chest to one pouch with a
    white button on his right; black paws; fat upright tail with 5 bands of dark and light grey."""
    GY, DG, BK, WH, BR, PK = "#7C7D8F", "#4C4E5C", "#2B2835", "#E2E2EB", "#BC7B49", "#F08A9B"
    r = A.Rig("Animal_Forest_Raccoon", voxel=0.26, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 2, 3, 7, lambda z: BK)
    b.box(-4, 3, 2, 4, 9, 8, GY)
    b.paint(-2, 3, 2, 2, 3, 6, WH)
    for x, z in ((4, 6), (3, 6), (2, 5), (1, 5), (0, 4), (-1, 4), (-2, 3), (-3, 3), (-4, 3)):
        b.paint(x, 3, z, x, 3, z, BR)                                        # the strap across the chest
    b.paint(4, 3, 6, 4, 3, 8, BR)                                            # up his left shoulder
    for x in range(-4, 5):                                                   # over the back
        y = 4 + (4 - x) // 2
        b.paint(x, y, 8, x, y, 8, BR)
    b.paint(-4, 8, 6, -4, 8, 8, BR); b.paint(-4, 4, 3, -4, 5, 3, BR)         # down his right side to the pouch
    b.box(-5, 6, 3, -5, 8, 5, BR); b.set(-5, 7, 4, WH)                       # one pouch, white button
    h.box(-4, 0, 7, 4, 3, 12, GY); h.sbox(5, 0, 8, 5, 2, 10, GY)             # head with cheek fluff
    h.spaint(1, 0, 9, 5, 0, 10, BK); h.spaint(5, 1, 9, 5, 1, 10, BK)         # mask patches, grey bridge between
    h.spaint(3, 0, 9, 3, 0, 9, WH)                                           # eye glint, low in the mask
    h.spaint(1, 0, 11, 2, 0, 11, WH)                                         # brows, a black row below them
    h.box(-1, -2, 7, 1, -1, 9, WH); h.paint(0, -2, 9, 0, -2, 9, BK); h.paint(0, -2, 7, 0, -2, 7, PK)
    h.sbox(2, 1, 13, 4, 2, 14, WH); h.spaint(3, 1, 13, 3, 1, 13, BK)         # ears
    t = r.tail = r.m.vox()
    for i, c in enumerate((DG, WH, DG, WH, DG)):
        t.box(-1, 10, 3 + 2 * i, 1, 11, 4 + 2 * i, c)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 3, 9), Tail=(0.5, 10, 4))
    r.m.symmetric = None                                                     # the strap and the pouch are on one side
    return r.model()


def wolf():
    """Sheet: slate blue body, darker along the back, with a thick pale stepped ruff all round the neck and chest;
    large head held high, long pale muzzle, black nose, pale cheek tufts; amber square eyes with a black pupil
    under a dark slanted brow, stern, not scary; upright pointed ears, pale inside; dark cord with one large blue
    crystal on the chest, painted flush; pale paws; bushy tail held low that steps down behind, pale tip."""
    SL, PA, DK, AM, BL, BK = "#5B6A8A", "#D5DCEC", "#3A455D", "#F7C53A", "#3C89EC", "#20222B"
    r = A.Rig("Animal_Forest_Wolf", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 5, 4, 10, lambda z: PA if z == 0 else SL)
    b.box(-3, 4, 5, 3, 12, 10, SL); b.box(-3, 13, 5, 3, 13, 9, SL)           # body, the rump one lower
    b.box(-3, 4, 11, 3, 8, 11, SL)                                           # shoulders
    b.paint(-2, 6, 11, 2, 8, 11, DK); b.paint(-2, 9, 10, 2, 12, 10, DK); b.paint(-2, 13, 9, 2, 13, 9, DK)
    b.box(-4, 3, 7, 4, 5, 12, PA); b.box(-3, 3, 5, 3, 4, 6, PA)              # ruff: collar and chest
    b.box(-4, 6, 9, 4, 6, 12, PA); b.box(-3, 3, 13, 3, 5, 13, PA)            # ruff: a step behind, a step on top
    b.paint(-1, 3, 6, 1, 3, 8, BL)                                           # crystal, flush
    b.spaint(2, 3, 10, 2, 3, 10, DK); b.spaint(1, 3, 9, 1, 3, 9, DK); b.paint(0, 3, 9, 0, 3, 9, DK)   # cord
    h.box(-3, -1, 11, 3, 2, 16, SL)
    h.paint(-1, -1, 16, 1, 2, 16, DK)                                        # dark stripe over the head
    h.spaint(2, -1, 11, 3, -1, 12, PA); h.sbox(4, -1, 11, 4, 1, 12, PA)      # cheek tufts
    h.box(-1, -4, 11, 1, -2, 13, PA); h.paint(-1, -4, 13, 1, -4, 13, BK)     # muzzle and nose
    h.spaint(2, -1, 14, 3, -1, 15, AM); h.spaint(2, -1, 14, 2, -1, 14, BK)   # amber eyes, pupil low and inside
    h.spaint(2, -1, 16, 3, -1, 16, DK); h.spaint(1, -1, 15, 1, -1, 15, DK)   # slanted brow
    h.sbox(2, 0, 17, 3, 1, 18, SL); h.sbox(3, 0, 19, 3, 1, 19, SL); h.spaint(2, 0, 17, 2, 0, 18, PA)   # ears
    t = r.tail = r.m.vox()
    t.box(-1, 14, 6, 1, 14, 9, SL); t.box(-1, 15, 4, 1, 16, 8, SL)
    t.paint(-1, 15, 4, 1, 16, 5, PA)
    r.j.update(Body=(0.5, 8, 0), Head=(0.5, 2, 12), Tail=(0.5, 14, 8))
    return r.model()


def grizzly():
    """Sheet: massive brown body with a stepped shoulder hump higher than the head and a darker back; head set
    low and forward, tan muzzle, wide black nose, square ears; black square eyes with a glint; red sash 2 high
    all round the belly with a round gold buckle on the chest under the chin, painted flush; thick legs with dark
    paws and cream claws; stub tail."""
    BR, DB, TAN, BK, GO, RED, CR = "#8B4A25", "#542B18", "#E3A163", "#33231D", "#F9BC32", "#C43025", "#F6E4C7"
    r = A.Rig("Animal_Forest_GrizzlyBear", voxel=0.33, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 3, 3, 3, 4, 2, 9, lambda z: BK if z == 0 else BR)
    for leg, y in ((r.legF, 2), (r.legB, 9)):
        leg.paint(3, y, 0, 3, y, 0, CR); leg.paint(5, y, 0, 5, y, 0, CR)     # claws
    b.box(-6, 2, 4, 6, 11, 12, BR)
    b.box(-5, 2, 13, 5, 9, 13, BR); b.box(-4, 3, 14, 4, 8, 14, DB); b.box(-3, 3, 15, 3, 6, 15, DB)   # hump
    b.paint(-4, 3, 13, 4, 9, 13, DB); b.paint(-4, 10, 12, 4, 11, 12, DB)     # darker back
    b.paint(-6, 2, 6, 6, 11, 7, RED)                                         # sash
    b.paint(-1, 2, 5, 1, 2, 8, GO); b.paint(-2, 2, 6, 2, 2, 7, GO)           # round buckle, flush
    h.box(-4, -2, 9, 4, 1, 14, BR)
    h.box(-2, -4, 9, 2, -3, 11, TAN); h.paint(-1, -4, 11, 1, -3, 11, BK)     # muzzle and nose
    A.eyes_front(h, -2, 12, 2, col=BK, h=2, w=2, white="out")
    h.sbox(3, 0, 15, 4, 1, 16, BR)                                           # ears
    t = r.tail = r.m.vox(); t.box(-1, 12, 8, 1, 12, 9, BR)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 2, 11), Tail=(0.5, 12, 9))
    return r.model()


def moose():
    """Sheet: tall dark brown body with a stepped shoulder hump; big head with a long square tan muzzle and 2
    brown nostrils; stepped tan chin beard; black square eyes with a glint; wide cream antlers, one flat piece per
    side with points up, 2 thick; green moss hanging from the outer end of each antler; long legs with cream
    socks and dark hooves; small dark tail stub."""
    BR, DB, TAN, CR, T2, GR, BK = "#743F25", "#4B291A", "#DFA76C", "#F3D39C", "#BD8653", "#539423", "#1E1D1D"
    r = A.Rig("Animal_Forest_Moose", voxel=0.33, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 9, 5, 11, lambda z: DB if z == 0 else CR if z < 3 else BR)
    b.box(-4, 5, 9, 4, 13, 15, BR)
    b.box(-3, 5, 16, 3, 10, 16, DB); b.box(-2, 5, 17, 2, 8, 17, DB)          # hump
    b.paint(-3, 11, 15, 3, 13, 15, DB)
    h.box(-3, 1, 14, 3, 5, 19, BR)
    h.box(-2, -4, 12, 2, 0, 16, TAN); h.spaint(1, -4, 14, 1, -4, 14, T2)     # muzzle and nostrils
    h.box(-1, -2, 11, 1, 0, 11, T2); h.box(-1, -1, 10, 1, 0, 10, T2); h.box(0, -1, 9, 0, -1, 9, T2)   # beard
    A.eyes_front(h, 1, 17, 2, col=BK, h=2, w=2, white="out")
    h.sbox(2, 3, 20, 6, 4, 21, CR)                                           # antler plate ...
    h.sbox(2, 3, 22, 2, 4, 22, CR); h.sbox(4, 3, 22, 4, 4, 23, CR); h.sbox(6, 3, 22, 6, 4, 23, CR)   # ... and points
    h.sbox(6, 3, 18, 6, 4, 19, GR); h.sbox(5, 3, 19, 5, 3, 19, GR)           # moss under the outer end
    t = r.tail = r.m.vox(); t.box(-1, 14, 13, 1, 14, 14, DB)
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 5, 15), Tail=(0.5, 14, 14))
    return r.model()


def stag():
    """Sheet: slim warm brown body with square cream spots along the back; cream chest strip from the chin down,
    cream belly; tall upright neck, head with a cream muzzle and dark nose, sideways ears, cream inside; lime
    square eyes and a small lime leaf mark on the forehead; antlers are dark branches with 2 forks per side, each
    tip with a green leaf cluster and one pink blossom, a single block here; long slim legs with cream socks and
    dark hooves; short cream tail."""
    BR, DK, CR, GR, LI, PK = "#BC6B2B", "#552E1B", "#FDE2B3", "#8BD31E", "#EAFC5D", "#FD8DB1"
    r = A.Rig("Animal_Forest_ForestStag", voxel=0.27, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 7, 3, 10, lambda z: DK if z == 0 else CR if z < 3 else BR)
    b.box(-3, 3, 7, 3, 11, 12, BR)
    b.paint(-3, 5, 7, 3, 9, 7, CR); b.paint(-2, 3, 7, 2, 3, 12, CR)          # belly and chest
    for y, z in ((5, 11), (7, 10), (9, 11), (6, 9), (10, 9)):
        b.spaint(3, y, z, 3, y, z, CR)                                       # spots on the sides ...
    for x, y in ((2, 5), (1, 8), (2, 10)):
        b.spaint(x, y, 12, x, y, 12, CR)                                     # ... and on the back
    h.box(-2, 2, 13, 2, 5, 17, BR); h.paint(-1, 2, 13, 1, 2, 17, CR)         # neck
    h.box(-3, 0, 18, 3, 4, 22, BR)
    h.box(-1, -2, 18, 1, -1, 19, CR); h.paint(0, -2, 19, 0, -2, 19, DK); h.paint(-1, 0, 18, 1, 0, 18, CR)
    h.spaint(2, 0, 20, 3, 0, 21, LI)                                         # eyes
    h.paint(0, 0, 21, 0, 0, 22, LI)                                          # leaf mark
    h.sbox(4, 2, 20, 5, 3, 21, BR); h.spaint(4, 2, 20, 5, 2, 20, CR)         # ears
    for x, z in ((1, 23), (1, 24), (2, 24), (2, 25), (2, 26), (2, 27), (3, 25), (4, 25), (5, 25), (6, 25), (6, 26)):
        h.sbox(x, 3, z, x, 4, z, DK)                                         # antlers, 2 thick
    h.sbox(1, 3, 28, 3, 4, 28, GR); h.sbox(5, 3, 27, 7, 4, 27, GR)           # leaf clusters
    h.sset(2, 3, 29, PK); h.sset(6, 3, 28, PK)                               # blossoms: single blocks
    t = r.tail = r.m.vox(); t.box(-1, 12, 10, 1, 12, 11, CR)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 3.5, 13), Tail=(0.5, 12, 11))
    return r.model()


def _dust(fn, hexcol):
    """meta.body_colour: the one body colour the hatch dust uses (Hatch.BODY)."""
    def build():
        m = fn()
        m.meta["body_colour"] = hexcol
        return m
    return build


REGISTRY = {
    "Animal_Forest_Bunny": _dust(bunny, "#CB915B"),
    "Animal_Forest_Fox": _dust(fox, "#EC6611"),
    "Animal_Forest_Raccoon": _dust(raccoon, "#7C7D8F"),
    "Animal_Forest_Boar": _dust(boar, "#8B5234"),
    "Animal_Forest_Wolf": _dust(wolf, "#5B6A8A"),
    "Animal_Forest_GrizzlyBear": _dust(grizzly, "#8B4A25"),
    "Animal_Forest_Moose": _dust(moose, "#743F25"),
    "Animal_Forest_ForestStag": _dust(stag, "#BC6B2B"),
}
