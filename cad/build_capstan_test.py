"""Capstan test joint (PETG). Run from the repo root:  PYTHONPATH=cad python3 cad/build_capstan_test.py
One knee-size 5:1 capstan with its nitinol brake, on a bench frame, with a 6 in lever.
It proves the drive the hips, knees and tower arm joints will use (docs/strength.md):
  - a 20 mm input drum on an 8 mm D-shaft in two 608ZZ bearings (the servo never carries the rope pull)
  - a 4.23 in output drum on two 608ZZ bearings, with a 6 in lever bolted on
  - 1.5 mm Dyneema rope: 4 wraps on the input drum, pinned through its cross-hole, both ends knotted in the output drum
  - the input bearings sit in sliding carriers: two M3 screws pull them back to tension the rope
  - brake: a spring pushes a 3 mm steel pin into one of 16 slots in the lock disc; two 7 in nitinol wires pull it out
Turn it by hand with the crank first; the crank face takes an STS3215 horn later.
Assembly axes: x along the frame (output axle at x=0, input at x=-75), y along the axles, z up.
Fits from cad/fits.py (docs/fits.md). The CAD works in millimeters; the docs give inches."""
import math, itertools, numpy as np
from manifold3d import Manifold, CrossSection, set_circular_segments
from fits import HOLE, SLIDE, PRESS, export
from partnum import stamp, STAMPED
set_circular_segments(96)

ROPE = 1.5
R_IN = (20 + ROPE) / 2          # 10.75 rope centre radius on the input drum
RATIO = 5
R_OUT = R_IN * RATIO            # 53.75
CORE_OUT = R_OUT - ROPE / 2     # 53.0
FL_OUT = 56.0
CD = 75.0                       # centre distance (carriers slide +-5 mm to tension the rope)
ZA = 75.0                       # axle height
XI = -CD                        # input axle x
CHK_IN, CHK_T = 17.0, 12.0      # cheek inner face |y| and thickness
B608, W608 = 22.0, 7.0
B688, W688 = 16.0, 5.0
PIN_R = 30.0                    # brake pin radius on the lock disc
PIN_Z = ZA - PIN_R
ENG = 4.5                       # pin engagement into the disc
DISC_R = 36.0
WEB = 5.0                       # cheek web the pin passes through
SL = 10.0                       # slider section
SL_L = 12.0
WIRE_LEN = 178.0                # 7 in nitinol wires

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def zcyl(r, z0, z1, x=0, y=0, r2=None):
    return Manifold.cylinder(z1 - z0, r, r if r2 is None else r2).translate((x, y, z0))
def ycyl(r, y0, y1, x=0, z=0, r2=None):
    """Cylinder along +y from y0 to y1 (r at y0, r2 at y1)."""
    return Manifold.cylinder(y1 - y0, r, r if r2 is None else r2).rotate((-90, 0, 0)).translate((x, y0, z))
def xcyl(r, x0, x1, y=0, z=0):
    return Manifold.cylinder(x1 - x0, r).rotate((0, 90, 0)).translate((x0, y, z))
def ytear(d, y0, y1, x, z):
    """Horizontal hole along y with a 45 degree point on top, so it prints in a vertical wall without support."""
    r = d / 2
    pts = [(r * math.cos(t), r * math.sin(t)) for t in np.linspace(math.pi * 0.75, math.pi * 2.25, 40)] + [(0, r * math.sqrt(2))]
    return Manifold.extrude(CrossSection([[(x_, -y_) for x_, y_ in pts][::-1]]), y1 - y0).rotate((-90, 0, 0)).translate((x, y0, z))
def xtear(d, x0, x1, y, z):
    r = d / 2
    pts = [(r * math.cos(t), r * math.sin(t)) for t in np.linspace(math.pi * 0.75, math.pi * 2.25, 40)] + [(0, r * math.sqrt(2))]
    return Manifold.extrude(CrossSection([[(-y_, x_) for x_, y_ in pts]]), x1 - x0).rotate((0, 90, 0)).translate((x0, y, z))

def dbore(y0, y1, x=0, z=0):
    """8 mm D-shaft bore along y: slip fit, flat 3.9 mm from the centre (a 0.02 in filed flat) on the -z side."""
    c = ycyl((8 + HOLE + 0.1) / 2, y0, y1, x, z)
    return c - box(x - 6, x + 6, y0 - 1, y1 + 1, z - 6, z - 3.9)

# ---------------- frame: base + two cheeks ----------------
def frame():
    m = box(XI - 37, 42, -50, CHK_IN + CHK_T, 0, 6)
    for cy0 in (-(CHK_IN + CHK_T), CHK_IN):
        prof = Manifold.batch_hull([box(XI - 29, 30, cy0, cy0 + CHK_T, 0, 6), ycyl(28, cy0, cy0 + CHK_T, 0, ZA), box(XI - 29, XI + 29, cy0, cy0 + CHK_T, 0, 97)])
        m += prof
    for gx in sorted(set([XI - 25, XI + 15] + list(range(int(XI + 55), 21, 40)) + [20])):                                     # gussets on the outside of cheek A
        m += Manifold.batch_hull([box(gx, gx + 4, -(CHK_IN + CHK_T) - 0.01, -(CHK_IN + CHK_T), 6, 54),   # stays under the carrier flange
                                  box(gx, gx + 4, -50, -(CHK_IN + CHK_T), 6, 6.01)])
    m -= box(-40, 43, -CHK_IN, CHK_IN, -1, 7)                           # open floor between the cheeks, so the lever can swing down
    m -= ytear(8 + HOLE, -40, 40, 0, ZA)                                # output axle (fixed)
    for cy0 in (-(CHK_IN + CHK_T), CHK_IN):                             # carrier windows: 34 x 30 carrier (608ZZ) + 10 mm travel
        m -= box(XI - CW - 5, XI + CW + 5, cy0 - 1, cy0 + CHK_T + 1, ZA - CH - SLIDE / 2, ZA + CH + SLIDE / 2)
        m -= xtear(3.2 + HOLE, XI - 35, XI - CW - 4, cy0 + CHK_T / 2, ZA)  # tension screws, head on the cheek's end
    yo = CHK_IN + CHK_T                                                 # cheek B outer face
    m -= box(XI - (SL + SLIDE) / 2, XI + (SL + SLIDE) / 2, yo - (CHK_T - WEB), yo + 1, PIN_Z - (SL + SLIDE) / 2, PIN_Z + (SL + SLIDE) / 2)  # slider pocket
    m -= ytear(3 + HOLE + SLIDE, CHK_IN - 1, yo, XI, PIN_Z)            # pin hole through the web
    for bx in (XI - 10, XI + 10):                                       # brake tower screws (M3 self-tapping)
        m -= ycyl((2.5 + HOLE) / 2, yo - 10, yo + 1, bx, 15)
    for x, y in ((XI - 29, -42), (34, -42), (XI - 29, 20), (34, 20)):         # clamp the frame to a table edge
        m -= zcyl((5 + HOLE) / 2, -1, 8, x, y)
    return m

# ---------------- input bearing carrier (x2) ----------------
CW, CH = 17.0, 15.0                 # carrier half-width (x) and half-height (z): holds a 608ZZ
def carrier(side):
    """Built for cheek B (inner face y=+17). side=-1 mirrors it for cheek A."""
    y0 = CHK_IN
    m = box(XI - CW, XI + CW, y0, y0 + CHK_T, ZA - CH, ZA + CH) + box(XI - CW - 3, XI + CW + 3, y0 + CHK_T, y0 + CHK_T + 2, ZA - CH - 3, ZA + CH + 3)
    m -= ycyl((B608 + HOLE + PRESS) / 2, y0 - 1, y0 + W608, XI, ZA)    # 608ZZ pressed in from the inner face
    m -= ycyl(4.6, y0 - 1, y0 + CHK_T + 3, XI, ZA)                     # shaft clearance
    m -= xcyl((3.2 + HOLE) / 2, XI - CW - 1, XI - 11.5, y0 + CHK_T / 2, ZA)   # tension screw
    m -= box(XI - 15.6, XI - 12.6, y0 + CHK_T / 2 - 3.2, y0 + CHK_T / 2 + 3.2, ZA - 3.2, ZA + CH + 1)   # M3 nut, dropped in from the top
    for dx, dz in ((-12, -11), (-12, 11), (12, -11), (12, 11)):        # M3 holes for the belt test's keeper plate (self-tapping)
        m -= ycyl((2.5 + HOLE) / 2, y0 - 1, y0 + 8, XI + dx, ZA + dz)
    return m if side > 0 else m.mirror((0, 1, 0))

# ---------------- input drum + lock disc ----------------
def in_drum():
    m = ycyl(13.0, -16.5, -15.5, XI, ZA) + ycyl(13.0, -15.5, -12.5, XI, ZA, 10.0)           # flange 1, 45 degree chamfer so it prints
    m += ycyl(10.0, -12.5, 0, XI, ZA)                                                       # rope core, 20 mm (0.5 in of rope room)
    m += ycyl(13.0, 0, 2, XI, ZA) + ycyl(12.0, 2, 6.5, XI, ZA)                              # flange 2 + neck
    m += ycyl(DISC_R, 6.5, 16.5, XI, ZA)                                                    # lock disc
    for i in range(16):                                                                     # 16 radial slots, 0.2 in long so the pin still finds them when the carrier slides
        a = 2 * math.pi * i / 16
        s = Manifold.cube((5, ENG + 2, 3.4)).translate((-2.5, 0, -1.7)).translate((PIN_R, 16.5 - ENG - 1, 0))
        s = s.rotate((0, -math.degrees(a), 0)).translate((XI, 0, ZA))
        m -= s
    for i in range(6):                                                                      # lighten the disc
        a = 2 * math.pi * (i + 0.5) / 6
        m -= ycyl(5.5, 6, 12, XI + 20 * math.cos(a), ZA + 20 * math.sin(a))
    m -= dbore(-20, 20, XI, ZA)
    m -= xcyl(1.1, XI - 12, XI + 12, -7, ZA + 7)                                           # rope cross-hole, beside the shaft
    m -= zcyl((2.5 + HOLE) / 2, ZA, ZA + 13, XI, 4.25)                                     # M3 grub screw onto the flat (from the top)
    return m

# ---------------- output drum (5:1) ----------------
WIN_A = [0, 60, 120, 180, 240, 300]
BOLT_A = [90, 210, 330]
def out_drum():
    m = ycyl(FL_OUT, -16, -13) + ycyl(CORE_OUT, -13, -1) + ycyl(CORE_OUT, -1, 2, r2=FL_OUT) + ycyl(FL_OUT, 2, 3)
    m += ycyl(15, -16, 16)                                                                  # hub
    m -= ycyl((B608 + HOLE + PRESS) / 2, -17, -16 + W608) + ycyl((B608 + HOLE + PRESS) / 2, 16 - W608, 17)
    m -= ycyl(5.5, -17, 17)
    for a in WIN_A:
        r = math.radians(a)
        m -= ycyl(11, -17, 4, 34 * math.cos(r), 34 * math.sin(r))
    for a in BOLT_A:
        r = math.radians(a)
        m -= ycyl((2.5 + HOLE) / 2, -8, 4, 26 * math.cos(r), 26 * math.sin(r))
    for a in (30, -30):                                                                     # rope anchors: hole from the rim to a knot pocket
        r = math.radians(a)
        pocket = Manifold.cube((8, 15, 8)).translate((-4, -11, -4)).rotate((0, -a, 0)).translate((43 * math.cos(r), 0, 43 * math.sin(r)))
        hole = xcyl(1.1, 44, 56, -7, 0).rotate((0, -a, 0))
        m -= pocket + hole
    return m.translate((0, 0, ZA))

# ---------------- 6 in lever ----------------
LEVER = 152.4
def lever():
    m = ycyl(32, 3, 13) + Manifold.batch_hull([box(20, 22, 3, 13, -12, 12), box(LEVER - 1, LEVER + 9, 3, 13, -9, 9)])
    m -= ycyl(15 + SLIDE / 2, 2, 14)
    for a in BOLT_A:
        r = math.radians(a)
        m -= ycyl((3.2 + HOLE) / 2, 2, 14, 26 * math.cos(r), 26 * math.sin(r))
        m -= ycyl(3.2, 10, 14, 26 * math.cos(r), 26 * math.sin(r))                          # counterbore for the screw heads
    for x in (LEVER / 2, LEVER * 0.75, LEVER):                                              # weight holes at 3, 4.5 and 6 in
        m -= ycyl((6 + HOLE) / 2, 2, 14, x, 0)
    for x in (45, 80, 115):
        m -= Manifold.batch_hull([ycyl(5, 2, 14, x - 8, 0), ycyl(5, 2, 14, x + 8, 0)])
    return m.translate((0, 0, ZA))

# ---------------- crank / servo coupler ----------------
def crank():
    yo = -(CHK_IN + CHK_T + 2)                      # carrier A flange outer face
    y0, y1 = yo - 1 - 12, yo - 1                    # hub
    m = ycyl(10, y0, y1, XI, ZA) + ycyl(16, y0 - 5, y0, XI, ZA)
    m += Manifold.batch_hull([ycyl(10, y0 - 5, y0, XI, ZA), ycyl(8, y0 - 5, y0, XI + 50, ZA)])
    m -= dbore(y0, y1 + 1, XI, ZA)
    m -= ycyl((4 + HOLE) / 2, y0 - 6, y0 + 1, XI + 50, ZA)                                 # handle: an M4 x 30 bolt + 2 nuts
    m -= ycyl((8 + HOLE) / 2, y0 - 6, y0 - 3, XI, ZA)                                      # STS3215 horn boss recess
    for a in range(0, 360, 90):                                                             # M3 horn slots
        r = math.radians(a)
        m -= Manifold.batch_hull([ycyl((3.2 + HOLE) / 2, y0 - 6, y0 + 1, XI + 5.5 * math.cos(r), ZA + 5.5 * math.sin(r)),
                                  ycyl((3.2 + HOLE) / 2, y0 - 6, y0 + 1, XI + 10 * math.cos(r), ZA + 10 * math.sin(r))])
    m -= zcyl((2.5 + HOLE) / 2, ZA, ZA + 11, XI, (y0 + y1) / 2)                            # M3 grub onto the flat
    return m

# ---------------- brake tower + wire bar ----------------
YO = CHK_IN + CHK_T          # 29, cheek B outer face
Y_BACK = YO + 26             # inside face of the tower's back wall
Y_POST = YO - (CHK_T - WEB) + SL_L + WIRE_LEN   # wire anchor face: slider back + 7 in
def brake_bar():
    m = box(XI - 14, XI + 14, YO, Y_BACK + 4, 0, PIN_Z + 11)                                # tower (stays under carrier B's flange)
    m += box(XI - 8, XI + 8, Y_BACK + 4, Y_POST, 0, 10)                                     # bar
    m += Manifold.batch_hull([box(XI - 8, XI + 8, Y_BACK + 4, Y_BACK + 40, 0, 10), box(XI - 8, XI + 8, Y_BACK + 4, Y_BACK + 4.01, 0, PIN_Z)])   # brace
    m += box(XI - 14, XI + 14, Y_POST, Y_POST + 10, 0, PIN_Z + 8)                           # anchor post
    m -= box(XI - (SL + SLIDE) / 2, XI + (SL + SLIDE) / 2, YO - 1, Y_BACK, PIN_Z - (SL + SLIDE) / 2, PIN_Z + (SL + SLIDE) / 2)   # slider channel
    m -= ycyl(2.6, Y_BACK - 0.1, Y_BACK + 2, XI, PIN_Z)                                     # spring seat
    m -= ycyl(1.6, Y_BACK, Y_BACK + 5, XI, PIN_Z)                                           # wires out through the spring's middle
    for dx in (-4, 4):                                                                      # wire terminals: M3 screws into the post face
        m -= ycyl((2.5 + HOLE) / 2, Y_POST - 1, Y_POST + 8, XI + dx, PIN_Z)
    for bx in (XI - 10, XI + 10):                                                           # M3 x 20 into cheek B, heads in counterbores
        m -= ycyl((3.2 + HOLE) / 2, YO - 1, Y_BACK + 5, bx, 15)
        m -= ycyl(3.2, YO + 12, Y_BACK + 5, bx, 15)
    return m

def slider(locked=True):
    """Pin carrier. Front face sits on the pocket floor when locked; a 3 x 16 mm dowel is pressed into it."""
    yf = YO - (CHK_T - WEB) + (0 if locked else ENG + 0.5)
    m = box(XI - SL / 2, XI + SL / 2, yf, yf + SL_L, PIN_Z - SL / 2, PIN_Z + SL / 2)
    m -= ycyl((3 + HOLE + PRESS) / 2, yf - 1, yf + 6, XI, PIN_Z)                            # dowel, pressed 0.24 in deep
    m -= box(XI - SL / 2 - 1, XI + SL / 2 + 1, yf + 6, yf + SL_L + 1, PIN_Z - 1.5, PIN_Z + 1.5)   # wire slot
    m -= zcyl((2.5 + HOLE) / 2, PIN_Z - 6, PIN_Z + 6, XI, yf + 9)                           # M3 screw: the nitinol wire loops round it
    return m

def axle_cap():
    return ycyl(7, 0, 3) + ycyl(6, 3, 9) - ycyl((8 + HOLE + PRESS) / 2, 2, 10)

# ---------------- assembly checks ----------------
parts = {"frame": frame(), "out_drum": out_drum(), "lever": lever(), "in_drum": in_drum(),
         "carrier_a": carrier(-1), "carrier_b": carrier(1), "crank": crank(), "brake_bar": brake_bar(), "slider": slider()}
def vol(m): return m.volume() if not m.is_empty() else 0.0
if __name__ == "__main__":
    print("check: rope centre radius in %.2f mm, out %.2f mm, ratio %.2f" % (R_IN, R_OUT, R_OUT / R_IN))
    bad = []
    for (a, ma), (b, mb) in itertools.combinations(parts.items(), 2):
        v = vol(ma ^ mb)
        if v > 1.0: bad.append((a, b, round(v, 1)))
    print("assembly overlaps (mm3):", bad or "none")
    # the lever swings +-45 deg in the test (2 in of lift at the 6 in hole is only 19 deg): check they never touch the frame, disc or crank
    turn = lambda m, deg: m.translate((0, 0, -ZA)).rotate((0, -deg, 0)).translate((0, 0, ZA))
    for deg in range(-50, 51, 5):
        od = turn(parts["out_drum"] + parts["lever"], deg)
        for k in ("frame", "in_drum", "carrier_a", "carrier_b", "brake_bar"):
            v = vol(od ^ parts[k])
            if v > 1.0: print("  swing", deg, "touches", k, round(v, 1))
    dowel = lambda locked: ycyl(1.5, YO - (CHK_T - WEB) - 10 + (0 if locked else ENG + 0.5), YO - (CHK_T - WEB) + 6 + (0 if locked else ENG + 0.5), XI, PIN_Z)
    print("dowel locked: in a slot, touching disc %.2f mm3, touching frame %.2f mm3; unlocked touching disc %.2f mm3" % (
        vol(dowel(True) ^ parts["in_drum"]), vol(dowel(True) ^ parts["frame"]), vol(dowel(False) ^ parts["in_drum"])))
    axle = ycyl(4, -30, 30, 0, ZA); shaft = ycyl(4, -45, 30, XI, ZA)
    print("8 mm axle through frame: %.2f mm3 (should be 0); input shaft through frame/carriers: %.2f / %.2f mm3" % (
        vol(axle ^ parts["frame"]), vol(shaft ^ parts["frame"]), vol(shaft ^ (parts["carrier_a"] + parts["carrier_b"]))))
    print("unlocked slider overlaps disc:", round(vol(slider(False) ^ parts["in_drum"]), 2),
          "| pin tip past disc face when unlocked (mm):", round((YO - (CHK_T - WEB) + ENG + 0.5) - 10 - (16.5), 2))
    # 1) separate STLs (stamped), 2) print plates
    for k, m in parts.items():
        print(k, "vol cm3 %.1f" % (vol(m) / 1000), "size mm", np.round(np.array(m.bounding_box()[3:]) - np.array(m.bounding_box()[:3]), 1))
    # print orientations (flat face on the bed)
    def down_y(m, top=False):    # axle-direction parts: lay the -y (or +y) face on the bed
        return m.rotate((90, 0, 0)) if not top else m.rotate((-90, 0, 0))
    P = {
        "frame":    parts["frame"],
        "out_drum": down_y(parts["out_drum"]),                       # big flange on the bed
        "lever":    down_y(parts["lever"]),
        "in_drum":  down_y(parts["in_drum"], top=True),              # lock disc on the bed
        "carrier":  down_y(carrier(1), top=True),                    # flange on the bed
        "crank":    down_y(parts["crank"]),                          # horn face on the bed
        "brake_bar": parts["brake_bar"],
        "slider":   parts["slider"].rotate((90, 0, 0)),              # front face on the bed
        "axle_cap": axle_cap().rotate((90, 0, 0)),
    }
    for k, m in P.items():
        b = m.bounding_box(); m = m.translate((0, 0, -b[2])); P[k] = m
        export(stamp("capstan/" + k, m), f"stl/capstan_{k}.stl", "PETG")
    S = {k: stamp("capstan/" + k, m) for k, m in P.items()}
    def place(m, x, y):
        b = m.bounding_box(); return m.translate((x - (b[0] + b[3]) / 2, y - (b[1] + b[4]) / 2, 0))
    plates = {   # one part (or one small set) per G-code file, so a failed print wastes little; the rest print from their own STLs
        "carriers": [place(S["carrier"], -24, 0), place(S["carrier"], 24, 0)],
        "small": [place(S["slider"], -25, 0), place(S["axle_cap"], 0, 0), place(S["axle_cap"], 25, 0)],
    }
    for name, ms in plates.items():
        for (i, a), (j, b) in itertools.combinations(enumerate(ms), 2):
            ba, bb = a.bounding_box(), b.bounding_box()
            gap = max(bb[0] - ba[3], ba[0] - bb[3], bb[1] - ba[4], ba[1] - bb[4])
            if gap < 5: print("  plate", name, "parts", i, j, "only", round(gap, 1), "mm apart")
        plate = ms[0]
        for x in ms[1:]: plate += x
        b = plate.bounding_box(); plate = plate.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, 0))
        b = np.round(np.array(plate.bounding_box()), 1)
        print("plate", name, "x", b[0], b[3], "y", b[1], b[4], "z", b[5], "OK" if max(b[3] - b[0], b[4] - b[1]) < 225 else "TOO BIG")
        export(plate, f"stl/capstan_plate_{name}.stl", "PETG", center=False)
    print("stamped:", {k: v for k, v in STAMPED.items() if k.startswith("capstan")})
