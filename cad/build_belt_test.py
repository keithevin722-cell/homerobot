"""Belt test joint (PETG). Run from the repo root:  PYTHONPATH=cad python3 cad/build_belt_test.py
The belt version of the capstan test joint, so the two drives can be compared with the same 13 lb test:
  - 5:1 with a Gates PowerGrip GT 3 mm pitch belt, 15 mm wide, 360 mm loop (360-3MGT-15)
  - 16-tooth cog on the input shaft (printed for a first test, or a store-bought aluminum one), 80-tooth printed pulley on the joint
  - keeper plate: a curved guard a hair off the belt's back round the small cog, so the belt can't jump a tooth
  - tensioner: the input bearings sit in the same sliding carriers as the capstan test; two M3 screws pull them back
  - same nitinol brake, 6 in lever, crank, carriers, slider, axle caps and brake tower as the capstan test (reprint none of them)
Assembly axes as in build_capstan_test.py: output axle at x=0, input at x=-CD, y along the axles, z up. Millimeters inside the CAD."""
import math, itertools, numpy as np
from manifold3d import Manifold, CrossSection, set_circular_segments
import build_capstan_test as cap
from build_capstan_test import box, zcyl, ycyl, xcyl, dbore, ZA, CHK_IN, CHK_T, B608, W608, DISC_R, PIN_R, ENG, WIN_A, BOLT_A
from fits import HOLE, SLIDE, PRESS, export
from partnum import stamp, STAMPED
set_circular_segments(96)

PITCH = 3.0
N_IN, N_OUT = 16, 80
PLD = 0.381                                  # GT 3 mm: pitch line sits 0.381 mm outside the pulley's tip
def r_pitch(n): return n * PITCH / (2 * math.pi)
R_IN_P, R_OUT_P = r_pitch(N_IN), r_pitch(N_OUT)          # 7.64, 38.20
BELT_LEN = 360.0
def belt_len(c): return 2 * c + math.pi * (R_OUT_P + R_IN_P) + (R_OUT_P - R_IN_P) ** 2 / c
CD = 100.0
while belt_len(CD) < BELT_LEN: CD += 0.01                # 103.5: carriers give +-5 mm round it to fit and tension the belt
CD = round(CD, 1)
XI = -CD
cap.XI = XI                                              # reuse the capstan parts at the new spacing
BACK = 1.3                                               # belt back surface, outside the pitch line
Y0, Y1 = -12.5, 2.5                                      # 15 mm belt zone (same rope plane centre as the capstan, y=-5)

def gt_pulley(n, y0, y1, x=0, z=0):
    """GT 3 mm pulley teeth: tip circle with n rounded grooves (close to the GT profile; print and check the belt meshes)."""
    rt = r_pitch(n) - PLD
    m = ycyl(rt, y0, y1, x, z)
    for i in range(n):
        a = 2 * math.pi * i / n
        m -= ycyl(0.85, y0 - 1, y1 + 1, x + (rt - 0.25) * math.cos(a), z + (rt - 0.25) * math.sin(a))
    return m

# ---------------- output pulley, 80 teeth (bolts the capstan lever on, same 608ZZ hub) ----------------
def out_pulley():
    rt = R_OUT_P - PLD
    m = ycyl(rt + 2.2, -16, -14.5) + ycyl(rt, -14.5, -13.0) + gt_pulley(N_OUT, -13.0, Y1 + 0.5)        # bed flange, teeth
    m += ycyl(rt, Y1 + 0.5, Y1 + 2.0, r2=rt + 2.0) + ycyl(rt + 2.0, Y1 + 2.0, Y1 + 3.0)                  # top flange, 45 deg underneath so it prints
    m += ycyl(15, -16, 16)
    m -= ycyl((B608 + HOLE + PRESS) / 2, -17, -16 + W608) + ycyl((B608 + HOLE + PRESS) / 2, 16 - W608, 17)
    m -= ycyl(5.5, -17, 17)
    for a in BOLT_A:                                                  # same 3-bolt pattern as the capstan drum, so the lever fits
        r = math.radians(a)
        m -= ycyl((2.5 + HOLE) / 2, -8, Y1 + 4, 26 * math.cos(r), 26 * math.sin(r))
    for a in (30, 150, 270):                                          # lightening windows between the bolts
        r = math.radians(a)
        m -= ycyl(5.0, -17, Y1 + 4, 27 * math.cos(r), 27 * math.sin(r))
    return m.translate((0, 0, ZA))
TOP = Y1 + 3.0                                                        # the lever sits on this face

# ---------------- printed 16-tooth cog + lock disc (one part, for a first test) ----------------
def in_cog():
    rt = R_IN_P - PLD
    m = ycyl(9.3, -14.8, -13.0, XI, ZA, rt)                                          # flange, 45 deg chamfer so it prints (clears the keeper plate)
    m += gt_pulley(N_IN, -13.0, 3.0, XI, ZA)
    m += ycyl(9.3, 3.0, 4.0, XI, ZA) + ycyl(12.0, 4.0, 6.5, XI, ZA)                # flange + neck
    m += lock_disc_only()
    m -= dbore(-20, 20, XI, ZA)
    m -= zcyl((2.5 + HOLE) / 2, ZA, ZA + 13, XI, 5.25)                              # M3 grub onto the shaft flat
    return m

def lock_disc_only():
    m = ycyl(DISC_R, 6.5, 16.5, XI, ZA)
    for i in range(16):
        a = 2 * math.pi * i / 16
        s = Manifold.cube((5, ENG + 2, 3.4)).translate((-2.5, 0, -1.7)).translate((PIN_R, 16.5 - ENG - 1, 0))
        m -= s.rotate((0, -math.degrees(a), 0)).translate((XI, 0, ZA))
    for i in range(6):
        a = 2 * math.pi * (i + 0.5) / 6
        m -= ycyl(5.5, 6, 12, XI + 20 * math.cos(a), ZA + 20 * math.sin(a))
    return m

def lock_collar():
    """For a store-bought aluminum 16T cog: the lock disc on its own, with a spacer that sets the cog's place on the shaft."""
    m = lock_disc_only() + ycyl(12.0, 4.0, 6.5, XI, ZA)
    m -= dbore(-20, 20, XI, ZA)
    m -= zcyl((2.5 + HOLE) / 2, ZA, ZA + 13, XI, 5.25)
    return m

# ---------------- keeper plate (screws to carrier A, so it slides with the cog) ----------------
KEEP_IN = 9.8                                                         # 0.02 in off the cog flanges, about 0.04 in off the belt's back
def keeper():
    yA = -CHK_IN                                                       # carrier A's inner face
    plate = box(XI - 14.5, XI + 14.5, yA, yA + 1.5, ZA - 13.5, ZA + 13.5)
    plate -= ycyl(5.5, yA - 1, yA + 3, XI, ZA)
    for dx, dz in ((-12, -11), (-12, 11), (12, -11), (12, 11)):
        plate -= ycyl((3.2 + HOLE) / 2, yA - 1, yA + 3, XI + dx, ZA + dz)
    # arc band round the far side of the small cog (the belt wraps 146 deg there), from the plate up to the near flange
    band = ycyl(KEEP_IN + 2.5, yA + 1.5 - 0.01, 3.0 + 1.0, XI, ZA) - ycyl(KEEP_IN, yA, 6, XI, ZA)
    wedge = Manifold.batch_hull([ycyl(0.01, -30, 30, 0, 0)] + [ycyl(0.01, -30, 30, 30 * math.cos(math.radians(t)), 30 * math.sin(math.radians(t))) for t in range(100, 261, 20)])
    band = band ^ wedge.translate((XI, 0, ZA))
    # the band stops short of the cog's near-side flange zone: keep it inside the teeth zone so the flanges never touch it
    band = band - box(XI - 20, XI + 20, yA + 1.5, -12.6, ZA - 20, ZA + 20)
    arm = Manifold.batch_hull([box(XI - 12.5, XI - 9.5, yA, yA + 1.5, ZA - 3, ZA + 3), box(XI - KEEP_IN - 2.5, XI - KEEP_IN, -12.7, -12.6, ZA - 3, ZA + 3)])
    return plate + band + arm

# ---------------- frame and the reused parts at the new spacing ----------------
frame = cap.frame()
parts = {"frame": frame, "out_pulley": out_pulley(), "lever": cap.lever().translate((0, TOP - 3, 0)),
         "in_cog": in_cog(), "carrier_a": cap.carrier(-1), "carrier_b": cap.carrier(1), "crank": cap.crank(),
         "brake_bar": cap.brake_bar(), "slider": cap.slider(), "keeper": keeper()}

def belt_envelope():
    """The belt as a solid: hull of the two back circles across the belt width (for clearance checks)."""
    return Manifold.batch_hull([ycyl(R_IN_P + BACK, Y0, Y1, XI, ZA), ycyl(R_OUT_P + BACK, Y0, Y1, 0, ZA)]) - \
           Manifold.batch_hull([ycyl(R_IN_P - 1.2, Y0 - 1, Y1 + 1, XI, ZA), ycyl(R_OUT_P - 1.2, Y0 - 1, Y1 + 1, 0, ZA)])

def vol(m): return m.volume() if not m.is_empty() else 0.0
if __name__ == "__main__":
    print("belt: %d mm loop, cogs %dT/%dT, pitch radii %.2f / %.2f mm, centre distance %.1f mm (%.2f in), ratio %.1f"
          % (BELT_LEN, N_IN, N_OUT, R_IN_P, R_OUT_P, CD, CD / 25.4, N_OUT / N_IN))
    wrap = 180 - 2 * math.degrees(math.asin((R_OUT_P - R_IN_P) / CD))
    print("wrap on the small cog %.0f deg; teeth in mesh %.1f" % (wrap, N_IN * wrap / 360))
    bad = []
    for (a, ma), (b, mb) in itertools.combinations(parts.items(), 2):
        v = vol(ma ^ mb)
        if v > 1.0: bad.append((a, b, round(v, 1)))
    print("assembly overlaps (mm3):", bad or "none")
    belt = belt_envelope()
    for k, m in parts.items():
        v = vol(belt ^ m)
        if v > 0.5 and k not in ("out_pulley", "in_cog"): print("  belt touches", k, round(v, 1))
    turn = lambda m, deg: m.translate((0, 0, -ZA)).rotate((0, -deg, 0)).translate((0, 0, ZA))
    for deg in range(-45, 46, 5):
        od = turn(parts["out_pulley"] + parts["lever"], deg)
        for k in ("frame", "in_cog", "carrier_a", "carrier_b", "brake_bar", "keeper"):
            v = vol(od ^ parts[k])
            if v > 1.0: print("  swing", deg, "touches", k, round(v, 1))
    kg = parts["keeper"]; cg = parts["in_cog"]
    for deg in range(0, 360, 15):    # the cog spins inside the keeper
        v = vol(kg ^ cg.translate((-XI, 0, -ZA)).rotate((0, deg, 0)).translate((XI, 0, ZA)))
        if v > 0.5: print("  cog at", deg, "touches keeper", round(v, 1))
    P = {"frame": parts["frame"],
         "out_pulley": parts["out_pulley"].rotate((90, 0, 0)),
         "in_cog": parts["in_cog"].rotate((-90, 0, 0)),
         "lock_collar": lock_collar().rotate((-90, 0, 0)),
         "keeper": parts["keeper"].rotate((90, 0, 0))}
    for k, m in P.items():
        b = m.bounding_box(); m = m.translate((0, 0, -b[2])); P[k] = m
        print(k, "vol cm3 %.1f" % (vol(m) / 1000), "size mm", np.round(np.array(m.bounding_box()[3:]) - np.array(m.bounding_box()[:3]), 1))
        export(stamp("belt/" + k, m), f"stl/belt_{k}.stl", "PETG")
    print("stamped:", {k: v for k, v in STAMPED.items() if k.startswith("belt")})
