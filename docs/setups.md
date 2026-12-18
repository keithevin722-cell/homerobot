# COMET setups

There is **one COMET**. His outer shell, face, rings and personality are the same in every setup. What changes for a job is:

1. **What's plugged into his eight ports:** six limb ports around the bottom (legs, wheel pods, tracks, tools, caps) and two top ports (tower arms or top tools). See [limb-port.md](limb-port.md).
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
| Top-left, top-right | Two ports facing up at the back of his top deck. The tower arms fold forward from here into their grooves. |

## Top ports

| Setup | Top-left | Top-right |
|---|---|---|
| **Home** | Tower arm | Tower arm |
| **Bed day** | Tower arm | Tower arm |
| **Floors only** | Cap | Cap (keeps him low enough to go under couches) |
| **Garden day** | Seed and fertilizer spreader (hopper + spinning disc) | Tower arm |
| **Deck and driveway** | Leaf blower nozzle (clears leaves before he washes) | Cap |

The blower and spreader share the vacuum fan or carry their own small motor (to be decided). A tower arm can also pick up a top tool and use it in its hand.

## The setups

| Setup | 30° | 90° | 150° | 210° | 270° | 330° | Inner shell | Port height |
|---|---|---|---|---|---|---|---|---|
| **Home** | Leg | Leg | Leg | Leg | Leg | Leg | Vacuum + dust bin, clean and dirty water tanks, dish caddy | 5.0 in |
| **Bed day** | Leg + long-reach wand | Leg | Leg | Leg | Leg | Leg | Same as Home | 5.0 in |
| **Floors only** | Caster | Wheel pod | Caster | Caster | Wheel pod | Caster | Bigger dust bin, wide mop pad | 2.4 in |
| **Garden day** | Weed-picking hand | Track pod | Cap | String trimmer | Track pod | Cap | Mower deck + blade motor, debris bin, sealed vents, bigger battery | 5.6 in |
| **Deck and driveway** | Scrub brush | Track pod | Cap | Cap | Track pod | Spray nozzle | Big clean-water and dirty-water tanks, sealed vents | 5.6 in |

- **Home:** floors, stairs, tables and dishes. His everyday look.
- **Bed day:** the 30–72 in wand from its stand on the dock reaches to the middle of a king bed from the side. Suction runs through the hand holding it.
- **Floors only:** low and quick for big open floors, and slides under couches (about 0.7 in floor clearance, body about 8 in tall). No stairs in this setup.
- **Garden day:** tracks for grass and dirt, a mower deck under his belly, a weed-picking hand in front, a trimmer in back for the edges. Weeds go in the debris bin; clippings are left on the lawn (mulching).

## Mower deck (Garden day)

The garden inner shell carries a blade motor, and a guarded deck drops out the bottom of his body. No limb port needed.

- **Deck:** about 12 in across, a closed skirt all the way around with a gold guard ring at the bottom edge. The blade sits about 0.5 in up inside the skirt.
- **Cut height:** about 2.5 in at the 5.6 in port height. He sets it by raising or lowering his body on the track pods (about 1.5–3.5 in).
- **Mowing:** the tracks drive him in stripes; the trimmer on his rear port does the edges he can't reach.
- **Safety, all required before it spins:** the blade stops in under 3 seconds (motor brake) if he's lifted, tilted past 20°, the deck touches something, or his camera sees a person, pet or toy within about 6 ft. It never runs during a swap, on the dock, or indoors. A rain sensor parks him.
- **Blade:** bought steel mower blade or printed plastic swing blades (safer, they fold back on a hit). To be decided.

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
- Mower deck, blade motor and blade brake
- Inner shells: shared mounting rails and connectors
- Parts rack and the inner-shell arm on the dock
- Limb port rev B (powered collar) CAD
- Weatherproofing for the outdoor setups
