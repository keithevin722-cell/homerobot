# Capstan test joint

One knee-size **5:1 capstan** with its **nitinol brake**, on a bench frame, with a 6 in lever. It proves the drive that every hip, knee and tower arm elbow and swivel will use ([strength.md](strength.md)). Turn it by hand with the crank first; the crank's face takes an STS3215 horn later.

![Capstan test joint](img/capstan-test.png)

CAD: `cad/build_capstan_test.py` · STLs: `stl/capstan_*.stl` · whole assembly to look at: `stl/capstan_assembly.stl`

## What to print (PETG)

One part (or one small set) per file, so a failed print wastes little. Print in this order: the small parts first, so you can press the bearings in and check the fits before the 14.5 h frame.

| File | Part | Time | Filament |
|---|---|---|---|
| SK_CAP_1_IN_DRUM.gcode | input drum + lock disc (`C-CP104`) | ~2.9 h | ~1.3 oz (37 g) |
| SK_CAP_2_CARRIERS.gcode | 2 bearing carriers for 608 bearings (`C-CP105`) | ~1.8 h | ~0.8 oz (22 g) |
| SK_CAP_3_SLIDER_CAPS.gcode | brake slider + 2 axle caps (`C-CP108`, `C-CP109`) | ~19 min | ~0.1 oz (3 g) |
| SK_CAP_4_CRANK.gcode | crank / servo coupler (`C-CP106`) | ~48 min | ~0.4 oz (10 g) |
| SK_CAP_5_OUT_DRUM.gcode | output drum (`C-CP102`) | ~6.4 h | ~3.1 oz (88 g) |
| SK_CAP_6_LEVER.gcode | 6 in lever (`C-CP103`) | ~3.0 h | ~1.2 oz (35 g) |
| SK_CAP_7_BRAKE_BAR.gcode | brake tower + wire bar (`C-CP107`) | ~4.6 h | ~2.1 oz (60 g) |
| SK_CAP_8_FRAME.gcode | frame: base + both cheeks (`C-CP101`) | ~14.6 h | ~7.4 oz (209 g) |

About 34 h and 460 g (1 lb) in all. 240°C nozzle, 80°C bed, 0.008 in (0.2 mm) layers, 4 walls, gyroid infill (30% frame, 40% the rest), no supports. Files 6–8 drop to 235°C after the first layer and retract before long travel moves, to cut stringing. Every part lies on a flat face; horizontal holes have pointed tops so they print without support.

## What to buy for it

| Part | Part # | How many |
|---|---|---|
| Dyneema SK99 rope, 1.5 mm | `C-B0108` | about 32 in |
| 608 bearings (8 × 22 × 7 mm, ZZ or 2RS) | `C-B0105` | 4 (2 in the drum, 2 in the carriers) |
| 8 mm steel rod | `C-B0107` | 2.4 in (output axle) + 2.9 in (input shaft, with a flat filed along it). The robot's output axles will be hollow 8 mm tube (`C-B0120`) for wires; solid rod is fine for this test. |
| Nitinol muscle wire, 0.012 in | `C-B0109` | 2 ft (one 16 in piece) |
| Adafruit MOSFET driver | `C-B0110` | 1 |
| Steel compression spring, 3/16 in OD, about 1 in long | `C-B0113` | 1 |
| 3 × 16 mm steel dowel pin | `C-B0114` | 1 |
| M3 screws: 3 × 16 mm (lever), 2 × 25 mm + 2 nuts (tension), 2 × 20 mm (brake tower), 2 grub screws, 1 × 12 mm (wire loop), 2 × 8 mm + ring terminals (wire ends) | `C-B0009` | |
| M4 × 30 mm bolt + 2 nuts (crank handle) | | 1 |

## Putting it together

1. **Shafts.** Cut the 8 mm rod: 2.4 in (60 mm) for the output axle and 2.9 in (74 mm) for the input shaft. File a flat about 0.02 in (0.5 mm) deep along the whole input shaft; the drum and crank grip it with grub screws.
2. **Output drum.** Press a 608ZZ into each side of the drum's hub. Bolt the lever onto the drum's top face with 3 M3 × 16 mm screws (heads go in the counterbores).
3. **Carriers.** Press a 608 into each carrier from its flat inner face. Drop an M3 nut into the slot in each carrier.
4. **Input drum.** Slide the input shaft through the drum with the flat under the grub screw, centered, and tighten the grub screw.
5. **Into the frame.** Put the carriers into the cheek windows (flanges outside), slide the input shaft and drum in between them, and push the output axle through the cheeks and the output drum. Press an axle cap on each end. Thread an M3 × 25 mm screw through each cheek's end into its carrier nut, but leave them loose.
6. **Rope.** Push the middle of the rope through the input drum's cross-hole so equal lengths come out each side. Wind 2 turns each way so the two ends leave the drum on opposite sides: one off the top and one off the bottom, both heading toward the output drum. Lead the top end over the top of the output drum and the bottom end under it. Pass each end through its hole in the rim into a knot pocket and tie a stopper knot (a double overhand), pulled snug with the lever level.
7. **Tension.** Tighten the two carrier screws evenly, a turn at a time, until the rope runs feel like a tight guitar string and the lever has no free play when you wiggle it. The carriers have 0.2 in (5 mm) of travel each way.
8. **Crank.** Slide the crank onto the shaft outside cheek A (flat under the grub screw) and tighten. Put the M4 bolt in the end hole with a nut on each side as the handle.
9. **Brake.** Press the dowel 0.24 in (6 mm) into the slider. Loop the middle of the muscle wire round an M3 × 12 mm screw in the slider's slot. Feed both wire ends through the spring and the hole in the tower's back wall, and out along the bar. Slide the slider (pin first) into the tower channel with the spring behind it. Bolt the tower to cheek B with 2 M3 × 20 mm screws so the pin lines up with the hole. Pull each wire end straight and clamp it under an M3 screw and ring terminal on the end post: tight, not stretched.
10. **Wiring the brake.** The two wire ends go to the MOSFET driver: + on one post screw, the driver's switched output on the other. Use a 6–7 V supply, or 12 V with PWM held at about 50%. **Never leave the wire on for more than a few seconds at full power while you test**; it gets hot (about 160°F) and can soften the PETG where it touches.

## Tests

| # | Test | How | Pass |
|---|---|---|---|
| 1 | Smooth | Turn the crank through the whole ±45° swing with no weight | No rubbing, the rope stays in its lanes, no slack spot |
| 2 | Ratio | Turn the crank exactly 1 full turn | The lever swings 72° (one fifth of a turn), so 5:1 |
| 3 | Play | Lever level, input held still: wiggle the lever end | Under 0.04 in (1 mm) of movement at the 6 in hole |
| 4 | Knee load | Hang **13 lb** on the 6 in hole (79 lb·in: a knee carrying his full 27 lb). Crank it up 2 in and down, 5 times | Lifts smoothly; the rope doesn't slip at the cross-hole or creep at the knots |
| 5 | Brake hold | Lever level, brake locked, crank let go. Hang 13 lb for 5 minutes | Doesn't move; nothing creaks or cracks |
| 6 | Brake margin | Brake locked, hang **20 lb** for 10 seconds | Holds |
| 7 | Release | With 13 lb hanging, hold the crank, power the wire | The pin pulls out in under a second; when the power goes off, it snaps back into the next slot as you turn the crank a little |
| 8 | Creep | Leave 13 lb on the brake overnight | Check rope tension in the morning: retighten the carrier screws a turn if it's slack |

Write down the crank force for test 4 (a luggage scale on the handle works): it tells us how much the capstan loses to friction before the servo goes on.

## After the test

Once it passes, the same input drum, rope, carriers and brake go into **test leg rev B**: twin-servo hip and knee capstans on the tube femur and tibia, lifting 27 lb on one leg.


## Views

Labeled renders of the assembled test joint (the rope is blue). The long brake bar runs out from the brake-side cheek to hold the 7 in muscle wire strands at full length.

| | |
|---|---|
| ![Front 3/4](img/capstan-view-iso_front.png) | ![Back 3/4](img/capstan-view-iso_back.png) |
| ![Side](img/capstan-view-side.png) | ![End](img/capstan-view-end.png) |
| ![Top](img/capstan-view-top.png) | ![Exploded](img/capstan-view-exploded.png) |
