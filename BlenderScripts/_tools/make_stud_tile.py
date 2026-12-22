"""Writes the shared stud tile (SA-4 owns it, CONTRACTS section 5): Exports/Images/Textures/StudTile.png, 256 px.
1 tile = 1 stud = 2 x 2 bumps, greyscale near white, exactly seamless (drawn by script).
    blender -b --factory-startup --python BlenderScripts/_tools/make_stud_tile.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv
kv.make_standin_tile(kv.STUD_TILE, px=256)
print("KV_TILE", kv.STUD_TILE, os.path.getsize(kv.STUD_TILE))
