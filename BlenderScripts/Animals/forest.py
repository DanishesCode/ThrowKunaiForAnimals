"""Biome 2 - Forest animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Forest_*_360.png + _spec.json.
Cross rule: every clover, blossom or cotton tail the sheets draw as a plus is one plain square here.
Nothing hangs or sticks out under the belly or between the legs: buckles and pendants are flush with the body."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv


def boar():
    """Sheet: heavy brown body, highest at the shoulders; dark stepped mane ridge 3 wide from the forehead to the
    middle of the back; square snout 3 out with a pink-tan flat nose and 2 nostrils; 2 thick cream tusks in an L;
    pointed ears, pink-tan inside; black square eyes with a glint; 2 green leaves in the mane; dark hooves;
    short tail with a dark tuft."""
    BR, DK, TAN, CR, BK, GR = "#8B5234", "#4B2B21", "#DB8F63", "#F6E4C7", "#1E1D1D", "#63A315"
    r = A.Rig("Animal_Forest_Boar", voxel=0.27, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 3, 2, 2, 3, 1, 9, lambda z: DK if z == 0 else BR)
    b.box(-4, 3, 3, 4, 10, 10, BR); b.box(-4, 3, 11, 4, 6, 11, BR)
    b.paint(-4, 5, 3, 4, 8, 3, TAN)
    b.box(-1, 3, 12, 1, 6, 12, DK); b.box(-1, 3, 13, 1, 4, 13, DK); b.box(-1, 7, 11, 1, 8, 11, DK)
    b.box(0, 5, 13, 0, 6, 13, GR)
    h.box(-4, 0, 4, 4, 2, 11, BR)
    h.box(-2, -3, 4, 2, -1, 7, BR); h.paint(-2, -3, 4, 2, -3, 7, TAN)
    h.spaint(1, -3, 5, 1, -3, 5, DK)
    h.sbox(3, -2, 4, 3, -1, 4, CR); h.sbox(3, -2, 5, 3, -2, 6, CR)
    A.eyes_front(h, 0, 8, 2, col=BK, h=2, w=2, white="out")
    h.sbox(3, 1, 12, 4, 2, 12, BR); h.sbox(4, 1, 13, 4, 2, 13, BR); h.spaint(3, 1, 12, 4, 1, 12, TAN)
    h.box(-1, 0, 12, 1, 2, 13, DK); h.box(0, 1, 14, 0, 2, 14, GR)
    t = r.tail = r.m.vox()
    t.box(0, 11, 8, 0, 11, 8, BR); t.box(0, 12, 6, 0, 12, 8, BR); t.box(0, 12, 5, 0, 12, 6, DK); t.box(0, 13, 5, 0, 13, 6, DK)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 3, 7), Tail=(0.5, 11, 8.5))
    return r.model()


def bunny():
    """Sheet: sitting bunny. 2 tall upright ears 3 wide, pink inside, the tips fold forward; rounded light brown
    body with a cream belly panel and cream cheeks; pink nose 2 wide that sticks out, 2 white front teeth; big
    black square eyes with a glint; green clover between the ears and white cotton tail, both plain squares
    here; 4 short legs with cream feet. Even grid so the nose and teeth are 2 wide."""
    LB, LB2, CR, PK, GR, BK = "#CB915B", "#A57345", "#FCE6C5", "#FD9EB2", "#82B53B", "#2E2834"
    r = A.Rig("Animal_Forest_Bunny", voxel=0.22)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 2, 0, 5, lambda z: CR if z == 0 else LB)
    b.box(-3, 1, 2, 2, 7, 7, LB); b.box(-4, 3, 2, 3, 6, 5, LB)
    b.paint(-2, 1, 2, 1, 1, 6, CR)
    b.paint(-4, 1, 2, 3, 7, 2, LB2)
    h.box(-4, 0, 7, 3, 5, 12, LB); h.box(-3, 1, 13, 2, 4, 13, LB)
    h.spaint(2, 0, 7, 3, 0, 8, CR); h.spaint(3, 1, 7, 3, 1, 8, CR)
    A.eyes_front(h, 0, 9, 1, col=BK, h=2, w=2, white="out")
    h.sbox(0, -1, 8, 0, -1, 9, PK); h.sbox(0, -1, 7, 0, -1, 7, A.WHITE)
    h.sbox(1, 2, 14, 3, 3, 17, LB); h.spaint(2, 2, 14, 2, 2, 16, PK)
    h.sbox(1, 0, 17, 3, 1, 17, LB); h.sbox(1, 0, 16, 3, 0, 16, LB)
    h.box(-1, 2, 14, 0, 2, 15, GR)
    t = r.tail = r.m.vox(); t.box(-1, 8, 3, 0, 9, 4, A.WHITE)
    r.j.update(Body=(0, 4, 0), Head=(0, 3, 7), Tail=(0, 8, 3.5))
    return r.model()


def fox():
    """Sheet: slim bright orange body with a cream chest patch; large pointed ears with black tips, cream inside;
    long narrow cream muzzle, black nose, wide cream cheeks that stick out; big black square eyes with a glint;
    leaf-green cape 1 block thick over the shoulders and back; black socks 2 high; huge tail as thick as the
    head rising behind to ear height, cream tip."""
    OR, CR, BK, GR = "#EC6611", "#FCE2BE", "#2E232D", "#8ABA31"
    r = A.Rig("Animal_Forest_Fox", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 4, 2, 6, lambda z: BK if z < 2 else OR)
    b.box(-3, 2, 4, 3, 7, 9, OR)
    b.paint(-1, 2, 4, 1, 2, 7, CR); b.paint(0, 2, 4, 0, 3, 4, CR)
    b.box(-4, 3, 10, 4, 6, 10, GR); b.sbox(4, 3, 8, 4, 6, 9, GR); b.sbox(4, 7, 9, 4, 7, 9, GR)
    b.box(-4, 7, 10, 4, 7, 10, GR); b.box(-2, 8, 10, 2, 8, 10, GR)
    h.box(-3, -1, 8, 3, 2, 13, OR)
    h.spaint(2, -1, 8, 3, -1, 9, CR); h.sbox(4, -1, 8, 4, 0, 9, CR)
    h.box(-1, -4, 8, 1, -2, 9, CR); h.paint(0, -4, 9, 0, -4, 9, BK)
    A.eyes_front(h, -1, 10, 2, col=BK, h=2, w=2, white="out")
    h.sbox(2, 1, 14, 3, 2, 14, OR); h.spaint(2, 1, 14, 2, 1, 14, CR)
    h.sbox(2, 1, 15, 3, 2, 15, BK); h.sbox(3, 1, 16, 3, 2, 16, BK)
    t = r.tail = r.m.vox()
    t.box(-2, 8, 6, 2, 9, 8, OR); t.box(-2, 8, 9, 2, 10, 13, OR)
    t.box(-2, 8, 14, 2, 10, 15, CR); t.box(-1, 8, 16, 1, 10, 16, CR)
    r.j.update(Body=(0.5, 5, 0), Head=(0.5, 2, 9), Tail=(0.5, 8, 7))
    return r.model()


def raccoon():
    """Sheet: wide grey head with a black mask band across the eyes and round the sides, white brow blocks; white
    muzzle with a black nose and a small pink tongue; upright ears with white edges, black inside; chubby grey
    body with a white chest; brown satchel strap from his left shoulder with one pouch and a white button on his
    right; black paws; fat upright tail with 5 bands of dark and light grey."""
    GY, DG, BK, WH, BR, PK = "#7C7D8F", "#4C4E5C", "#2B2835", "#E2E2EB", "#BC7B49", "#F08A9B"
    r = A.Rig("Animal_Forest_Raccoon", voxel=0.26, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 2, 3, 7, lambda z: BK)
    b.box(-4, 3, 2, 4, 9, 8, GY)
    b.paint(-2, 3, 2, 2, 3, 6, WH)
    for x in range(-4, 5):                                        # the strap: over the back, down both sides
        y = 4 + (4 - x) // 2
        b.paint(x, y, 8, x, y, 8, BR)
    b.paint(4, 4, 5, 4, 4, 8, BR)
    b.paint(-4, 8, 6, -4, 8, 8, BR)
    b.box(-5, 6, 3, -5, 8, 5, BR); b.set(-5, 7, 4, WH)
    h.box(-4, 0, 7, 4, 3, 12, GY)
    h.paint(-4, 0, 9, 4, 1, 10, BK)
    h.spaint(2, 0, 11, 3, 0, 11, WH); h.spaint(2, 0, 10, 2, 0, 10, WH)
    h.box(-1, -2, 7, 1, -1, 9, WH); h.paint(0, -2, 9, 0, -2, 9, BK); h.paint(0, -2, 7, 0, -2, 7, PK)
    h.sbox(2, 1, 13, 4, 2, 14, WH); h.spaint(3, 1, 13, 3, 1, 13, BK)
    t = r.tail = r.m.vox()
    t.box(-1, 10, 3, 1, 11, 4, DG)
    for i, c in enumerate((WH, DG, WH, DG)):
        t.box(-1, 10, 5 + 2 * i, 1, 11, 6 + 2 * i, c)
    r.j.update(Body=(0.5, 6, 0), Head=(0.5, 3, 9), Tail=(0.5, 10, 4))
    r.m.symmetric = None                                          # the strap and the pouch are on one side
    return r.model()


def wolf():
    """Sheet: slate blue body with a thick pale stepped neck ruff all round the neck and chest; long pale muzzle,
    black nose; amber square eyes with a black pupil under a dark slanted brow, stern, not scary; upright
    pointed ears, pale inside; dark cord with one large blue crystal high on the chest, flush with the ruff;
    pale paws; bushy tail held low that steps down behind, pale tip."""
    SL, PA, DK, AM, BL, BK = "#5B6A8A", "#D5DCEC", "#3A455D", "#F7C53A", "#3C89EC", "#20222B"
    r = A.Rig("Animal_Forest_Wolf", voxel=0.25, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 5, 3, 9, lambda z: PA if z == 0 else SL)
    b.box(-3, 3, 5, 3, 10, 10, SL)
    b.paint(-3, 3, 10, 3, 10, 10, DK)
    b.box(-4, 2, 6, 4, 4, 11, PA); b.box(-3, 2, 5, 3, 3, 5, PA); b.box(-4, 5, 8, 4, 5, 11, PA)
    b.paint(-1, 2, 6, 1, 2, 8, BL)
    b.spaint(2, 2, 9, 2, 2, 9, DK); b.spaint(3, 2, 10, 3, 2, 10, DK); b.paint(-1, 2, 9, 1, 2, 9, DK)
    h.box(-3, -1, 10, 3, 2, 14, SL)
    h.spaint(2, -1, 10, 3, -1, 11, PA)
    h.box(-1, -4, 10, 1, -2, 11, PA); h.paint(0, -4, 11, 0, -4, 11, BK)
    h.spaint(3, -1, 12, 3, -1, 12, AM); h.spaint(2, -1, 12, 2, -1, 12, BK)
    h.spaint(1, -1, 13, 3, -1, 13, DK); h.spaint(1, -1, 12, 1, -1, 12, DK)
    h.sbox(2, 1, 15, 3, 2, 16, SL); h.sbox(3, 1, 17, 3, 2, 17, SL); h.spaint(2, 1, 15, 2, 1, 16, PA)
    t = r.tail = r.m.vox()
    t.box(-1, 11, 7, 1, 12, 10, SL); t.box(-1, 13, 5, 1, 14, 8, SL); t.paint(-1, 14, 5, 1, 14, 8, PA)
    t.paint(-1, 13, 5, 1, 13, 5, PA)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 2, 12), Tail=(0.5, 11, 9))
    return r.model()


def grizzly():
    """Sheet: massive brown body with a stepped shoulder hump and a darker back; head set low and forward, tan
    muzzle, wide black nose, square ears; black square eyes with a glint; red sash 2 high all round the belly
    with a round gold buckle on the front, flush with the sash; thick legs with dark paws and cream claw
    blocks; stub tail."""
    BR, DB, TAN, BK, GO, RED, CR = "#8B4A25", "#542B18", "#E3A163", "#33231D", "#F9BC32", "#C43025", "#F6E4C7"
    r = A.Rig("Animal_Forest_GrizzlyBear", voxel=0.33, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 3, 3, 3, 4, 2, 10, lambda z: BK if z == 0 else BR)
    for leg, y in ((r.legF, 2), (r.legB, 10)):
        leg.paint(3, y, 0, 3, y, 0, CR); leg.paint(5, y, 0, 5, y, 0, CR)
    b.box(-6, 2, 4, 6, 12, 12, BR)
    b.box(-5, 3, 13, 5, 9, 13, DB); b.box(-4, 4, 14, 4, 7, 14, DB); b.paint(-5, 9, 12, 5, 12, 12, DB)
    b.paint(-6, 2, 6, 6, 12, 7, RED)
    b.paint(-1, 2, 5, 1, 2, 7, GO); b.spaint(2, 2, 6, 2, 2, 7, GO)
    h.box(-4, -2, 8, 4, 2, 14, BR)
    h.box(-2, -4, 8, 2, -3, 11, TAN); h.paint(-1, -4, 11, 1, -3, 11, BK)
    A.eyes_front(h, -2, 12, 2, col=BK, h=2, w=2, white="out")
    h.sbox(3, 0, 15, 4, 1, 16, BR); h.spaint(3, 0, 15, 4, 0, 15, DB)
    t = r.tail = r.m.vox(); t.box(-1, 13, 8, 1, 13, 9, BR)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 2, 11), Tail=(0.5, 13, 9))
    return r.model()


def moose():
    """Sheet: tall dark brown body with a stepped shoulder hump, highest behind the head; long square tan muzzle 5
    out with 2 large brown nostrils; stepped tan chin beard hanging 3; black square eyes with a glint; wide
    cream antlers, one flat piece per side with points up, 2 thick; green moss hanging from the outer end of
    each antler; long legs with cream socks and dark hooves; small dark tail stub."""
    BR, DB, TAN, CR, T2, GR, BK = "#743F25", "#4B291A", "#DFA76C", "#F3D39C", "#BD8653", "#539423", "#1E1D1D"
    r = A.Rig("Animal_Forest_Moose", voxel=0.33, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 2, 2, 9, 5, 12, lambda z: DB if z == 0 else CR if z < 3 else BR)
    b.box(-3, 5, 9, 3, 14, 15, BR)
    b.box(-3, 5, 16, 3, 10, 16, DB); b.box(-2, 5, 17, 2, 8, 17, DB)
    b.paint(-3, 11, 15, 3, 14, 15, DB)
    h.box(-3, 2, 13, 3, 5, 18, BR)
    h.box(-2, -3, 12, 2, 1, 15, TAN); h.spaint(1, -3, 14, 1, -3, 14, T2); h.paint(-2, -3, 12, 2, 1, 12, T2)
    h.box(-1, -1, 11, 1, 1, 11, T2); h.box(-1, 0, 10, 1, 1, 10, T2); h.box(0, 0, 9, 0, 0, 9, T2)
    A.eyes_front(h, 2, 16, 2, col=BK, h=2, w=1, white="out")
    h.sbox(2, 3, 19, 2, 4, 21, CR); h.sbox(3, 3, 20, 6, 4, 20, CR)
    h.sbox(4, 3, 21, 4, 4, 22, CR); h.sbox(6, 3, 21, 6, 4, 23, CR)
    h.sbox(6, 3, 18, 6, 3, 19, GR); h.sbox(6, 4, 19, 6, 4, 19, GR); h.sbox(5, 3, 19, 5, 3, 19, GR)
    t = r.tail = r.m.vox(); t.box(-1, 15, 13, 1, 15, 14, DB)
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 5, 15), Tail=(0.5, 15, 14))
    return r.model()


def stag():
    """Sheet: slim warm brown body with square cream spots along the back; cream chest strip from the chin down,
    cream belly; tall upright neck, small head with a cream muzzle and dark nose, sideways ears; lime square
    eyes and a small lime leaf mark on the forehead; antlers are dark branches with 2 forks per side, each tip
    with a green leaf cluster and one pink blossom, a single block here; long slim legs with cream socks and
    dark hooves; short cream tail."""
    BR, DK, CR, GR, LI, PK = "#BC6B2B", "#552E1B", "#FDE2B3", "#8BD31E", "#EAFC5D", "#FD8DB1"
    r = A.Rig("Animal_Forest_ForestStag", voxel=0.3, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 7, 3, 9, lambda z: DK if z == 0 else CR if z < 3 else BR)
    b.box(-2, 3, 7, 2, 11, 11, BR)
    b.paint(-2, 5, 7, 2, 9, 7, CR); b.paint(-1, 3, 7, 1, 3, 11, CR)
    for y in (4, 7, 10):
        b.spaint(1, y, 11, 1, y, 11, CR)
    for y in (5, 8):
        b.spaint(2, y, 10, 2, y, 10, CR)
    b.spaint(2, 10, 9, 2, 10, 9, CR)
    h.box(-1, 2, 12, 1, 4, 16, BR); h.paint(-1, 2, 12, 1, 2, 16, CR)
    h.box(-2, 0, 17, 2, 4, 20, BR)
    h.box(-1, -2, 17, 1, -1, 18, CR); h.paint(0, -2, 18, 0, -2, 18, DK); h.paint(-1, 0, 17, 1, 0, 17, CR)
    h.spaint(2, 0, 19, 2, 0, 19, LI); h.paint(0, 0, 20, 0, 0, 20, LI)
    h.sbox(3, 3, 19, 4, 4, 19, BR)
    for x, z in ((1, 21), (1, 22), (2, 22), (2, 23), (3, 23), (3, 24), (4, 23), (5, 23), (5, 24)):
        h.sset(x, 3, z, DK)
    h.sbox(2, 2, 25, 3, 4, 25, GR); h.sbox(5, 2, 25, 6, 4, 25, GR)
    h.sset(2, 3, 26, PK); h.sset(6, 3, 26, PK)
    t = r.tail = r.m.vox(); t.box(-1, 12, 9, 1, 12, 10, CR)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 3.5, 12), Tail=(0.5, 12, 10))
    return r.model()


REGISTRY = {
    "Animal_Forest_Bunny": bunny,
    "Animal_Forest_Fox": fox,
    "Animal_Forest_Raccoon": raccoon,
    "Animal_Forest_Boar": boar,
    "Animal_Forest_Wolf": wolf,
    "Animal_Forest_GrizzlyBear": grizzly,
    "Animal_Forest_Moose": moose,
    "Animal_Forest_ForestStag": stag,
}
