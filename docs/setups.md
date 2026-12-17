# COMET setups

There is **one COMET**. His outer shell, face, rings, tower arms and personality are the same in every setup. What changes for a job is:

1. **What's plugged into his six limb ports** (legs, wheel pods, tracks, tools, caps). See [limb-port.md](limb-port.md).
2. **The inner shell** he carries (vacuum and water tanks, debris bin, bigger battery, and so on).

He swaps both himself at the parts rack on his dock. COMET Lite and COMET Trail are no longer separate robots; they became the **Floors only** and **Garden / Deck** setups below.

See them in 3D, with the swap animated: https://keithevin722-cell.github.io/homerobot/setups/

## Ports

Six ports around the bottom ring, 60° apart, all 1.7 in up from the bottom of his shell. 0° is straight ahead (his face).

| Port | Where |
|---|---|
| 30° | Front-left |
| 90° | Left side |
| 150° | Rear-left |
| 210° | Rear-right |
| 270° | Right side |
| 330° | Front-right |

## The setups

| Setup | 30° | 90° | 150° | 210° | 270° | 330° | Inner shell | Port height |
|---|---|---|---|---|---|---|---|---|
| **Home** | Leg | Leg | Leg | Leg | Leg | Leg | Vacuum + dust bin, clean and dirty water tanks, dish caddy | 5.0 in |
| **Bed day** | Leg + long-reach wand | Leg | Leg | Leg | Leg | Leg | Same as Home | 5.0 in |
| **Floors only** | Caster | Wheel pod | Caster | Caster | Wheel pod | Caster | Bigger dust bin, wide mop pad | 2.4 in |
| **Garden day** | Weed-picking hand | Track pod | Cap | String trimmer | Track pod | Cap | Debris bin, sealed vents, bigger battery | 5.6 in |
| **Deck and driveway** | Scrub brush | Track pod | Cap | Cap | Track pod | Spray nozzle | Big clean-water and dirty-water tanks, sealed vents | 5.6 in |

- **Home:** floors, stairs, tables and dishes. His everyday look.
- **Bed day:** the 30–72 in wand from its stand on the dock reaches to the middle of a king bed from the side. Suction runs through the hand holding it.
- **Floors only:** low and quick for big open floors, and slides under couches (about 0.7 in floor clearance, body about 8 in tall). No stairs in this setup.
- **Garden day:** tracks for grass and dirt, a weed-picking hand in front, a trimmer in back. Weeds and clippings go in the debris bin.
- **Deck and driveway:** tracks for grip on wet boards and concrete; sprays, then scrubs.

## How he swaps

1. Rolls to the parts rack on his dock and parks a limb in an empty cradle.
2. The powered collar in the port (limb port rev B) twists 30° and unlocks. He pulls away and the module stays in its cradle.
3. He pushes the empty port onto the new module. The collar twists and locks; a spring latch holds it even with the power off.
4. Pogo pins connect power and the servo bus. He reads the module's ID, moves it once to check it, then does the next one.
5. He always stands on at least 4 supports while swapping.
6. For a new inner shell, he raises his rings and the dock's arm slides the old shell out and the new one in.

## Still to design

- Wheel pod, caster, track pod, weed hand, trimmer, brush and sprayer modules (CAD, motors, part numbers)
- Inner shells: shared mounting rails and connectors
- Parts rack and the inner-shell arm on the dock
- Limb port rev B (powered collar) CAD
- Weatherproofing for the outdoor setups
