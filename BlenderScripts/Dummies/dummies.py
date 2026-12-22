"""Training dummies (SA-4). Sheets: ConceptSheets/Dummies. Parts as each sheet names them; every part's joint is
where it meets the part below, and each part runs one voxel into its neighbour."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv


def wood_straw():
    """Sheet Dummy_01: burlap block head with stitched X X eyes and mouth, straw topknot, golden straw torso
    tapering to a post, 2 rope bands, stub arms with pale tufts, square red and cream target, 2-step wood base."""
    GOLD, GOLD2, ROPE, DARK, RED, PALE, BURLAP = "#DE9B2F", "#C98A27", "#A35C2C", "#653319", "#B5351D", "#F4D38D", "#EBCB93"
    V = 0.25
    m = kv.Model("Dummy_01_WoodStraw", "Dummies", "dummy", voxel=V, odd=True)
    base, post, torso, head = m.vox(), m.vox(), m.vox(), m.vox()
    base.box(-6, -4, 0, 6, 4, 1, DARK); base.box(-4, -3, 2, 4, 3, 2, ROPE)
    post.box(-1, -1, 2, 1, 1, 6, DARK)
    for c in list(base.c):
        if c in post.c:
            del base.c[c]
    # torso: tip, lower rope, body, upper rope
    torso.box(-2, -1, 6, 2, 1, 6, GOLD2); torso.box(-3, -2, 7, 3, 2, 7, GOLD2)
    torso.box(-5, -3, 8, 5, 3, 8, ROPE)
    torso.fill_if(lambda x, y, z: True, -4, -2, 9, 4, 2, 15,
                  lambda x, y, z: GOLD2 if (abs(x) * 3 + abs(y) * 5 + z * 7) % 11 == 0 else GOLD)
    torso.box(-5, -3, 16, 5, 3, 16, ROPE)
    for x in range(-2, 3):                                       # target stands 1 block proud of the chest
        for z in range(10, 15):
            ring = max(abs(x), abs(z - 12))
            torso.set(x, -3, z, PALE if ring == 1 else RED)
    torso.sbox(5, -1, 13, 6, 1, 15, GOLD)                        # stub arms
    torso.sbox(7, -1, 13, 8, 1, 15, PALE)                        # straw tufts
    torso.sbox(8, 0, 12, 8, 0, 12, PALE); torso.sbox(8, 0, 16, 8, 0, 16, PALE)
    for c in list(torso.c):
        if c in post.c:
            del torso.c[c]
    # head
    head.box(-4, -3, 17, 4, 3, 25, BURLAP)
    head.box(-1, -1, 16, 1, 1, 16, BURLAP)                       # neck plug inside the rope band
    for c in list(torso.c):
        if c in head.c:
            del torso.c[c]
    for sx in (-1, 1):                                           # X eyes: stepped 1-block diagonals
        for dx, dz in ((-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)):
            head.set(sx * 2 + dx, -3, 23 + dz, DARK)
    head.paint(-3, -3, 19, 3, -3, 19, DARK)                      # stitched mouth
    for x in (-2, 2):                                            # 2 stitches across it
        head.paint(x, -3, 18, x, -3, 20, DARK)
    head.box(-1, -1, 26, 1, 1, 26, DARK)                         # band of the topknot
    head.box(-1, -1, 27, 1, 1, 27, GOLD2)                        # straw tufts fan out of the band
    head.box(-2, 0, 28, 2, 0, 28, GOLD); head.box(0, -2, 28, 0, 2, 28, GOLD); head.box(-1, -1, 28, 1, 1, 28, GOLD)
    head.sbox(2, 0, 29, 2, 0, 30, GOLD); head.box(0, -2, 29, 0, -2, 29, GOLD); head.box(0, 2, 29, 0, 2, 29, GOLD)
    head.box(0, 0, 29, 0, 0, 30, GOLD)
    m.part("Base", base, joint_cells=(0.5, 0.5, 0))
    m.part("Post", post, joint_cells=(0.5, 0.5, 3))
    m.part("Torso", torso, joint_cells=(0.5, 0.5, 6))
    m.part("Head", head, joint_cells=(0.5, 0.5, 17))
    m.meta.update(front="-Y", target={"centre": [0, -0.75, 3.125], "size": 1.25},
                  joints="Post on Base, Torso on Post (wobble pivot), Head on Torso")
    return m


REGISTRY = {"Dummy_01_WoodStraw": wood_straw}
