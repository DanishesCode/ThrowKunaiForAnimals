"""VFX meshes (SA-4). VFX_Chunk is the debris block thrown out by hits and cuts: a 1-stud block with two bites
out of opposite corners so it does not read as a plain cube when it tumbles. Origin at its centre, near-white
vertex colour so the game can tint it (MeshPart.Color) to the animal or the ground it came from."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_lib"))
import kunai_voxel as kv


def chunk():
    W = "#F4F4F4"
    m = kv.Model("VFX_Chunk", "Props", "chunk", voxel=0.25, odd=False, origin="custom", symmetric=None,
                 notes="near-white: tint with MeshPart.Color; origin at the centre")
    m.meta.update(origin="centre", tint="MeshPart.Color")
    v = m.vox()
    v.box(-2, -2, -2, 1, 1, 1, W)
    v.carve(1, -2, 1, 1, -2, 1)                       # one block off the top front corner
    v.carve(-2, 0, -2, -2, 1, -2)                     # a two-block bite out of the opposite bottom edge
    m.single(v)
    return m


REGISTRY = {"VFX_Chunk": chunk}
