# Test wheel-leg (prototype 1)

Goal: prove that a simplified version of one of Skitter's six base limbs (hip + knee + wheel) can carry its share of the body and place its foot on a step up to 210 mm rise.
The full limb adds hip yaw, a wrist, a telescoping forearm, and the flip-up wheel-hand with four fingers. Those come after this test passes.

## Print (CR-6 SE)
Ready-to-print G-code is in `gcode/` (see `gcode/README.md`); STLs are in `stl/`.
| Part | Material | Notes |
|---|---|---|
| hip_bracket | PETG | holds the hip servo by its ears; weight-saving side windows |
| femur | PETG | print flat |
| tibia | PETG | print flat; wheel motor pocket at the end |
| wheel | PETG | spoked hub, 3 mm D-shaft bore |
| tire | TPU 95A | 1 mm stretch fit on the hub; slow (20 mm/s), no retraction |

PETG: 240 °C / bed 80 °C, 0.2 mm, 4 walls, 25% gyroid. Total about 101 g PETG and about 8.5 h of printing.
To change dimensions, edit `cad/build_stl.py` (manifold3d) and re-run it. `cad/test_leg.scad` is the original OpenSCAD reference.

## Parts for one leg
- 2× Feetech STS3215 serial-bus servo (45.2 × 24.7 × 35 mm) + a bus driver board
- 1× Pololu micro metal gearmotor (3 mm D shaft, 12 V, ~100–200 RPM) + DRV8833 motor driver
- ESP32 dev board, 12 V supply or a 4S pack with a 12 V buck converter, M3 screws (horn screws go in the radial slots)

## Test plan
1. Test-fit a servo in the hip bracket first. If anything is tight or loose, measure it and update `cad/build_stl.py`.
2. Mount the hip bracket to a board with the leg hanging free. Sweep the hip and knee, and check the range and that nothing collides.
3. Add a 0.65 kg weight (about 1/6 of the robot, since he stands on up to six limbs) above the hip. Check that the servos hold position without overheating.
4. Place a 210 mm block: script the step trajectory. The foot must land fully on top.
5. Drive the wheel on carpet and wood. Check grip and stall current.
