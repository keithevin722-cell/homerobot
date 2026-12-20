# Design notes

Build rules: every part is sized for after it cools, snaps together wherever possible, and carries its air and water channels inside the structure, with TPU seal rings between segments (`docs/fits.md`).

Current design at a glance: a glossy white soft-square body on 4 telescoping rings, six identical wheel-hand limbs around the base, two tower arms that fold into the top deck (and pop out of two top ports), a black screen face with two LED dot eyes, and a smoked-glass lidar dome. 3D model: `app/comet3d.html`. Looks and personality: `docs/character.md`.

## Scope: whole home
Comet cleans every floor in the house, not just the stairs: all rooms, hallways, under furniture, and the stairs between floors. He also wipes counters and tables, picks up papers, and puts pet toys away.

## Body shape: soft square
- Squircle (superellipse, n≈4) footprint: square-ish, but every corner and edge is rounded and nothing is sharp. About 13.4 in across the upper shell and about 12 in across the lower shell.
- The flat front face carries the black screen face. The face sits between the two front limbs.
- The shell and rings are larger than the CR-6 SE bed (9.25 in), so they print in sections that **snap together** with hidden clips and alignment pins (no glue, so he can be taken apart). See `docs/fits.md`.

## Smooth everywhere (styling rule)
- **Shape:** a squarish box with generously rounded corners and edges (≈0.6–0.8 in corner radius, soft fillets on every edge). It still reads as a box, but nothing is sharp.
- **Tucked limbs close flush:** each limb folds into a fitted pocket, and its outer panel is shaped to match the shell, so shell mode is one smooth, unbroken box.
- **Sensor dome retracts flush** into the top deck in shell mode and rises when he's active.
- **Touchscreen under flush glass**, with no bezel lip. **The stop button sits flush** in a slightly recessed ring, so it can't be bumped by accident but leaves no bump.
- **Doors and seams:** flush panels, hidden hinges, tight even gaps. No exposed screws (they go in from inside or under covers).
- **Light lines:** LED strips under frosted diffusers, set flush in printed channels (see `docs/character.md`).
- **Printing:** fillets on all CAD edges, 0.005–0.006 in layers on visible shell parts, light sanding, primer and gloss white.

## Body lift: 4 telescoping rings
- The body is about 6.5 in tall collapsed (drives under couches and beds) and about 24 in fully up. With the tower arm, reach is about 40 in (kitchen counters, tables, desks).
- A single motor and winch drive a cable over pulleys through all four rings, so every stage rises together (forklift-mast style). Gravity lowers the rings and the motor controls the speed. Rings run on printed guide rails with PTFE/felt glide pads and latch at each height.
- Wires and the water line run as coiled cable inside the column (the rings slide, so these can't be fixed channels). Within each ring, air and water run in channels printed into the ring wall.
- **Outrigger stance before going tall:** he parks, then extends four limbs (telescoping) straight out and plants them wide like a crane's outriggers. The support footprint grows from about 19 in to about 35 in across, so his low center of gravity stays well inside it. The outrigger legs can also push the body up a few inches for extra height.
- **Brace hand:** at a counter, a front limb can press flat on the cabinet face as an extra support point.
- **Rules:** full height only when parked in outrigger stance; never on stairs or while driving; the tilt sensor drops the rings instantly if he leans; heavy parts (battery, tanks, computer) stay in the base.
- **Personality use:** he pops up tall when curious or excited and squishes down when shy.

## Limb layout v6 + tower arm (current)
- **Six identical limbs, all on the base:** mounted evenly around the bottom ring, 60° apart, all at the same height. Each folds flat into its own fitted pocket in the ring and tucks under in shell mode. No limbs ride on the rings, so nothing has to route through moving parts.
- **Any limb can be a leg or an arm.** The controller assigns roles: drive on wheels, walk, brace, or hold a tool. He can scuttle in any direction without turning, and on stairs he always keeps at least four feet planted going down (three going up), rests his belly shroud on the step while he moves a leg, and locks his joints with the nitinol brakes if the power cuts ([strength.md](strength.md)).
- Each limb: hip yaw + pitch, knee, wrist, telescoping forearm, and a wheel-hand (below).
  - **Strong enough for stairs, fully loaded (about 27 lb):** any one leg can lift his full weight by itself. Every hip and knee runs through a **5:1 capstan drive** (1.5 mm Dyneema rope on printed drums: no teeth to strip, no play). The hip pitch has **two servos** sharing one capstan (247 lb·in) and the knee has one (124 lb·in), on 608 ball bearings and 8 mm steel axles. Each hip and knee has a **nitinol brake**: a spring pushes a steel pin into a lock disc so the joint holds with the power off, and two thin nitinol muscle wires pull the pin out to move. On floors he drives with the brakes locked, so the leg servos rest. Hip yaw and wrist stay direct. Each femur and tibia has a **1/2 in aluminum tube** inside, and the printed parts clamp onto it with a cross bolt. The tube can carry the leg's air channel inside. The full math is in [strength.md](strength.md).
- **Tower arms (counters, tables, dishes): a matched pair.** Two identical articulated arms fold flat into grooves on the left and right of the top deck (like desk lamps folding down), with the sensor dome and control panel between them, and rise with the rings.
  - **Why two:** one hand holds a plate or glass while the other wipes, sprays or scrubs it; one holds the dishwasher rack or door while the other loads; both hands together lift about 4 lb (a stack of plates, a pot, a full tray); each hand carries its own item, so a table takes about half the trips. When only one hand is needed, the other stays folded.
  - **No collisions:** the arms share one workspace map, and the planner keeps their links apart and hands over items hand to hand when needed.
  - Each arm, as below:
  - Shoulder swivel + lift, elbow, wrist twist + tilt, plus a 3-stage telescoping forearm (about +8 in).
  - Hand: 4 fingers, palm suction, and the tool connector (rotating sponge, spray nozzle, microfiber pad, small squeegee).
  - **Strong build for dishes (v2):** each arm lifts up to **2 lb** (about 4 lb with both) (a ceramic dinner plate is about 1–1.5 lb, a full glass about 1 lb) at its full reach of about 22 in from the shoulder. See "Dishes" below for the numbers. Each arm weighs about 1.75 lb (3.5 lb for the pair), with the heavy shoulder servos kept inside the upper shell to keep his balance point low.
- **Counter/table routine:** outriggers out → tower up to just above the surface → **clear** (slide or lift items aside to a clear zone, or load dishes into his caddy for the sink or dishwasher; up to 2 lb per item) → **spray** a light mist → **scrub/wipe** with the rotating sponge → **dry** with the microfiber pad → put the items back where they were (the camera remembers positions).
- **Crumb drawer:** a thin squeegee blade slides out of the upper shell's front edge. The arm sweeps crumbs toward it, and palm suction pulls them into a small top bin, which empties into the base bin at the dock.
- **Water:** a coiled tube runs up the tower to the arm's spray nozzle. It uses tiny amounts only, and drips are checked.
- **Reach:** with the rings at about 24 in plus the outrigger lift, the arm reaches countertops (36 in) and dining tables (about 30 in), about 14 in in from the edge. For the middle of a big table, he moves around it.
- **Dishes: plates, glasses and utensils to the sink or dishwasher**
  - **Why it needs to be stronger:** a 2 lb load at 22 in plus the arm's own weight is about 62 lb·in (about 985 oz·in) at the shoulder. One STS3215 alone is about 417 oz·in at stall, so the joints now get gear reductions:
    Per arm:

    | Joint | Drive | Holds (continuous, about) |
    |---|---|---|
    | Shoulder lift | STS3215 through a 20:1 worm drive (steel worm, printed wheel) | ~1,100 oz·in; the worm is self-locking, so a plate can't drop if power cuts. A flanged ball bearing (F608ZZ) at each end of the worm takes the ~105 lb sideways push, so the servo only turns it |
    | Shoulder swivel | STS3215 through a 3:1 capstan (Dyneema rope), nitinol brake | ~400 oz·in; holds with the power off |
    | Elbow | STS3215 through a 4:1 capstan (Dyneema rope) on a full round drum, so it swings about 300° and the arm folds flat; nitinol brake | ~550 oz·in (needs ~530); holds with the power off |
    | Wrist tilt | STS3215, direct | ~140 oz·in (needs ~100) |
    | Wrist twist | STS3215, direct | keeps glasses level |
    | Fingers | standard-size 20 kg·cm (280 oz·in) digital servo in the wrist housing, pulling the tendons | firm grip on a glass |
  - **Stiffer arm:** the upper arm is a 1/2 in aluminum tube and the telescoping forearm stages are carbon-fiber tubes, with printed PETG joints, so the arm doesn't sag under a plate. The forearm stays retracted when lifting anything over 1 lb.
  - **How he grips:**
    - **Plates:** the palm suction cup lifts a plate from its flat top, then the fingers pinch the rim.
    - **Glasses and mugs:** the fingers wrap around the body. The wrist twist keeps it level so drips don't spill.
    - **Forks and spoons:** thin fingernail edges on the fingertips slide under the handle, with suction as a backup.
    - **Knives are left for you** (sharp edges), unless you turn that on in the app.
  - **Dish caddy:** a slim tray with a soft TPU liner slides out of the side of the upper shell, so it never pushes into the table or cabinet. It holds 2 plates, 1 glass and a utensil cup, so he clears a whole place setting in one trip.
  - **Carrying:** he folds the arm, drops the rings low, retracts all forearms and drives slowly with the caddy. He never carries dishes on stairs, and he stops and waits if a pet or person comes within 3 ft.
  - **At the sink:** kitchen cabinets go to the floor, so he stops just short of them with his front legs tucked and his side and rear legs spread wider for the outrigger stance. He lifts each item from the caddy into the sink, glasses first, then plates, then utensils.
  - **At the dishwasher:** this needs the door open and the racks pulled out. He can pull the door down himself with a hand on the handle if you allow it in the app. Plates go upright in the bottom-rack slots, glasses upside down in the top rack, utensils in the basket. The camera finds the empty slots.
  - **Limits:** 2 lb per item, nothing hot (over 120 °F), nothing sharp by default. Slow, gentle moves with soft fingertip pads. If something slips, he sets it down rather than trying to catch it.
- Interlock: both tower arms and all forearms must be folded before any stepping.
- 3D: "Table demo" in `app/comet3d.html`.

## Swappable parts: one body, many jobs

**Hidden headlights:** each tower arm has a bright white LED behind a flush white cover in its tip. Off, the cover looks like plain shell, so you can't see them. On, they light about 6–10 ft ahead and angle down about 23° onto the floor or snow. They're used for dark rooms, under beds, the yard at dusk, and snow days before sunrise. Because they're in the arms, he can also aim them anywhere: under the couch, into a closet, or at a spot he's cleaning. The arm module's pogo pins carry the power, so the lights go wherever the arm goes.

**Face headlights:** two more small headlights hide in thin slits on either side of his screen, behind smoked covers that match the shell. They're part of the body, so he still has headlights in any setup with the tower arms off (snowblower, sweeper, wheel pods). Each is a 3W white LED on a FemtoBuck driver, aimed about 23° down and dimmed with PWM. In Auto mode he uses the face lights first and adds the arm lights when he needs to aim light somewhere.

**Mood underglow:** a hidden LED strip runs round the underside of the base and lights the floor under him in the same color as his eyes: amber when all is well, green when charging, red for an error, and so on. It's soft in daylight and brighter in the dark, so you can tell his mood across a dark room and see where he is at night. It uses an IP65 sealed strip because it sits near the floor and the wet tools.

**Caution light:** a small amber dome sits on the top deck. It blinks yellow, about once a second, whenever he's moving, and stays dark when he stops. Inside is a 7-LED NeoPixel Jewel under a dome printed in clear PETG, on the same data line as the light strips.

His two tower arms swap too: they plug into two top ports at the back of the top deck, so on garden or deck day one or both can come out for a top tool (spreader, leaf blower) or a cap. See [setups.md](setups.md).
COMET keeps one body and one personality and changes his parts for the job. Every limb plugs into a **limb port** (`docs/limb-port.md`), so a leg can come off and a track pod, an arm, a hand or a yard tool can go on. On garden day he takes his legs off and puts his garden parts on, by himself.

- **Same outer body every day:** white shell, face, pinstripe, six ports. Inner shells and internal modules (water tank, bigger battery, debris bin) swap too, through the top deck.
- **Twist-lock with a powered collar (port rev B):** rev A is a manual twist plus a lock pin, to prove the fit and strength. Rev B keeps the same lugs and slots, but the socket gets a **lock collar turned by a small servo**. The module just pushes in straight; the collar turns 30 degrees to capture its lugs and a spring latch clicks in. To let go, the collar turns back. No hands needed, so he can swap parts himself. If power fails, the spring latch keeps the module locked.
- **Parts rack (on the dock):** each module stands in its own cradle, held at the right height and angle for a port.
- **How he swaps a leg:**
  1. He stands on the other legs (at least 4) and drops his rings low.
  2. He turns his body so the port faces an empty cradle, slides the leg into it, and his collar lets go.
  3. He turns to the cradle with the new module, pushes the port onto it, and the collar locks.
  4. The servo bus reads the new module's ID, and he checks it moves before he drives off.
  He swaps one port at a time and never lifts a leg he needs for balance. For a full change (legs off, tracks on) he works in an order that always leaves him standing on at least 4 supports, or he sits on the rack's support pad while the side ports change.
- **Setups (full list in [setups.md](setups.md), 3D at `setups/index.html`):** Home, Bed day, Floors only, Garden day (tracks, mower deck with full belly shroud, weed hand, trimmer, spreader on top), Deck and driveway (tracks, spray nozzle, scrub brush, leaf blower on top), Snow day (mini snowblower across both front ports), Light snow (two arms holding a spinning sweeper brush), and Wash bay (he rinses himself off after yard work). Yard and snow tools have guards and stop if anything comes close.

## Long-reach wand (under beds, ceiling corners)
- **Why:** a king bed is 76 in deep, so its middle is 38 in in from the side; a queen's is 30 in. His leg reaches only about 10 in past his body. An 8 ft ceiling is 96 in; he reaches about 40 in high.
- **The wand:** a 3-stage telescoping carbon-fiber tube, about 30 in collapsed and 72 in extended. It stands in a holder on the dock and he only picks it up when he needs it.
- **Heads:** a flat under-bed nozzle (about 10 in wide, 1 in tall, on small rollers) and a soft round ceiling brush.
- **Under the bed:** a front hand grabs the wand's handle in grab mode; the handle seals over the hand's nozzle, so suction runs through the leg's air channel into the wand. He zigzags to the middle and back while driving along the side, then does the other side. The nozzle slides on the floor, so the wand's weight is carried by the floor, not his hand. (Bed demo in `app/comet3d.html`.)
- **Beds with 7 in or more underneath:** he can also drop his rings and drive part way under (he's about 6.5 in tall collapsed).
- **Ceiling corners:** a tower arm holds the wand straight up with the ceiling brush, rings up. The brush loosens cobwebs and dust; he vacuums the floor after.
- **Safety:** he only extends the wand all the way when it's straight up or the nozzle is resting on the floor, never sticking straight out in the air.

## Wheel-hands (every limb)
Each limb ends in a **wheel-hand**: a motorized wheel that flips up and tucks behind the wrist, uncovering a 4-finger hand.
- **Wheel mode:** wheel down, fingers folded flat around the hub. Fast, quiet driving on floors.
- **Walk mode:** wheel tucked, fingers spread into a 4-point foot with TPU pads. Fingertips can hook a stair nose for extra grip; better on carpet edges and thresholds.
- **Grab mode:** wheel tucked, fingers close around an object, so any limb can pick up pet toys, socks and the like. No separate gripper tool is needed.
- **Pad mode (soft ground):** the wrist turns the wheel flat and locks it, so the wheel's side face becomes a broad foot, like a snowshoe. A 2.4 in wheel face spreads his weight over about 4.4 in², many times the area of the fingertips, so he doesn't sink in sand, mud, deep carpet or snow. He walks in pad mode (three feet always planted), and the fingers can spread around the pad for grip.
  - **Mud shoes (fold-out petals):** eight thin TPU petals rest folded flat over the wheel's outer face, inside the pad cap. In pad mode the wheel can't roll, so its own motor turns a small cam ring that swings the petals out into a ring about 4.2 in across (13.9 in² instead of 4.4 in²). Standing on three feet, he then presses down at about 0.6 psi, about what a snowshoe does, so he walks across mud or deep snow instead of sinking. Reversing the motor folds them back. No extra servo is needed. (Mud demo in `app/comet3d.html`.)
  - **Getting unstuck:** if a wheel spins without moving him (wheel speed vs. camera and IMU), he stops, lifts that limb, switches to pad mode and walks out. Once he's on firm ground, he flips back to wheels.
  - **Wheel face:** the outer face of the wheel gets a snap-on TPU pad cap with shallow cleats, which covers the spoke windows so mud can't pack in. The current test wheel prints without it.
  - **After soft ground:** he rinses at the dock before driving indoors.
- **Fingers:** tendon-driven. One small servo per hand closes all four together (underactuated, so they wrap around odd shapes), and springs open them. Soft TPU fingertip pads wipe clean.
- **Flip:** one small servo per limb swings the wheel up or down and locks it in both positions.
- **Tools:** the tool connector sits on the back of the palm plate, so a hand can still lock onto a nozzle or brush from the carousel.
- **Picking up flat things (papers, mail, receipts):** fingers can't get under paper lying flat, so each palm has a **soft suction cup** fed from the vacuum line. The palm presses down, a valve opens, and the sheet sticks; then the fingers close around it to hold it. Thin fingernail edges help peel up a corner as a backup.
- **Papers are never thrown away:** Comet stacks them neatly in one "paper spot" you choose on the map (desk tray, counter basket). He asks first about anything that looks like trash (wrappers, receipts).
- **Cost:** 2 extra small servos per limb (12 total), about 40 g more per limb (the valves are printed; see below).

### Telescoping forearms (reach under furniture)
- Each limb's forearm has 2–3 nested stages that slide out (about +6–8 in of reach), driven by a small motor and a printed rack inside the stages (or a cable reel). They stay put when unpowered.
- **The forearm IS the air duct:** the stages are hollow tubes nested inside each other, like a telescoping vacuum wand. A soft TPU wiper ring at each stage joint seals well enough; small leaks are fine.
- **Water:** fixed segments carry water in sealed internal channels. Only across the sliding forearm stages does water run in a coiled, spring-style tube (like a phone cord), since a sliding water seal would drip.
- **Wires:** a coiled cable inside, same as the water line, for the hand's servos and fingertip sensors.
- **Through the joints:** every hip, knee and tower arm joint pivots on a hollow 8 mm stainless axle with a 6 mm bore, so the wires pass straight through the joint centre. They barely move as the joint turns, instead of flexing around the outside.
- The stages retract fully before walking, stepping or shell mode (firmware interlock).
- **First test:** print a pinch-valve + duct test coupon and check that it holds vacuum before printing whole limbs.

## Sense of touch and weight (wheel-hands and tower arm hands)

COMET can feel how hard he's gripping and how heavy something is, in all 8 hands (6 wheel-hands + 2 tower arm hands).

- **Fingertip touch:** a thin force-sensitive pad (FSR, 1/2 in round) under the soft TPU pad of every fingertip: 4 per hand, 32 in all. He feels contact the moment a finger touches, and how hard each finger is pressing.
- **Hand sensor board:** a tiny board (Seeed XIAO RP2040) in each hand reads its 4 fingertips and talks on the servo bus like one more servo, so it needs no extra wires through the limb port. It sends him the 4 finger forces many times a second.
- **Weight in the tower arms:** a small load cell (5 kg / 11 lb) in each tower arm wrist weighs whatever the hand holds. This matters because the arm's worm gear holds weight on its own, so the motor feels almost nothing while the arm is still. The load cell weighs it anyway: lifting, holding or carrying.
- **Weight in the legs:** the STS3215 servos report their load. When a wheel-hand lifts something, he compares the joint loads before and after to estimate its weight. His tilt sensor and the other legs' loads confirm it.

What he does with it:
- **Gentle grip:** he squeezes just enough. Fragile things (an egg, a glass, a toy) get a light grip; a pot gets a firm one. He learns how hard to grip each object he recognizes.
- **Slip catch:** if a finger's force suddenly drops, the object is slipping, so he tightens a little or sets it down. He never tries to catch a falling object.
- **Too heavy:** he test-lifts first. If it's over his limit (about 2 lb at full tower arm reach, more held close to his body), he sets it down and asks for help.
- **Weighing:** he can tell you what something weighs (within a few percent in the tower arms), and he notices if a cup still has liquid in it.
- **Safety:** if a hand meets unexpected force (bumps a person or a pet), it stops and backs off.

## Printed-in air & water channels and valves
- **Internal ducts and water lines:** suction and water channels are printed inside every limb segment, ring and body section (no loose hoses). Where segments snap together, a TPU seal ring in a groove around each channel is squeezed shut; the wrist and hip yaw use printed rotary seals.
- **Pinch valves (palm suction):** a short TPU tube section is printed into the palm, and a cam presses it shut. The cam rides on the finger servo: the first ~20° of travel opens suction and the rest closes the fingers (suction stays on). No extra valve motor.
- **Rotary selector valve (body):** a printed plug valve under the carousel routes the vacuum to the main nozzle, the limb 1–6 palms, the tower arm palm, or the dirty-water tank. One small servo turns it.
- **Check valves (water):** printed TPU duckbill valves on the clean and dirty tanks, so they can't spill in a fall (protect mode).
- **Air parts (vacuum, palm suction):** small leaks are OK because a strong, high-flow blower makes up for them. Print normally (PETG, 3–4 walls, 30–40% infill); only the valve seats need to be smooth.
- **Water parts must stay sealed** because they sit near electronics: PETG at 100% infill, 4+ walls, ~245 °C, 0.006 in layers, and a thin epoxy coat inside. TPU 95A for seals, sleeves and flexures.
- Leak budget: aim for under 15% suction loss from the ducts so battery runtime and noise stay reasonable.

## Tool carousel (inside the body)
- A lazy-susan turntable in the waist, fully enclosed by the shell. One small motor indexes it.
- Two sliding side doors (left and right). The carousel turns the requested tool to a door, the door opens, a limb's wrist docks onto it and twists to lock, and the door closes.
- Nothing sticks out, so nothing snags on furniture, and the tools stay clean and dry.
- Tool slots are short enough to fit when the body is collapsed.
- The battery and water tanks sit below the carousel, in the base, for a low center of gravity.
- **Tool connector:** bayonet twist-lock with magnets for alignment and pogo pins for powered tools. Camera + ID tag on each tool confirms the right one is attached.
- **Tools:** crevice nozzle, dusting brush, wide floor head, spinning edge brush, pet-hair turbo head, scrub brush, microfiber pad, carpet spot head, rotating riser sponge, spot steamer.

## Stairs: adapt to any step
Comet measures every step himself (depth camera + downward ToF) and adapts his leg motion. No fixed stair size is programmed in.
Design envelope (covers US code stairs plus older and steeper homes):
- Rise: 4–8.3 in (code max 7.75 in)
- Run: 9–13 in (code min 10 in); also handles nosing overhang up to ~1.25 in
- Width: 24 in+
- Surfaces: carpet, hardwood, tile, painted. Open-riser stairs are detected and handled slowly.
- Also: thresholds, rug edges, single steps between rooms, landings and winder (turning) steps.
Per step: measure rise/run/nosing → plan foot placement → step → verify with the IMU → clean the tread → next.
For an unknown or out-of-range step, he stops, alerts the app, and does not attempt it.

Footprint: the body never needs to sit on a single tread. Comet stands on his legs (body about 2 in above the steps on stairs, so any drop is short) with his feet spread across the two steps below the one he's cleaning, so the ~13.4 in (34 cm) shell is fine.

### Stair cleaning method: work from the step below
1. Climb to the top without cleaning (or start at the top landing).
2. Clean **top-down**: stand with his feet on the two steps below the target step, body level above them.
3. Reach up and forward with the front limbs (telescoping) and clean the target step's tread, nosing, corners and riser.
4. Step down one step and repeat.
- **Riser scrub:** while one front hand vacuums the tread, the other holds a **rotating sponge** (a soft foam disc with a light scrub pad, spun by a small motor) and lightly scrubs the riser in up-and-down passes, staying clear of the nosing. Light, force-limited pressure, damp not wet. Drips land on the uncleaned step below.
- Top-down means dust and any drips fall onto steps that haven't been cleaned yet, never onto clean ones.
- Reach needed per step: up ~8 in (rise) + forward ~10–12 in (run), well within a front limb's telescoping reach.
- The top landing is cleaned from the top step like a floor, and the bottom step from the floor.
- No rings up, no tower arm and no music on stairs.

## Navigation & mapping
- 2D lidar (under the smoked-glass dome) + depth camera + IMU + wheel odometry.
- ROS 2 `slam_toolbox` builds a map of each floor, and `Nav2` plans routes room to room.
- Multi-floor: a separate map per floor, with the stairs linking them.
- Room labels, no-go zones (pet bowls, cords) and cleaning schedules are set from the phone app.
- Coverage planning: he drives in tidy lanes, then does edges and corners with a limb.
- Obstacles: his legs let him step over thresholds, rug edges and cords instead of getting stuck.
- He collapses his rings to drive under couches and beds; telescoping forearms reach further when he can't fit.

## All-surface cleaning
- Carpet, hardwood, tile, laminate, vinyl.
- Surface detection: camera + suction/brush motor current.
- Suction modes: high on carpet, eco on hard floors.
- Tool choice per surface (for example, the turbo head on carpet and the floor head on wood).

## Wash & scrub (wet cleaning)
- Clean-water tank (~250 ml) with a small 12 V diaphragm pump. The spray line runs through the limb or tower arm to the tool tip.
- Wet tools: spinning scrub brush, microfiber scrub pad, carpet spot-extraction head.
- Dirty water is sucked back up through the limb duct into a separate recovery tank.
- A water separator before the vacuum fan means the motor never takes in water.
- Hard floors: spray → scrub → suck up. Carpet: spot-clean only (light spray + extraction), never soak.
- Stairs: spray small amounts per tread and recover immediately, so nothing drips onto the next step.
- Optional low-foam cleaning solution in the clean tank.
- Waterproofing: sealed electronics bay, conformal-coated boards, drip edges on the shell, tanks in the lowest part of the base.

## Spot steamer (stubborn dirt)
- **Tool head in the carousel:** a small "flash" steamer. A tiny aluminum heater block (~150 W) turns a few drops of clean water into steam on demand, through a short nozzle with a soft brush ring. There's no boiler, so little hot water is ever on board.
- **Use:** only for marked stubborn spots (dried mud, sticky spills). Steam in 10–20 s bursts, let it soak, then scrub with the sponge or brush and vacuum up the moisture.
- **Power reality:** steam is power-hungry. About 150 W from the 4S pack costs about 2–3% battery per spot, with ~20–30 s of heat-up. It's not for whole-floor steaming. Optionally, top up the battery at the dock afterward.
- **Floors:** sealed tile, stone, vinyl and carpet spots only. **Never on hardwood, laminate or unsealed floors** (steam warps them). The floor type comes from the map and camera.
- **Safety (pets and people):**
  - Steam only when the camera and lidar see no pet or person within ~3 ft; stop instantly if one approaches.
  - The nozzle points down only, shielded by the brush ring, never above floor level.
  - Thermal fuse + temperature sensor on the heater; auto-off after 30 s per burst.
  - Protect mode (fall or tip): the heater is cut instantly and the steam valve closes.
  - The hot tool returns to the carousel only after cooling below ~45 °C, and its carousel slot is insulated.
- He can ask first: "Found a sticky spot in the kitchen. Steam it?" (optional setting).

## Tidy-up: pet toys back in their places
- **Grabbing:** uses the 4-finger wheel-hands (no separate gripper tool).
- **Learning toys by asking (no setup):** when Comet finds something that looks like a pet toy he doesn't know yet, he stops, takes a photo, and asks, by voice if you're nearby or with a phone notification and the photo: *"Found this by the couch. Whose is it?"* Answers: Dog's / Cat's / Not a toy / Leave it alone (or say a name out loud). His eyes turn pink with hearts when he finds a toy.
- He remembers the answer (stores the photo and a visual fingerprint) and recognizes that toy from then on, without asking again.
- Things he isn't sure are toys (socks, cables, shoes): he asks about these too, and "not a toy" teaches him to clean around it. If nobody answers, he leaves it where it is.
- **Their places:** mark each spot on the map in the app (dog toy basket, cat toy bin). Each toy can have its own home, or use a default bin per pet.
- **Pick-up:** he stops, aims a hand with the camera, grips and lifts. Limit about 250 g and about ball or plush size; heavier or bigger toys are left and reported.
- **Polite rules:** he only picks up a toy that hasn't moved for ~10 min (so he never steals a toy mid-game), waits if a pet is near it or playing, and never plays tug-of-war: if a pet grabs the toy, Comet lets go.
- **Pick-up before cleaning:** a tidy pass clears the floor first, then he vacuums.
- **Carrying:** he holds the toy in a hand (no storage inside), one at a time, walks it to its bin and drops it in.
- **Report:** "Put away 6 toys. The squeaky duck is under the couch out of reach."

## Control panel (outside, top deck)
- A flush touchscreen (~3.5 in, sealed, works with wet or gloved hands) beside the sensor dome. On-screen buttons cover Clean, Dock, mode (vacuum, wash, scrub, spot) and mute, plus tool, tank levels and errors.
- One physical red stop button stays, for safety: it must work even if the screen or software freezes.
- Status shows in his eye color and light lines (see `docs/character.md`).
- Works without the app or Wi-Fi.

## Shell mode (Comet's hide-in-his-shell move)
Comet tucks into one smooth, closed box: limbs fold under, the tower arm lies flat in its groove, the rings collapse, the sensor dome sinks flush, and the screen goes dark.
- **When startled:** a loud bang, a fall, the dog lunging, or being picked up. He peeks back out after a few seconds of quiet: the eyes fade in and glance around, then he unfolds.
- **When charging:** he settles onto the dock and closes up, and his light lines slowly breathe green.
- **When idle at night:** optional quiet mode.
- Safety bonus: tucked-in limbs and stopped motors are also the safe state for any fault.

### Shell mode = shipping mode
- He ships folded in shell mode, with the limbs latched by a removable transport pin through the base.
- Battery switch OFF / main connector unplugged; LiPo at storage charge (~3.8 V/cell) for transport.
- First power-on runs an "unboxing" sequence: the eyes fade in and peek, then the limbs unfold.

### Shell mode = protect mode (falls)
- **Prevention first:** step/cliff sensors around the base, IMU tilt limits, and on stairs he never steps without at least three feet planted.
- **Fall detection:** IMU free-fall (accel magnitude < ~0.3 g for > ~40 ms) or a sudden tilt past ~35°.
- **Reflex (ESP32, < 20 ms to start):** stop the wheels; switch servos to soft, compliant torque so gears don't strip on impact; tuck the limbs as far as they can go; drop the rings; cut the pump and steamer; eyes go white and wide.
- A one-step fall takes about 0.2 s, so the tuck may only be partly done: **the shell itself must protect him passively.**
- **Passive protection:** TPU corner bumpers and rubber edge strips on the rounded corners; the electronics bay on rubber shock mounts; the Jetson and battery strapped low and central; water tanks with check valves so they don't spill; the sensor dome recessed.
- **After a fall:** he stays shelled, checks every joint and sensor, and sends a phone alert ("I took a tumble on step 6 — all OK" or "left knee servo not responding"). Then he peeks out and only unfolds if everything checks out.

## Electronics
- Reflex brain: ESP32 for servos, wheels, cliff sensors and safety interlocks.
- Thinking brain: Jetson Orin Nano + OAK-D Lite depth camera for vision, planning, voice, beat detection and tool selection.
- Sensors: LD19 lidar, BNO085 IMU, VL53L1X ToF sensors.
- Actuators: Feetech STS3215 serial-bus servos for the limb joints, Pololu micro metal gearmotors for the wheels (DRV8833 drivers).
- Lights: WS2812B/SK6812 strips for the light lines and the mood underglow (IP65 strip under the base); RGB LED matrices or a small display for the eyes; a NeoPixel Jewel in the amber caution beacon on top; 3W white LEDs on FemtoBuck drivers for the four headlights (two in the arm tips, two beside the screen).
- Battery: 4S LiPo with a 12 V buck converter.

## Dock (base station)
- Charges him, empties his dirty water, refills clean water, empties his dust bin, and rinses and dries his pads. He backs onto it by himself.
- **Modular water bay:** a tank module (two slide-out 1-gallon jugs) or a plumbed module (water line + drain). Both use the same ports, and the dock detects which one is fitted.
- Ports under his base are cone receptacles with TPU duckbill check valves (no drips). Dock nozzles have TPU face rings. Magnets and guide rails align him; pogo pins charge him.
- Full design: `docs/dock.md`. 3D: "Dock demo" in `app/comet3d.html`.

## Targets
- Total mass about 27 lb fully loaded, from the weight budget in [strength.md](strength.md). Weigh the real parts as they arrive.
- Step time 30–60 s; floor speed ~1 ft/s

## Design history (superseded)
- v1: four 2-DOF wheel-legs + one arm on a box body. v2: four identical swap-limbs, balancing on two. v3: one-stage telescoping body + internal carousel. v4/v5: six limbs incl. two shoulder arms on the upper shell, 2-ring lift, graphite/copper then earth-tone styling. All replaced by the current design above.
