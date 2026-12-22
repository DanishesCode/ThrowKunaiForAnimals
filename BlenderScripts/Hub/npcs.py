"""The three hub NPCs (SA-4). Sheets: ConceptSheets/Hub/Hub_NPC_*. Built like the animals (see _npc_lib)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _npc_lib import Npc, kv


def bounty_hunter():
    """Wide stepped straw hat, dark face strip with white square eyes, red mask and 2 scarf tails down the back,
    navy tunic with a lighter collar, red sash with 2 hanging ends, cream forearm wraps, rolled scroll on the back.
    The sash ends and the collar are centred (the sheet has them left of centre) so the model stays mirrored."""
    NAVY, PURP, RED, RED2, STRAW, STRAW2 = "#2D2634", "#483951", "#CC3029", "#A82520", "#E6B362", "#D29E4C"
    CREAM, CREAM2, WHITE, SKIN, STRAP = "#F1D3B4", "#DDB993", "#FAF9F9", "#F2B48C", "#5A3A2A"
    n = Npc("Hub_NPC_BountyHunter", 0.25)
    B, H, L, A = n.body, n.head, n.leg, n.arm
    # legs and boots
    L.box(0, -2, 0, 2, 1, 9, NAVY); L.box(0, -3, 0, 3, 1, 1, PURP)
    # tunic: skirt, torso, sash, collar
    B.box(-4, -2, 8, 3, 1, 17, NAVY)
    B.box(-5, -3, 8, 4, 2, 9, NAVY)                              # skirt hem flares 1 block
    B.box(-5, -3, 11, 4, 2, 12, RED)                             # sash
    B.sbox(0, -4, 6, 0, -4, 12, RED); B.sbox(0, -4, 6, 0, -4, 7, RED2)   # 2 hanging ends
    for k in range(4):                                           # V collar
        B.spaint(k, -2, 14 + k, k, -2, 14 + k, PURP)
    B.spaint(0, -2, 13, 0, -2, 13, PURP)
    # scroll across the upper back, with red caps and 2 straps
    B.box(-6, 2, 13, 5, 4, 15, CREAM); B.sbox(5, 2, 13, 6, 4, 15, RED)
    B.sbox(6, 3, 14, 7, 3, 14, RED2)
    B.spaint(2, 2, 13, 2, 4, 15, STRAP)
    # scarf tails: out of the mask, behind the scroll, down to the hips
    B.sbox(0, 2, 16, 1, 5, 17, RED); B.sbox(0, 5, 9, 1, 5, 15, RED); B.sbox(1, 5, 7, 1, 5, 8, RED2)
    # arms: sleeve, band, 3 wraps, hand
    A.box(4, -2, 9, 6, 0, 17, NAVY)
    A.paint(4, -2, 14, 6, 0, 14, PURP)
    for z, c in ((13, CREAM), (12, CREAM2), (11, CREAM)):
        A.paint(4, -2, z, 6, 0, z, c)
    A.paint(4, -2, 9, 6, 0, 10, SKIN)
    # head, eyes, mask, hat
    H.box(-4, -3, 18, 3, 2, 21, NAVY)
    H.sbox(1, -3, 20, 2, -3, 21, WHITE)
    H.box(-5, -4, 18, 4, 3, 19, RED)
    for k, w in enumerate((7, 5, 3, 2, 1)):                      # straw hat, 5 steps
        H.box(-w, -w, 22 + k, w - 1, w - 1, 22 + k, STRAW if k % 2 == 0 else STRAW2)
    n.j.update(Body=(0, 0, 10), Head=(0, -0.5, 18), Arm=(4, -1, 17), Leg=(1.5, -0.5, 10))
    return n.model()


def blacksmith():
    """Stocky old smith: white hair, brows, moustache and square beard, red and white twisted headband with the
    knot on his left, closed smiling eyes, big nose, cream shirt, brown apron with crossed straps, 2 buckles and
    a kunai emblem, grey trousers, brown boots, square hammer in his right hand. Not mirrored (knot, hammer)."""
    SKIN, SKIN2, BROWN, BROWN2, RED, CREAM = "#DC8B52", "#C97A45", "#743E21", "#5E3019", "#CD2526", "#F4D7A5"
    DARK, WHITE, WHITE2, GREY, GREY2 = "#42424E", "#F2EAEA", "#DCD3D3", "#8E8B94", "#6F6C76"
    n = Npc("Hub_NPC_KunaiBlacksmith", 0.25, symmetric=None)
    B, H, L, A, AR = n.body, n.head, n.leg, n.arm, n.arm_r
    L.box(1, -2, 0, 3, 1, 5, DARK); L.box(1, -3, 0, 4, 1, 1, BROWN)
    # torso, apron, straps, buckles, emblem
    B.box(-4, -2, 5, 3, 1, 14, CREAM)
    B.box(-4, -2, 5, 3, 1, 6, DARK)                               # trouser top
    B.box(-4, -3, 4, 3, -3, 12, BROWN)                            # apron front, 1 block proud
    B.box(-5, -3, 9, 4, 2, 9, BROWN2)                             # belt all round
    B.box(-4, 2, 5, 3, 2, 8, BROWN)                               # apron back flap
    B.paint(-2, -3, 5, 1, -3, 8, BROWN2)                          # pocket
    for x, z in ((-1, 8), (0, 8), (-1, 7), (0, 7), (-1, 6), (0, 6)):
        B.c[(x, -3, z)] = GREY                                    # kunai blade
    B.c[(-1, -3, 5)] = GREY2; B.c[(0, -3, 5)] = GREY2
    B.sbox(2, -3, 13, 2, -3, 14, BROWN); B.spaint(2, -2, 15, 2, 1, 15, BROWN)
    B.sbox(2, -3, 12, 2, -3, 12, GREY)                            # buckles
    for k in range(5):                                            # straps cross on the back
        B.spaint(2 - k if k < 3 else k - 2, 1, 14 - k, 2 - k if k < 3 else k - 2, 1, 14 - k, BROWN)
    # arms: short cream sleeve, thick bare forearm, fist
    for v, s in ((A, 1), (AR, -1)):
        x0, x1 = (4, 6) if s > 0 else (-7, -5)
        v.box(x0, -2, 5, x1, 1, 14, SKIN)
        v.box(min(x0, x0 + s), -2, 12, max(x1, x1 + s), 1, 14, CREAM)
        v.paint(x0, -2, 5, x1, 1, 6, SKIN2)
    AR.box(-7, -5, 4, -5, -3, 6, GREY); AR.box(-6, -2, 5, -6, -2, 5, BROWN2)      # hammer head on a stub handle
    AR.paint(-7, -5, 4, -5, -5, 4, GREY2)
    # head: skin, hair, band, face, beard
    H.box(-4, -3, 15, 3, 2, 22, SKIN)
    H.box(-4, 3, 16, 3, 3, 22, WHITE)                             # hair at the back
    H.box(-4, -3, 23, 3, 3, 23, WHITE); H.box(-3, -2, 24, 2, 2, 24, WHITE2)
    H.fill_if(lambda x, y, z: x in (-5, 4) or y in (-4, 3), -5, -4, 21, 4, 3, 22,
              lambda x, y, z: RED if ((x + y + z) // 2) % 2 == 0 else WHITE)      # twisted headband
    H.box(5, -1, 20, 6, 0, 21, RED); H.box(6, -1, 18, 6, 0, 19, RED)              # knot and ends, his left only
    H.sbox(1, -4, 20, 3, -4, 20, WHITE)                           # brows
    for x, z in ((1, 18), (1, 19), (2, 19), (3, 19), (3, 18)):    # closed smiling eyes
        H.c[(x, -3, z)] = DARK; H.c[(-x - 1, -3, z)] = DARK
    H.box(-1, -5, 17, 0, -4, 18, SKIN2)                           # nose
    H.box(-3, -4, 16, 2, -4, 17, WHITE)                           # moustache
    H.box(-3, -5, 12, 2, -4, 15, WHITE); H.box(-2, -5, 11, 1, -4, 11, WHITE2)     # square beard
    H.sbox(3, -3, 15, 3, -2, 19, WHITE)                           # sideburns
    H.sbox(4, -1, 17, 4, 0, 18, SKIN2)                            # ears
    H.box(-1, -1, 14, 0, 0, 14, SKIN)                             # neck
    n.j.update(Body=(0, 0, 6), Head=(0, -0.5, 15), Arm=(4, -0.5, 14), Leg=(2.5, -0.5, 6))
    return n.model()


def yeti():
    """Master Yeti, twice a player's height: wide white shaggy body with pale blue shaded steps, blue face set
    into the fur with V brows, cyan eyes, a jaw that sticks out and 2 fangs, 2 ice-blue horns, big blue fists
    and feet, near-black apron with shoulder straps, wide belt, hollow gold buckle and short skirt."""
    WHITE, PALE, BLUE, BLUE2, GOLD, BLACK, CYAN, ICE = "#DDE9FB", "#B9CDF2", "#3C5EAC", "#324F93", "#FDC225", "#232336", "#43DAF5", "#8FB5EE"
    n = Npc("Hub_NPC_MasterYeti", 0.35)
    B, H, L, A = n.body, n.head, n.leg, n.arm

    def shag(v):                                                  # shaded fur steps every 4 rows, ragged edge
        for (x, y, z), c in list(v.c.items()):
            if c == WHITE and (z % 4 == 1 or (z % 4 == 2 and (abs(2 * x + 1) // 2 + y) % 2 == 0)):
                v.c[(x, y, z)] = PALE
    L.box(2, -3, 0, 5, 1, 5, WHITE); L.box(1, -5, 0, 6, 1, 1, BLUE)
    B.box(-5, -4, 5, 4, 3, 7, WHITE); B.box(-6, -5, 8, 5, 4, 15, WHITE); B.box(-7, -5, 16, 6, 4, 21, WHITE)
    A.box(7, -3, 4, 10, 2, 20, WHITE); A.box(7, -4, 8, 10, 3, 12, WHITE)             # forearm fur flares
    shag(B); shag(A); shag(L)
    A.box(7, -3, 4, 10, 0, 7, BLUE); A.paint(7, -3, 4, 10, 0, 4, BLUE2)           # fist
    # apron: skirt, belt, buckle, straps, blue chest
    B.box(-5, -6, 4, 4, -5, 9, BLACK)
    B.fill_if(lambda x, y, z: x in (-7, 6) or y in (-6, 5), -7, -6, 10, 6, 5, 12, BLACK)
    for x in range(-2, 2):
        for z in range(10, 13):
            B.set(x, -7, z, GOLD if (x in (-2, 1) or z in (10, 12)) else BLACK)
    B.spaint(0, -5, 13, 2, -5, 16, BLUE)
    B.spaint(0, -5, 16, 0, -5, 16, WHITE); B.spaint(2, -5, 16, 2, -5, 16, WHITE)  # fur edge over the chest
    B.spaint(3, -5, 13, 4, -5, 21, BLACK); B.spaint(3, -5, 21, 4, 4, 21, BLACK); B.spaint(3, 4, 13, 4, 4, 21, BLACK)
    # head set forward on the shoulders
    H.box(-5, -7, 18, 4, 0, 25, WHITE); shag(H)
    H.carve(-3, -7, 19, 2, -7, 23)
    H.paint(-3, -6, 19, 2, -6, 23, BLUE)
    H.spaint(1, -6, 22, 2, -6, 22, CYAN)
    H.spaint(1, -6, 23, 2, -6, 23, WHITE); H.spaint(0, -6, 22, 0, -6, 22, WHITE)  # V brows
    H.box(-4, -8, 18, 3, -7, 19, BLUE); H.paint(-4, -8, 18, 3, -8, 18, BLUE2)     # jaw sticks out
    H.sbox(2, -7, 20, 2, -7, 20, WHITE)                           # fangs
    H.sbox(2, -3, 26, 3, -2, 27, ICE); H.sbox(3, -3, 28, 3, -3, 28, ICE)          # horns
    n.j.update(Body=(0, 0, 6), Head=(0, -2, 18), Arm=(7, -0.5, 20), Leg=(3.5, -1, 6))
    return n.model()


REGISTRY = {"Hub_NPC_BountyHunter": bounty_hunter, "Hub_NPC_KunaiBlacksmith": blacksmith, "Hub_NPC_MasterYeti": yeti}
