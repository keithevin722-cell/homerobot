# Test wheel-leg (prototype 1, v2: snap-fit)

Goal: prove the fits, the snap-together build, the wheel drive and the leg motion of one simplified limb (hip + knee + wheel), and that it can place its foot on a step up to 8.3 in rise.

**This is rev A, with the servos driving the joints directly.** That's fine for fits and motion, but too weak to carry his weight on stairs. The full-strength leg is **test leg rev B**: 5:1 rope capstans with nitinol brakes at the hip and knee, after the [capstan test joint](capstan-test.md) passes ([strength.md](strength.md)).
The full limb adds hip yaw, a wrist, a telescoping forearm, and the flip-up wheel-hand with four fingers. Those come after this test passes.

## Print (CR-6 SE)
Ready-to-print G-code (v2) is in `gcode/` (see `gcode/README.md`); STLs are in `stl/`.
| Part | Material | Notes |
|---|---|---|
| hip_bracket | PETG | servo cradle: the hip servo drops in and two flex hooks snap over its ears |
| femur | PETG | print flat; knee servo snaps into the same kind of cradle at the far end |
| tibia | PETG | print flat; the wheel motor slides in from the back and a roof tongue clicks behind it |
| wheel | PETG | spoked hub; presses onto the 0.12 in (3 mm) D-shaft (grub screw optional) |
| tire | TPU 95A | 0.04 in stretch fit on the hub; slow (0.8 in/s), no retraction |

PETG: 240 °C / bed 80 °C, 0.008 in (0.2 mm) layers, 4 walls, 25% gyroid. Total about 121 g PETG + 12 g TPU and about 10 h of printing.
All parts are sized for after they cool and use the allowances in `docs/fits.md`.

**Snap-together (v2):** both servos snap in (the ear screw holes are still there as an optional backup), and the motor snaps in. Only the servo horn screws remain, because they carry the joint torque.
**Already printed v1 parts?** They still work: hold the servos with M3 self-tapping screws through the ears, and glue or zip-tie the motor.
To change dimensions, edit `cad/build_stl.py` (manifold3d) and run `cd cad && python3 build_stl.py ../stl`.

## Parts for one leg
- 2× Feetech STS3215 serial-bus servo (1.78 × 0.97 × 1.38 in) + a bus driver board
- 1× Pololu micro metal gearmotor (0.12 in / 3 mm D shaft, 12 V, ~100–200 RPM) + DRV8833 motor driver
- ESP32 dev board, 12 V supply or a 4S pack with a 12 V buck converter, M3 screws (horn screws go in the radial slots)

## Test plan
1. Snap a servo into the hip bracket first: press it straight down until both hooks click over the ears. To release it, push the hooks outward with a fingernail. If anything is tight or loose, measure it and update `cad/build_stl.py`.
2. Mount the hip bracket to a board with the leg hanging free. Sweep the hip and knee, and check the range and that nothing collides.
3. Hang a light weight (about 1 lb) at the wheel and check that the servos hold position without overheating. Rev A isn't meant to carry stair loads; that's rev B's job.
4. Place an 8.3 in block: script the step trajectory. The foot must land fully on top.
5. Drive the wheel on carpet and wood. Check grip and stall current.
