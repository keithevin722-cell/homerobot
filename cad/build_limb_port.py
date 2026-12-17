"""Limb port test (rev A): the twist-lock socket every COMET leg, arm, wheel pod or track pod plugs into.
Run from the repo root: PYTHONPATH=cad python3 cad/build_limb_port.py

How it works: push the module's plug into the socket with its 3 lugs in the 3 slots, twist 30 degrees,
then drop the lock pin through both flanges. To remove: pull the pin, twist back, pull out.
The 3 lugs are spaced unevenly (0, 110, 230 deg), so a module only goes in one way.
The lugs' load faces are 45 deg wedges, so both parts print flat with no supports.
Five pogo pins in the socket floor (2 power, 3 servo bus) touch copper pads on the plug tip only when locked.

Parts (all PETG): port_socket S-LP101 (body side), port_plug S-LP102 (module side), port_cap S-LP103 (blank),
port_lockpin S-LP104. Units: mm inside the code; inches in the docs."""
import math
from manifold3d import Manifold, CrossSection
from fits import HOLE, SLIDE, PRESS, export
from partnum import stamp, STAMPED

SQ = 61.0                      # 2.4 in square flange
BOLT = 44.45 / 2               # M4 bolts on a 1.75 in square
R = 20.0                       # bore radius (1.57 in bore)
RB = R - SLIDE / 2             # plug boss radius
RL = 23.0                      # lug outer radius
RG = RL + 0.4                  # groove / slot outer radius
H = 18.0                       # socket height; bore floor at z=4
FLOOR = 4.0
LUG_A = (0.0, 110.0, 230.0)    # uneven, so it only fits one way
LUG_W = 20.0                   # lug width in degrees (about 0.31 in at the rim)
TWIST = 30.0
LOCK_R, LOCK_A = 27.0, 60.0    # lock pin: socket hole angle; the plug's hole starts 30 deg behind it
POGO_R, POGO_A = 10.0, (18.0, 90.0, 162.0, 234.0, 306.0)
POGO_D = 5.0                   # 3/16 in spring pins

def ring(pts, a0, a1):
    """Revolve an (r, z) profile from angle a0 to a1 (degrees)."""
    m = Manifold.revolve(CrossSection([pts]), 48, a1 - a0)
    return m.rotate((0, 0, a0))

def sq_plate(z0, t):
    return Manifold.cube((SQ, SQ, t)).translate((-SQ / 2, -SQ / 2, z0))

def bolt_holes(z0, t):
    m = Manifold()
    for sx in (-1, 1):
        for sy in (-1, 1):
            m += Manifold.cylinder(t + 2, (4.2 + HOLE) / 2, circular_segments=24).translate((sx * BOLT, sy * BOLT, z0 - 1))
    return m

def at(r, a, z=0):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)

# lug wedge, in the socket frame (plug inserted, boss pointing down): flat bottom at z=5.5,
# 45-degree top face rising toward the boss (that face takes the pull-out load)
LUG = [(RB - 0.5, 5.5), (RL, 5.5), (RL, 9.5), (RB - 0.5, 9.5 + (RL - RB + 0.5))]
# matching groove in the socket: 0.5 mm clearance all round, 45-degree ceiling (prints without supports)
GROOVE = [(R - 1, 5.0), (RG, 5.0), (RG, 10.0), (R - 1, 10.0 + (RG - R + 1))]

def socket():
    m = Manifold.cube((SQ, SQ, H)).translate((-SQ / 2, -SQ / 2, 0))
    m -= Manifold.cylinder(H, R, circular_segments=96).translate((0, 0, FLOOR))
    m -= bolt_holes(0, H)
    for a in LUG_A:
        m -= ring([(R - 1, 5.0), (RG, 5.0), (RG, H + 1), (R - 1, H + 1)], a - LUG_W / 2 - 1, a + LUG_W / 2 + 1)   # entry slot
        m -= ring(GROOVE, a - LUG_W / 2 - 1, a + LUG_W / 2 + TWIST + 1)                                       # twist groove
    for a in POGO_A:                                                     # spring pins pressed into the floor
        m -= Manifold.cylinder(FLOOR + 2, (POGO_D + PRESS) / 2, circular_segments=24).translate(at(POGO_R, a, -1))
    m -= Manifold.cylinder(12, (3.0 + HOLE + SLIDE) / 2, circular_segments=24).translate(at(LOCK_R, LOCK_A, H - 11))
    # index mark: a notch on the top edge at the first lug's slot, so you can see where to line up
    m -= Manifold.cube((3, 3, 2), True).translate(at(SQ / 2, LUG_A[0], H))
    return m

def plug(pads=True, square=True):
    """Built in the socket frame (inserted, before the twist), then flipped to print flange-down."""
    fl = sq_plate(H, 5) if square else Manifold.cylinder(5, SQ / 2 - 2, circular_segments=96).translate((0, 0, H))
    m = fl + Manifold.cylinder(H - 4.5, RB, circular_segments=96).translate((0, 0, 4.5))
    for a in LUG_A:
        m += ring(LUG, a - LUG_W / 2, a + LUG_W / 2)
    if square:
        m -= bolt_holes(H, 5)
        m -= Manifold.cylinder(7, (3.0 + HOLE + SLIDE) / 2, circular_segments=24).translate(at(LOCK_R, LOCK_A - TWIST, H - 1))
    if pads:   # copper-tape pads that land on the pogo pins after the 30 deg twist; wires run up the center hole
        for a in POGO_A:
            m -= Manifold.cylinder(1.4, 3.5, circular_segments=24).translate(at(POGO_R, a - TWIST, 4.5 - 1))
            m -= Manifold.cylinder(H, 0.9, circular_segments=12).translate(at(POGO_R, a - TWIST, 4.5 - 1))
    if square:   # index notch on the flange edge: line it up with the socket's notch, push in, twist 30 deg
        m -= Manifold.cube((3, 3, 12), True).translate(at(SQ / 2, LUG_A[0], H + 2.5))
    return m.rotate((180, 0, 0))

def lockpin():
    return Manifold.cylinder(2, 3.5, circular_segments=32) + Manifold.cylinder(23, 1.5, circular_segments=24)

parts = {"port_socket": socket(), "port_plug": plug(), "port_cap": plug(pads=False, square=False), "port_lockpin": lockpin().rotate((0, 90, 0))}

if __name__ == "__main__":
    out = {}
    for k, m in parts.items():
        s = stamp("shared/" + k, m)
        out[k] = s
        export(s, f"stl/port_{k[5:]}.stl", "PETG")
    plate = (out["port_socket"].translate((-36, 36, 0)) + out["port_plug"].translate((36, 36, 0))
             + out["port_cap"].translate((-36, -36, 0)) + out["port_lockpin"].translate((30, -30, 0)))
    export(plate, "stl/limb_port_test_PETG.stl", "PETG")
    print("stamped:", {k: v for k, v in STAMPED.items() if k.startswith("shared")})
    # check: the plug, twisted 30 deg, must not touch the socket; unrotated it must clear the slots
    plug_in = plug().rotate((180, 0, 0))
    for tw in (0, 10, 20, 30):
        v = (socket() ^ plug_in.rotate((0, 0, tw))).volume()
        print(f"twist {tw:2d} deg: overlap {v:.2f} mm3")
    # pulled up 1 mm when locked: the lugs must bear on the groove ceilings (overlap > 0)
    print("locked + pulled 1.0 mm:", round((socket() ^ plug_in.rotate((0, 0, 30)).translate((0, 0, 1.0))).volume(), 1), "mm3 (should be > 0)")
    print("unlocked + pulled 1.0 mm:", round((socket() ^ plug_in.translate((0, 0, 1.0))).volume(), 2), "mm3 (should be 0)")
