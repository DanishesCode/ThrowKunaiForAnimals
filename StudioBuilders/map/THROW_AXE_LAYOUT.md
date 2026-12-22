# Hub and lane: 1 to 1 with Throw Axe For Trees

The user's decision, 22 Dec 2026: "i want a literal 1 to 1 with the throw an axe game". This page replaces every
hub position in CONTRACTS section 4 and every Snipe-style hub reference. Same layout, sizes and look; our own meshes.

Pictures: `MapReferences/ThrowAxe_01..06*.png` and `MapReferences/ThrowAxe_Frames/a_*.jpg` (frame numbers below).
Positions are measured from those frames, give or take 10 percent. Where a frame disagrees with a number here, follow the frame.

## World frame
Unchanged: lane X -45..45, floor top Y -28, toward -Z; hub ground Y 0; launch strip Z 0..12.
"Left" and "right" below are for a player in the hub looking down the lane (-Z): left = -X, right = +X.

## The hub is one wide, open lawn
- X -145..145, Z 12..118. Not a long avenue. Nothing stands in the middle except dummies, rings and the gift.
- Ground: one strong two-tone green checker, squares of 6 studs, big studs (frames 5, 95, 107). It runs straight through
  the plots: **no plot base, no white or blue outline**.
- Walls on all sides: dark brown / near-black checker (squares about 3 to 4 studs; lighter brown beside the shops), about
  15 studs high, bright green checker grass on top hanging over in uneven steps. Behind it a second and third terrace, each
  about 12 studs back and 13 higher, with bushes, flowers, mushrooms, trees, white picket fences, a red barn, a windmill
  (99, 107, 139, 94, 70). The void is never visible.
- The front wall (face at Z 12) has one opening, X -45..45: the lane.

## Launch strip (70, 98, 98.5, 107)
- Z 0..12, X -45..45, orange and yellow checker, squares of 6 studs, big studs. **No railing, no banners.**
- One thin, bright white glowing line along its hub edge (Z 12).

## Front wall, left to right (89, 90, 91, 94 | lane | 31, 32, 53, 95)
| X | What | Notes |
|---|---|---|
| -118 | Update board | "UPDATE 1 / IN 4D 15H" floats above it |
| -88 | Sell stall | small, green and white awning, coin sign; dashed ring in front |
| -56 | Exclusive Kunai | floats over a dark rune disc on the ground, about 12 tall, no stone pedestal |
| -45..45 | the lane | |
| 56 | Exclusive Egg | same rune disc |
| 80 | Weather board | |
| 106 | Kunai shop | wide, red and white awning, big sign, log pile and grindstone beside it; dashed ring in front |
All stand about 6 studs in front of the wall and face the plots (+Z).

## Right end wall, X 145: the 3 leaderboards side by side, facing left (31, 95, 143)
Z 34, 56, 78. About 14 to 16 tall on two posts: lower ours.

## Left end wall, X -145: what Throw Axe does not have
Mutation Forge with Master Yeti (Z 40), AFK gate (Z 66), Bounty Hunter (Z 92), facing right (+X). Same clean spacing.

## Plots: 5 in ONE row along the back wall, gates facing the lane (1, 5, 6, 99, 107, 136, 139.5, 142.5, 143)
- Centres X -110, -55, 0, 55, 110; Z 90; 48 x 48; front (-Z) at Z 66; back wall face at Z 118. A 7-stud green aisle between plots.
- Fence, about 3.5 studs high (chest height): tan pointed pickets between two dark brown rails; plain brown posts with a
  flat cap, about 4.5 high. **No lanterns on these posts** (5, 136, reference 04).
- Gate in the middle of the front, 14 wide: two thick dark brown pillars about 7 high, each with one glowing yellow lantern
  block and a small roof (reference 04, 1). The only lights of a plot.
- `SignExpand`: right of the gate as you face the plot (-X side), in the fence line, about 9 wide and 8 high: dark brown
  frame, grass roof, dark panel (142.5, reference 01).
- `SignDummy` is no longer a sign. It is a flat round stone pad on the ground, 7 across (5, 5.5).

## Outside each plot, in front of its fence on the +X side (5, 5.5, 6.5, 142.5, 143)
Offsets from the plot centre (cx, 90):
| What | X | Z | |
|---|---|---|---|
| Training ring (dashed) | cx + 13 | 54 | 9 across, white, glowing dashes flat on the ground |
| `DummyAnchor` | cx + 17.5 | 49.5 | the dummy at rest, beside the ring and facing it; in training it hops 4 studs back, to (cx + 20, 47) |
| `SignDummy` pad | cx + 22 | 58 | |
"+90 (target) / shot" floats large above the dummy.

## Free gift (139.5, 140, reference 04)
X 27, Z 46: two big wrapped boxes, blue (about 7 wide) and pink (about 4), yellow ribbon, a glowing yellow ring around them.

## Lane (70, 95, 98.5, 100, references 05 and 06)
- **No gates across the lane.** At each biome border one slim white pole stands against each wall.
- Floor: clear two-tone checker in the biome's two colours, squares of 6 studs.
- Walls: dark checker with the light blue stepped cave frames; grass drip on top.
- On the rims, close to the edge: white picket fences, bushes and round trees, then rows of tall trees, and per biome its
  landmark (Farm: red barn, windmill, silo). Along both sides of the lane floor: crates, chests, logs, bushes, flowers.

## Light
Day and night cycle. At night a deep blue sky with stars; the lanterns, rings, strip line and lane frames glow.

## Two-tone surfaces that also take a tint
A SurfaceAppearance drops vertex colours. So tinted checker parts (lane floor, walls, rims, hills) use one shared ColorMap:
a greyscale checker with studs (2 x 2 squares per tile), UVs scaled to match, and the tint as Color.
Untinted parts (hub ground, launch strip) keep their two colours as vertex colours.
All floors have Material Fabric, or the sun leaves a white spot.
