# Tower-arm worm drive test + wheel pad cap (prototype 3)

## Worm drive test (`gcode/SK_ARM_WORM_TEST.gcode`, PETG, about 7.4 h)

**v2.1 (Dec 18, 2026):** v2 printed well, but the pin holes came out too small for filament and had to be drilled, and the two worm halves printed with their flanges touching. Now the pin holes are 0.087 in (2.2 mm) so filament slides in, and the halves sit 1.6 in apart on the plate. `SK_ARM_WORM_HALVES_QUICK` reprints just the two halves in about 53 min.

**v2 (Dec 17, 2026):** the first try failed because the worm printed on its side (see the build log). Now every part prints flat with no supports.
The shoulder of each tower arm lifts through a 20:1 worm drive. This test proves the printed gears mesh, turn smoothly and **self-lock**, so a plate can't drop if power cuts.

**Parts on the plate:**
- **Base:** two snap-in bearing blocks for the worm, plus two walls that hold the wheel's axle.
- **Worm, in two halves:** the thread, with a crank flange and knob on one end, split lengthwise so each half prints cut face down. The flange has slots for an STS3215 servo horn later.
- **Wheel with lever:** a 20-tooth wheel with a 4.7 in lever arm and weight holes at 1.6, 3.1 and 4.7 in from the center. Its hub sticks out on one side only.
- **Spacer ring:** sits on the pin on the flat side of the wheel.
- **Snap pin:** the wheel's axle, so no bolt is needed.

**Assemble:**
1. **Glue the worm:** if the pin holes are too tight (v2 prints), drill them out by hand with a 5/64 in bit, about 1/4 in deep into each half (tape on the bit as a depth stop). Then cut 3 pieces of 1.75 mm filament, each 0.43 in (11 mm) long. Push them into the holes in one half, put a thin line of CA (super) glue on the cut face, press the other half on so the threads line up, and hold for a minute. Let it cure 10 minutes. Sand off any glue squeeze-out on the threads.
2. Press the worm's two shafts straight down into the bearing blocks until they snap in.
3. Set the wheel between the two walls so its teeth rest in the worm's thread, with the spacer ring on its flat side.
4. Push the snap pin through the walls, wheel and spacer until its tip clicks out the far side.
5. Put a drop of light oil or grease on the teeth.

**Test:**
1. **Turn the crank knob.** The wheel should turn smoothly, one tooth per crank turn: 20 turns = one full wheel turn.
2. **Backlash:** wiggle the lever by hand. A little play is normal. If it's more than about 1/16 in at the lever tip, tell Claude and the center distance can be tightened.
3. **Self-lock:** hang a weight from the outer hole (4.7 in), starting with about 1 lb and working up to 5–6 lb. The lever must **not** drive the worm backward. About 5.5 lb at 4.7 in is the same load as 2 lb at the arm's full 22 in reach.
4. **Strength:** with the weight hanging, crank the lever up. Watch for teeth skipping or flexing.

**Pass:** smooth by hand, self-locks under 5.5 lb on the outer hole, no skipping. Note what you see in the build log.
Later, an STS3215 servo bolts to the crank flange with its horn screws to drive it.

## Wheel pad cap (`gcode/SK_PAD_CAP_TPU.gcode`, TPU, about 43 min)
A TPU cap for pad mode. It stretches over the outer rim of the test wheel and covers the spoke openings, with shallow cleats on its face. Push it on until its inner bead snaps over the rim edge.

- **Check the fit:** it should stay on when you press the wheel face-down and twist, and peel off by hand.
- **Check the grip:** press the capped face onto a towel, sand or carpet and slide it. It shouldn't skate.

CAD: `cad/build_arm_test.py`. Sizes follow `docs/fits.md`.
