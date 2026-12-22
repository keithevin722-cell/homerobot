# Build log

## Dec 11, 2026: first real part
![First printed wheel: white PETG spoked rim with a black TPU tire](photos/2026-12-11-first-wheel.jpg)

The test-leg wheel (`SK_WHEEL`, PETG) and tire (`SK_TIRE_TPU`, TPU 95A), printed on the CR-6 SE. The tire stretched on and sits snug and even on the rim. The spokes and treads came out clean, with a little stringing (normal for TPU and PETG, cleaned up with a heat gun).

## Dec 13, 2026: leg parts and dock port test
![Printed PETG parts: femur with knee-servo cradle, hip bracket, wheel with TPU tire, and the two dock port test plates](photos/2026-12-13-leg-and-dock-parts.jpg)

In PETG: the femur (with its snap-in knee-servo cradle), the hip bracket, the wheel (with its TPU tire) and both dock port test plates. The snap hooks on the servo cradles, the hose barbs and the nozzle face-ring grooves all printed cleanly, with only light stringing. Along the way, a loose hotend on the printer was found and re-secured; it had been causing a messy first layer.

![The printer running SK_VALVE_TEST_TPU at 225 °C nozzle and 50 °C bed](photos/2026-12-13-tpu-printing.jpg)

Next on the printer: the TPU seals for the valve test (`SK_VALVE_TEST_TPU`).

## Dec 17, 2026: arm gear test, first try failed
![The first arm gear test print: the base and snap pin came out, but the worm and the axle walls turned into spaghetti](photos/2026-12-17-arm-test-v1-failed.jpg)

The base, bearing blocks and snap pin printed fine. The worm was laid on its side, so the threads underneath had nothing to print on and turned to spaghetti; the nozzle then dragged the mess into the other parts. The wheel's hub also stuck out below the teeth, which left the teeth and lever starting in mid-air.

Fixed in v2 (`SK_ARM_WORM_TEST`, reprint): the worm now prints as two halves, cut face down, glued and lined up with 3 filament pins; the wheel's hub is on one side only so it prints flat (a loose spacer ring makes up the rest); the axle walls are thicker (0.24 in) with gussets. Everything prints flat with no supports.

## Dec 18, 2026: arm gear test v2 printed
![Arm gear test v2 on the bed: two worm halves, the 20-tooth wheel with its lever, the base with its axle walls, the spacer ring and the snap pin](photos/2026-12-18-arm-test-v2.jpg)

The v2 fixes worked. The worm halves printed cut face down with clean threads and pin holes, the wheel's teeth came out sharp because the hub is only on one side, and the thicker axle walls with gussets printed standing up with no sagging. Light stringing only. The two worm halves printed with their crank flanges touching, so they may need a knife to separate. Next: glue the worm halves on filament pins and assemble ([arm-test.md](arm-test.md)).

## Dec 18, 2026: arm gear test, first dry fit
![Arm gear test assembled dry: lever up, wheel meshed with the worm](photos/2026-12-18-arm-test-assembled.jpg)
![Close-up of the wheel teeth sitting in the worm thread](photos/2026-12-18-arm-test-mesh.jpg)

Assembled with no glue or pins to check the fit first. The v2 pin holes were too small for 1.75 mm filament (v2.1 makes them 2.2 mm), and the worm halves printed with their flanges touching (v2.1 spaces them apart); a fresh pair is printing from `SK_ARM_WORM_HALVES_QUICK`.

- **Mesh:** good. Very little play between the gear teeth.
- **Play at the lever:** comes from the worm sliding side to side in its bearing blocks (end float), not from the gears.
- **Self-lock:** with the worm held from sliding, pushing hard on the lever by hand did not drive the worm backward. It feels strong, even unglued.
- **For the real arm:** add thrust shoulders or small flanged bearings on both sides of the worm, so the base takes the sideways push from the load instead of the servo's output shaft.
- **Next:** glue and pin the new halves, then the hanging-weight test (1 lb up to 5.5 lb on the outer hole).

## Dec 18, 2026: Micro Center run
![3 spools of Inland PETG+ white, 1 spool of Inland TPU black, and an Adafruit DRV8833 motor driver](photos/2026-12-18-micro-center.jpg)

3 × Inland PETG+ white 1 kg ($13.99 each), 1 × Inland TPU black 1 kg ($24.99) and 1 × Adafruit DRV8833 ($5.99): about $72 before tax. The PETG+ prints with our existing PETG settings. Keep the unopened spools sealed so they stay dry.

## Dec 18, 2026: valve test TPU parts scrapped
The TPU valve test parts from Dec 13 (wiper, pinch tube, duckbill, 2 seal rings) printed too close together and fused, so they went in the trash. The only TPU part on hand is the tire on its wheel. Cause: parts only 0.3 in apart, retraction off (so every move between parts dragged a TPU string), and a thin 2.4 in pinch tube wobbling next to them. Fixed in `SK_VALVE_TEST_TPU` v2 (parts at least 1.1 in apart, light retraction, travel kept inside each part) and a separate `SK_PINCH_TUBE_TPU` with a brim.

## Dec 18, 2026: legs and arms switch to capstan drives with nitinol brakes
GT2 belts can't carry COMET's joint torque (the hip belt would see about 20 times its rated pull), so every hip and knee, and each tower arm elbow and swivel, now runs through a 5:1 capstan: 1.5 mm Dyneema rope on printed drums, no teeth to strip and no play. Each hip gets a second servo (40 servos in all). Every one of those joints gets a nitinol brake: a spring pushes a steel pin into a lock disc so the joint holds with the power off, and two thin nitinol muscle wires pull it out to move. With the honest weight of all the axles and bearings he's about 26 lb, and one leg still lifts all of it with a 1.58× margin. The GT2 parts (`C-B0059`, `C-B0100`–`C-B0104`) are dropped. First step: the capstan test joint, 3 PETG plates (see [capstan-test.md](capstan-test.md)).

## Dec 19, 2026: capstan input drum printed
First capstan test part, `SK_CAP_1_IN_DRUM` (`C-CP104`), printed clean in PETG.

![Capstan input drum](photos/2026-12-19-capstan-in-drum.jpg)

The input drum's bed face came out rough (first layer not squished), so the Z offset went from 0.50 to 0.40 mm. The bearing carriers (`C-CP105`) printed next with flat, smooth flanges.

![Capstan bearing carriers](photos/2026-12-19-capstan-carriers.jpg)

## Dec 19, 2026: belt test joint drawn
A second test joint to compare with the capstan: a store-bought Gates PowerGrip GT3 belt (3 mm pitch, 15 mm wide, 360 mm loop) at 5:1, with a keeper plate round the small cog and the same sliding-carrier tensioner, brake and lever. Store-bought belt, because a printed belt can't carry the load. See [belt-test.md](belt-test.md).

## Dec 19, 2026: 608 bearings everywhere
Keith has a 20-pack of sealed 608-2RS bearings, and they're cheap, so every joint now uses 608s, including the capstan and belt input shafts (the 688ZZ, `C-B0112`, is dropped). The carriers grew to hold them (reprint `SK_CAP_2_CARRIERS`); the frames' windows and the brake tower changed to suit, before either frame was printed. The extra bearing weight brings him to about 27 lb; one leg still lifts it all with a 1.54× margin.

Carriers v2 for 608 bearings printed clean after re-leveling on freshly cleaned glass (Z offset now 0.35 mm). The crank printed too.

![Carriers v2](photos/2026-12-19-capstan-carriers-608.jpg)

608 bearings pressed into both carriers: they seat flush, so the 22 mm press fit (fits.py PRESS) works on this printer.

![608s in the carriers](photos/2026-12-19-carriers-608-pressed.jpg)


## 2026-12-19: Stringing on the output drum

`SK_CAP_5_OUT_DRUM` showed fine PETG hairs inside its holes on the first layers. A check of the G-code found no travel moves over the holes: the hairs were ooze from long travel moves with no retract. The remaining files (capstan 6–8 and belt 1–5) were resliced at 235°C after the first layer, with a retract before any travel longer than 0.4 in (10 mm). Each adds about 10% to print time. The drum print kept going; its strings pull out by hand.

## 2026-12-19: Tower arm elbow gets a full round drum

To fold flat into the top deck, each tower arm's elbow bends about 170°. The half-circle capstan sector only gave about 160° once the rope anchors took their room, so the elbow output is now a full round 3.39 in drum (still 4:1), which swings about 300°. Updated in the design and strength docs and the 3D model.

## 2026-12-19: Mood underglow, face headlights, caution light

- **Mood underglow:** an IP65 WS2812B strip (C-B0117) round the underside of the base lights the floor in his eye color.
- **Face headlights:** two 3W LEDs in slits beside the screen, on FemtoBuck drivers (C-B0118), so he has headlights in setups with no tower arms. The LEDs come from the same SparkFun 5-pack as the arm headlights.
- **Caution light:** an amber dome on the top deck with a NeoPixel Jewel inside (C-B0119) blinks yellow while he moves.
- All three are in both 3D models (try the Headlights button), the design and character docs, and the parts list (full robot now $4,176.89).
- Also fixed the parts list's Where-to-buy links from the tower arm servo down: an earlier row delete had left each link one row off (two rows off further down) in the Excel file and the parts page. The Claude Sheet was already right.

## 2026-12-20: Output drum printed

`SK_CAP_5_OUT_DRUM` came off the bed clean, apart from PETG strings in the six windows, which pulled out by hand. The top face has a few rough spots, which are only cosmetic. Two 608-2RS bearings pressed into the hub, one from each side, and they spin freely. Next: `SK_CAP_6_LEVER`, resliced to cut stringing.

![Output drum with a 608 pressed into the hub](photos/2026-12-20-capstan-out-drum.jpg)
![Output drum, other side](photos/2026-12-20-capstan-out-drum-2.jpg)

## 2026-12-20: Mud shoes and a Mud demo

The wheel-hands gain fold-out mud shoes. In pad mode the wrist turns each wheel flat, and the wheel motor (free to work, since the wheel can't roll) turns a cam ring that swings eight TPU petals out from the wheel face into a ring about 4.2 in across. Standing on three feet, he presses down at about 0.6 psi, like a snowshoe. The new **Mud demo** in the 3D model shows him drive into mud, get stuck, switch to shoes, walk out leaving prints, then fold them and roll on.

## 2026-12-20: Lever printed

`SK_CAP_6_LEVER` came out clean with the resliced settings (235°C, retract on long moves). There's much less stringing than on the drum: just a few hairs in the slots, which pull out. All four bolt holes and the hub hole are open. Next: `SK_CAP_7_BRAKE_BAR`.

![Lever, top](photos/2026-12-20-capstan-lever.jpg)
![Lever, bed side with part number](photos/2026-12-20-capstan-lever-2.jpg)

## 2026-12-20: Hollow joint axles for wiring

Idea from TQ's RoboDrive whitepaper (hollow joints for cable routing). The output axle of every capstan joint is now a hollow 8 mm OD × 1 mm wall 304 stainless tube with a 6 mm bore, still fitting the 608 bearings, so servo and sensor wires pass through the joint pivot. Strength at worst load (stall plus full leg load) drops from 5.2× with solid rod to 2.1×, which is still fine. Input shafts stay solid (they need the filed flat for the grub screws). Added C-B0120 (5 tubes, about $50, estimate). The capstan test joint can keep its solid rod.

## 2026-12-20: Brake bar printed

`SK_CAP_7_BRAKE_BAR` finished in 6 h 13 min (the slicer estimate was 4.6 h). The tower, channel and screw holes all came out clean. Next is `SK_CAP_8_FRAME` (about 14.6 h), the last part of the capstan test joint.

![Brake bar on the bed](photos/2026-12-20-capstan-brake-bar.jpg)

## 2026-12-20: Frame warped, resliced

The first `SK_CAP_8_FRAME` print lifted almost 1/4 in at a corner of the 6 mm base, about 4 hours in, with the room at 55°F. It was stopped. The frame is resliced with an 8 mm brim, an 85°C bed and less part cooling (30–50%), still about 14.7 h and 211 g. For the reprint: glue stick on the bed, the printer covered with a box to hold heat, and the part left to cool on the bed before it comes off.

## 2026-12-21: Frame printed, all capstan test parts done

The `SK_CAP_8_FRAME` reprint (brim, 85°C bed, 40% part fan, printer covered in a 55°F room) came out flat, with no lifting, in about 20 hours. With the brim trimmed off, the base sits flat. All eight capstan test parts are now printed. Next: dry test-fit of the carriers, drum, lever and brake bar, then full assembly once the rope, muscle wire, spring, dowel pin and 8 mm rod arrive.

![Capstan test frame](photos/2026-12-21-capstan-frame.jpg)

## 2026-12-22: Messy bed face on the input drum, fixed

The first input drum's bed face, printed at Z offset 0.50 before re-leveling, came out rough, and the part number letters cut into the first layer were a tangle. Fixes:
- **Part numbers moved to the top face** (`cad/partnum.py`), so the first layer is one clean solid sheet.
- **All capstan and belt G-code resliced** with a 5 mm brim, a 15 mm/s first layer, an 85°C bed and a 40% part fan (the same recipe that fixed the frame warping).
- **Shrink compensation unchanged** (0.3% XY): the 608 press fits and carrier slides came out right, so the mess was first-layer adhesion, not size.
- Reprint `SK_CAP_1_IN_DRUM` so the lock disc slots are clean for the brake pin.
