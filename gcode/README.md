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

PLA fit-check version: `pla/PLA_DOCK_PORT.gcode`.

## Capstan test joint
One knee-size 5:1 capstan (Dyneema rope) with its nitinol brake and a 6 in lever; see `docs/capstan-test.md`.

| File | Material | Time | Filament |
|---|---|---|---|
| SK_CAPSTAN_A_FRAME.gcode | PETG | ~14.5 h | ~7.5 oz (213 g) |
| SK_CAPSTAN_B_DRUMS.gcode | PETG | ~11.6 h | ~5.3 oz (150 g) |
| SK_CAPSTAN_C_LEVER_BRAKE.gcode | PETG | ~7.1 h | ~3.4 oz (95 g) |

PETG settings as above, with 40% gyroid (30% for the frame) because the drums and lever carry the joint load. No supports: horizontal holes have pointed tops. Checked: every move inside the bed, max Z matches the tallest part (4.1 in frame), heaters off at the end, header filled in, every part on a plate at least 0.2 in from its neighbors.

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
