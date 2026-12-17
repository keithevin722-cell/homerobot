"""COMET test wheel-leg (prototype 1, v2: snap-fit + shrink-compensated). Builds STLs with manifold3d.
Run from the repo root:  python3 cad/build_stl.py stl
Fits come from cad/fits.py (docs/fits.md):
  - both STS3215 servos SNAP into their cradles (flex hooks over the servo ears; ear screws optional)
  - the wheel motor SNAPS into the tibia (roof tongue clicks behind the motor)
  - the wheel PRESSES onto the D-shaft; the TPU tire STRETCHES onto the wheel
  - servo horns still use their M3 screws: they carry the joint torque
"""
from partnum import stamp, STAMPED
import sys, numpy as np
from manifold3d import Manifold, set_circular_segments
from fits import HOLE, SLIDE, PRESS, SNAP_CATCH, SNAP_GAP, snap_strain, export
set_circular_segments(64)
out = sys.argv[1] if len(sys.argv) > 1 else "stl"

servo_l, servo_w, servo_h, tab = 45.2, 24.7, 35.0, 7    # STS3215 body + ear length each side
c = SLIDE / 2 + 0.1                                     # 0.3 mm per side around the servo body
ear_t = 3.0                                             # ear recess depth at the top of the cradle
slot_w, slot_r0, slot_r1, boss_d = 3.2 + HOLE, 5.5, 10.0, 8.0 + HOLE   # M3 horn slots
femur_len, tibia_len, bar_w, bar_t, wall = 120, 130, 30, 6, 3
n20_w, n20_h, n20_len = 12.0 + 0.2, 10.0 + 0.2, 25       # Pololu micro metal gearmotor + slide gap
shaft = 3.0 + HOLE + PRESS                              # 3 mm D-shaft press fit
wd, ww, tt = 60, 20, 4
ARM_L, ARM_W = 16, 10                                   # servo snap arm length / width

C = lambda s, t=(0, 0, 0): Manifold.cube(s).translate(t)
Y = lambda d, h, t=(0, 0, 0): Manifold.cylinder(h, d / 2).translate(t)

def horn(h):
    m = Y(boss_d, h)
    for a in range(0, 360, 90):
        r = np.radians(a)
        m += Manifold.batch_hull([Y(slot_w, h, (slot_r0 * np.cos(r), slot_r0 * np.sin(r), 0)),
                                  Y(slot_w, h, (slot_r1 * np.cos(r), slot_r1 * np.sin(r), 0))])
    return m

def cradle(floor):
    """Servo cradle: servo drops in from the top, its ears land in the top recess and two
    flex arms (one at each end) snap over the ears."""
    L2 = servo_l / 2 + tab                       # x of the ear tips
    H = floor + servo_h - ear_t                  # top of cradle = top of the ears
    m = C((2 * (L2 + wall), servo_w + 2 * wall, H), (-L2 - wall, -servo_w / 2 - wall, 0))
    pocket = (C((servo_l + 2 * c, servo_w + 2 * c, servo_h), (-servo_l / 2 - c, -servo_w / 2 - c, floor))
              + C((2 * L2 + 2 * c, servo_w + 2 * c, ear_t + 1), (-L2 - c, -servo_w / 2 - c, H - ear_t))
              + C((8, 8, 10), (servo_l / 2 - 2, -4, floor)))           # cable exit
    m -= pocket
    x_in, x_out = L2 + c, L2 + wall                # +x end wall (the -x end is mirrored)
    cut = C((x_out - x_in + SNAP_GAP + 1, SNAP_GAP, ARM_L + 1), (x_in - SNAP_GAP, ARM_W / 2, H - ARM_L))
    cut += cut.mirror((0, 1, 0))                                                    # side slots
    cut += C((SNAP_GAP, ARM_W + 2 * SNAP_GAP, ARM_L + 1), (x_in - SNAP_GAP, -ARM_W / 2 - SNAP_GAP, H - ARM_L))  # relief behind
    hook = Manifold.batch_hull([C((x_out - x_in + SNAP_CATCH, ARM_W, 1.2), (x_in - SNAP_CATCH, -ARM_W / 2, H)),
                                C((x_out - x_in, ARM_W, 0.01), (x_in, -ARM_W / 2, H + 2.6))])  # lip + lead-in chamfer
    m -= cut + cut.mirror((1, 0, 0))
    m += hook + hook.mirror((1, 0, 0))
    for x in (-1, 1):                             # optional ear screws (M3 self-tapping) as a backup
        for y in (-1, 1):
            m -= Y(2.5 + HOLE, 100, (x * (servo_l / 2 + tab / 2), y * (servo_w / 2 - 4), 0))
    for y in (-1, 1):                             # weight-saving windows in the long walls
        m -= C((24, wall + 2, 12), (-12, y * (servo_w / 2 + wall / 2) - (wall + 2) / 2, floor + 6))
    return m

def bar(L): return Manifold.batch_hull([Y(bar_w, bar_t), Y(bar_w, bar_t, (L, 0, 0))])
def slot(a, b, d=14): return Manifold.batch_hull([Y(d, bar_t + 2, (a, 0, -1)), Y(d, bar_t + 2, (b, 0, -1))])

def hip():
    m = cradle(wall)
    for x in (-15, 15): m -= Y(3.2 + HOLE, wall + 2, (x, 0, -1))      # M3 mounting holes
    return m

def femur():
    m = bar(femur_len) + cradle(bar_t).translate((femur_len, 0, 0))
    m -= horn(bar_t + 2).translate((0, 0, -1))
    return m - slot(28, femur_len - servo_l / 2 - tab - wall - 6)

def tibia():
    xb = tibia_len - n20_len / 2                 # motor back face
    xs = xb + n20_len + 0.3                      # front stop inner face
    x0, x1 = xb - 3, xs + 1.2
    roof = wall + n20_h
    hgt = n20_h + 2 * wall
    m = bar(tibia_len) + C((x1 - x0, n20_w + 2 * wall, hgt), (x0, -(n20_w / 2 + wall), 0))
    m -= horn(bar_t + 2).translate((0, 0, -1))
    m -= C((xs - x0 + 1, n20_w, n20_h), (x0 - 1, -n20_w / 2, wall))   # motor channel, open at the back
    m -= Manifold.cylinder(3, 3.6).rotate((0, 90, 0)).translate((xs - 1, 0, wall + n20_h / 2))  # shaft/bushing hole
    # snap tongue in the roof: free on three sides, thinned to 2 mm, hook drops behind the motor
    tw, tl = 6, 14
    for y in (-tw / 2 - SNAP_GAP, tw / 2):
        m -= C((tl + 1, SNAP_GAP, wall + 1), (x0 - 1, y, roof))
    m -= C((tl, tw, 1.01), (x0 - 0.01, -tw / 2, hgt - 1))
    # hook under the tongue tip: vertical face at the motor's back face, ramp facing the open back end
    hook = Manifold.batch_hull([C((3, tw, 0.5), (x0, -tw / 2, roof - 0.01)),
                                C((0.6, tw, 0.01), (xb - 0.6, -tw / 2, roof - SNAP_CATCH))])
    m += hook
    return m - slot(24, x0 - 8)

def wheel():
    m = Y(wd, ww)
    d = Y(shaft, ww + 2, (0, 0, -1)) - C((shaft, 2 * shaft, ww + 4), (shaft / 2 - 0.5, -shaft, -2))
    m -= d
    m -= Manifold.cylinder(wd, 1.25).rotate((0, 90, 0)).translate((0, 0, ww / 2))   # optional grub screw
    m -= (Y(wd + 1, ww - 6) - Y(wd - 3, ww - 6)).translate((0, 0, 3))                # tire seat (57 mm)
    web = Y(48, ww + 2, (0, 0, -1)) - Y(14, ww + 4, (0, 0, -2))
    for a in range(0, 360, 72):
        web -= C((26, 6, ww + 6), (0, -3, -3)).rotate((0, 0, a))
    return m - web

def tire():
    m = Y(wd + 2 * tt, ww - 6) - Y(wd - 4, ww, (0, 0, -1))   # 56 mm ID on a 57 mm seat: stretch fit
    for a in range(0, 360, 15):
        m -= C((3, 2, ww), (wd / 2 + tt - 1, -1, -1)).rotate((0, 0, a))
    return m

print("servo snap arm strain %.1f%%" % (100 * snap_strain(wall - c, SNAP_CATCH, ARM_L)),
      "| motor tongue strain %.1f%%" % (100 * snap_strain(2.0, SNAP_CATCH, 14)))
for name, f, mat in [("hip_bracket", hip, "PETG"), ("femur", femur, "PETG"), ("tibia", tibia, "PETG"),
                     ("wheel", wheel, "PETG"), ("tire_TPU", tire, "TPU")]:
    t = export(stamp("leg/" + name, f()), f"{out}/comet_{name}.stl", mat)
    print(name, t.is_watertight, np.round(t.extents, 1), round(t.volume / 1000, 1), "cm3")

print("stamped:", STAMPED)
