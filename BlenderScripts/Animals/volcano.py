"""Biome 9 - Volcano animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Volcano_*_360.png + _spec.json.
Part names are the ones AnimalRigBuilder animates. Glowing cells (lava, flames, eyes) are plain bright cells."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"


def velociraptor():
    """Sheet: upright orange raptor, body leans forward, cream belly strip; dark red stripes on the head sides,
    thighs, back and tail; long open snout, square white teeth above, dark red mouth, cream lower jaw; black
    square eyes with a glint; 3 turquoise feather blocks on top of the head, the middle one higher; 2 short arms
    with dark hands; 2 strong legs, dark toes; tail straight back, striped.
    Parts: Body, Head, ArmL, ArmR, LegL, LegR, Tail."""
    OR, DR, CR, DKP, TQ, WH = "#F6641C", "#BD3D13", "#FCD492", "#452D3E", "#1BCCC1", "#F2F2F3"
    r = A.Rig("Animal_Volcano_Velociraptor", voxel=0.25, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(2, 7, 4, 4, 10, 7, OR); lg.box(2, 8, 1, 4, 10, 3, OR); lg.box(2, 6, 0, 4, 10, 0, OR)
    lg.paint(2, 6, 0, 4, 6, 0, DKP); lg.paint(2, 7, 5, 4, 10, 5, DR); lg.paint(2, 7, 7, 4, 10, 7, DR)
    r.j["LegF"] = (3.5, 8.5, 7)
    b.box(-2, 6, 6, 2, 11, 10, OR); b.box(-2, 4, 8, 2, 9, 13, OR)            # hips, chest
    b.paint(-1, 4, 8, 1, 4, 13, CR); b.paint(-1, 4, 8, 1, 5, 8, CR); b.paint(-1, 6, 6, 1, 9, 7, CR)
    b.paint(-2, 7, 12, 2, 9, 12, DR); b.paint(-2, 9, 8, 2, 11, 8, DR)        # stripes
    h.box(-2, 2, 10, 2, 7, 16, OR)
    h.box(-2, -2, 12, 2, 1, 13, OR); h.box(-2, -1, 11, 2, 1, 11, DR); h.box(-2, -1, 10, 2, 1, 10, CR)   # snout
    h.spaint(1, -1, 11, 1, -1, 11, WH); h.spaint(2, 0, 11, 2, 0, 11, WH)     # teeth
    h.spaint(1, 2, 14, 2, 2, 15, BK); h.spaint(2, 3, 14, 2, 3, 15, BK); h.spaint(2, 2, 15, 2, 2, 15, WH)
    h.spaint(2, 5, 12, 2, 7, 12, DR); h.spaint(2, 6, 14, 2, 7, 14, DR)
    h.box(-1, 3, 17, 1, 6, 17, TQ); h.box(-1, 4, 18, 1, 5, 18, TQ); h.box(0, 4, 19, 0, 5, 19, TQ)   # feathers
    a = r.add("Arm", (3, 5, 10), "Body", pair=True)
    a.box(3, 3, 9, 3, 5, 10, OR); a.box(3, 1, 8, 3, 2, 9, OR); a.paint(3, 1, 8, 3, 1, 9, DKP)
    t = r.tail = r.m.vox()
    t.box(-1, 12, 7, 1, 13, 10, OR); t.box(-1, 14, 8, 1, 15, 10, OR); t.box(0, 16, 9, 0, 17, 10, OR)
    t.paint(-1, 13, 7, 1, 13, 10, DR); t.paint(-1, 15, 8, 1, 15, 10, DR); t.paint(0, 17, 9, 0, 17, 10, DR)
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 6, 11), Tail=(0.5, 12, 8.5))
    return r.model()


_FLAME = ("#FC6503", "#FD9A0A", "#FDC81E", "#FEF394")


def _flames(v, heights, z0, half=2):
    """Stepped flames along the back: heights[y] is the top row on the middle line; lower toward the sides."""
    for y, top in heights.items():
        for x in range(-half, half + 1):
            for z in range(z0, top - abs(x) + 1):
                v.set(x, y, z, _FLAME[min(3, z - z0)])


def hellhound():
    """Sheet: young playful dog in dark volcanic brown-purple, orange lava cracks 1 block wide; tall pointed
    ears, orange inside; white muzzle, black nose, orange tongue hanging out, glowing yellow square eyes; grey
    stone collar, orange and gold gem in front; stepped flames in orange and yellow along the back; 4 legs that
    fade from orange to yellow at the paws; the tail is an upright flame, yellow at the top."""
    DK, OR, GO, PY, WH, YE, GY = "#4C3345", "#FC6503", "#EDBC3B", "#FEF394", "#EDE6E1", "#FFE21F", "#9A9AA6"
    r = A.Rig("Animal_Volcano_Hellhound", voxel=0.24, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 6, 3, 12, lambda z: "#FDD63A" if z < 2 else OR if z < 4 else DK)
    b.box(-4, 3, 6, 4, 14, 12, DK)
    for y, z in ((4, 6), (4, 7), (5, 8), (6, 9), (7, 10), (8, 9), (9, 8), (9, 7), (9, 6),
                 (11, 6), (11, 7), (12, 8), (12, 9), (13, 10), (14, 11)):
        b.spaint(4, y, z, 4, y, z, OR)                                       # lava cracks on the sides
    for x, z in ((2, 6), (2, 7), (3, 8), (3, 9), (2, 10)):
        b.spaint(x, 14, z, x, 14, z, OR)                                     # and on the back
    b.box(-1, 2, 8, 1, 2, 10, GO); b.paint(0, 2, 9, 0, 2, 9, OR)             # gem on the chest
    _flames(b, {6: 13, 7: 14, 8: 15, 9: 14, 10: 16, 11: 14, 12: 15, 13: 13}, 13)
    h.box(-4, 0, 13, 4, 6, 19, DK); h.box(-4, 0, 12, 4, 6, 12, GY)           # head, collar
    h.box(-2, -2, 13, 2, -1, 15, WH); h.paint(-1, -2, 15, 1, -2, 15, BK)     # muzzle, nose
    h.paint(0, -2, 13, 0, -2, 13, OR); h.box(0, -2, 12, 0, -2, 12, OR)       # tongue
    h.spaint(3, 0, 16, 4, 0, 17, YE); h.spaint(4, 1, 16, 4, 1, 17, YE)
    h.paint(0, 0, 18, 0, 0, 19, OR); h.paint(0, 0, 19, 0, 2, 19, OR)
    h.sbox(2, 2, 20, 4, 5, 21, DK); h.sbox(3, 3, 22, 4, 5, 23, DK); h.sbox(3, 4, 24, 4, 5, 24, DK)   # ears
    h.spaint(3, 2, 20, 3, 2, 21, OR); h.spaint(3, 3, 22, 3, 3, 23, OR)
    for y, z in ((2, 14), (3, 15), (4, 14), (5, 16)):
        h.spaint(4, y, z, 4, y, z, OR)
    t = r.tail = r.m.vox()
    for z, y0, y1, w in ((9, 15, 16, 1), (10, 15, 17, 1), (11, 15, 18, 1), (12, 15, 18, 1), (13, 16, 18, 1),
                         (14, 16, 18, 1), (15, 17, 18, 1), (16, 17, 18, 0), (17, 18, 18, 0)):
        t.box(-w, y0, z, w, y1, z, _FLAME[0 if z < 12 else 1 if z < 14 else 2 if z < 16 else 3])
    r.j.update(Body=(0.5, 9, 0), Head=(0.5, 5, 13), Tail=(0.5, 15, 10))
    return r.model()


def triceratops():
    """Sheet: heavy blue body, darker blue squares on the back; big square frill standing up behind the head,
    orange stepped edge, 7 cream square spots, the same on the back of the frill; 2 long cream horns above the
    eyes, 1 short cream horn on the nose; cream beak with a small smile, black square eyes with a glint; 4 thick
    legs with cream toenails; thick darker blue tail, straight back in steps. The frill is part of Head."""
    BL, DB, CR, OR, DK = "#4692B6", "#2D6C93", "#F1DCB2", "#EE7C2B", "#26242F"
    r = A.Rig("Animal_Volcano_Triceratops", voxel=0.27, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 5, 6, 12, lambda z: CR if z == 0 else BL)
    b.box(-4, 5, 5, 4, 15, 11, BL)
    b.spaint(2, 9, 11, 3, 10, 11, DB); b.spaint(1, 13, 11, 2, 14, 11, DB)
    b.spaint(4, 10, 9, 4, 11, 10, DB); b.spaint(4, 13, 7, 4, 14, 8, DB)
    h.box(-3, 1, 5, 3, 6, 11, BL)
    h.box(-2, -1, 5, 2, 0, 8, CR); h.paint(-1, -1, 6, 1, -1, 6, DK)          # beak, smile
    h.box(0, -1, 9, 0, 0, 10, CR)                                            # nose horn
    h.spaint(2, 1, 9, 3, 1, 10, BK); h.spaint(3, 2, 9, 3, 2, 10, BK); h.spaint(3, 1, 10, 3, 1, 10, A.WHITE)
    h.sbox(2, 1, 11, 3, 2, 12, CR); h.sbox(2, 0, 13, 2, 1, 14, CR); h.sbox(2, -1, 15, 2, 0, 15, CR)   # horns
    half = {7: 5, 8: 5, 9: 7, 10: 7, 11: 7, 12: 7, 13: 7, 14: 7, 15: 6, 16: 6, 17: 5, 18: 3}
    spots = ((0, 16), (3, 15), (-3, 15), (5, 12), (-5, 12), (5, 9), (-5, 9))
    for z, w in half.items():                                                # the frill leans back
        y = 6 + (z - 7) // 4
        for x in range(-w, w + 1):
            edge = abs(x) == w or abs(x) > half.get(z + 1, -1) or (abs(x) > half.get(z - 1, 99))
            h.box(x, y, z, x, y + 1, z, CR if (x, z) in spots else OR if edge else BL)
    t = r.tail = r.m.vox()
    t.box(-2, 16, 6, 2, 17, 10, DB); t.box(-1, 18, 6, 1, 19, 8, DB)
    r.j.update(Body=(0.5, 10, 0), Head=(0.5, 6, 8), Tail=(0.5, 16, 8))
    return r.model()


def trex():
    """Sheet: strong green body, cream belly; huge square head, wide grin with one row of white square teeth,
    cream lower jaw, 2 dark nostrils; black square eyes with a glint; dark green plates from the head down the
    back to the tail; red bandana: triangle in front, knot with 2 ends at the back; 2 tiny arms with cream claws;
    2 big legs with cream claws; thick tail straight back with dark green bands.
    Parts: Body, Head, ArmL, ArmR, LegL, LegR, Tail."""
    GR, DG, CR, RED, WH = "#5AB32D", "#1B6325", "#F5E0A5", "#C42D22", "#F4F4F4"
    r = A.Rig("Animal_Volcano_TRex", voxel=0.29, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(3, 6, 1, 5, 10, 8, GR); lg.box(3, 4, 0, 5, 10, 0, GR); lg.paint(3, 4, 0, 5, 4, 0, CR)
    r.j["LegF"] = (4.5, 8.5, 8)
    b.box(-3, 5, 4, 3, 12, 17, GR); b.paint(-2, 5, 4, 2, 5, 14, CR); b.paint(-2, 5, 4, 2, 8, 4, CR)
    for z, w in ((15, 3), (14, 2), (13, 1), (12, 0)):
        b.box(-w, 4, z, w, 4, z, RED)                                        # bandana: triangle in front ...
    b.sbox(4, 5, 15, 4, 12, 15, RED); b.box(-4, 13, 15, 4, 13, 15, RED)
    b.box(-2, 14, 15, 2, 14, 15, RED); b.sbox(1, 14, 13, 2, 14, 14, RED)     # ... knot and 2 ends
    b.box(0, 13, 11, 0, 13, 12, DG); b.box(0, 13, 8, 0, 13, 9, DG)           # plates
    h.box(-4, 2, 16, 4, 9, 24, GR); h.box(-4, -2, 16, 4, 1, 20, GR)          # head, snout
    h.paint(-4, -2, 16, 4, -2, 17, CR); h.spaint(4, -1, 16, 4, 5, 17, CR); h.paint(-4, -2, 16, 4, 5, 16, CR)
    h.paint(-4, -2, 18, 4, -2, 18, WH); h.spaint(4, -1, 18, 4, 4, 18, WH)    # teeth
    h.spaint(4, 5, 18, 4, 5, 19, DG)                                         # the grin turns up
    h.spaint(2, -2, 20, 2, -2, 20, DG)                                       # nostrils
    h.spaint(3, 2, 21, 4, 2, 23, BK); h.spaint(4, 3, 21, 4, 3, 23, BK); h.spaint(4, 2, 23, 4, 2, 23, WH)
    h.box(0, 3, 25, 0, 4, 25, DG); h.box(0, 6, 25, 0, 7, 25, DG)
    h.box(0, 10, 22, 0, 10, 23, DG); h.box(0, 10, 19, 0, 10, 20, DG)
    a = r.add("Arm", (4, 6, 13), "Body", pair=True)
    a.box(4, 5, 12, 4, 6, 13, GR); a.box(4, 3, 12, 4, 4, 12, GR); a.paint(4, 3, 12, 4, 3, 12, CR)
    t = r.tail = r.m.vox()
    t.box(-2, 13, 6, 2, 15, 10, GR); t.box(-1, 16, 6, 1, 18, 8, GR); t.box(0, 19, 6, 0, 19, 7, GR)
    t.paint(-2, 14, 6, 2, 14, 10, DG); t.paint(-1, 17, 6, 1, 17, 8, DG); t.paint(0, 19, 6, 0, 19, 7, DG)
    t.paint(-2, 13, 6, 2, 13, 6, CR)
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 8, 17), Tail=(0.5, 13, 8))
    return r.model()


def demon_bull():
    """Sheet: heavy dark brown body with orange lava cracks 1 block wide; thick cream horns: out, then straight
    up, orange tips; stern brow, glowing yellow square eyes, tan muzzle, thick gold nose ring; mane of orange and
    yellow stepped flames from the head to the middle of the back; 4 thick legs, a yellow and an orange band
    above black hooves; thin tail with a flame tuft, wide below and pointed on top."""
    BR, OR, YL, TAN, DK = "#643332", "#FC640A", "#FECD0B", "#FBDDB2", "#241F2B"
    r = A.Rig("Animal_Volcano_DemonBull", voxel=0.27, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 8, 5, 14, lambda z: DK if z < 2 else OR if z == 2 else YL if z == 3 else BR)
    b.box(-4, 4, 8, 4, 17, 15, BR); b.box(-4, 4, 16, 4, 11, 17, BR)          # body, shoulder hump
    crack = (10, 11, 12, 11, 10, 9, 10, 11, 12, 13, 12, 11, 10, 11)
    for i, z in enumerate(crack):
        b.spaint(4, 4 + i, z, 4, 4 + i, z, OR)
    for y, z in ((6, 13), (6, 14), (9, 8), (13, 14), (13, 15), (15, 9), (15, 8)):
        b.spaint(4, y, z, 4, y, z, OR)
    for x, z in ((1, 15), (2, 14), (3, 13), (3, 12), (2, 11), (3, 10)):
        b.spaint(x, 17, z, x, 17, z, OR)                                     # cracks on the back
    _flames(b, {3: 19, 4: 20, 5: 21, 6: 20, 7: 21, 8: 20, 9: 19, 10: 20, 11: 19}, 18)
    _flames(b, {12: 17, 13: 18, 14: 17}, 16)
    h.box(-3, -1, 10, 3, 4, 16, BR)
    h.box(-2, -3, 10, 2, -2, 12, TAN); h.spaint(1, -3, 12, 1, -3, 12, DK)    # muzzle, nostrils
    h.sbox(1, -4, 10, 1, -4, 10, YL); h.box(-1, -4, 9, 1, -4, 9, YL)         # nose ring
    h.spaint(2, -1, 13, 3, -1, 14, YL); h.spaint(3, 0, 13, 3, 0, 14, YL)     # eyes ...
    h.spaint(1, -1, 15, 3, -1, 15, DK); h.spaint(1, -1, 14, 1, -1, 14, DK)   # ... under a stern brow
    h.sbox(4, 1, 14, 6, 2, 15, TAN); h.sbox(6, 1, 16, 7, 2, 17, TAN); h.sbox(7, 1, 18, 8, 2, 19, TAN)   # horns curve up
    h.sbox(8, 1, 20, 8, 2, 20, OR)
    t = r.tail = r.m.vox()
    t.box(0, 18, 12, 0, 20, 12, BR); t.box(0, 20, 13, 0, 20, 14, BR)
    t.box(-1, 19, 15, 1, 21, 16, OR); t.box(0, 20, 17, 0, 20, 17, _FLAME[1]); t.box(0, 20, 18, 0, 20, 18, YL)
    t.paint(0, 19, 15, 0, 19, 16, YL); t.paint(0, 21, 15, 0, 21, 16, YL); t.spaint(1, 20, 15, 1, 20, 16, YL)
    r.j.update(Body=(0.5, 11, 0), Head=(0.5, 4, 13), Tail=(0.5, 18, 12))
    return r.model()


def brachiosaurus():
    """Sheet: very long straight neck, half of the total height; lilac purple body, pale lilac strip from the
    chin to the belly, darker purple squares on the back; small rounded head, gentle smile, black square eyes
    with a glint; green leafy twig in the mouth that sticks out at one side; 4 column legs with cream toenails;
    the tail slopes down to the ground in steps. The neck is part of Head. Not mirrored: the twig."""
    PU, DP, PA, GRN, DK, CR, TW = "#9B81E2", "#5C42AD", "#E4D2FC", "#6CCA24", "#221C33", "#F3E9D2", "#8A5A2B"
    r = A.Rig("Animal_Volcano_Brachiosaurus", voxel=0.32, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 3, 3, 3, 9, 8, 15, lambda z: CR if z == 0 else PU)
    b.box(-5, 7, 9, 5, 18, 17, PU); b.box(-4, 8, 18, 4, 17, 18, PU)
    b.paint(-1, 7, 9, 1, 7, 17, PA); b.paint(-2, 7, 9, 2, 18, 9, PA); b.spaint(5, 11, 9, 5, 14, 10, PA)
    b.spaint(2, 11, 18, 3, 12, 18, DP); b.spaint(1, 15, 18, 2, 16, 18, DP)
    b.spaint(5, 10, 15, 5, 11, 16, DP); b.spaint(5, 15, 13, 5, 16, 14, DP)
    h.box(-2, 5, 15, 2, 8, 21, PU); h.box(-2, 4, 22, 2, 7, 28, PU)           # neck, leaning forward
    h.paint(-1, 5, 15, 1, 5, 21, PA); h.paint(-1, 4, 22, 1, 4, 27, PA)
    h.box(-3, 2, 27, 3, 7, 31, PU); h.box(-2, 3, 32, 2, 6, 32, PU)           # head
    h.box(-2, 0, 27, 2, 1, 29, PU); h.paint(-2, 0, 27, 2, 1, 27, PA)         # snout, chin
    h.paint(-1, 0, 28, 1, 0, 28, DK); h.spaint(2, 0, 29, 2, 0, 29, DK)       # gentle smile
    h.spaint(2, 2, 30, 3, 2, 31, BK); h.spaint(3, 3, 30, 3, 3, 31, BK); h.spaint(3, 2, 31, 3, 2, 31, A.WHITE)
    h.box(3, 0, 28, 4, 0, 28, TW); h.box(5, 0, 28, 6, 0, 29, GRN); h.box(5, 0, 27, 5, 0, 27, GRN)   # twig
    h.box(4, 0, 29, 4, 0, 29, GRN)
    t = r.tail = r.m.vox()
    t.box(-3, 19, 11, 3, 20, 16, PU); t.box(-2, 21, 7, 2, 22, 13, PU); t.box(-1, 23, 3, 1, 24, 9, PU)
    t.box(-1, 25, 0, 1, 26, 4, PU)
    r.j.update(Body=(0.5, 12.5, 0), Head=(0.5, 7, 16), Tail=(0.5, 19, 14))
    r.m.symmetric = None
    return r.model()


def lava_titan():
    """Sheet: broad rock creature on 2 short legs, dark purple-grey boulders; orange lava seams between the
    rocks; small head set low between the shoulders, glowing yellow square eyes and a calm glowing smile; round
    rock shoulders with a small lava pool on top; long arms with huge square fists, lighter rock; red-brown
    volcano cone on the back, yellow lava on top, one lava stream down the back. No tail.
    Parts: Body, Head, ArmL, ArmR (shoulder, arm and fist), LegL, LegR."""
    RK, R2, DR, OR, YL, PY, RB, RB2 = "#3A2D3D", "#5B4A63", "#2A2030", "#FC6C06", "#FECA15", "#FEEB95", "#84362E", "#6F2C27"
    r = A.Rig("Animal_Volcano_LavaTitan", voxel=0.27, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(2, 3, 0, 6, 10, 2, RK); lg.box(2, 5, 3, 5, 10, 7, RK); lg.paint(2, 5, 3, 5, 10, 3, OR)
    r.j["LegF"] = (4, 7.5, 8)
    b.box(-5, 4, 8, 5, 11, 11, RK); b.box(-7, 3, 12, 7, 12, 20, RK)          # waist, chest
    b.paint(-5, 4, 11, 5, 11, 11, OR)                                        # seams
    b.paint(-3, 3, 13, 3, 3, 13, OR); b.spaint(4, 3, 14, 4, 3, 14, OR); b.spaint(5, 3, 15, 5, 3, 16, OR)
    b.spaint(6, 3, 17, 7, 3, 17, OR); b.spaint(7, 3, 14, 7, 12, 14, OR)
    b.spaint(4, 3, 18, 6, 3, 20, R2); b.paint(-2, 4, 9, 2, 4, 10, R2)
    b.paint(-6, 12, 14, 6, 12, 14, OR); b.paint(0, 12, 12, 0, 12, 20, OR)    # the stream down the back
    b.spaint(2, 12, 16, 5, 12, 19, R2)
    for i, (w, y0, y1) in enumerate(((5, 4, 13), (4, 5, 12), (3, 6, 11), (2, 6, 11), (1, 7, 10))):
        z = 21 + 2 * i                                                       # the cone
        b.box(-w, y0, z, w, y1, z + 1, RB if i % 2 == 0 else RB2)
        b.paint(0, y0, z, 0, y0, z + 1, OR); b.paint(0, y1, z, 0, y1, z + 1, OR)
    b.box(-1, 7, 31, 1, 10, 31, PY); b.paint(0, 7, 30, 0, 10, 30, YL)
    h.box(-3, 0, 15, 3, 6, 21, DR)
    h.spaint(2, 0, 19, 2, 0, 19, YL); h.paint(-1, 0, 16, 1, 0, 16, YL); h.spaint(2, 0, 17, 2, 0, 17, YL)
    a = r.add("Arm", (8, 7.5, 18), "Body", pair=True)
    A.rbox(a, 8, 3, 16, 12, 12, 21, RK)                                      # shoulder ...
    a.paint(9, 5, 21, 11, 10, 21, OR); a.paint(10, 6, 21, 10, 9, 21, YL)     # ... with its lava pool
    a.box(9, 5, 10, 12, 10, 15, R2); a.paint(9, 5, 15, 12, 10, 15, OR); a.paint(9, 5, 10, 12, 10, 10, OR)
    a.box(8, 2, 3, 13, 12, 9, R2); a.paint(8, 2, 6, 13, 2, 6, RK); a.paint(13, 2, 6, 13, 12, 6, RK)   # fist
    r.j.update(Body=(0.5, 7.5, 0), Head=(0.5, 6, 16))
    return r.model()


def magma_dragon():
    """Sheet: crimson body, yellow and orange belly plates; dark rock plates down the neck, back and tail with
    yellow glow between them; square snout, glowing yellow square eyes, 2 big dark horns that curve out and up; 2
    wings with dark frames and orange panels, up and outward; 4 strong legs, dark claws; long tail that curves
    down and up, flame at the end. Parts: Body, Head (with the neck), 4 legs, Tail, WingL, WingR."""
    CM, DR, OR, YL, RK, CRE = "#BB2B1C", "#8D160C", "#FD8404", "#FEDE5C", "#422C3C", "#FCDB9B"
    r = A.Rig("Animal_Volcano_MagmaDragon", voxel=0.26, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 7, 10, 18, lambda z: RK if z == 0 else DR if z < 3 else CM)
    b.box(-4, 9, 7, 4, 21, 13, CM)
    for y in range(9, 22):
        b.paint(-3, y, 7, 3, y, 7, YL if y % 2 else OR)
        if y >= 11:
            if y % 2:
                b.box(-1, y, 14, 1, y, 14, RK)                               # rock plates ...
            else:
                b.paint(-1, y, 13, 1, y, 13, YL)                             # ... and the glow between
    h.box(-2, 7, 12, 2, 10, 23, CM)                                          # neck
    for z in range(12, 23):
        h.paint(-1, 7, z, 1, 7, z, YL if z % 2 else OR)
        if z >= 14:
            if z % 2:
                h.box(-1, 11, z, 1, 11, z, RK)
            else:
                h.paint(-1, 10, z, 1, 10, z, YL)
    h.box(-3, 4, 23, 3, 10, 28, CM)
    h.box(-2, 0, 23, 2, 3, 26, CM); h.paint(-2, 0, 23, 2, 3, 23, CRE); h.paint(-1, 4, 23, 1, 6, 23, YL)
    h.paint(-2, 0, 24, 2, 0, 24, RK); h.spaint(2, 1, 24, 2, 2, 24, RK)       # mouth line
    h.spaint(1, 0, 26, 1, 0, 26, RK)                                         # nostrils
    h.spaint(2, 4, 26, 3, 4, 27, YL); h.spaint(3, 5, 26, 3, 5, 27, YL)       # eyes
    h.sbox(2, 8, 29, 4, 9, 30, RK); h.sbox(4, 8, 31, 5, 9, 32, RK); h.sbox(3, 8, 33, 5, 9, 33, RK)   # horns
    w = r.wing = r.m.vox()
    for x, z0, z1 in ((5, 11, 15), (6, 11, 17), (7, 12, 19), (8, 12, 21), (9, 13, 22), (10, 14, 24),
                      (11, 16, 25), (12, 19, 26)):
        for z in range(z0, z1 + 1):
            w.box(x, 7 + x, z, x, 8 + x, z, RK if z >= z1 - 1 or x in (8, 12) else OR if (x + z) % 3 else "#FDA532")
    r.j["Wing"] = (5, 13, 13)
    t = r.tail = r.m.vox()
    t.box(-2, 22, 9, 2, 24, 12, CM); t.box(-1, 25, 7, 1, 28, 10, CM); t.box(-1, 29, 6, 1, 31, 8, CM)
    t.box(-1, 32, 7, 1, 33, 10, CM)
    t.paint(-2, 22, 9, 2, 24, 9, YL); t.paint(-1, 25, 7, 1, 28, 7, OR); t.paint(-1, 29, 6, 1, 31, 6, YL)
    t.box(0, 23, 13, 0, 23, 13, RK); t.box(0, 26, 11, 0, 26, 11, RK); t.box(0, 28, 11, 0, 28, 11, RK)
    t.box(0, 30, 9, 0, 30, 9, RK)
    t.box(-1, 32, 11, 1, 34, 12, OR); t.box(0, 33, 13, 0, 33, 13, _FLAME[1]); t.box(0, 33, 14, 0, 33, 14, YL)
    t.paint(0, 34, 11, 0, 34, 12, YL); t.spaint(1, 33, 11, 1, 33, 12, YL)    # flame
    r.j.update(Body=(0.5, 15, 0), Head=(0.5, 9, 13), Tail=(0.5, 22, 11))
    return r.model()


REGISTRY = {
    "Animal_Volcano_Velociraptor": A.dust(velociraptor, "#F6641C"),
    "Animal_Volcano_Hellhound": A.dust(hellhound, "#4C3345"),
    "Animal_Volcano_Triceratops": A.dust(triceratops, "#4692B6"),
    "Animal_Volcano_TRex": A.dust(trex, "#5AB32D"),
    "Animal_Volcano_DemonBull": A.dust(demon_bull, "#643332"),
    "Animal_Volcano_Brachiosaurus": A.dust(brachiosaurus, "#9B81E2"),
    "Animal_Volcano_LavaTitan": A.dust(lava_titan, "#3A2D3D"),
    "Animal_Volcano_MagmaDragon": A.dust(magma_dragon, "#BB2B1C"),
}
