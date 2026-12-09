# G-code for the CR-6 SE

## Test leg (prototype 1, v2 snap-fit)
All files are v2: sized for after cooling and snap-together (see `docs/fits.md`). If you already printed v1 parts, they still work with screws.

Copy these to the SD card and print from the printer's menu. Run the printer's auto-level first.

| File | Material | Time | Weight |
|---|---|---|---|
| SK_HIP.gcode | PETG | ~2.4 h | ~30 g |
| SK_FEMUR.gcode | PETG | ~3.3 h | ~43 g |
| SK_TIBIA.gcode | PETG | ~1.5 h | ~20 g |
| SK_WHEEL.gcode | PETG | ~2.0 h | ~28 g |
| SK_TIRE_TPU.gcode | TPU 95A | ~1.0 h | ~12 g |

PETG: 240°C / bed 80°C, 0.2 mm, 4 walls, 4 top/bottom, 25% gyroid, 45 mm/s.
TPU: 225°C / bed 50°C, 0.2 mm, 3 walls, 20% gyroid, 20 mm/s, retraction off.

Checked: every move inside the 235 × 235 bed, max Z matches each part, heaters off at the end, header time/filament/bounds filled in.
Servo pockets: Feetech STS3215 (45.2 × 24.7 × 35 mm). Horn holes are radial slots for the M3 horn screws (fit bolt circles 11–20 mm).
Wheel: 3 mm D-shaft bore for a Pololu micro metal gearmotor; tire is a 1 mm stretch fit on the hub.

## Valve + duct test (prototype 2)
Prints the vacuum test pieces; see `docs/valve-test.md` for assembly and tests.

| File | Material | Time | Weight |
|---|---|---|---|
| SK_VALVE_TEST_PETG.gcode | PETG | ~7.7 h | ~101 g |
| SK_VALVE_TEST_TPU.gcode | TPU 95A | ~36 min | ~5 g |

Same PETG and TPU settings as above. Checked: every move inside the bed, max Z matches the tallest part (90 mm duct and 60 mm tube), heaters off at the end, header filled in.

## Dock port test
Checks that COMET's base ports seal on the dock and don't drip when he leaves; see `docs/dock.md`.

| File | Material | Time | Weight |
|---|---|---|---|
| SK_DOCK_PORT_PETG.gcode | PETG | ~6.9 h | ~95 g |
| SK_DOCK_PORT_TPU.gcode | TPU 95A | ~17 min | ~3 g |

PLA fit-check version: `pla/PLA_DOCK_PORT.gcode`.

All files sliced with the first layer pulled in 0.15 mm (`xy_offset_layer_0`) to stop elephant's foot spoiling the fits.
