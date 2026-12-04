# Test wheel-leg (prototype 1)

Goal: prove one 2-DOF leg + wheel can lift its share of the body and place the foot on a step up to 210 mm rise.

## Print (CR-6 SE)
| Part | Material | Notes |
|---|---|---|
| hip_bracket | PETG | 40% infill, 4 walls |
| femur | PETG | 40% infill, 4 walls, print flat |
| tibia | PETG | 40% infill, 4 walls, print flat |
| wheel | PETG | 30% infill |
| tire | TPU 95A | 20% infill, slow (20 mm/s) |

Export: open `cad/test_leg.scad`, set `part = "femur"` (etc.), F6, Export STL.
**Measure your servo and N20 motor first** and update the dimensions at the top of the file.

## Parts for one leg
- 2× serial-bus servo, ~30–35 kg·cm (STS3215-class) + driver board
- 1× N20 gear motor (12V, ~100–200 RPM) + small motor driver (DRV8833)
- ESP32 dev board, 12V supply or 3S/4S pack, M2/M3 screws

## Test plan
1. Mount hip bracket to a board; leg hanging free. Sweep hip + knee, check range and no collisions.
2. Add a 0.9 kg weight (¼ of robot) above the hip; check servos hold position without overheating.
3. Place a 210 mm block: script the step trajectory, foot must land fully on top.
4. Drive the wheel on carpet + wood; check grip and stall current.
