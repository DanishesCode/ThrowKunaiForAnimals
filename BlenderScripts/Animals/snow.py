"""Biome 6 - Snow animals (SA-4). Sheets: ConceptSheets/Animals/Animal_Snow_*_360.png + _spec.json.
Part names are the ones AnimalRigBuilder animates: flippers are WingL / WingR."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _animal_lib as A
kv = A.kv
BK = "#232429"


def penguin():
    """Sheet: round navy body, big white belly, white face in 2 arches; black square eyes with a glint; wide flat
    orange beak; red scarf, 3 blocks high with a white middle stripe, one end hangs on the chest; 2 flat flippers
    that stand out a little from the sides; orange feet, 4 blocks wide; short navy tail stub low on the back.
    Even grid. Not mirrored: the scarf end. Parts: Body, Head, WingL, WingR (flippers), LegL, LegR, Tail."""
    NV, WH, OR, RED = "#2A3355", "#EBEAED", "#F18412", "#C52B25"
    r = A.Rig("Animal_Snow_Penguin", voxel=0.22, biped=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox(); lg.box(1, 1, 0, 4, 4, 1, OR)
    r.j["LegF"] = (3, 4, 2)
    A.rbox(b, -5, 2, 2, 4, 8, 10, NV, top=False)
    b.paint(-3, 2, 3, 2, 2, 10, WH)                                          # belly
    for z, col in ((11, RED), (12, WH), (13, RED)):
        A.rbox(b, -5, 2, z, 4, 8, z, col, top=False, bottom=False)           # scarf
    b.box(1, 1, 7, 2, 1, 10, RED); b.paint(1, 1, 8, 2, 1, 8, WH)             # its end on the chest
    A.rbox(h, -5, 2, 14, 4, 8, 19, NV, bottom=False)
    h.paint(-4, 2, 14, 3, 2, 17, WH); h.paint(-1, 2, 17, 0, 2, 17, NV)       # white face in 2 arches
    h.spaint(1, 2, 15, 2, 2, 16, BK); h.spaint(2, 2, 16, 2, 2, 16, A.WHITE)
    h.box(-2, 0, 14, 1, 1, 14, OR)                                           # beak
    w = r.wing = r.m.vox()
    w.box(5, 4, 5, 5, 6, 10, NV); w.box(6, 4, 4, 6, 6, 7, NV)
    r.j["Wing"] = (5, 5.5, 10)
    t = r.tail = r.m.vox(); t.box(-1, 9, 3, 0, 9, 4, NV)
    r.j.update(Body=(0, 5.5, 0), Head=(0, 5.5, 14), Tail=(0, 9, 4))
    r.m.symmetric = None
    return r.model()


def arctic_fox():
    """Sheet: puffy white body with pale blue shade blocks; black square eyes with a glint, black nose, small
    pink tongue; upright ears, pink inside; light blue collar 1 block high, silver bell 3 x 3 on the chest; 4
    short legs with grey-blue paws; huge tail as thick as the body that rises behind, blue tip."""
    W, SH, BLU, CO, DK, PK, SI = "#EAF1FC", "#C6D7F1", "#7CA1D5", "#5CCAFB", "#373B55", "#FAA2BC", "#B4BCC9"
    r = A.Rig("Animal_Snow_ArcticFox", voxel=0.22, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 2, 2, 4, 4, 9, lambda z: BLU if z == 0 else W)
    A.rbox(b, -3, 3, 4, 3, 11, 9, W)
    b.spaint(3, 6, 5, 3, 8, 5, SH); b.spaint(3, 9, 6, 3, 9, 6, SH)
    b.box(-3, 2, 8, 3, 5, 8, CO)                                             # collar
    b.box(-1, 2, 5, 1, 2, 7, SI); b.paint(0, 2, 5, 0, 2, 5, DK)              # bell
    A.rbox(h, -4, 0, 9, 4, 5, 15, W)
    h.spaint(2, 0, 12, 3, 0, 13, DK); h.spaint(2, 0, 13, 2, 0, 13, A.WHITE)
    h.box(-1, -1, 10, 1, -1, 11, W); h.paint(0, -1, 11, 0, -1, 11, DK); h.paint(0, -1, 10, 0, -1, 10, PK)
    h.sbox(2, 2, 16, 3, 3, 17, W); h.sbox(3, 2, 18, 3, 3, 18, W)             # ears
    h.spaint(2, 2, 16, 3, 2, 16, PK); h.spaint(3, 2, 17, 3, 2, 17, PK)
    t = r.tail = r.m.vox()
    A.rbox(t, -2, 11, 7, 2, 15, 15, lambda x, y, z: BLU if z >= 14 else SH if z == 13 else W)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 4, 10), Tail=(0.5, 11, 8))
    return r.model()


def snow_leopard():
    """Sheet: pale grey body, dark slate square rings 3 x 3 with a pale middle, the same on both sides; white
    chest and muzzle, black nose, small smile, pink tongue; glowing cyan square eyes under a dark brow; round
    dark ears, white inside; 3 cyan crystals on each shoulder, silver band round the neck; 4 thick legs with big
    white paws; very long thick tail that curves up to above the head, grey with dark bands, dark end."""
    GY, WH, SL, CY, DK, SI, PK = "#E1E4EE", "#F8F9FC", "#727C96", "#5CECFD", "#48506D", "#B9C0CF", "#F58A9B"
    r = A.Rig("Animal_Snow_SnowLeopard", voxel=0.24, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 1, 3, 3, 7, 4, 11, lambda z: WH if z < 2 else GY)
    for leg, y in ((r.legF, 5), (r.legB, 12)):
        leg.paint(3, y, 4, 3, y, 4, DK)
    b.box(-3, 4, 7, 3, 13, 12, GY); b.paint(-2, 4, 7, 2, 4, 10, WH)
    for yc, zc in ((7, 10), (11, 9)):                                        # square rings
        b.spaint(3, yc - 1, zc - 1, 3, yc + 1, zc + 1, DK); b.spaint(3, yc, zc, 3, yc, zc, GY)
    for x, y in ((1, 9), (2, 12)):
        b.spaint(x, y, 12, x, y, 12, DK)
    b.paint(-3, 6, 12, 3, 6, 12, SI); b.spaint(3, 6, 11, 3, 6, 11, SI)       # silver band
    b.sbox(3, 7, 13, 3, 7, 15, CY); b.sbox(3, 8, 13, 3, 8, 14, CY); b.sbox(4, 7, 12, 4, 7, 14, CY)   # crystals
    h.box(-3, 0, 12, 3, 5, 17, GY)
    h.box(-2, -1, 12, 2, -1, 14, WH); h.paint(-1, -1, 14, 1, -1, 14, DK); h.paint(0, -1, 12, 0, -1, 12, PK)
    h.spaint(2, 0, 15, 3, 0, 16, CY); h.spaint(1, 0, 17, 3, 0, 17, DK)       # eyes under a dark brow
    h.spaint(3, 2, 14, 3, 3, 15, DK); h.spaint(3, 2, 15, 3, 2, 15, GY)
    h.sbox(2, 3, 18, 3, 4, 19, DK); h.spaint(2, 3, 18, 3, 3, 18, WH)         # ears
    t = r.tail = r.m.vox()
    band = lambda z: DK if z in (12, 13, 17, 18) else GY
    t.box(-1, 14, 9, 1, 15, 10, GY)
    for z in range(9, 21):
        t.box(-1, 15, z, 1, 16, z, band(z))
    t.box(-1, 13, 21, 1, 16, 22, DK)
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 5, 13), Tail=(0.5, 14, 10))
    return r.model()


def walrus():
    """Sheet: fat brown body, highest at the head, that steps down to the back; wide tan muzzle with 4 dark dots
    on each side, black nose; 2 long straight cream tusks; black square eyes with a glint; blue knitted hat in 3
    steps with a white pompom; 2 wide dark brown front flippers on the ground; flat 2-part dark brown tail fin on
    the ground at the back. Parts: Body, Head, WingL, WingR (the flippers), Tail. Rig: Slide."""
    BR, DB, TAN, CRM, BLU, DK, WH = "#A56344", "#6D4334", "#CBB59B", "#F6ECDB", "#3674CB", "#29242A", "#F4F4F3"
    r = A.Rig("Animal_Snow_Walrus", voxel=0.29, odd=True)
    b, h = r.body, r.head
    b.box(-5, 2, 0, 5, 12, 2, BR); b.box(-5, 2, 3, 5, 10, 5, BR); b.box(-4, 2, 6, 4, 8, 8, BR)
    b.box(-4, 2, 9, 4, 7, 10, BR)
    h.box(-4, 1, 7, 4, 5, 12, BR)
    h.box(-3, 0, 6, 3, 0, 8, TAN); h.paint(0, 0, 6, 0, 0, 7, "#B39C82")      # muzzle in 2 lobes
    for x, z in ((1, 6), (3, 6), (1, 8), (3, 8)):
        h.spaint(x, 0, z, x, 0, z, DK)                                       # 4 dots a side
    h.box(-1, 0, 9, 1, 0, 9, DK)                                             # nose
    h.sbox(2, 0, 0, 2, 0, 5, CRM)                                            # tusks
    h.spaint(2, 1, 10, 3, 1, 11, BK); h.spaint(3, 1, 11, 3, 1, 11, WH)
    h.box(-4, 1, 13, 4, 5, 13, BLU); h.box(-3, 2, 14, 3, 4, 14, BLU); h.box(-2, 2, 15, 2, 4, 15, BLU)   # hat
    h.box(0, 3, 16, 0, 3, 16, WH)
    w = r.wing = r.m.vox(); w.box(4, 0, 0, 6, 3, 1, DB)
    r.j["Wing"] = (5.5, 3, 1)
    t = r.tail = r.m.vox(); t.box(-3, 13, 0, 3, 13, 0, DB); t.sbox(1, 14, 0, 3, 14, 0, DB)
    r.j.update(Body=(0.5, 7, 0), Head=(0.5, 4, 8), Tail=(0.5, 13, 0.5))
    r.rig = "Slide"
    return r.model()


def polar_bear():
    """Sheet: massive white body, pale blue shade blocks on the belly and legs; small head on a thick neck, square
    muzzle, big black nose, open smile with a pink tongue; black square eyes with a glint; small ears, pale blue
    inside; royal blue scarf with gold edges round the neck, 2 ends hang in front; 4 thick legs, 3 black claw
    blocks on each paw; white tail stub at the back."""
    W, PB, B2, BLU, GO, DK, PK = "#EAF1FC", "#ABCCF4", "#6C94C4", "#1D5BD4", "#FCC334", "#252132", "#F58A9B"
    r = A.Rig("Animal_Snow_PolarBear", voxel=0.29, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 6, 4, 10, lambda z: PB if z < 2 else W)
    r.legF.box(2, 3, 0, 4, 3, 0, DK); r.legB.box(2, 9, 0, 4, 9, 0, DK)       # claws
    b.box(-4, 4, 6, 4, 13, 12, W); b.box(-4, 4, 13, 4, 8, 13, W)
    b.paint(-3, 4, 6, 3, 13, 6, PB); b.spaint(4, 7, 6, 4, 9, 7, PB)
    for x in range(-5, 6):
        for y in range(3, 8):
            if abs(x) == 5 or y == 3:
                for z, col in ((9, GO), (10, BLU), (11, BLU), (12, GO)):
                    b.set(x, y, z, col)                                      # scarf
    b.paint(-4, 6, 13, 4, 7, 13, BLU); b.paint(-4, 8, 13, 4, 8, 13, GO)
    b.sbox(1, 2, 5, 2, 2, 9, BLU); b.spaint(1, 2, 5, 2, 2, 5, GO)            # its 2 ends
    h.box(-3, 0, 12, 3, 5, 17, W)
    h.box(-2, -2, 12, 2, -1, 14, W); h.paint(-1, -2, 14, 1, -1, 14, DK)      # muzzle, big nose
    h.paint(-1, -2, 12, 1, -2, 12, DK); h.paint(0, -2, 12, 0, -2, 12, PK)    # open smile
    h.spaint(2, 0, 15, 3, 0, 16, BK); h.spaint(3, 0, 16, 3, 0, 16, A.WHITE)
    h.sbox(2, 3, 18, 3, 4, 19, W); h.spaint(2, 3, 18, 3, 3, 18, PB)          # ears
    t = r.tail = r.m.vox(); t.box(-1, 14, 9, 1, 14, 10, W)
    r.j.update(Body=(0.5, 8.5, 0), Head=(0.5, 5, 13), Tail=(0.5, 14, 10))
    return r.model()


def mammoth():
    """Sheet: huge brown body in shaggy stepped fur layers, high domed head; white snow cap on the head and a
    snow patch on the back with drips; long ringed trunk (straight here); 2 thick cream tusks: forward, then up;
    black square eyes with a glint, ears flat on the sides with a tan middle; short pale blue icicles under the
    belly on each side; 4 thick legs with cream toenails; short shaggy tail at the back."""
    BR, DB, TAN, CRM, ICE, SN = "#A5592C", "#6D331A", "#DC8C55", "#FDE9C4", "#95CCEE", "#EDEBF5"
    B2 = "#8C4722"
    r = A.Rig("Animal_Snow_WoolyMammoth", voxel=0.3, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 4, 4, 8, 6, 15, lambda z: DB if z < 3 else B2)
    for leg, y in ((r.legF, 6), (r.legB, 15)):
        leg.paint(2, y, 0, 2, y, 0, CRM); leg.paint(4, y, 0, 4, y, 0, CRM)
    A.rbox(b, -6, 5, 8, 6, 19, 18, BR)
    for y in range(6, 19):                                                   # shaggy lower hem
        b.spaint(6, y, 9, 6, y, 10 + (y % 3 == 0) + (y % 2), B2)
    b.paint(-5, 9, 18, 5, 17, 18, SN); b.spaint(6, 9, 17, 6, 17, 17, SN)     # snow on the back ...
    for y in (10, 13, 16):
        b.spaint(6, y, 16, 6, y, 16, SN)                                     # ... with drips
    for y, z0 in ((10, 6), (12, 7), (13, 6)):
        b.sbox(5, y, z0, 5, y, 7, ICE)                                       # icicles
    A.rbox(h, -5, 0, 12, 5, 6, 23, BR)
    h.paint(-5, 0, 22, 5, 6, 23, SN)                                         # snow cap
    for x in (-4, -2, 0, 2, 4):
        h.paint(x, 0, 21, x, 0, 21, SN)
    h.spaint(5, 2, 21, 5, 2, 21, SN); h.spaint(5, 4, 21, 5, 4, 21, SN)
    h.spaint(3, 0, 17, 4, 0, 18, BK); h.spaint(4, 0, 18, 4, 0, 18, A.WHITE)
    h.sbox(6, 2, 15, 6, 4, 19, B2); h.spaint(6, 3, 16, 6, 3, 18, TAN)        # ears
    for z in range(1, 16):
        h.box(-1, -2, z, 1, -1, z, B2 if z % 2 else BR)                      # ringed trunk
    h.box(-1, -4, 1, 1, -3, 1, BR); h.box(-1, -4, 2, 1, -4, 2, B2)
    h.sbox(2, -5, 11, 3, -1, 12, CRM); h.sbox(2, -5, 13, 3, -4, 15, CRM)     # tusks
    t = r.tail = r.m.vox(); t.box(-1, 20, 12, 1, 20, 16, DB)
    r.j.update(Body=(0.5, 12, 0), Head=(0.5, 6, 16), Tail=(0.5, 20, 16))
    return r.model()


def frost_yeti():
    """Sheet: stands upright, very broad shaggy icy white fur in hanging steps; blue square face, friendly smile
    with 2 small white teeth pointing up; black square eyes with a glint; 2 cyan horns that curve out and up; 3
    cyan crystals on each shoulder; dark blue chest patch in a stepped rounded triangle; long heavy arms with
    blue fists, short legs with big blue feet, 3 toes; round white fur tail on the lower back.
    Parts: Body, Head, ArmL, ArmR, LegL, LegR, Tail."""
    W, SH, BLU, NV, CY, CH = "#E4F1FD", "#C3D9F4", "#4583D2", "#19356D", "#74E2FA", "#2C5FB4"
    r = A.Rig("Animal_Snow_FrostYeti", voxel=0.28, biped=True, odd=True)
    b, h = r.body, r.head
    lg = r.legF = r.m.vox()
    lg.box(1, 3, 2, 4, 7, 5, W); lg.box(1, 1, 0, 5, 7, 1, BLU)
    for x in (1, 3, 5):
        lg.box(x, 0, 0, x, 0, 1, BLU)                                        # 3 toes
    r.j["LegF"] = (3, 5, 6)
    b.box(-6, 1, 6, 6, 9, 19, W); b.sbox(7, 2, 16, 7, 8, 19, W)
    b.box(-5, 10, 9, 5, 10, 18, W); b.box(-4, 10, 7, 4, 10, 8, SH)           # shaggy layer down the back
    for x in (-6, -5, 0, 5, 6):
        b.box(x, 1, 5, x, 9, 5, SH)                                          # hanging fur hem
    b.paint(-6, 1, 6, 6, 9, 6, SH)
    for z, hw in ((17, None), (16, 3), (15, 3), (14, 3), (13, 2), (12, 1), (11, 0)):
        if hw is None:
            b.spaint(2, 1, 17, 3, 1, 17, CH)
        else:
            b.paint(-hw, 1, z, hw, 1, z, CH)                                 # chest patch
    b.sbox(5, 4, 20, 5, 6, 22, CY); b.sbox(6, 4, 20, 6, 6, 21, CY); b.sbox(7, 4, 20, 7, 6, 20, CY)   # crystals
    a = r.add("Arm", (9, 5, 18), "Body", pair=True)
    a.box(8, 3, 7, 9, 7, 18, W); a.paint(8, 3, 7, 9, 7, 7, SH); a.box(8, 2, 3, 9, 7, 6, BLU)
    h.box(-5, 0, 20, 5, 8, 26, W)
    h.box(-4, 9, 20, 4, 9, 25, W)                                            # fur at the back of the head
    h.paint(-4, 0, 20, 4, 0, 24, BLU)                                        # blue face
    h.spaint(2, 0, 22, 3, 0, 23, BK); h.spaint(3, 0, 23, 3, 0, 23, A.WHITE)
    h.paint(-2, 0, 20, 2, 0, 20, NV); h.spaint(2, 0, 21, 2, 0, 21, "#F4F4F3")   # smile, 2 teeth
    h.sbox(6, 4, 24, 7, 5, 25, CY); h.sbox(7, 4, 26, 7, 5, 28, CY); h.sbox(6, 4, 28, 6, 5, 28, CY)   # horns
    t = r.tail = r.m.vox(); t.box(-1, 11, 8, 1, 12, 10, W)
    r.j.update(Body=(0.5, 5.5, 0), Head=(0.5, 5, 20), Tail=(0.5, 11, 9.5))
    return r.model()


def glacier_dragon():
    """Sheet: light blue body, white belly plates from the chin to the tail; deep blue plates down the neck and
    back; long upright neck, square snout with 2 nostrils, open smile with a lilac tongue; glowing white square
    eyes; crown of 5 pale ice crystals on a dark blue head band; 2 wings with deep blue frames and pale ice
    panels, up and outward; 4 legs with a white band and blue feet; long tail that goes straight back and ends in
    3 pale crystals pointing up. Parts: Body, Head (with the neck), 4 legs, Tail, WingL, WingR."""
    LB, MB, ICE, DB, LI, WH = "#7ADBFD", "#4AABE7", "#D3F4FD", "#1E5CBD", "#B998E7", "#F9F9F9"
    r = A.Rig("Animal_Snow_GlacierDragon", voxel=0.26, odd=True)
    b, h = r.body, r.head
    A.legs4(r, 2, 3, 3, 7, 10, 18, lambda z: DB if z < 2 else WH if z == 2 else MB)
    b.box(-4, 9, 7, 4, 21, 13, LB); b.paint(-3, 9, 7, 3, 21, 7, WH); b.spaint(4, 13, 7, 4, 17, 7, WH)
    for y in (12, 14, 16, 18, 20):
        b.box(-1, y, 14, 1, y, 14, DB)                                       # plates down the back
    h.box(-2, 7, 12, 2, 10, 23, LB); h.paint(-1, 7, 12, 1, 7, 23, WH)        # neck, belly plates
    for z in (15, 17, 19, 21):
        h.box(-1, 11, z, 1, 11, z, DB)
    h.box(-3, 4, 23, 3, 10, 28, LB)
    h.box(-2, 0, 23, 2, 3, 26, LB)                                           # snout
    h.paint(-2, 0, 23, 2, 3, 23, WH); h.paint(-1, 4, 23, 1, 6, 23, WH)       # chin
    h.paint(-2, 0, 24, 2, 0, 24, DB); h.spaint(2, 1, 24, 2, 2, 24, DB); h.paint(-1, 0, 24, 1, 0, 24, LI)
    h.spaint(1, 0, 26, 1, 0, 26, DB)                                         # nostrils
    h.spaint(3, 4, 26, 3, 5, 27, WH)                                         # eyes
    h.paint(-3, 4, 28, 3, 10, 28, DB)                                        # head band ...
    h.box(0, 7, 29, 0, 8, 32, ICE); h.sbox(2, 7, 29, 2, 8, 31, ICE); h.sbox(4, 7, 27, 4, 8, 30, ICE)   # ... crown
    w = r.wing = r.m.vox()
    for x, z0, z1 in ((5, 11, 15), (6, 11, 17), (7, 12, 19), (8, 12, 21), (9, 13, 22), (10, 14, 24),
                      (11, 16, 25), (12, 19, 26)):
        for z in range(z0, z1 + 1):
            w.box(x, 7 + x, z, x, 8 + x, z, DB if z >= z1 - 1 or x in (8, 12) else ICE)   # swept back
    r.j["Wing"] = (5, 13, 13)
    t = r.tail = r.m.vox()
    t.box(-2, 22, 9, 2, 24, 12, LB); t.box(-1, 25, 9, 1, 28, 11, LB); t.box(-1, 29, 9, 1, 31, 10, LB)
    t.paint(-2, 22, 9, 2, 31, 9, WH)
    t.box(0, 27, 12, 0, 27, 13, ICE); t.box(0, 29, 11, 0, 29, 14, ICE); t.box(0, 31, 11, 0, 31, 12, ICE)
    r.j.update(Body=(0.5, 15, 0), Head=(0.5, 9, 13), Tail=(0.5, 22, 11))
    return r.model()


REGISTRY = {
    "Animal_Snow_Penguin": A.dust(penguin, "#2A3355"),
    "Animal_Snow_ArcticFox": A.dust(arctic_fox, "#EAF1FC"),
    "Animal_Snow_SnowLeopard": A.dust(snow_leopard, "#E1E4EE"),
    "Animal_Snow_Walrus": A.dust(walrus, "#A56344"),
    "Animal_Snow_PolarBear": A.dust(polar_bear, "#EAF1FC"),
    "Animal_Snow_WoolyMammoth": A.dust(mammoth, "#A5592C"),
    "Animal_Snow_FrostYeti": A.dust(frost_yeti, "#E4F1FD"),
    "Animal_Snow_GlacierDragon": A.dust(glacier_dragon, "#7ADBFD"),
}
