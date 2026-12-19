"""Comet valve + duct test pieces (prototype 2). Builds STLs with manifold3d.
Run from the repo root:  python3 cad/build_valve_test.py
Parts:
  duct_outer, duct_inner, duct_cap  (PETG)  telescoping duct stage with wiper seal
  wiper_TPU                         (TPU)   seal ring between the stages
  pinch_body, pinch_plunger, pinch_cam (PETG) cam-operated pinch valve (hand lever now, servo later)
  pinch_tube_TPU                    (TPU)   squeezable tube through the valve
  duckbill_TPU                      (TPU)   one-way check valve (cut the slit after printing)
  axle_pin                          (PETG)  snap pin: the cam axle clicks in, no bolt
  seg_a, seg_b, seal_air_TPU, seal_water_TPU   joint test: two body segments with the air and water
        channels printed inside them, sealed by TPU rings when the segments snap together
All fits come from cad/fits.py (shrink-compensated, hole allowances, snap rules).
Two print plates are written: valve_test_PETG.stl and valve_test_TPU.stl."""
import numpy as np
from manifold3d import Manifold, set_circular_segments
from fits import HOLE, SLIDE, SNAP_CATCH, SNAP_GAP, snap_strain, export
from partnum import stamp, STAMPED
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
    m -= cyl(1.3, 34 / 2, z=OUT_L - 10.3) - cyl(1.3, 30.8 / 2, z=OUT_L - 10.3)   # snap groove for the cap
    return m.translate((0, 0, 20))

IN_OD, IN_ID, IN_L = 25.8, 21.0, 90.0
def duct_inner():
    m = cyl(IN_L, IN_OD / 2) + cyl(4, 26.3 / 2)          # guide lip at the bottom (stops under the wiper)
    m -= cyl(IN_L + 2, IN_ID / 2, z=-1)
    return m

def duct_cap():   # printed plate-down; 4 flex fingers with an inward bead snap into the tube's groove
    SK = 10.0                                            # skirt length
    m = cyl(2, 36 / 2) + cyl(SK, 36 / 2, z=2)
    m -= cyl(SK + 4, 27 / 2, z=-1)                      # opening the inner tube slides through
    m -= cyl(SK + 1, (32 + SLIDE / 2) / 2, z=2.01)      # skirt over the 32 mm tube
    bead = cyl(1.0, (32 + SLIDE / 2) / 2, 31.2 / 2, z=2 + SK - 1.0)   # lead-in cone at the skirt opening
    m += (cyl(1.0, 36 / 2, z=2 + SK - 1.0) - bead) + (cyl(0.6, 36 / 2, z=2 + SK - 1.6) - cyl(0.6, 31.2 / 2, z=2 + SK - 1.6))
    for a in (0, 45, 90, 135):                          # 4 slits -> 8 fingers
        m -= box(40, 1.0, SK - 1, (-20, -0.5, 2 + 1.01)).rotate((0, 0, a))
    return m

def wiper():
    return cyl(3, 29.8 / 2) - cyl(5, 24.6 / 2, z=-1)    # squeezes the 25.8 mm inner tube by ~0.6 mm

# ---------- pinch valve ----------
TUBE_OD, TUBE_ID = 10.0, 7.0
CH_Z = 8.0                                              # channel centre height
BX, BY, BZ = 40.0, 30.0, 22.0
PIN_D = 5.0
CAM_T, CHEEK_T, AXLE_Z = 8.0, 4.0, 37.5   # cam never dips below the body top (22 + clearance)
def pinch_body():
    m = box(BX, BY, BZ, (-BX / 2, -BY / 2, 0))
    for s in (-1, 1):                                    # cheeks carrying the M3 cam axle
        y0 = s * (CAM_T / 2 + 0.6) + (0 if s > 0 else -CHEEK_T)
        m += box(14, CHEEK_T, AXLE_Z + 7 - BZ, (-7, y0, BZ))
    m -= Manifold.cylinder(BX + 2, (TUBE_OD + HOLE + SLIDE / 2) / 2).rotate((0, 90, 0)).translate((-BX / 2 - 1, 0, CH_Z))
    m -= box(8.2, 8.2, BZ, (-4.1, -4.1, CH_Z))           # plunger bore down to the channel
    m -= Manifold.cylinder(BY + 2, (PIN_D + HOLE) / 2).rotate((90, 0, 0)).translate((0, BY / 2 + 1, AXLE_Z))   # snap-pin holes
    m -= Manifold.cylinder(BX + 2, (3.2 + HOLE) / 2).rotate((0, 90, 0)).translate((-BX / 2 - 1, -10, 4))  # mounting holes
    m -= Manifold.cylinder(BX + 2, (3.2 + HOLE) / 2).rotate((0, 90, 0)).translate((-BX / 2 - 1, 10, 4))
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
    m -= cyl(CAM_T + 2, (PIN_D + HOLE + SLIDE) / 2, z=-1)   # turns freely on the snap pin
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

def axle_pin():   # head + shaft through cheek/cam/cheek + split barbed tip; printed lying down on a flat
    span = 2 * CHEEK_T + CAM_T + 1.2
    d = PIN_D - 0.1
    m = cyl(2, 9 / 2) + cyl(span + 2, d / 2, z=2)
    m += cyl(1.2, 5.7 / 2, z=2 + span) + cyl(1.2, 5.7 / 2, 4.4 / 2, z=2 + span + 1.2)   # barb + lead-in
    m -= box(10, 1.4, 8, (-5, -0.7, 2 + span + 2.4 - 8))   # split so the two prongs squeeze together
    m = m.rotate((0, 90, 0))                                # lie down along x
    return m - box(60, 20, 10, (-30, -10, -10 - (d / 2 - 0.4)))   # 0.4 mm flat to sit on the bed

# --- joint test: channels inside the structure, TPU rings seal between segments ---
SEG, SEG_H = 30.0, 20.0
AIR, WATER = (-6.0, 10.0, 12.0), (8.5, 4.0, 6.0)        # (x, channel dia, ring inner dia)
RING_W, RING_H, GROOVE_D = 1.6, 1.6, 1.2                # ring sticks out 0.4 mm -> squeezed when snapped
def seg_a():   # lower segment: ring grooves in its top face + two snap arms that reach up over seg_b
    m = box(SEG, SEG, SEG_H, (-SEG / 2, -SEG / 2, 0))
    for x, d, rid in (AIR, WATER):
        m -= cyl(SEG_H + 2, (d + HOLE) / 2, z=-1).translate((x, 0, 0))
        m -= (cyl(GROOVE_D + 1, (rid + 2 * RING_W + 0.2) / 2) - cyl(GROOVE_D + 1, rid / 2)).translate((x, 0, SEG_H - GROOVE_D))
    for s_ in (-1, 1):
        x0 = SEG / 2 + 0.6                                                  # 0.6 mm gap so the arm prints free
        arm = box(2.0, 10, 8 + 8.0, (x0, -5, SEG_H - 8))                    # free arm, 16 mm long
        root = box(x0 + 2.0 - (SEG / 2 - 0.2), 10, 4.01, (SEG / 2 - 0.2, -5, SEG_H - 12))   # joins the arm to the block
        lip = Manifold.batch_hull([box(2.0 + SNAP_CATCH + 0.4, 10, 1.2, (x0 - SNAP_CATCH - 0.4, -5, SEG_H + 8)),
                                   box(2.0, 10, 0.01, (x0, -5, SEG_H + 8 + 2.4))])
        a = arm + root + lip
        m += a if s_ > 0 else a.mirror((1, 0, 0))
    return m

def seg_b():   # upper segment: flat sealing face, matching channels, recesses the snap lips drop into
    m = box(SEG, SEG, SEG_H, (-SEG / 2, -SEG / 2, 0))
    for x, d, rid in (AIR, WATER):
        m -= cyl(SEG_H + 2, (d + HOLE) / 2, z=-1).translate((x, 0, 0))
    for s_ in (-1, 1):
        r = box(SNAP_CATCH + 0.4, 10 + SLIDE, 4, (SEG / 2 - SNAP_CATCH - 0.2, -5 - SLIDE / 2, 8))
        m -= r if s_ > 0 else r.mirror((1, 0, 0))
    return m   # printed sealing-face down

def seal_ring(rid):
    return cyl(RING_H, (rid + 2 * RING_W) / 2) - cyl(RING_H + 2, rid / 2, z=-1)

def drop(m):
    b = m.bounding_box(); return m.translate((0, 0, -b[2]))

parts = {
    "duct_outer": duct_outer(), "duct_inner": duct_inner(), "duct_cap": duct_cap(), "wiper_TPU": wiper(),
    "pinch_body": pinch_body(), "pinch_plunger": pinch_plunger(), "pinch_cam": pinch_cam(),
    "pinch_tube_TPU": pinch_tube(), "duckbill_TPU": duckbill(), "axle_pin": axle_pin(),
    "seg_a": seg_a(), "seg_b": seg_b(), "seal_air_TPU": seal_ring(AIR[2]), "seal_water_TPU": seal_ring(WATER[2]),
}
print("snap strain: cap finger %.1f%%, segment arm %.1f%%" % (100 * snap_strain(1.9, 0.5, 9), 100 * snap_strain(2.0, SNAP_CATCH, 16)))
for k, m in parts.items():
    export(stamp("valve/" + k, m), f"stl/valve_{k}.stl", "TPU" if k.endswith("TPU") else "PETG")
    print(k, "vol cm3 %.1f" % (m.volume() / 1000), "bbox", np.round(np.array(m.bounding_box()), 1))

# print plates (centred on the 235 x 235 bed)
petg = (stamp("valve/duct_outer", parts["duct_outer"]).translate((-55, 40, 0)) + stamp("valve/duct_inner", parts["duct_inner"]).translate((-55, 0, 0))
        + stamp("valve/duct_cap", parts["duct_cap"]).translate((-55, -42, 0)) + stamp("valve/pinch_body", parts["pinch_body"]).translate((-5, 45, 0))
        + stamp("valve/pinch_plunger", parts["pinch_plunger"].rotate((90, 0, 0))).translate((40, 50, 0)) + stamp("valve/pinch_cam", parts["pinch_cam"]).translate((-15, 5, 0))
        + stamp("valve/axle_pin", parts["axle_pin"]).translate((45, 28, 0))
        + stamp("valve/seg_a", parts["seg_a"]).translate((0, -45, 0)) + stamp("valve/seg_b", parts["seg_b"]).translate((50, -10, 0)))
# TPU plate v2: v1 printed the parts too close together (0.3 in) and TPU strings fused them, so the
# small parts now sit about 1.2 in or more apart and the tall pinch tube prints on its own plate.
tpu = (stamp("valve/wiper_TPU", parts["wiper_TPU"]).translate((-50, 0, 0)) + stamp("valve/duckbill_TPU", parts["duckbill_TPU"]).translate((50, 0, 0))
       + stamp("valve/seal_air_TPU", parts["seal_air_TPU"]).translate((0, 45, 0)) + stamp("valve/seal_water_TPU", parts["seal_water_TPU"]).translate((0, -45, 0)))
tube_plate = stamp("valve/pinch_tube_TPU", parts["pinch_tube_TPU"])
export(tube_plate, "stl/valve_pinch_tube_TPU_plate.stl", "TPU")
export(petg, "stl/valve_test_PETG.stl", "PETG", center=False); export(tpu, "stl/valve_test_TPU.stl", "TPU", center=False)
for n, m in (("PETG", petg), ("TPU", tpu)):
    print("plate", n, np.round(np.array(m.bounding_box()), 1))

print("stamped:", STAMPED)
