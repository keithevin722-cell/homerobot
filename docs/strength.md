# Strength: carrying COMET fully loaded

COMET has to carry his own full weight on stairs, tanks full, with only some feet down. This page works out how heavy he is, the worst load on one leg, and what each joint, rope, axle, brake and tube has to handle. The numbers come from `tools/strength.py`.

**Requirement: any one leg can lift his full weight by itself**, so he can catch himself, recover from a slip or push up from one leg on an odd step.

**Bottom line:** direct-drive servos can't do that, and GT2 belts can't carry the torque either (the hip belt would see about 20 times its rated pull). So every hip and knee now runs through a **capstan drive** (Dyneema rope on printed drums, 5:1), the hips get **two servos each**, every leg and tower arm joint gets a **nitinol brake** that locks when the power is off, and the leg bones keep their aluminum tube. One leg lifts his full 27 lb with a **1.54× margin**; with 4 feet down, every joint runs at under a quarter of what it can do. All of this is still a design to be proven on the capstan test joint and then the test leg.

## How heavy he is

This is an estimate for the Home setup, fully loaded, counting every capstan axle and bearing and the hips' second servos.

| Part | Weight |
|---|---|
| 40 STS3215 servos (~55 g each; hips now have 2) | 4.9 lb |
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
| Aluminum leg tubes | 0.3 lb |
| Knee capstans (6) | 1.7 lb |
| Hip capstans, twin (6) | 2.5 lb |
| Nitinol brakes (16: legs + tower arms) | 0.5 lb |
| Full clean-water tank + dust | 0.7 lb |
| **Total, fully loaded** | **26.8 lb** |

Design for about **27 lb**. The winter battery and outdoor tools add more, but those setups run on tracks, not legs on stairs. Weigh the real robot as parts arrive and update this table.

## Worst case: going down stairs

Stepping down tips his weight toward the lower legs.

| Feet down | Load on the busiest leg | Knee load | Hip load |
|---|---|---|---|
| 4 (the rule going down) | 9.4 lb (35%) | 28 lb·in | 56 lb·in |
| 3 | 13.4 lb (50%) | 40 lb·in | 80 lb·in |
| **1 (one leg lifts him alone)** | **26.8 lb (100%)** | **80 lb·in** | **161 lb·in** |

The knee lever is about 3 in (knee to foot, sideways) and the hip lever is about 6 in.

| Joint | Full weight on one leg | One STS3215, direct | With capstan | Margin, one leg | Margin, 4 feet down |
|---|---|---|---|---|---|
| Knee | 80 lb·in | 26 lb·in ✗ | **5:1 capstan: 124 lb·in** | 1.54× | 4.4× |
| Hip pitch | 161 lb·in | 26 lb·in ✗ | **two servos, 5:1 capstan: 247 lb·in** | 1.54× | 4.4× |
| Hip yaw | swings the leg, carries no weight | 26 lb·in ✓ | direct | | |
| Wrist | the wheel sits under it, little lever | 26 lb·in ✓ | direct | | |

(STS3215 stall: 30 kg·cm, or 26 lb·in. Capstan losses taken as 5%.)

Lifting on one leg is a short move (a few seconds). The rest of the time the brakes hold the legs, so the servos don't have to.

**Speed:** the servo turns about 45 rpm, so the hips and knees turn 9 rpm, about 54° a second.

## Capstan drives

A capstan is a rope drive: the rope wraps 4 times around a small drum on the servo and runs to a big drum on the joint. Friction and an anchor knot carry the load, so there are no teeth to strip and no play.

| Part | Size | Load at servo stall | Check |
|---|---|---|---|
| Rope | 1.5 mm Dyneema SK99 (Marlow Kiteline Race) | 62 lb | breaks at 713 lb spliced; about 356 lb with knots, so **5.8×** |
| Input drum (on the servo) | 20 mm core, 0.42 in rope radius, printed PETG, on an 8 mm D-shaft | servo torque goes in through the D-shaft | the rope anchors through a cross-hole beside the shaft |
| Knee and hip output drum | 4.23 in across at the rope (2.12 in rope radius) = 5:1; only a half-circle sector is needed on the robot | | |
| Tower arm elbow | 3.39 in across = 4:1; full round drum (the fold needs about 170° of swing, more than a half-circle sector gives) | | |
| Tower arm swivel | 2.54 in across = 3:1 | | |
| Rope stretch | | 0.010 in over the free span | the knee gives 0.3° at full stall |

- **One module everywhere.** Knees, hips and tower arm joints all use the same input drum and rope; only the output drum size changes.
- **Twin-servo hips.** Each hip has two servos, each with its own input drum and rope, both on one wide output sector. Two ropes share the load, so each stays at 62 lb. If one servo fails, the other plus the brake still holds the leg.
- **The servo never carries the rope pull.** The input drum is keyed to an 8 mm D-shaft that turns in two 608ZZ bearings (the same cheap 608s used everywhere); the servo horn just turns the shaft through a coupler. A servo output shaft can't take a 90 lb side pull.
- **The output drum is part of the leg bone.** Rope pull turns the drum, and the drum is bolted to the bone's tube clamp, so the joint torque never goes through a printed hub onto an axle. The axle is only a pivot, so it can be **hollow**: an 8 mm stainless tube with a 6 mm bore lets each joint's servo and sensor wires run straight through the pivot instead of looping around the outside. Thread the bare wires through before crimping the connectors. It still holds the worst stall-plus-full-leg load at 2.1×.
- **Tension screws:** the input shaft's bearings sit in sliding carriers. Two M3 screws pull them away from the output drum, which tightens both rope runs at once. Check the tension after the first few hours and then now and then.
- The servo still reads its own load, so touch and weight sensing work, through the 5:1 ratio.

### Axles and bearings

| Part | Load | Stress / rating | Safety factor |
|---|---|---|---|
| Output axle, **hollow** 8 mm OD × 1 mm wall 304 stainless tube (6 mm bore), 1 in between bearings | 118 lb (rope pull + preload + leg load) | 14,100 psi (304 annealed yield 30,000) | 2.1× |
| (Solid 8 mm mild steel rod, for comparison or the test joint) | 118 lb | 9,600 psi (50,000) | 5.2× |
| Input shaft, 8 mm steel, 0.8 in between bearings | 92 lb | 6,000 psi | 8.4× |
| 608ZZ (output drum, 2 per joint) | 59 lb each | static rating 308 lb | 5.2× |
| 608ZZ (input shaft, 2 per drum) | 46 lb each | static rating 308 lb | 6.7× |
| Hip output sector, printed web 0.5 × 1.5 in at the hub | 260 lb·in (two ropes) | 1,400 psi (printed PETG ~4,500) | 3.2× |

Print the drums with 4 walls and 40% infill, lying flat on the bed so the layers run across the rope pull.

## Nitinol brakes

Each hip and knee, and each tower arm elbow and swivel (16 in all), has a brake:

- A **lock disc** (2.8 in across, 16 slots) is printed on the input drum. A **3 mm steel pin** slides 0.18 in into a slot.
- A **steel spring pushes the pin in**, so the brake locks by itself whenever the power is off.
- **Two 7 in nitinol muscle wires (0.012 in) pull the pin out** to let the joint move. They pull up to 2.83 lb each; using half of that gives 2.8 lb against the 1.5 lb spring (1.9×). At 3% shrink they move 0.21 in, and the pin needs 0.20 in to clear.
- Nitinol coil springs aren't sold as ready-made actuators with a known force, so the "thin springs" are thin straight muscle wires. Same material, buyable, with a rated pull.
- On the twin hips, one brake on one input drum locks the whole hip.

| Check | Load | Result |
|---|---|---|
| Holding full weight on one leg (hip, at the braked drum) | 31 lb·in → 27 lb on the pin (53 lb with a 2× bump) | |
| Pin, 3 mm steel dowel | 53 lb | shears at about 650 lb |
| Printed web between slots | 53 lb | 900 psi shear, **4.4×** |
| Pin pressing on the slot wall | 53 lb | 2,500 psi, **2.8×** |
| Hip rope while braked (all load on the braked drum's rope) | 76 lb | 356 lb with knots, **4.7×** |

**How it's used:**
- To lock, the servo turns the drum to the nearest slot and the wires cool. The slots are 22.5° apart at the drum, so 4.5° at the joint.
- To unlock, the servo first takes up the load (so the pin isn't pinched), then the wires heat for about 0.3 s and pull the pin.
- **Power:** the two wires in series are 4.3 Ω. Pulling takes 1.5 A at 6.5 V, about 10 W for under a second; holding open takes about 3.5 W at 60% PWM. On floors he drives on his wheels with every brake locked, so they use no power at all. On stairs only the leg that's stepping unlocks (2 brakes, about 7 W).
- Each brake has one Adafruit MOSFET driver, switched by one channel of a 16-channel PWM board.

## Metal tubes

Each leg bone (femur and tibia) and the tower arm's upper arm gets a **1/2 in aluminum tube (6061-T6, 0.049 in wall)** inside it. The printed part clamps onto the tube with an M3 cross bolt through it, so it can't twist or slide.

| Part | Load | Stress in the tube | Safety factor (yield 35,000 psi) |
|---|---|---|---|
| Femur, one leg carrying all 27 lb | 107 lb·in | 15,000 psi | 2.3× |
| Tower arm, 2 lb at 22 in plus its own weight | 62 lb·in | 8,700 psi | 4.0× |

The tubes are hollow, so the leg's air channel or water line can run inside them.

## Tower arm joints

- **Shoulder lift:** stays a 20:1 worm drive. It locks itself, so it needs no brake. A 2 lb load at full reach puts about **105 lb** of sideways push on the worm, so a flanged ball bearing (F608ZZ) at each end carries it and the servo only turns the worm.
- **Elbow:** 4:1 capstan on a full round drum with a nitinol brake. The arm bends about 170° to fold flat into its groove, and a half-circle sector only swings about 160° once the rope anchors take their room; a full drum swings about 300°.
- **Swivel:** 3:1 capstan with a nitinol brake.

## Stair rules (updated)

- **At least 4 feet down** when going down stairs. Stepping up can still use 3.
- **Belly rest:** before moving a leg on stairs, he lowers his belly shroud onto the step he's standing over, so most of his weight sits on the shroud while the leg moves. Then he lifts and steps.
- **Low over the steps:** on stairs his belly stays about 2 in above the tread, so if anything fails he only drops a short distance.
- **Power loss:** the brakes lock by themselves, so he freezes in place on the stairs instead of sagging. The belly shroud (TPU bumper underneath) is still there as a backup.
- **Load check:** every leg servo reports its load. If any joint goes over 60% of what it can hold, he stops, brings in another foot or rests on his belly.
- Tanks full or empty, these rules don't change.

## Proving it

**Step 1: capstan test joint** (printable now, `cad/build_capstan_test.py`, see [capstan-test.md](capstan-test.md)): one knee-size 5:1 capstan with its brake, on a bench frame, with a 6 in lever.

**Step 1b: belt test joint** ([belt-test.md](belt-test.md)): the same joint with a store-bought Gates 3 mm GT belt, 15 mm wide (about 67 lb working pull), and a keeper plate. With a 3.0 in joint pulley, the belt pull stays under its rating even for the one-leg lift (about 53 lb). The drive that does better goes into test leg rev B.

**Step 2: test leg rev B**, with twin-servo hip and knee capstans, brakes and the tube femur and tibia:

1. **Full-weight lift:** hang **27 lb** at the foot in the stair pose (knee about 3 in, hip about 6 in out) and have the leg lift it 2 in and lower it, 5 times. Watch the servo load and temperature.
2. **Hold:** 13 lb (the 3-feet case) held for 5 minutes on the brakes, servos off.
3. Pass: it lifts and holds, nothing bends or slips, the rope doesn't creep at the knots, and the servos stay cool enough to touch.
4. **Margin check:** 35 lb for 10 seconds on the brakes, with the leg already in position (no lift).
