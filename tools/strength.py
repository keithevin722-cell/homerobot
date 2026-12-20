# Weight budget, stair loads, capstan drives and nitinol brakes for docs/strength.md.
# Run: python3 tools/strength.py
import math
LB = 453.6
IN = 25.4

# ---------- weight budget, grams ----------
W = [("40 STS3215 servos (~55 g each; hips now have 2)", 40 * 55), ("Other servos (2 finger servos, 18 micro servos)", 2 * 60 + 18 * 13),
     ("Motors: 6 wheel, 9 small, ring winch", 6 * 10 + 9 * 10 + 210), ("Vacuum blower + water pump", 200 + 100),
     ("Battery, 4S 5500 mAh", 560), ("Computer, cameras, lidar, screen, eyes, lights, sensors", 280 + 61 + 47 + 60 + 60 + 100 + 70),
     ("Driver boards, power converters", 300), ("Printed shell, rings, limbs (PETG)", 3500), ("TPU tires, pads, seals", 600),
     ("Tower arm gearing + tubes", 320), ("Wiring, screws, magnets", 400),
     ("Aluminum leg tubes", 6 * 8.25 * 0.0068 * LB),
     # capstans: knee = 2 axles (18 g), 4x608 (12 g each: 608s everywhere, cheap), drums (40 g), rope (2 g)
     #           hip  = 3 axles, 6x608, 3 drums (big sector), rope
     ("Knee capstans (6)", 6 * (2 * 18 + 4 * 12 + 40 + 2)), ("Hip capstans, twin (6)", 6 * (3 * 18 + 6 * 12 + 60 + 4)),
     ("Nitinol brakes (16: legs + tower arms)", 16 * 15), ("Full clean-water tank + dust", 300)]
tot = sum(g for _, g in W)
Wlb = tot / LB
print("| Part | Weight |\n|---|---|")
for n, g in W: print(f"| {n} | {g / LB:.1f} lb |")
print(f"| **Total, fully loaded** | **{Wlb:.1f} lb** |")

STS = 30 * 0.8681            # STS3215 stall, 30 kg-cm -> lb-in (26.0)
EFF = 0.95                   # capstan efficiency (rope bending, bearings)
print("\nweight lb", round(Wlb, 1), "STS3215 stall lb-in", round(STS, 1))
for feet, share in ((4, 0.35), (3, 0.5), (1, 1.0)):
    F = Wlb * share
    print(f"{feet} feet: one leg {F:.1f} lb, knee {F * 3:.0f} lb-in, hip {F * 6:.0f} lb-in")

# ---------- capstan geometry ----------
ROPE = 1.5                   # mm, Dyneema SK99, min break 713 lb spliced (Marlow), ~50% with knots
ROPE_KNOT = 713 * 0.5
CORE = 20.0                  # input drum core diameter, mm (room for the rope's cross-hole anchor beside the 8 mm shaft)
r_in = (CORE + ROPE) / 2 / IN  # rope centre radius, in
T_stall = STS / r_in
print(f"\ninput drum: core {CORE} mm, rope radius {r_in:.3f} in; rope tension at servo stall {T_stall:.0f} lb; "
      f"rope SF with knots {ROPE_KNOT / T_stall:.1f}")
for name, ratio in (("knee", 5), ("hip", 5), ("elbow", 4), ("swivel", 3)):
    R = r_in * ratio
    print(f"  {name} {ratio}:1 output rope radius {R:.2f} in ({R * 2:.2f} in across)")
knee_t = 5 * STS * EFF
hip_t = 2 * 5 * STS * EFF            # twin servos, two ropes on one sector
print(f"knee 5:1 {knee_t:.0f} lb-in, margin one leg {knee_t / (Wlb * 3):.2f}, 4 feet {knee_t / (Wlb * 0.35 * 3):.1f}")
print(f"hip twin 5:1 {hip_t:.0f} lb-in, margin one leg {hip_t / (Wlb * 6):.2f}, 4 feet {hip_t / (Wlb * 0.35 * 6):.1f}")
# rope stretch: SK99 ~0.6% at 10% of break; free span ~2 in each side
stretch = 2.0 * 0.006 * (T_stall / 713 / 0.10)
print(f"rope stretch at stall over 2 in span {stretch:.3f} in -> knee twist {math.degrees(stretch / (r_in * 5)):.1f} deg")

# ---------- axles and bearings ----------
pre = 15                                       # rope preload, lb
F_out = T_stall + 2 * pre + Wlb                # output axle: rope pull + leg load
F_in = T_stall + 2 * pre
def Zs(d): return math.pi * d ** 3 / 32         # solid round
d8 = 8 / IN
s_out = (F_out * 1.0 / 4) / Zs(d8); s_in = (F_in * 0.8 / 4) / Zs(d8)
print(f"\noutput axle load {F_out:.0f} lb, 8 mm steel, 1 in span: {s_out:.0f} psi, SF {50000 / s_out:.1f} (mild steel 50 ksi)")
print(f"input shaft load {F_in:.0f} lb, 0.8 in span: {s_in:.0f} psi, SF {50000 / s_in:.1f}")
# hollow output axle: 8 mm OD x 1 mm wall 304 stainless tube, 6 mm bore for the servo and sensor wires
def Zt(D, d): return math.pi * (D ** 4 - d ** 4) / (32 * D)
s_tube = (F_out * 1.0 / 4) / Zt(8 / IN, 6 / IN)
print(f"hollow output axle 8x1 mm 304 tube (6 mm bore for wires): {s_tube:.0f} psi, SF {30000 / s_tube:.1f} (304 stainless yield 30 ksi, annealed)")
print(f"608ZZ static 308 lb: per bearing {F_out / 2:.0f} lb, SF {308 / (F_out / 2):.1f}")
print(f"608ZZ on the input shaft, static 308 lb: per bearing {F_in / 2:.0f} lb, SF {308 / (F_in / 2):.1f}")

# printed sector web at the hub (hip: two ropes)
web_b, web_h = 0.5, 1.5
M = 2 * T_stall * r_in * 5
s_web = M / (web_b * web_h ** 2 / 6)
print(f"hip sector web 0.5 x 1.5 in at hub: {M:.0f} lb-in, {s_web:.0f} psi, SF {4500 / s_web:.1f} (PETG printed ~4500 psi)")

# ---------- brake ----------
slots, r_pin = 16, 30 / IN                      # 16 lock slots on a 72 mm disc, pin at 30 mm radius
hold_hip = Wlb * 6 / 5                          # full weight on one leg, at the braked input drum (one brake per hip)
F_pin = hold_hip / r_pin
ENG = 4.5                                       # mm the pin goes into the disc
pitch = 2 * math.pi * 30 / slots; web = pitch - 3.4
A_web = web * ENG / IN ** 2; A_bear = 3 * ENG / IN ** 2
print(f"\nbrake: {slots} slots at 30 mm, hold {hold_hip:.0f} lb-in at input -> pin {F_pin:.0f} lb (x2 bump {2 * F_pin:.0f})")
print(f"  web between slots shear {2 * F_pin / A_web:.0f} psi SF {4000 / (2 * F_pin / A_web):.1f}; pin bearing {2 * F_pin / A_bear:.0f} psi SF {7000 / (2 * F_pin / A_bear):.1f}")
print(f"  3 mm steel dowel shear capacity ~{60000 * math.pi * (3 / IN) ** 2 / 4:.0f} lb")
print(f"  step {360 / slots:.1f} deg at input = {360 / slots / 5:.1f} deg at the joint")
# nitinol: 2 x 0.012 in muscle wire, 2.83 lb each (SparkFun), use half
pull = 2 * 2.83 * 0.5; spring = 1.5
L = 7.0
print(f"  nitinol: 2 wires x {L:g} in, usable pull {pull:.1f} lb vs spring {spring} lb (SF {pull / spring:.1f}); stroke at 3% {L * 0.03:.2f} in (pin needs {(ENG + 0.5) / IN:.2f} in)")
R_w = 0.31 * L * 2
print(f"  wires in series {R_w:.1f} ohm, 1.5 A -> {1.5 * R_w:.1f} V, {1.5 ** 2 * R_w:.1f} W to pull, ~{0.6 ** 2 * 1.5 ** 2 * R_w:.1f} W to hold at 60% PWM")
print(f"  hip rope while braked: {Wlb * 6 / (r_in * 5):.0f} lb, SF with knots {ROPE_KNOT / (Wlb * 6 / (r_in * 5)):.1f}")

# ---------- tubes ----------
def Z(D, t): d = D - 2 * t; return math.pi * (D ** 4 - d ** 4) / (32 * D)
z = Z(0.5, 0.049)
print(f"\ntube: femur one leg {Wlb * 4:.0f} lb-in, {Wlb * 4 / z:.0f} psi, SF {35000 / (Wlb * 4 / z):.1f} | arm 62 lb-in SF {35000 / (62 / z):.1f}")
print("worm thrust lb", round(62 / (15 / 25.4)))
print("speed: servo ~45 rpm -> 5:1 joints", 45 / 5, "rpm =", 45 / 5 * 6, "deg/s")
