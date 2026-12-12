# Valve + duct test (prototype 2)

Goal: before printing whole limbs, prove that printed parts can hold vacuum and water. Test four things: a telescoping duct stage with a TPU wiper seal, a cam-driven pinch valve on a TPU tube, a TPU duckbill check valve, and a **segment joint**: two snap-together blocks with air and water channels built inside them, sealed by TPU rings. Everything snaps together; no bolts or glue.

## Print (CR-6 SE): two files for the SD card
| File | Material | Time | Weight | Parts on the plate |
|---|---|---|---|---|
| `gcode/SK_VALVE_TEST_PETG.gcode` | PETG | ~7.7 h | ~101 g | duct outer, duct inner, duct cap, pinch body, plunger, cam, axle pin, segment A, segment B |
| `gcode/SK_VALVE_TEST_TPU.gcode` | TPU 95A | ~36 min | ~5 g | wiper ring, pinch tube, duckbill, air seal ring, water seal ring |

PETG: 240 °C / bed 80 °C, 0.008 in (0.2 mm) layers, 4 walls, 25% gyroid. TPU: 225 °C / bed 50 °C, 0.8 in/s, 3 walls, retraction off.
No supports needed. Sized for after cooling, with the allowances in `docs/fits.md`. STLs are in `stl/valve_*.stl`; the CAD is `cad/build_valve_test.py`.

## Also needed
- A hand vacuum pump with a gauge (a "brake bleeder" pump, about $20) or a shop vac
- A short piece of 3/8 in (10 mm) ID silicone tube to join the pump to the pinch tube (or tape)
- Hobby knife (to cut the duckbill slit)

## Assemble
1. **Duct:** drop the TPU wiper ring into the counterbore at the top of the duct outer. Slide the duct inner up through the outer from the tapered end until its lip stops under the wiper. Press the duct cap down over the top until its fingers click into the groove; that holds the ring in.
2. **Pinch valve:** push the TPU tube through the channel in the pinch body so the same length sticks out both ends. Drop the plunger into the square hole (rounded tip down). Put the cam between the two cheeks and push the printed axle pin through until its split tip clicks out the far side (squeeze the tip to remove it).
   - Lever horizontal one way: **open**. Flip it over the top to the other side: **pinched shut**.
3. **Segment joint:** drop the large TPU ring into the groove around the big (air) channel on segment A, and the small ring around the small (water) channel. Set segment B on top, sealing face down, and press until both side arms click into its recesses.
4. **Duckbill:** cut a 1/4 in slit across the flat tip with a fresh blade. Push the duckbill over one end of the pinch tube.

## Tests
1. **Duct seal:** push the tapered end into a shop-vac hose (1.25 in cuff) or the hand pump. Cover the top of the inner tube with your palm. Slide the inner tube in and out. It should slide smoothly and you should feel steady suction with no hiss at the wiper. With the gauge, aim to lose **less than 15%** versus the pump on a capped hose.
2. **Pinch valve:** connect the pump to the free end of the pinch tube (no duckbill on it yet). Pump down with the valve shut. It should hold vacuum for 30 s. Open it: the vacuum should drop at once.
3. **Duckbill (water side):** with the duckbill on the tube, blow gently into the tube: air should pass. Suck on the pump side: the bill should close and hold. Then try it under water: no drips back through.
5. **Segment joint:** cover the bottom of segment A's air channel with your thumb or tape and pump on the top of B: it should hold vacuum like the capped hose. Then fill the small water channel with a syringe (cover the bottom): no water should seep out at the joint after 10 minutes.
6. Note the results (gauge readings and any leaks), and tell Claude what you found. Fixes are quick: the wiper squeeze, the plunger length and the bore sizes are one-line changes in `cad/build_valve_test.py`.

## What passes
- Duct: slides with one finger, under 15% suction loss.
- Pinch valve: shuts fully with the lever, holds 30 s, reopens cleanly.
- Duckbill: one-way, no water drips back.
- Segment joint: air holds like the duct test; water shows no seep at the seam.
After this passes, the same parts go into the real limbs: the duct stages into the telescoping forearms, the pinch valve into each palm, the duckbill onto the water tanks, and the ring-sealed joint between every limb segment, ring and body section.
