# COMET build status

Where every part stands, as of Dec 18, 2026. Update this page as parts print, fit and get signed off.

**What the levels mean**
- **Final:** the design is locked; the part is printed, tested and goes on the real robot.
- **Test part:** a real, printable design used to prove a fit or mechanism. It may change after testing.
- **Concept:** an idea, a sketch or a 3D-view shape only. No printable CAD yet.

**Final parts so far: none.** Every printed part is still a test part. The first parts that can become final are the wheel and tire, once the test leg drives.

## 1. Printed and ready to assemble

- [x] `C-LG104` Wheel-hand wheel (PETG), printed Dec 11
- [x] `C-LG105` Wheel-hand tire (TPU), printed Dec 11, fits the wheel
- [x] `C-LG101` Test leg hip bracket (PETG), printed Dec 13 (before part number stamps)
- [x] `C-LG102` Test leg femur with snap-in knee servo cradle (PETG), printed Dec 13
- [x] `C-DK401` Dock port test, COMET side (PETG), printed Dec 13
- [x] `C-DK402` Dock port test, dock side (PETG), printed Dec 13

- [x] Arm gear test v2 (`SK_ARM_WORM_TEST`): `C-AR201` base, `C-AR202` / `C-AR203` worm halves, `C-AR204` wheel, `C-AR205` spacer, `C-AR206` pin, printed Dec 18. Next: glue the worm halves and assemble ([arm-test.md](arm-test.md))

Test leg assembly is waiting on: `C-LG103` tibia (not printed yet), plus the servos, wheel motor and servo driver (bought parts, see section 4).

## 2. Printing now

- Nothing printing. Next print: limb port test rev A.

## 3. Designed, G-code ready, not printed (or not confirmed)

- [ ] `C-LG103` Test leg tibia (`SK_TIBIA`, 1.7 h)
- [ ] `C-LG106` Wheel pad cap, TPU (`SK_PAD_CAP_TPU`)
- [ ] Limb port test rev A (`SK_LIMB_PORT_TEST`, 6.3 h): `S-LP101` socket, `S-LP102` plug, `S-LP103` cap, `S-LP104` lock pin. **Next print**
- [ ] Valve test, TPU seals (`SK_VALVE_TEST_TPU` v2 + `SK_PINCH_TUBE_TPU`): v1 printed too close together and was thrown out Dec 18; v2 spaces them out
- [ ] Valve test, PETG parts (`SK_VALVE_TEST_PETG`, 8.0 h): `C-VT301`–`C-VT312`
- [ ] `C-DK403` Dock nozzle face ring, TPU (`SK_DOCK_PORT_TPU`)
- [ ] **Capstan test joint** ([capstan-test.md](capstan-test.md)), 8 small PETG files, about 33 h and 1 lb of PETG: `SK_CAP_1_IN_DRUM` → `SK_CAP_8_FRAME`. `SK_CAP_1_IN_DRUM`, `SK_CAP_2_CARRIERS` (v2, 608 bearings), `SK_CAP_3_SLIDER_CAPS` and `SK_CAP_4_CRANK` printed Dec 19; `SK_CAP_5_OUT_DRUM` printed Dec 20 with two 608s pressed in; `SK_CAP_6_LEVER` and `SK_CAP_7_BRAKE_BAR` printed Dec 20; `SK_CAP_8_FRAME` printed Dec 21 (reprint with brim after the first warped). **All 8 capstan test parts are printed.** Next: dry test-fit, then assembly when the rope, muscle wire, spring, dowel pin and 8 mm rod arrive
- [ ] **Belt test joint** ([belt-test.md](belt-test.md)): the same joint with a Gates 3 mm GT belt (15 mm wide) and keeper plate, to compare with the capstan. 5 PETG files (`SK_BELT_1_IN_COG` → `SK_BELT_5_FRAME`), shares the capstan test's carriers, crank, slider, caps, lever and brake tower.

## 4. Bought parts

Full list of what's on hand: [inventory](inventory.md).

**Have (Dec 18, 2026, Micro Center):**
- [x] Inland PETG+ white, 1 kg × 3 ($13.99 each): covers `C-B0006` (PETG filament). Prints with our PETG settings (240°C, 80°C bed).
- [x] Inland TPU black, 1 kg × 1 ($24.99): covers `C-B0007` (TPU filament). Box says 215–230°C; our TPU G-code prints at 225°C.
- [x] Adafruit DRV8833 motor driver × 1 ($5.99): `C-B0004`, for the test leg's wheel motor.

**Still to buy for the test leg:** STS3215 servos (`C-B0001`), Waveshare servo driver (`C-B0002`), Pololu wheel motor (`C-B0003`), 12V 5A supply (`C-B0005`), XT60 connectors (`C-B0008`), M3 screws and wire (`C-B0009`). For the capstan test joint: Dyneema rope (`C-B0108`), muscle wire (`C-B0109`), one MOSFET driver (`C-B0110`), 608 bearings (`C-B0105`, 20 on hand), 8 mm steel rod (`C-B0107`), a brake spring and 3 mm dowel pins (`C-B0113`, `C-B0114`). The GT2 pulleys and belts (`C-B0100`–`C-B0104`) are dropped: don't buy them.

- [ ] Everything else on the [parts list](../app/parts.html): 73 core parts plus 33 attachment parts. Tell Claude what arrives and it gets checked off here.

## 5. Tests to pass before a part can go final

- [ ] Test leg: hip, knee and wheel move on the servo bus; the wheel drives
- [ ] Capstan test joint: 5:1 capstan + nitinol brake on the bench ([capstan-test.md](capstan-test.md))
- [ ] Test leg rev B: twin-servo hip and knee capstans with brakes; lifts 27 lb at the foot in the stair pose (5 lifts), holds 13 lb for 5 min on the brakes, 35 lb for 10 s
- [x] Arm gear test (dry fit): the worm drives the wheel smoothly and self-locks under a hard push (Dec 18). Still to do: glued worm and hanging-weight test
- [ ] Limb port rev A: twists in and locks, holds weight, pogo pins touch only when locked
- [ ] Valve test: the pinch valve seals and the selector switches air between ducts
- [ ] Segment joint test: air and water seals hold
- [ ] Dock port test: COMET side and dock side line up and seal

## 6. Concept only (no printable CAD yet)

**Body**
- [ ] Squircle outer shell, 4 telescoping rings and winch
- [ ] Face screen and eye module, light lines, gold pinstripe and nameplate
- [ ] Inner shells (Home, Floors only, Garden with mower deck, Deck, Snow) and their mounting rails

**Limbs**
- [ ] Full leg: telescoping forearm (+6–8 in), wrist, wheel-hand fingers (grab mode)
- [ ] Strong legs for stairs fully loaded (~27 lb): 5:1 capstan drives (Dyneema rope) at every hip and knee, twin servos on each hip, a nitinol brake on every hip and knee, 608 bearings throughout, 1/2 in aluminum tube in each femur and tibia ([strength.md](strength.md)). Capstan test joint first, then test leg rev B: lift 27 lb on one leg
- [ ] Air and water channels inside the legs, selector valve in the body
- [ ] Limb port rev B: powered lock collar and spring latch
- [ ] Tower arms (2), full size, now pop out of 2 top ports: the arm gear test only proves the shoulder worm; elbow and swivel are now capstans with nitinol brakes
- [ ] Top tools: leaf blower nozzle, seed and fertilizer spreader
- [ ] Hidden headlights in the tower arm tips: LED, flush white cover, driver
- [ ] Touch and weight sensing: fingertip force pads in all 8 hands, a sensor board per hand, load cells in the tower arm wrists

**Setup modules**
- [ ] Wheel pod, caster, track pod
- [ ] Weed-picking hand, string trimmer, scrub brush, spray nozzle
- [ ] Mower deck with a full belly shroud (garden inner shell): blade, motor, brake, guard lip, drain slots
- [ ] Mini snowblower, locks into both front ports: housing, auger, turning chute, motor; cold-weather battery and heater
- [ ] Snow sweeper, 2 arms in both front ports holding a spinning brush: brush, hood, gearmotor
- [ ] Self-wash: wash tray with drain, spray wand, rinsing in the parts rack, spray-proof sealing (IPX5 target)
- [ ] Long-reach wand (30–72 in, 3 stages) and its stand

**Dock**
- [ ] Full dock: charging, bin emptying, water bay (tank and plumbed modules)
- [ ] Parts rack for self-swapping modules, inner-shell swap arm

**Electronics and software**
- [ ] Wiring, battery pack, power board
- [ ] Firmware for the test leg (the `firmware/` folder is empty)
- [ ] Brain software: mapping, navigation, stairs, voice (the `ros2/` folder is empty)
- [x] Web control app and 3D model pages (working mockups, not connected to a robot yet)
