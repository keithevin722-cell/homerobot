"""Skitter valve + duct test pieces (prototype 2). Builds STLs with manifold3d.
Run from the repo root:  python3 cad/build_valve_test.py
Parts:
  duct_outer, duct_inner, duct_cap  (PETG)  telescoping duct stage with wiper seal
  wiper_TPU                         (TPU)   seal ring between the stages
  pinch_body, pinch_plunger, pinch_cam (PETG) cam-operated pinch valve (hand lever now, servo later)
  pinch_tube_TPU                    (TPU)   squeezable tube through the valve
  duckbill_TPU                      (TPU)   one-way check valve (cut the slit after printing)
Two print plates are written: valve_test_PETG.stl and valve_test_TPU.stl."""
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, set_circular_segments
set_circular_segments(96)

def cyl(h, r, r2=None, z=0):
    return Manifold.cylinder(h, r, r if r2 is None else r2).translate((0, 0, z))
def box(x, y, z, at=(0, 0, 0)):
    return Manifold.cube((x, y, z)).translate(at)

# ---------- telescoping duct stage ----------
OUT_OD, OUT_ID, OUT_L = 32.0, 26.6, 70.0
CB_D, CB_H = 30.0, 3.0                       # counterbore for the wiper ring
def duct_outer():
    m = cyl(OUT_L, OUT_OD / 2)
    m += cyl(20, 34.0 / 2, 31.0 / 2, z=-20)  # tapered hose end: fits 1.25" shop-vac cuffs
    m -= cyl(OUT_L + 22, OUT_ID / 2, z=-21)
    m -= cyl(CB_H + 1, CB_D / 2, z=OUT_L - CB_H)
    return m.translate((0, 0, 20))

IN_OD, IN_ID, IN_L = 25.8, 21.0, 90.0
def duct_inner():
    m = cyl(IN_L, IN_OD / 2) + cyl(4, 26.3 / 2)          # guide lip at the bottom (stops under the wiper)
    m -= cyl(IN_L + 2, IN_ID / 2, z=-1)
    return m

def duct_cap():                                         # printed upside down: top plate on the bed
    m = cyl(2, 36 / 2) + cyl(6, 36 / 2, z=2)
    m -= cyl(10, 27 / 2, z=-1)                          # opening the inner tube slides through
    m -= cyl(5, 32.3 / 2, z=2.01)                       # skirt that presses over the outer tube
    return m

def wiper():
    return cyl(3, 29.8 / 2) - cyl(5, 24.6 / 2, z=-1)    # squeezes the 25.8 mm inner tube by ~0.6 mm

# ---------- pinch valve ----------
TUBE_OD, TUBE_ID = 10.0, 7.0
CH_Z = 8.0                                              # channel centre height
BX, BY, BZ = 40.0, 30.0, 22.0
CAM_T, CHEEK_T, AXLE_Z = 8.0, 4.0, 37.5   # cam never dips below the body top (22 + clearance)
def pinch_body():
    m = box(BX, BY, BZ, (-BX / 2, -BY / 2, 0))
    for s in (-1, 1):                                    # cheeks carrying the M3 cam axle
        y0 = s * (CAM_T / 2 + 0.6) + (0 if s > 0 else -CHEEK_T)
        m += box(14, CHEEK_T, AXLE_Z + 7 - BZ, (-7, y0, BZ))
    m -= Manifold.cylinder(BX + 2, (TUBE_OD + 0.4) / 2).rotate((0, 90, 0)).translate((-BX / 2 - 1, 0, CH_Z))
    m -= box(8.2, 8.2, BZ, (-4.1, -4.1, CH_Z))           # plunger bore down to the channel
    m -= Manifold.cylinder(BY + 2, 3.4 / 2).rotate((90, 0, 0)).translate((0, BY / 2 + 1, AXLE_Z))
    m -= Manifold.cylinder(BX + 2, 3.4 / 2).rotate((0, 90, 0)).translate((-BX / 2 - 1, -10, 4))  # mounting holes
    m -= Manifold.cylinder(BX + 2, 3.4 / 2).rotate((0, 90, 0)).translate((-BX / 2 - 1, 10, 4))
    return m

def pinch_plunger():                                    # rounded tip presses the tube onto the channel floor
    m = box(7.6, 7.6, 15.1, (-3.8, -3.8, 2))   # 17.1 mm long: tip touches the tube when open
    m += Manifold.cylinder(7.6, 2.5).rotate((90, 0, 0)).translate((0, 3.8, 2.5))
    m += box(7.6, 7.6, 0.5, (-3.8, -3.8, 2))
    return m - box(10, 10, 5, (-5, -5, -5))

def pinch_cam():   # eccentric disc (radius 7 -> 15 about the axle), offset 90 deg from the hand lever:
    # lever horizontal one way = open, flipped 180 deg (over the top) = pinched shut
    disc = cyl(CAM_T, 11).translate((0, 4, 0))
    lever = box(40, 8, CAM_T, (4, -4, 0))
    m = disc + lever + cyl(CAM_T, 5)
    m -= cyl(CAM_T + 2, 3.3 / 2, z=-1)                  # M3 axle
    for dx in (24, 32):                                 # holes to screw on a micro-servo horn later
        m -= cyl(CAM_T + 2, 1.1, z=-1).translate((dx, 0, 0))
    return m

def pinch_tube():
    return cyl(60, TUBE_OD / 2) - cyl(62, TUBE_ID / 2, z=-1)

def duckbill():                                         # slips over the pinch tube end; tip is solid: slit it
    base = cyl(6, 14 / 2)
    outer = (cyl(0.1, 12 / 2, z=6) + box(10, 1.6, 0.1, (-5, -0.8, 18))).hull()
    inner = (cyl(0.1, 9.6 / 2, z=5.9) + box(7.6, 0.2, 0.1, (-3.8, -0.1, 16.8))).hull()
    m = base + outer
    m -= cyl(7, 9.6 / 2, z=-1)                          # 9.6 mm bore grips the 10 mm tube
    m -= inner
    return m

def save(m, path):
    mesh = m.to_mesh()
    trimesh.Trimesh(np.array(mesh.vert_properties)[:, :3], np.array(mesh.tri_verts)).export(path)

def drop(m):
    b = m.bounding_box(); return m.translate((0, 0, -b[2]))

parts = {
    "duct_outer": duct_outer(), "duct_inner": duct_inner(), "duct_cap": duct_cap(), "wiper_TPU": wiper(),
    "pinch_body": pinch_body(), "pinch_plunger": pinch_plunger(), "pinch_cam": pinch_cam(),
    "pinch_tube_TPU": pinch_tube(), "duckbill_TPU": duckbill(),
}
for k, m in parts.items():
    save(drop(m), f"stl/valve_{k}.stl")
    print(k, "vol cm3 %.1f" % (m.volume() / 1000), "bbox", np.round(np.array(m.bounding_box()), 1))

# print plates (centred on the 235 x 235 bed)
petg = (drop(parts["duct_outer"]).translate((-45, 25, 0)) + drop(parts["duct_inner"]).translate((-45, -25, 0))
        + drop(parts["duct_cap"]).translate((0, -45, 0)) + drop(parts["pinch_body"]).translate((15, 25, 0))
        + drop(parts["pinch_plunger"].rotate((90, 0, 0))).translate((50, -40, 0)) + drop(parts["pinch_cam"]).translate((10, -15, 0)))
tpu = (drop(parts["wiper_TPU"]).translate((-30, 0, 0)) + drop(parts["pinch_tube_TPU"]).translate((5, 0, 0))
       + drop(parts["duckbill_TPU"]).translate((30, 0, 0)))
save(petg, "stl/valve_test_PETG.stl"); save(tpu, "stl/valve_test_TPU.stl")
for n, m in (("PETG", petg), ("TPU", tpu)):
    print("plate", n, np.round(np.array(m.bounding_box()), 1))
