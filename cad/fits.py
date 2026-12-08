"""Shared fit rules for every COMET part (see docs/fits.md).

Parts are modelled at their final, cooled size. Two corrections are applied:
1. Shrinkage: export() scales each part up so it shrinks back to nominal as it cools.
2. FDM hole/fit allowances: the constants below are added in the CAD itself.
"""
import numpy as np, trimesh

# --- shrinkage (linear, cooled part vs. hot print) ---
SHRINK = {            # (XY, Z) scale factors applied at export
    "PETG": (1.003, 1.002),   # PETG shrinks ~0.3 % in XY, ~0.2 % in Z
    "TPU":  (1.004, 1.002),   # TPU 95A ~0.4 % in XY
}

# --- allowances (mm, on diameter or total gap) ---
HOLE = 0.20      # printed round holes come out ~0.2 mm small: add to every hole diameter
SLIDE = 0.40     # total gap for parts that must slide or rotate freely
PRESS = -0.10    # interference for press fits that stay put
SNAP_CATCH = 1.0 # hook overhang for PETG snap hooks (strain kept under ~2 %)
SNAP_GAP = 1.0   # width of relief slots that free a snap arm

def snap_strain(t, deflection, length):
    """Peak strain of a straight cantilever snap arm (keep < 0.02 for PETG)."""
    return 1.5 * t * deflection / length ** 2

def export(m, path, material="PETG", center=True):
    """Save a manifold as STL: optionally centred on the bed and sitting on Z=0, then shrink-compensated."""
    g = m.to_mesh()
    t = trimesh.Trimesh(vertices=np.array(g.vert_properties)[:, :3], faces=np.array(g.tri_verts), process=False)
    if center:
        c = (t.bounds[0] + t.bounds[1]) / 2
        t.apply_translation([-c[0], -c[1], -t.bounds[0][2]])
    sxy, sz = SHRINK[material]
    t.apply_scale([sxy, sxy, sz])
    t.export(path)
    return t
