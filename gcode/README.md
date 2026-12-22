# G-code for the CR-6 SE

Printed parts carry their part number, sunk into the bottom face (see `docs/part-numbers.md`). Re-sliced Dec 17, 2026.

## Test leg (prototype 1, v2 snap-fit)
All files are v2: sized for after cooling and snap-together (see `docs/fits.md`). If you already printed v1 parts, they still work with screws.

Copy these to the SD card and print from the printer's menu. Run the printer's auto-level first.

| File | Material | Time | Weight |
|---|---|---|---|
| SK_HIP.gcode | PETG | ~2.5 h | ~31 g |
| SK_FEMUR.gcode | PETG | ~3.6 h | ~46 g |
| SK_TIBIA.gcode | PETG | ~1.7 h | ~22 g |
| SK_WHEEL.gcode | PETG | ~2.1 h | ~29 g |
| SK_TIRE_TPU.gcode | TPU 95A | ~1.0 h | ~12 g |

PETG: 240°C / bed 80°C, 0.008 in (0.2 mm) layers, 4 walls, 4 top/bottom, 25% gyroid, 1.8 in/s (45 mm/s).
TPU: 225°C / bed 50°C, 0.008 in (0.2 mm) layers, 3 walls, 20% gyroid, 0.8 in/s (20 mm/s), retraction off.

Checked: every move inside the 235 × 235 bed, max Z matches each part, heaters off at the end, header time/filament/bounds filled in.
Servo pockets: Feetech STS3215 (1.78 × 0.97 × 1.38 in). Horn holes are radial slots for the M3 horn screws (fit bolt circles 0.43–0.79 in).
Wheel: 0.12 in (3 mm) D-shaft bore for a Pololu micro metal gearmotor; tire is a 0.04 in stretch fit on the hub.

## Valve + duct test (prototype 2)
Prints the vacuum test pieces; see `docs/valve-test.md` for assembly and tests.

| File | Material | Time | Weight |
|---|---|---|---|
| SK_VALVE_TEST_PETG.gcode | PETG | ~8.0 h | ~104 g |
| SK_VALVE_TEST_TPU.gcode (v2) | TPU 95A | ~14 min | ~2 g |
| SK_PINCH_TUBE_TPU.gcode | TPU 95A | ~27 min | ~3 g |

Same PETG and TPU settings as above, except the two valve-test TPU files: v1 printed the parts 0.3 in apart and TPU strings fused them, so v2 spreads the wiper, duckbill and 2 seal rings at least 1.1 in apart, moves the 2.4 in pinch tube to its own file (with a brim), and adds light retraction (0.04 in / 1 mm) with travel kept inside each part. Checked: every move inside the bed, max Z matches the tallest part (3.5 in duct and 2.4 in tube), heaters off at the end, header filled in.

## Dock port test
Checks that COMET's base ports seal on the dock and don't drip when he leaves; see `docs/dock.md`.

| File | Material | Time | Weight |
|---|---|---|---|
| SK_DOCK_PORT_PETG.gcode | PETG | ~7.7 h | ~103 g |
| SK_DOCK_PORT_TPU.gcode | TPU 95A | ~17 min | ~3 g |


## Capstan test joint
One knee-size 5:1 capstan (Dyneema rope) with its nitinol brake and a 6 in lever; see `docs/capstan-test.md`.

One part (or one small set) per file, so a failed print wastes little. Print them in this order: the small parts first, so you can check the bearing fits before the long frame.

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

PETG settings as above, with 40% gyroid (30% for the frame) because the drums and lever carry the joint load. No supports: horizontal holes have pointed tops. Checked: every move inside the bed, max Z matches the tallest part (4.1 in frame), heaters off at the end, header filled in, small sets spaced at least 0.47 in apart. Files 6–8 were resliced Dec 19 to cut PETG stringing: 235°C after the first layer and a retract before any travel longer than 0.4 in (10 mm).

## Belt test joint
The belt version of the capstan test (Gates 3 mm GT belt, 15 mm wide, keeper plate); see `docs/belt-test.md`. Carriers, crank, slider, axle caps, lever and brake tower are shared with the capstan test.

| File | Material | Time | Filament |
|---|---|---|---|
| SK_BELT_1_IN_COG.gcode | PETG | ~3.2 h | ~1.2 oz (34 g) |
| SK_BELT_2_KEEPER.gcode | PETG | ~17 min | ~0.1 oz (3 g) |
| SK_BELT_3_LOCK_COLLAR.gcode | PETG | ~2.9 h | ~1.1 oz (31 g) |
| SK_BELT_4_OUT_PULLEY.gcode | PETG | ~4.7 h | ~2.0 oz (56 g) |
| SK_BELT_5_FRAME.gcode | PETG | ~17.8 h | ~9.0 oz (256 g) |

Same PETG settings, 40% gyroid (30% frame), no supports, with the same anti-stringing travel as capstan files 6–8. Checked: every move inside the bed, heaters off at the end, header filled in.

## Arm worm-drive test + wheel pad cap
See `docs/arm-test.md`.

| File | Material | Time | Weight |
|---|---|---|---|
| SK_ARM_WORM_HALVES_QUICK.gcode | PETG | ~53 min | ~0.3 oz (9 g) |
| SK_ARM_WORM_TEST.gcode (v2.1) | PETG | ~7.5 h | ~3.2 oz (91 g) |
| SK_PAD_CAP_TPU.gcode | TPU 95A | ~43 min | ~0.3 oz (8 g) |

All files sliced with the first layer pulled in 0.006 in (0.15 mm, `xy_offset_layer_0`) to stop elephant's foot spoiling the fits.

## Limb port test (twist-lock, rev A)

| File | Material | Time | Filament |
|---|---|---|---|
| SK_LIMB_PORT_TEST.gcode | PETG | ~6.3 h | ~2.9 oz (81 g) |

Socket, plug, blank cap and lock pin. See `docs/limb-port.md` for what to check.


**Frame reprint (Dec 20):** the first frame warped about 1/4 in at a corner in a 55°F room. `SK_CAP_8_FRAME` is now sliced with an 8 mm brim, an 85°C bed and the part fan capped at 30–50%. Use glue stick on the bed and cover the printer (a cardboard box works) to keep it warm.

**Cleaner first layers (Dec 22):** part numbers are now cut into each part's **top** face instead of the bed face; letters in the first layer printed messy and cut down bed grip. All capstan and belt G-code is resliced with a 5 mm brim, a slow first layer (15 mm/s), an 85°C bed and the part fan at 40%. Use glue stick on the bed for PETG. Shrink compensation stays at 0.3% XY, since the 608 press fit and carrier slides fit as printed.
