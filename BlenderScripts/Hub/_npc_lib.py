"""Hub NPC rigs (SA-4): parts Body, Head, ArmL, ArmR, LegL, LegR, "rig": "Npc". Feet on the ground at the
origin, facing -Y. Joints: arms at the shoulder, head at the neck, legs at the hip (cell-corner coordinates).
Left = +X in Blender. Every limb runs one voxel into the body at its joint."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "_lib"))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "Animals"))
import kunai_voxel as kv
from _animal_lib import plug


class Npc:
    def __init__(self, id, voxel, symmetric="X", notes=""):
        self.m = kv.Model(id, "Hub", "npc", voxel=voxel, symmetric=symmetric, notes=notes)
        self.body, self.head, self.leg = self.m.vox(), self.m.vox(), self.m.vox()
        self.arm = self.m.vox()        # the left arm (+X); mirrored for the right one unless arm_r is filled
        self.arm_r = self.m.vox()      # optional: a right arm (-X side) that differs, e.g. it holds a tool
        self.j = {}
        self.fix_head = symmetric is None   # a lopsided head may be patched after the neck plug

    def model(self):
        m = self.m
        for c in self.head.c:
            self.body.c.pop(c, None)
        limbs = [self.leg, self.arm] + ([self.arm_r] if self.arm_r.c else [])
        for limb in limbs:
            for c in [c for c in limb.c if c in self.body.c or c in self.head.c]:
                del limb.c[c]
        for limb in limbs + [self.head]:
            plug(limb, self.body)
        for limb in limbs + ([self.head] if self.fix_head else []):
            limb.fix_diagonals()
        m.meta["rig"] = "Npc"
        m.part("Body", self.body, joint_cells=self.j.get("Body", (0, 0, 0)))
        m.part("Head", self.head, joint_cells=self.j["Head"])
        ax, ay, az = self.j["Arm"]
        if self.arm_r.c:
            m.part("ArmL", self.arm, joint_cells=(ax, ay, az))
            m.part("ArmR", self.arm_r, joint_cells=(-ax, ay, az))
        else:
            m.pair("ArmL", "ArmR", self.arm, joint_cells=(ax, ay, az))
        m.pair("LegL", "LegR", self.leg, joint_cells=self.j["Leg"])
        m.meta["parents"] = {n: "Body" for n in ("Head", "ArmL", "ArmR", "LegL", "LegR")}
        return m
