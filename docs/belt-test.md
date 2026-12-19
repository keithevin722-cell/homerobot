# Belt test joint

The belt version of the [capstan test joint](capstan-test.md): the same 5:1 knee-size joint, 6 in lever, nitinol brake and 13 lb test, but driven by a store-bought toothed belt. Build both, run the same tests, and keep the drive that does better.

![Belt test joint](img/belt-test.png)

CAD: `cad/build_belt_test.py` · STLs: `stl/belt_*.stl`

## The drive

- **Belt:** Gates PowerGrip GT3, 3 mm pitch, 15 mm wide, 360 mm loop (`360-3MGT-15`, `C-B0115`). Fiberglass cords inside. Rated about **67 lb** of working pull.
- **Cogs:** 16 teeth on the input shaft, 80 teeth on the joint, so 5:1. The 80-tooth pulley is about 3.0 in across. The capstan drum is 4.2 in.
- **Axle spacing:** 4.07 in (103.5 mm). The belt wraps 146° round the small cog, so about 6½ teeth carry the load.
- **Keeper plate** (`C-BT110`): a curved guard about 0.04 in off the belt's back round the small cog, so a bump can't make the belt jump a tooth. It screws to carrier A, so it moves with the cog when you tension the belt.
- **Tensioner:** the input bearings sit in the same sliding carriers as the capstan test. Two M3 screws pull them back to tighten the belt (0.2 in of travel each way).

**Belt pull, from [strength.md](strength.md):**

| Case | Knee belt | Hip belt (twin servos, one belt each) | Belt rating |
|---|---|---|---|
| Walking, 4 feet down | about 18 lb | about 18 lb | 67 lb working |
| One leg lifts all 27 lb | about 53 lb | about 52 lb | 67 lb working |
| Servo pulling at full stall | about 87 lb | | breaks at about 1,300 lb |

## What to print (PETG)

One part per file. Everything else (carriers, crank, slider, axle caps, lever and brake tower) is shared with the capstan test, so don't print those twice.

| File | Part | Time | Filament |
|---|---|---|---|
| `gcode/SK_BELT_1_IN_COG.gcode` | printed 16-tooth cog + lock disc (`C-BT104`), for a first test | ~3.2 h | ~1.2 oz (34 g) |
| `gcode/SK_BELT_2_KEEPER.gcode` | belt keeper plate (`C-BT110`) | ~17 min | ~0.1 oz (3 g) |
| `gcode/SK_BELT_3_LOCK_COLLAR.gcode` | lock disc collar (`C-BT105`), only if you buy the aluminum 16-tooth cog | ~2.9 h | ~1.1 oz (31 g) |
| `gcode/SK_BELT_4_OUT_PULLEY.gcode` | 80-tooth pulley (`C-BT102`) | ~4.7 h | ~2.0 oz (56 g) |
| `gcode/SK_BELT_5_FRAME.gcode` | frame, 4.07 in axle spacing (`C-BT101`) | ~17.8 h | ~9.0 oz (256 g) |

240°C first layer then 235°C, 80°C bed, 4 walls, 40% gyroid (30% for the frame), no supports. Print the small parts first and check that the belt meshes with the printed teeth before the frame. If the teeth are tight or loose, tell me and I'll adjust the tooth shape.

## What to buy for it

| Part | Part # | How many |
|---|---|---|
| Gates 360-3MGT-15 belt | `C-B0115` | 1 |
| Gates 3MR-16S-15 cog (optional, stronger than the printed one; drill its bore to 8 mm) | `C-B0116` | 1 |
| 608 bearings (4), 8 mm rod, brake parts | same as the capstan test | |
| M3 × 8 mm screws for the keeper plate | `C-B0009` | 4 |

## Putting it together

1. Press the two 608ZZ bearings into the 80-tooth pulley's hub and bolt the 6 in lever onto its top face (same 3 screws as the capstan drum).
2. Press 608 bearings into the carriers, slide the input shaft through the 16-tooth cog (flat under the grub screw), and put the carriers in the cheek windows.
3. Screw the keeper plate to carrier A's inner face with 4 M3 × 8 mm screws (the carriers have the holes), so its curved guard wraps the far side of the cog.
4. Loop the belt on both pulleys, push the output axle through, and add the axle caps.
5. Tighten the two carrier screws evenly until the belt's long run deflects about 0.1 in when you press its middle with a finger, and the lever has no free play.
6. Crank, brake tower, slider, spring and nitinol wire go on exactly as in the [capstan test](capstan-test.md).

## Tests

Run the capstan test's 8 tests (smooth, ratio, play, 13 lb knee load, brake hold, 20 lb margin, release, overnight creep), plus:

| # | Test | Pass |
|---|---|---|
| 9 | Hang 13 lb, crank it up and down 50 times | No skipped teeth, no new play |
| 10 | Drop test: hang 5 lb, lift 1 in, let it fall onto the brake | The keeper stops the belt jumping a tooth; the belt stays in place |

Write down which drive feels better, has less play, and holds tension longer. That decides what goes into test leg rev B.
