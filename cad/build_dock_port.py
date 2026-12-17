"""COMET dock port test: does COMET's base seal onto the dock and stay dry when he leaves?
Run from the repo root:  PYTHONPATH=cad python3 cad/build_dock_port.py
  port_comet  (PETG)  COMET side: two cone receptacles with duckbill check valves, IN (tip up) and OUT (tip down),
                      hose barbs on top, magnet pockets, copper contact-pad recesses. Printed mating face DOWN.
  port_dock   (PETG)  dock side: two nozzles with TPU face-ring grooves, side hose barbs, magnet pockets,
                      pogo-pin pockets. Printed base down.
  face_ring_TPU (x2)  seals around each dock nozzle
  duckbill: reuse stl/valve_duckbill_TPU.stl (print 2)
Fits from cad/fits.py (docs/fits.md)."""
import numpy as np
from manifold3d import Manifold, set_circular_segments
from fits import HOLE, SLIDE, export
from partnum import stamp, STAMPED
set_circular_segments(96)

def cyl(h, r, r2=None, z=0):
    return Manifold.cylinder(h, r, r if r2 is None else r2).translate((0, 0, z))
def box(x, y, z, at=(0, 0, 0)):
    return Manifold.cube((x, y, z)).translate(at)

PX = 25.0                     # ports at x = -25 (IN) and +25 (OUT)
W, D = 90.0, 44.0             # plate size
NOZ_OD, NOZ_H = 10.8, 4.5     # dock nozzle
CONE_D0, CONE_D1, CONE_H = 18.0, NOZ_OD + SLIDE + HOLE, 5.0
CH_D, SPIG_OD, SPIG_ID = 15.0, 10.0, 7.0      # duckbill chamber + spigot (duckbill bore grips 10 mm)
RING_ID, RING_W, RING_H, GROOVE_D = 20.0, 1.7, 1.6, 1.2
MAG_D, MAG_H = 8.0 + HOLE + 0.1, 3.2          # 8 x 3 mm disc magnets, press fit
MAG_Y, POGO_X = 13.0, 10.0

def barb(h, base_d=8.4, ridge_d=9.4, bore=5.0):   # for 8 mm ID silicone tube
    m = cyl(h, base_d / 2)
    for z in (h - 4, h - 8):
        m += cyl(3, ridge_d / 2, base_d / 2, z=z)
    return m, cyl(h + 2, bore / 2, z=-1)

def port_comet():
    T = 30.0                                       # z = 0 is the mating face (printed on the bed)
    m = box(W, D, T, (-W / 2, -D / 2, 0))
    for x, kind in ((-PX, "IN"), (PX, "OUT")):
        hole = cyl(CONE_H, CONE_D0 / 2, CONE_D1 / 2, z=-0.01) + cyl(3.1, CONE_D1 / 2, z=CONE_H - 0.05)
        hole += cyl(T - 3 - 8, CH_D / 2, z=8)                  # duckbill chamber, z 8..27
        hole += cyl(4, SPIG_ID / 2, z=T - 3.5)                 # exit to the top barb
        m -= hole.translate((x, 0, 0))
        if kind == "OUT":   # duckbill base presses up into a pocket in the ceiling, bill points down
            # (a pocket, not a hanging spigot, so it prints face-down with no supports)
            m += (cyl(T - 3 - 21, CH_D / 2 + 0.5, z=21) - cyl(T - 3 - 21 + 0.01, (14.0 - 0.2 + HOLE) / 2, z=21)).translate((x, 0, 0))
        else:               # spigot stands on the floor, the duckbill pushes over it, bill points up
            m += (cyl(6, SPIG_OD / 2, z=8) - cyl(8, SPIG_ID / 2, z=7)).translate((x, 0, 0))
        b, bore = barb(14)
        m += b.translate((x, 0, T)); m -= bore.translate((x, 0, T - 1))
        # raised letters on the top: a notch marks OUT
        if kind == "OUT":
            m -= box(3, 10, 1.2, (x + 9, -5, T - 1.2))
    for y in (-MAG_Y, MAG_Y):
        m -= cyl(MAG_H, MAG_D / 2, z=-0.01).translate((0, y, 0))
    for x in (-POGO_X, POGO_X):                                # recesses for 10 mm copper contact discs/tape
        m -= cyl(1.0, 10.4 / 2, z=-0.01).translate((x, 0, 0))
        m -= cyl(T, 1.6, z=0).translate((x, 0, 0))             # wire hole
    for x in (-W / 2 + 8, W / 2 - 8):                          # lighten
        m -= box(6, D - 12, T - 6, (x - 3, -D / 2 + 6, 3))
    return m

def port_dock():
    T = 14.0                                       # top face (mating face) at z = 14
    m = box(W, D, T, (-W / 2, -D / 2, 0))
    for x in (-PX, PX):
        noz = cyl(NOZ_H - 1, NOZ_OD / 2, z=T - 0.01) + cyl(1, NOZ_OD / 2, NOZ_OD / 2 - 1, z=T + NOZ_H - 1)
        m += noz.translate((x, 0, 0))
        m -= cyl(NOZ_H + 10, 6.0 / 2, z=5).translate((x, 0, 0))          # vertical bore down to the side channel
        m -= (cyl(GROOVE_D + 1, (RING_ID + 2 * RING_W + 0.2) / 2) - cyl(GROOVE_D + 1, RING_ID / 2)).translate((x, 0, T - GROOVE_D))
        ch = Manifold.cylinder(D / 2 + 1, 6.0 / 2).rotate((90, 0, 0)).translate((x, 0, 5))   # channel to the -y side
        m -= ch
        b, bore = barb(14)
        b = b.rotate((90, 0, 0)).translate((x, -D / 2 + 0.01, 5)); bore = bore.rotate((90, 0, 0)).translate((x, -D / 2 + 1, 5))
        m += b; m -= bore
    for y in (-MAG_Y, MAG_Y):
        m -= cyl(MAG_H + 1, MAG_D / 2, z=T - MAG_H).translate((0, y, 0))
    for x in (-POGO_X, POGO_X):                                # pogo pin pockets (5 mm spring contacts) + wire exit
        m -= cyl(T + 1, (5.0 + HOLE) / 2, z=2).translate((x, 0, 0))
        m -= box(4, D / 2 + 1, 4, (x - 2, -D / 2 - 1, 2))
    return m

def face_ring():
    return cyl(RING_H, (RING_ID + 2 * RING_W) / 2) - cyl(RING_H + 2, RING_ID / 2, z=-1)

def drop(m):
    b = m.bounding_box(); return m.translate((0, 0, -b[2]))

parts = {"port_comet": port_comet(), "port_dock": port_dock(), "face_ring_TPU": face_ring()}
for k, m in parts.items():
    export(stamp("dock/" + k, m), f"stl/dock_{k}.stl", "TPU" if k.endswith("TPU") else "PETG")
    print(k, "vol cm3 %.1f" % (m.volume() / 1000), "bbox", np.round(np.array(m.bounding_box()), 1))

from manifold3d import Manifold as _M
import trimesh
duck = trimesh.load("stl/valve_duckbill_TPU.stl")                # already shrink-compensated
petg = stamp("dock/port_comet", parts["port_comet"]).translate((0, 32, 0)) + stamp("dock/port_dock", parts["port_dock"]).translate((0, -38, 0))
export(petg, "stl/dock_port_test_PETG.stl", "PETG", center=False)
tpu = stamp("dock/face_ring_TPU", parts["face_ring_TPU"]).translate((-20, 0, 0)) + stamp("dock/face_ring_TPU", parts["face_ring_TPU"]).translate((20, 0, 0))
t = export(tpu, "stl/dock_port_test_TPU_rings.stl", "TPU", center=False)
d1 = duck.copy(); d1.apply_translation([-20, 25, 0]); d2 = duck.copy(); d2.apply_translation([20, 25, 0])
trimesh.util.concatenate([t, d1, d2]).export("stl/dock_port_test_TPU.stl")
print("plates written")

print("stamped:", STAMPED)
