"""COMET tests, round 3. Run from the repo root:  PYTHONPATH=cad python3 cad/build_arm_test.py
1) Worm-drive test (PETG): the tower-arm shoulder gear. A printed worm turns a 20-tooth wheel (20:1)
   with a lever arm. Turn it by hand now; the crank flange takes an STS3215 horn later.
   Checks mesh, backlash, and that the worm self-locks (a weight on the lever can't turn it back).
   Parts: arm_base (snap-in bearing blocks + gusseted axle walls), arm_worm in two halves (glued, pinned),
   arm_wheel (with lever, hub on one side), arm_spacer, arm_pin. v2: everything prints flat, no supports.
2) Wheel pad cap (TPU): snaps over the outer face of the test wheel for pad mode (sand, mud).
Fits from cad/fits.py (docs/fits.md). The CAD works in millimeters; the docs give inches."""
import math, numpy as np
from manifold3d import Manifold, CrossSection, set_circular_segments
from fits import HOLE, SLIDE, export
from partnum import stamp, STAMPED
set_circular_segments(96)

def cyl(h, r, r2=None, z=0):
    return Manifold.cylinder(h, r, r if r2 is None else r2).translate((0, 0, z))
def box(x, y, z, at=(0, 0, 0)):
    return Manifold.cube((x, y, z)).translate(at)

M_ = 1.5                       # module
LEAD = math.pi * M_            # single-start worm: lead = axial pitch
WP, WO, WR = 12.0, 15.0, 8.25  # worm pitch / outer / root diameter
ZT = 20                        # wheel teeth -> 20:1
GP = M_ * ZT                   # wheel pitch diameter 30
GO, GR = GP + 2 * M_, GP - 2.5 * M_
CD = (WP + GP) / 2 + 0.4       # center distance with backlash for printed teeth (mesh checked: no interference through a full turn)
PA = math.radians(20)
THREAD_L = 30.0
H = 25.0                       # worm axis height above the base top
BASE_T = 5.0
JOURNAL = 8.0

def worm():
    pts = []
    s_tip, s_root = (LEAD / 4) - M_ * math.tan(PA), (LEAD / 4) + 1.25 * M_ * math.tan(PA)
    for i in range(240):
        ph = 2 * math.pi * i / 240
        s = (ph / (2 * math.pi)) * LEAD
        d = abs(((s + LEAD / 2) % LEAD) - LEAD / 2)
        if d <= s_tip: r = WO / 2
        elif d >= s_root: r = WR / 2
        else: r = WO / 2 - (d - s_tip) / (s_root - s_tip) * (WO / 2 - WR / 2)
        pts.append((r * math.cos(ph), r * math.sin(ph)))
    thread = Manifold.extrude(CrossSection([pts]), THREAD_L, n_divisions=240, twist_degrees=360 * THREAD_L / LEAD)
    thread = thread.translate((0, 0, -THREAD_L / 2))
    j = JOURNAL
    m = thread + cyl(THREAD_L / 2 + 14, j / 2, z=-(THREAD_L / 2 + 14)) + cyl(THREAD_L / 2 + 13, j / 2, z=0)
    flange_z = THREAD_L / 2 + 13
    fl = cyl(4, 15) + cyl(10, 4, z=4)                                   # crank flange + knob post
    for a in range(0, 360, 90):                                         # M3 slots for an STS3215 horn
        r_ = math.radians(a)
        fl -= Manifold.batch_hull([cyl(6, (3.2 + HOLE) / 2, z=-1).translate((5.5 * math.cos(r_), 5.5 * math.sin(r_), 0)),
                                   cyl(6, (3.2 + HOLE) / 2, z=-1).translate((10 * math.cos(r_), 10 * math.sin(r_), 0))])
    fl += cyl(4, 4)                                                     # keep the center solid
    m += fl.translate((0, 0, flange_z))
    return m.rotate((0, 90, 0))                                         # axis along x, thread centered at 0

PIN_X = (-(THREAD_L / 2 + 7), 0.0, THREAD_L / 2 + 6.5)                  # alignment pins: journal, thread core, journal
PIN_HOLE = 1.75 + HOLE + 0.25   # 2.2 mm: v2's 1.95 mm holes printed too tight for filament and had to be drilled out
def worm_halves():
    """The worm split along its axis into two halves that print flat-face down with no supports
    (the first test printed the whole worm on its side and the threads underneath had nothing to sit on).
    Glue the halves with CA, lined up by three 1.75 mm filament pins, each 0.43 in (11 mm) long."""
    w = worm()
    for x in PIN_X:
        w -= Manifold.cylinder(12, PIN_HOLE / 2).translate((x, 0, -6))
    top = w.trim_by_plane((0, 0, 1), 0)                                 # z >= 0, cut face at z = 0
    bot = w.trim_by_plane((0, 0, -1), 0).rotate((180, 0, 0))            # flipped so its cut face is down too
    return top, bot

def wheel():
    pts = []
    rp, rt, rr = GP / 2, GO / 2, GR / 2
    half_p = (math.pi * M_ / 2) / 2 - 0.2      # teeth thinned 0.016 in for printing
    for i in range(ZT):
        th = 2 * math.pi * i / ZT
        a_tip = max((half_p - (rt - rp) * math.tan(PA)) / rt, 0.01)
        a_root = min((half_p + (rp - rr) * math.tan(PA)) / rr, math.pi / ZT * 0.95)
        for r, a in ((rr, -a_root), (rt, -a_tip), (rt, a_tip), (rr, a_root)):
            pts.append((r * math.cos(th + a), r * math.sin(th + a)))
        mid = th + math.pi / ZT
        pts.append((rr * math.cos(mid), rr * math.sin(mid)))
    t = 6.0
    helix = math.degrees(t * math.tan(math.atan(LEAD / (math.pi * WP))) / rp)
    g = Manifold.extrude(CrossSection([pts]), t, n_divisions=8, twist_degrees=helix)
    g += cyl(17.2 - 5.6, 6)                # hub on one side only, so the teeth and lever print flat on the bed
    lever = Manifold.batch_hull([cyl(6, 9), cyl(6, 6).translate((120, 0, 0))])
    g += lever
    for x in (40, 80, 120):
        g -= cyl(10, (5 + HOLE) / 2, z=-1).translate((x, 0, 0))         # weight holes
    g -= cyl(30, (5.0 + HOLE + SLIDE) / 2, z=-10)                       # spins on the 5 mm pin
    return g

def spacer():   # loose ring on the pin: with the one-sided hub it centers the wheel between the walls
    return cyl(5.6, 6) - cyl(8, (5.0 + HOLE + SLIDE) / 2, z=-1)

GAP = 18.0                     # between the axle walls (worm passes between them)
def base():
    L, W = 150.0, 60.0
    m = box(L, W, BASE_T, (-L / 2, -W / 2, 0))
    zc = BASE_T + H
    for x in (-21, 21):                                                 # snap-in bearing blocks
        blk = box(8, 22, zc + 7, (x - 4, -11, 0))
        blk -= Manifold.cylinder(10, (JOURNAL + HOLE + SLIDE) / 2).rotate((0, 90, 0)).translate((x - 5, 0, zc))
        blk -= box(10, JOURNAL - 0.8, 10, (x - 5, -(JOURNAL - 0.8) / 2, zc + 1.5))   # narrow entry: journal snaps down
        blk -= box(10, 1.2, 12, (x - 5, -JOURNAL / 2 - 3.2, zc - 4))                # relief slots so the jaws flex
        blk -= box(10, 1.2, 12, (x - 5, JOURNAL / 2 + 2.0, zc - 4))
        m += blk
    wz = zc + CD
    WT = 6.0                                                            # wall thickness (was 4: too thin for 2.4 in tall)
    for y, out in ((-GAP / 2 - WT, -1), (GAP / 2, 1)):                  # axle walls for the wheel
        wall = box(24, WT, wz + 9, (-12, y, 0))
        for gx in (-12, 9):                                             # outside gussets, so the walls can't snap off
            yo = y + WT if out > 0 else y
            wall += Manifold.batch_hull([box(3, 0.1, wz * 0.75, (gx, yo - 0.05, 0)), box(3, 12, 0.1, (gx, yo if out > 0 else yo - 12, 0))])
        wall -= Manifold.cylinder(WT + 4, (5.0 + HOLE) / 2).rotate((90, 0, 0)).translate((0, y + WT + 2, wz))
        m += wall
    for x in (-L / 2 + 8, L / 2 - 8):
        for y in (-W / 2 + 8, W / 2 - 8):
            m -= cyl(BASE_T + 2, (4 + HOLE) / 2, z=-1).translate((x, y, 0))   # clamp/screw holes
    return m

def pin():
    span = 6 + GAP + 6 + 1.2
    d = 5.0 - 0.1
    m = cyl(2, 9 / 2) + cyl(span + 2, d / 2, z=2)
    m += cyl(1.2, 5.8 / 2, z=2 + span) + cyl(1.2, 5.8 / 2, 4.4 / 2, z=2 + span + 1.2)
    m -= box(10, 1.4, 8, (-5, -0.7, 2 + span + 2.4 - 8))
    m = m.rotate((0, 90, 0))
    return m - box(80, 20, 10, (-40, -10, -10 - (d / 2 - 0.4)))

def pad_cap():   # TPU: stretches over the 3 mm rim band on the wheel's outer face
    m = cyl(2.0, 58 / 2)
    m += cyl(3.5, 61.6 / 2, z=0) - cyl(4, 59.6 / 2, z=-0.01)            # skirt (59.6 ID on the 60 mm rim)
    m += cyl(0.8, 61.6 / 2, z=3.5) - cyl(1, 58.8 / 2, z=3.49)           # inward bead holds it on
    for a in range(0, 360, 30):                                         # shallow cleats on the face
        m -= box(22, 1.4, 0.9, (6, -0.7, -0.01)).rotate((0, 0, a))
    return m

def drop(m):
    b = m.bounding_box(); return m.translate((0, 0, -b[2]))

wt, wb = worm_halves()
parts = {"arm_base": base(), "arm_worm_top": wt, "arm_worm_bottom": wb, "arm_wheel": wheel(), "arm_spacer": spacer(),
         "arm_pin": pin(), "pad_cap_TPU": pad_cap()}
for k, m in parts.items():
    export(stamp(("leg/" if k.endswith("TPU") else "arm/") + k, m), f"stl/test3_{k}.stl", "TPU" if k.endswith("TPU") else "PETG")
    b = np.array(m.bounding_box()); print(k, "vol cm3 %.1f" % (m.volume() / 1000), "size", np.round(b[3:] - b[:3], 1))
petg = (stamp("arm/arm_base", parts["arm_base"]).translate((0, 45, 0)) + stamp("arm/arm_wheel", parts["arm_wheel"]).translate((-62, -28, 0))
        + stamp("arm/arm_worm_top", parts["arm_worm_top"]).translate((-20, -60, 0)) + stamp("arm/arm_worm_bottom", parts["arm_worm_bottom"]).translate((-20, -100, 0))   # 40 mm apart: the 1.2 in flanges no longer touch
        + stamp("arm/arm_pin", parts["arm_pin"]).translate((62, -60, 0)) + stamp("arm/arm_spacer", parts["arm_spacer"]).translate((62, -85, 0)))
_b = petg.bounding_box(); petg = petg.translate((-(_b[0] + _b[3]) / 2, -(_b[1] + _b[4]) / 2, 0))   # center the plate on the bed
export(petg, "stl/test3_arm_PETG.stl", "PETG", center=False)
export(stamp("leg/pad_cap_TPU", parts["pad_cap_TPU"]), "stl/test3_pad_cap_TPU.stl", "TPU")
print("stamped:", STAMPED)
print("plate", np.round(np.array(petg.bounding_box()), 1))
quick = parts["arm_worm_top"].translate((0, 20, 0)) + parts["arm_worm_bottom"].translate((0, -20, 0))   # just the worm halves, unstamped, for a fast reprint
export(quick, "stl/test3_arm_worm_halves_quick.stl", "PETG")
