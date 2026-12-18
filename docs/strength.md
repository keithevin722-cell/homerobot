# Strength: carrying COMET fully loaded

COMET has to carry his own full weight on stairs, tanks full, with only some feet down. This page works out how heavy he is, the worst load on one leg, and what each joint and tube has to handle. The numbers come from `tools/strength.py`.

**Requirement: any one leg can lift his full weight (22 lb) by itself**, so he can catch himself, recover from a slip or push up from one leg on an odd step.

**Bottom line:** direct-drive servos can't do that. The hips get a 10:1 belt drive (two stages), the knees get 5:1, the leg and arm bones get an aluminum tube inside, he keeps at least 4 feet down going downstairs, and his belly shroud can take his weight. All of this is still a design to be proven on the test leg.

## How heavy he is

The old target of 3.5–4 kg (8–9 lb) was set before he had six limbs, two tower arms and 34 servos. This is an estimate for the Home setup, fully loaded:

| Part | Weight |
|---|---|
| 34 STS3215 servos (~55 g each) | 4.1 lb |
| Other servos (2 finger servos, 18 micro servos) | 0.8 lb |
| Motors: 6 wheel, 9 small, ring winch | 0.8 lb |
| Vacuum blower + water pump | 0.7 lb |
| Battery, 4S 5500 mAh | 1.2 lb |
| Computer, cameras, lidar, screen, eyes, lights, sensors | 1.5 lb |
| Driver boards, power converters | 0.7 lb |
| Printed shell, rings, limbs (PETG) | 7.7 lb |
| TPU tires, pads, seals | 1.3 lb |
| Tower arm gearing + tubes | 0.7 lb |
| Wiring, screws, magnets | 0.9 lb |
| New: aluminum leg tubes | 0.3 lb |
| New: leg belts, pulleys, bearings (12 joints) | 1.1 lb |
| Full clean-water tank + dust | 0.7 lb |
| **Total, fully loaded** | **22.4 lb** |

Design for about **22 lb**. The winter battery and outdoor tools add more, but those setups run on tracks, not legs on stairs. Weigh the real robot as parts arrive and update this table.

## Worst case: going down stairs

Stepping down tips his weight toward the lower legs.

| Feet down | Load on the busiest leg | Knee load | Hip load |
|---|---|---|---|
| 4 (the new rule) | 7.9 lb (35%) | 24 lb·in | 47 lb·in |
| 3 (the old rule) | 11.2 lb (50%) | 34 lb·in | 67 lb·in |
| **1 (one leg lifts him alone)** | **22.4 lb (100%)** | **67 lb·in** | **135 lb·in** |

The knee lever is about 3 in (knee to foot, sideways) and the hip lever is about 6 in. Each joint is sized so **one leg can lift all 22 lb with margin to spare**:

| Joint | Full weight on one leg | One STS3215, direct | With gearing | Margin, one leg | Margin, 4 feet down |
|---|---|---|---|---|---|
| Knee | 67 lb·in | 26 lb·in ✗ | **5:1 belt: 124 lb·in** | 1.84× | 5.3× |
| Hip pitch | 135 lb·in | 26 lb·in ✗ | **10:1, two belts: 234 lb·in** | 1.74× | 5.0× |
| Hip yaw | swings the leg, carries no weight | 26 lb·in ✓ | direct | | |
| Wrist | the wheel sits under it, little lever | 26 lb·in ✓ | direct | | |

Lifting on one leg is a short move (a few seconds). In normal walking with 4 feet down, every joint runs at a fifth of what it can do, so the servos stay cool.

(STS3215 stall: 30 kg·cm, or 26 lb·in. Belt losses taken as 5% per stage.)

**Speed:** the servo turns about 45 rpm, so the knee turns 9 rpm and the hip 4.5 rpm (about 27° a second). A step takes a few seconds of leg motion, well inside the 30–60 s per stair.

## Belt drives (hip and knee)

- **Knee, 5:1:** a GT2 16-tooth pulley on the knee servo drives an 80-tooth pulley (about 2 in across) on the knee axle.
- **Hip pitch, 10:1 in two stages:** 16 → 80 teeth (5:1) onto a middle shaft, then 22 → 44 teeth (2:1) onto the hip axle. Both stages sit inside the body next to the limb port.
- Joints turn on 608 ball bearings on 8 mm steel axles, so the printed parts never carry the load on a plastic pin.
- The servo still reads its own load, so touch and weight sensing still work, just through the 5:1 or 10:1 ratio.

## Metal tubes

Each leg bone (femur and tibia) and the tower arm's upper arm gets a **1/2 in aluminum tube (6061-T6, 0.049 in wall)** inside it. The printed part clamps onto the tube and holds the servo, belt and covers.

| Part | Load | Stress in the tube | Safety factor (yield 35,000 psi) |
|---|---|---|---|
| Femur, one leg carrying all 22 lb | 90 lb·in | 12,600 psi | 2.8× |
| Tower arm, 2 lb at 22 in plus its own weight | 62 lb·in | 8,700 psi | 4.0× |

The tubes are hollow, so the leg's air channel or water line can run inside them.

## Tower arm worm: thrust bearings

A 2 lb load at full reach puts about 62 lb·in on the worm wheel. The wheel's teeth are about 0.6 in from its center, so they push the worm sideways along its axis with about **105 lb**. That's far too much for the servo's output shaft. A flanged ball bearing (F608ZZ) at each end of the worm carries that push into the base, and the servo only turns the worm. (The arm test showed this: the play at the lever was the worm sliding end to end.)

## Stair rules (updated)

- **At least 4 feet down** when going down stairs (was 3). Stepping up can still use 3.
- **Belly rest:** before moving a leg on stairs, he lowers his belly shroud onto the step he's standing over, so most of his weight sits on the shroud while the leg moves. Then he lifts and steps.
- **Low over the steps:** on stairs his belly stays about 2 in above the tread, not 4.3 in, so if anything fails he only drops a short distance.
- **Power loss:** with the power off, the servos go limp. He settles onto his belly shroud (TPU bumper underneath) instead of collapsing.
- **Load check:** every leg servo reports its load. If any joint goes over 60% of what it can hold, he stops, brings in another foot or rests on his belly.
- Tanks full or empty, these rules don't change.

## Proving it on the test leg

1. Build the test leg with the 10:1 hip and 5:1 knee belts and the tube femur and tibia.
2. **Full-weight lift:** hang **22 lb** at the foot in the stair pose (knee about 3 in, hip about 6 in out) and have the leg lift it 2 in and lower it, 5 times. Watch the servo load and temperature.
3. **Hold:** 11 lb (the 3-feet case) held for 5 minutes.
4. Pass: it lifts and holds, servo load stays under 60% on the hold, nothing bends, slips or skips a belt tooth, and the servos stay cool enough to touch.
5. **Margin check:** 30 lb for 10 seconds, with the leg already in position (no lift).
