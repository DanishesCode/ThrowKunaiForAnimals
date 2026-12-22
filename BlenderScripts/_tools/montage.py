"""Stacks review rows (or any PNGs) into one picture so many models can be checked at once.
blender -b --factory-startup --python BlenderScripts/_tools/montage.py -- <out.png> <width> <cols> <png> [<png> ...]"""
import bpy, sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv

a = sys.argv[sys.argv.index("--") + 1:]
out, width, cols, files = os.path.abspath(a[0]), int(a[1]), int(a[2]), [os.path.abspath(f) for f in a[3:]]
cw = width // cols
tiles = [kv.load_array(f, cw) for f in files]
rows = []
for i in range(0, len(tiles), cols):
    grp = tiles[i:i + cols]
    h = max(t.shape[0] for t in grp)
    line = np.ones((h, cw * cols, 4), dtype=np.float32)
    for k, t in enumerate(grp):
        line[h - t.shape[0]:, k * cw:k * cw + t.shape[1]] = t
    rows.append(line)
kv.save_array(np.concatenate(rows[::-1], axis=0), out)
print("KV_MONTAGE", out)
