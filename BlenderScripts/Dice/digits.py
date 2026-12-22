"""Digit_0 .. Digit_9 (SA-4): chunky voxel numerals that code puts on the sides of the blank dice (Gold rolls 5 to
10, Rainbow 11 to 20, Void 21 to 30, Glitch 31 to 40: more than pips can show).

Every digit sits in the same box of 10 x 16 blocks of 0.12 studs = 1.2 wide, 1.92 high, 0.12 deep, and every digit
touches all four sides of that box, so the ten meshes have the same size and the same centre. Strokes are 3 blocks
(0.36 studs) thick, seven-segment shapes, so they read from far away: the 6 has a full top bar and a full foot, the 9 a straight stem and NO foot, so a 9
turned upside down is not the same shape as the 6; the 1 is a middle stem with a flag and a full foot, the 7 a full top bar with a slanted stem and no
foot. Plain white vertex colour, one part "Digit"; code tints it.
Origin: middle of the BACK face. Front (the side you read) faces -Y in Blender = -Z in Roblox.
Two digits side by side: put them at x -0.7 and +0.7 (0.2 gap) = 2.6 wide, on a 4-stud side."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

V = 0.12
W, HGT = 10, 16
WHITE = "#FFFFFF"
GLYPHS = {
    0: """
.XXXXXXXX.
XXXXXXXXXX
XXXXXXXXXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXXXXXXXXX
XXXXXXXXXX
.XXXXXXXX.""",
    1: """
...XXXX...
..XXXXX...
.XXXXXX...
XXXXXXX...
XXX.XXX...
....XXX...
....XXX...
....XXX...
....XXX...
....XXX...
....XXX...
....XXX...
....XXX...
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX""",
    2: """
.XXXXXXXX.
XXXXXXXXXX
XXXXXXXXXX
.......XXX
.......XXX
.......XXX
.XXXXXXXXX
XXXXXXXXXX
XXXXXXXXX.
XXX.......
XXX.......
XXX.......
XXX.......
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX""",
    3: """
.XXXXXXXX.
XXXXXXXXXX
XXXXXXXXXX
.......XXX
.......XXX
.......XXX
..XXXXXXXX
..XXXXXXX.
..XXXXXXXX
.......XXX
.......XXX
.......XXX
.......XXX
XXXXXXXXXX
XXXXXXXXXX
.XXXXXXXX.""",
    4: """
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
.......XXX
.......XXX
.......XXX
.......XXX
.......XXX
.......XXX
.......XXX""",
    5: """
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
XXX.......
XXX.......
XXX.......
XXXXXXXXX.
XXXXXXXXXX
.XXXXXXXXX
.......XXX
.......XXX
.......XXX
.......XXX
XXXXXXXXXX
XXXXXXXXXX
.XXXXXXXX.""",
    6: """
.XXXXXXXX.
XXXXXXXXXX
XXXXXXXXXX
XXX.......
XXX.......
XXX.......
XXXXXXXXX.
XXXXXXXXXX
XXXXXXXXXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXXXXXXXXX
XXXXXXXXXX
.XXXXXXXX.""",
    7: """
XXXXXXXXXX
XXXXXXXXXX
XXXXXXXXXX
.......XXX
.......XXX
......XXXX
......XXX.
.....XXXX.
.....XXX..
....XXXX..
....XXX...
....XXX...
....XXX...
....XXX...
....XXX...
....XXX...""",
    8: """
.XXXXXXXX.
XXXXXXXXXX
XXXXXXXXXX
XXX....XXX
XXX....XXX
XXX....XXX
XXXXXXXXXX
.XXXXXXXX.
XXXXXXXXXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXXXXXXXXX
XXXXXXXXXX
.XXXXXXXX.""",
    9: """
.XXXXXXXX.
XXXXXXXXXX
XXXXXXXXXX
XXX....XXX
XXX....XXX
XXX....XXX
XXX....XXX
XXXXXXXXXX
XXXXXXXXXX
.XXXXXXXXX
.......XXX
.......XXX
.......XXX
.......XXX
.......XXX
.......XXX""",
}


def rows(n):
    r = [x for x in GLYPHS[n].split("\n") if x]
    assert len(r) == HGT and all(len(x) == W for x in r), (n, len(r), [len(x) for x in r])
    return r


def digit(n):
    m = kv.Model("Digit_%d" % n, "Dice", "die", voxel=V, odd=False, origin="custom", symmetric=None,
                 notes="Numeral for the blank dice. White vertex colour, tinted by code.")
    d = m.vox()
    for i, row in enumerate(rows(n)):
        for j, ch in enumerate(row):
            if ch == "X":
                d.set(j - W // 2, -1, HGT // 2 - 1 - i, WHITE)        # one block deep, back face on y = 0
    m.part("Digit", d, (0.0, 0.0, 0.0))
    m.meta.update(origin="middle of the back face", front="-Y in Blender = -Z in Roblox (the side you read)",
                  box_studs=[W * V, V, HGT * V], stroke_studs=3 * V, colour="white vertex colour, tint in code",
                  pair="two digits at x -0.7 and +0.7: 2.6 studs wide on a 4-stud side")
    return m


REGISTRY = {"Digit_%d" % n: (lambda n=n: digit(n)) for n in range(10)}
