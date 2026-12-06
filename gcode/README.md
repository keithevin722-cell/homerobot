# G-code for the test leg (Creality CR-6 SE)

Copy these to the SD card and print from the printer's menu. Run the printer's auto-level first.

| File | Material | Time | Weight |
|---|---|---|---|
| SK_HIP.gcode | PETG | ~2.2 h | ~29 g |
| SK_FEMUR.gcode | PETG | ~1.9 h | ~25 g |
| SK_TIBIA.gcode | PETG | ~1.4 h | ~19 g |
| SK_WHEEL.gcode | PETG | ~2.0 h | ~28 g |
| SK_TIRE_TPU.gcode | TPU 95A | ~1.0 h | ~13 g |

PETG: 240°C / bed 80°C, 0.2 mm, 4 walls, 4 top/bottom, 25% gyroid, 45 mm/s.
TPU: 225°C / bed 50°C, 0.2 mm, 3 walls, 20% gyroid, 20 mm/s, retraction off.

Checked: every move inside the 235 × 235 bed, max Z matches each part, heaters off at the end, header time/filament/bounds filled in.
Servo pockets: Feetech STS3215 (45.2 × 24.7 × 35 mm). Horn holes are radial slots for the M3 horn screws (fit bolt circles 11–20 mm).
Wheel: 3 mm D-shaft bore for a Pololu micro metal gearmotor; tire is a 1 mm stretch fit on the hub.
