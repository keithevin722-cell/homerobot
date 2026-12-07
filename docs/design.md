# Design notes

## Stairs: adapt to any step
Skitter measures every step itself (depth camera + downward ToF) and adapts its leg motion; no fixed stair size is programmed in.
Design envelope (covers US code stairs plus older/steeper homes):
- Rise: 100–210 mm (code max ~196 mm / 7.75 in)
- Run: 230–330 mm (code min ~254 mm / 10 in); also handles nosing overhang up to ~32 mm
- Width: 600 mm+ (robot footprint must fit on one tread)
- Surfaces: carpet, hardwood, tile, painted; open-riser stairs detected and handled slowly
- Also: thresholds, rug edges, single steps between rooms, landings and winder (turning) steps
Per step: measure rise/run/nosing -> plan foot placement -> step -> verify with IMU -> clean tread -> next.
Unknown/out-of-range step: stop, alert the app, do not attempt.

Footprint: the body never needs to sit on a single tread. Skitter stands on his legs (body ~4.3 in / 11 cm above the steps), feet spread across the two steps below the one he's cleaning, so the round ~13.4 in (34 cm) shell is fine.

### Stair cleaning method: work from the step below
1. Climb to the top without cleaning (or start at the top landing).
2. Clean **top-down**: stand with his feet on the two steps below the target step, body level above them.
3. Reach up and forward with the front limbs (telescoping) and clean the target step's tread, nosing, corners, and riser.
4. Step down one step and repeat.
- **Riser scrub:** while one front hand vacuums the tread, the other holds a **rotating sponge** (soft foam disc with a light scrub pad, spun by a small motor) and lightly scrubs the riser (front face of the step) in up-and-down passes, staying clear of the nosing. Light pressure only (force-limited), damp not wet; drips are caught on the uncleaned step below.
- Top-down means dust and any drips fall onto steps not cleaned yet, never onto clean ones.
- Reach needed per step: up ~8 in (rise) + forward ~10–12 in (run): within a front limb's ~16 in total reach.
- The top landing is cleaned from the top step like a floor; the bottom step from the floor.

## Scope: whole home
Skitter cleans every floor in the house, not just the stairs: all rooms, hallways, under furniture, and the stairs between floors.

## Navigation & mapping
- 2D lidar (in the copper top puck) + depth camera + IMU + wheel odometry.
- ROS 2 `slam_toolbox` builds a map of each floor; `Nav2` plans routes room to room.
- Multi-floor: separate map per floor, stairs are the link between them.
- Room labels, no-go zones (pet bowls, cords), and cleaning schedules set from a phone app.
- Coverage planning: drives in tidy lanes, then edges and corners with the arm.
- Obstacles: legs let it step over thresholds, rug edges, and cords instead of getting stuck.
- Crouches to drive under couches/beds; arm reaches further when it can't fit.

## Limbs v2: four identical swap-limbs (supersedes the 4-leg + 1-arm layout below)
- 4 identical limbs, each: shoulder/hip yaw + pitch, elbow/knee, wrist, wheel foot, tool-changer at the wrist.
- Any limb can be a leg or an arm at any moment; the controller assigns roles.
- **Floor mode:** balances upright on 2 wheel-legs (self-balancing, like a two-wheeled balancer, using the IMU). The other 2 limbs are free arms: vacuum nozzle, scrub brush, etc.
- **Stair / rough mode:** all 4 limbs go down for stable climbing; tools fold away.
- **Recovery:** if balance is lost, the arms drop to the floor as legs to catch it.
- Box body (chamfered) with the visor eye in the front face, lidar puck on top.
- Cost: 16 actuators + 4 wheel motors; balancing on 2 needs fast control loops (ESP32 at ~500 Hz+).

## Wheel-legs (v1 notes)
- 4 legs, 2 DOF each (hip + knee) on ~35 kg·cm serial-bus servos.
- Motorized wheel on each foot (small geared hub motor), lockable to act as a foot.
- **Floors:** legs crouch low, drives on 4 wheels (fast, efficient, fits under furniture).
- **Stairs:** walks up/down, front legs step first then rear; wheels lock while stepping and roll to reposition on the tread.
- Crouch height targets furniture clearance; stand height clears one step.

## Arm (one)
- 4 DOF (shoulder yaw, shoulder pitch, elbow, wrist) + one telescoping stage for reach under furniture.
- Vacuum hose routed through the arm to the tool tip.
- Folds flat along the top of the shell when not in use.
- Arm MUST be folded before any stepping (firmware interlock).

## Tool changer
- Bayonet twist-lock with magnets for alignment; pogo pins for powered tools.
- Tools: crevice nozzle, dusting brush, wide floor head, spinning edge brush, pet-hair turbo head, rotating riser sponge, spot steamer.

## Wash & scrub (wet cleaning)
- Clean-water tank (~250 ml) with a small 12V diaphragm pump; spray line runs up the arm to the tool tip.
- Wet tools: spinning scrub brush, microfiber scrub pad, carpet spot-extraction head.
- Dirty water is sucked back up the arm into a separate recovery tank.
- Water separator before the vacuum fan so the motor never ingests water.
- Hard floors: spray -> scrub -> suck up. Carpet: spot-clean only (light spray + extraction), never soak.
- Stairs: spray small amounts per tread and recover immediately so nothing drips onto the next step.
- Optional cleaning solution in the clean tank (low-foam).
- Waterproofing: sealed electronics bay, conformal-coated boards, drip edges on the shell, tanks in the lowest part of the belly.

## Limb layout v6 + tower arm (current)
- **All walking limbs on the base:** mounted around the outside of the bottom base, staggered high/low evenly from the base's top to its bottom, so they fold flat in layers and tuck under in shell mode. No limbs on the rings; nothing to route through moving parts for them.
- **Tower arm (for counters and tables):** one articulated arm that folds flat into a groove in the top deck (like a desk lamp folding down) and rises with the tower.
  - Shoulder swivel + lift, elbow, wrist twist + tilt, plus a 3-stage telescoping forearm (~+8 in).
  - Hand: 4 fingers, palm suction, and the tool connector (rotating sponge, spray nozzle, microfiber pad, small squeegee).
  - Light build (PETG + micro servos, shoulder motor inside the top shell) to keep weight up high to ~400 g.
- **Counter/table routine:** outriggers out → tower up to just above the surface → **clear** (slide/lift items aside to a clear zone; light, unbreakable items only at first, ~1 lb max) → **spray** a light mist → **scrub/wipe** with the rotating sponge → **dry** with the microfiber pad → put items back where they were (camera remembers positions).
- **Crumb drawer:** a thin squeegee blade slides out of the top shell's front edge; the arm sweeps crumbs toward it and the palm suction pulls them into a small top bin (emptied into the base bin at the dock).
- **Water:** a coiled tube runs up the tower to the arm's spray nozzle; tiny amounts only, drip-checked.
- **Reach:** tower top at ~24 in body height + outrigger lift, arm reaches countertops (36 in) and dining tables (~30 in), about 14 in in from the edge; for the middle of a big table he moves around it.
- Replaces the two shoulder arms from v5.

## Body lift: 4 telescoping rings
- Body ~6.5 in collapsed → ~24 in fully up; arm reach ~40 in (kitchen counters, tables, desks).
- **Outrigger stance before going tall:** he parks, then extends four limbs (telescoping) straight out and plants them wide like a crane's outriggers. Support footprint grows from ~19 in to ~35 in across, so the low center of gravity stays well inside it.
- **Brace hand:** at a counter, one front hand can press flat on the counter edge or cabinet face as an extra support point while the other hand works.
- **Rules:** full height only when parked in outrigger stance; never on stairs or while driving; tilt sensor drops the rings instantly if he leans; rings latch at each height; heavy parts (battery, tanks, computer) stay in the base.
- Same single winch + pulley cascade lifts all four rings together.
- **Shoulder arms ride up with the top:** the six base limbs can't reach counter height (they mount on the lower shell), so two slim telescoping shoulder arms live folded flush inside the upper shell's sides and rise with the rings. At the counter: one braces flat on the counter edge, the other wipes with the rotating sponge. (8 limbs total: 6 base + 2 shoulder.)
- Outrigger legs also push the body up a few inches for extra height when parked.
- 3D: "Counter demo" in app/skitter3d-round.html.

## Body lift: 2 telescoping rings (previous)
- Lower shell + 2 nested rings + upper shell. Body height ~6 in collapsed → ~15 in fully up (was 6 → 10 in with one stage).
- One motor + small winch; a cable runs over pulleys through both rings so all stages rise together (forklift-mast style); gravity lowers, the motor controls speed. Rings have printed guide rails and PTFE/felt glide pads.
- Wires and water lines in coiled cable inside the column.
- Personality use: pops up tall when curious/excited, squishes down when shy.
- Max reach with an arm pointed up and body fully up ≈ 31 in (79 cm).
- Printing: shell and rings are larger than the CR-6 SE bed (235 mm), so they print in quarter sections joined with pins + glue at hidden seams.

## Body shape (current): soft square
- Squircle (superellipse, n≈4) footprint: square-ish, but every corner and edge rounded — no sharp edges anywhere. ~13.4 in across the upper shell, ~12 in the lower.
- Six identical limbs spaced every 60° around the rim (face between the two front limbs).
- Flat front face carries the visor; hinged copper/terracotta shutter folds down over it.
- 3D: app/skitter3d-round.html (routine, stairs demo, steam demo).

## Smooth everywhere (styling rule)
- **Shape:** squarish box with generously rounded corners and edges (≈15–20 mm corner radius, soft fillets on every edge) — still reads as a box, never sharp.
- **Tucked limbs close flush:** each limb folds into a fitted pocket in the shell; a curved sliding cover (or the limb's own outer panel, shaped to match the shell) closes over it, so shell mode is one smooth, unbroken box.
- **Sensor puck retracts flush** into the top deck in shell mode; rises when active.
- **Touchscreen under flush glass**, no bezel lip. **Stop button sits flush** in a slightly recessed ring so it can't be bumped by accident but leaves no bump.
- **Doors, shutter, seams:** flush panels, hidden hinges, tight even gaps; no exposed screws (screws go in from inside or under covers).
- Printing: fillets on all CAD edges, 0.12–0.16 mm layers on visible shell parts, light sanding + primer + paint for a smooth finish.

## Retractable body + internal lazy-susan tool carousel (v3)
- **Telescoping body:** upper shell slides over the lower shell on a central lead screw.
  - Collapsed ~12 cm tall: drives under couches/beds.
  - **Hide-away face:** when Skitter ducks down, a curved copper shutter slides down over the visor and the eye goes dark, so the face disappears into a smooth box. When it rises, the shutter lifts and the eye blinks back on.
  - Extended ~25 cm tall: stair clearance, reach countertop edges and step backs.
  - Cables in a coiled/folding cable track; water lines in kink-proof flexible tubing.
- **Tool carousel inside the body:** a lazy-susan turntable in the waist, fully enclosed by the shell. One small motor indexes it.
  - Two sliding side doors (left/right). The carousel turns the requested tool to a door, the door opens, a limb's wrist docks onto it and twists to lock, door closes.
  - Nothing sticks out, so nothing snags on furniture; tools stay clean and dry.
  - Collapsing the body lowers the carousel with it; tool slots are short enough to fit the collapsed height.
  - Battery and water tanks sit below the carousel, in the base, for a low center of gravity.

## Shoulder arms (v4: six limbs)
- Two extra arms mounted on the sides of the **upper shell**, so they rise with the telescoping body and reach higher (counter edges, shelves, door handles).
- Each: shoulder swivel + lift, elbow, wrist, and a 4-finger hand with palm suction (no wheel). 5 servos per arm.
- The 4 lower limbs keep wheel-hands for driving/walking/climbing; the shoulder arms do the handling, so Skitter can drive and work at the same time.
- Tuck flat against the upper shell sides in shell mode; folded before stepping (interlock).
- Cost: +10 servos, ~+400 g.

## Wheel-hand feet (every lower limb)
Each limb ends in a **wheel-hand**: a motorized wheel that flips up and tucks behind the wrist, uncovering a 4-finger hand.
- **Wheel mode:** wheel down, fingers folded flat around the hub. Fast, quiet driving on floors.
- **Walk mode:** wheel tucked, fingers spread into a 4-point foot with TPU pads. Fingertips can hook a stair nose for extra grip when climbing; better on carpet edges and thresholds.
- **Grab mode:** wheel tucked, fingers close around an object. Picks up pet toys, socks, etc. with any limb — no separate gripper tool needed.
- **Fingers:** tendon-driven, one small servo per hand closes all four together (underactuated, so they wrap around odd shapes); springs open them. Soft TPU fingertip pads, wipe-clean.
- **Flip:** one small servo per limb swings the wheel up/down; locks in both positions.
- **Tools:** the tool-changer moves to the back of the hand's palm plate, so a hand can still lock on a nozzle or brush from the carousel.
- **Picking up flat things (papers, mail, receipts):** fingers can't get under paper lying flat, so each palm has a **soft suction cup** fed from the vacuum line. Palm presses down, a valve opens, the sheet sticks; fingers close around it to hold it. Thin fingernail edges help peel up a sheet's corner as backup.
- **Papers are never thrown away:** Skitter stacks them neatly in one "paper spot" you choose on the map (desk tray, counter basket). Anything that looks like trash (wrappers, receipts) he asks about first.
- **Cost:** +2 small servos per limb (8 total), ~+40 g per limb (valves are printed — see below).

## Printed-in air & water channels and valves
- **Internal ducts:** suction channels printed inside each limb segment (no loose hoses). Short TPU sleeves seal across each joint; the wrist uses a printed rotary seal.
- **Pinch valves (palm suction):** a short TPU tube section printed into the palm; a cam presses it shut. The cam rides on the finger servo: first ~20° of travel opens suction, the rest closes the fingers (suction stays on) — no extra valve motor.
- **Rotary selector valve (body):** printed plug valve under the carousel routes the vacuum to: main nozzle / limb 1–4 palms / dirty-water tank. One small servo turns it.
- **Check valves (water):** printed TPU duckbill valves on the clean and dirty tanks so they can't spill in a fall (protect mode).
- **Air parts (vacuum, palm suction):** small leaks are OK — a strong, high-flow blower makes up for them. Print normally (PETG, 3–4 walls, 30–40% infill); only the valve seats need to be smooth.
- **Water parts must stay sealed** (they sit near electronics): PETG at 100% infill, 4+ walls, ~245°C, 0.15 mm layers, thin epoxy coat inside. TPU 95A for seals, sleeves and flexures.
- Leak budget: aim for <15% suction loss from ducts so battery runtime and noise stay reasonable.

### Telescoping forearms (reach under furniture)
- Each limb's forearm has 2–3 nested stages that slide out (~+150 mm reach). Driven by a small motor + printed rack inside the stages (or a cable reel), and stays put when unpowered.
- **The forearm IS the air duct:** the stages are hollow tubes nested inside each other, like a telescoping vacuum wand. A soft TPU wiper ring at each stage joint seals well enough (small leaks are fine).
- **Water stays in a real tube:** a coiled, spring-style tube (like a phone cord) inside the stages stretches as they extend; no sliding seals for water.
- **Wires:** a coiled cable inside, same as the water line, for the hand's servos and fingertip sensors.
- Stages retract fully before walking, stepping or shell mode (firmware interlock).
- **First test:** print a pinch-valve + duct test coupon and check that it holds vacuum before printing whole limbs.

## Tidy-up: pet toys back in their places
- **Grabbing:** uses the 4-finger wheel-hands (no separate gripper tool).
- **Learning toys by asking (no setup):** when Skitter finds something that looks like a pet toy but he doesn't know it yet, he stops, takes a photo, and asks — by voice if you're nearby, or a phone notification with the photo: *"Found this by the couch. Whose is it?"* Answers: Dog's / Cat's / Not a toy / Leave it alone (or say a name out loud).
- He remembers the answer (stores the photo + a visual fingerprint) and recognizes that toy from then on — no asking again.
- Unknown things he isn't sure are toys (socks, cables, shoes): asks too, and "not a toy" teaches him to clean around it. If nobody answers, he leaves it where it is.
- **Their places:** mark each spot on the map in the app (dog toy basket, cat toy bin). Each toy can have its own home, or a default bin per pet.
- **Pick up:** stops, aims the arm with the camera, grips, lifts. Limit ~250 g and about ball/plush size; heavier or bigger toys get left and reported.
- **Polite rules:** only picks up a toy that hasn't moved for ~10 min (so it never steals a toy mid-game); waits if a pet is near it or playing; never tug-of-war — if a pet grabs the toy, Skitter lets go.
- **Pick-up before cleaning:** a tidy pass clears the floor first, then vacuums.
- **Carrying:** holds the toy in the gripper (no storage inside), one at a time; walks it to its bin and drops it in.
- **Report:** "Put away 6 toys. The squeaky duck is under the couch out of reach."

## Control panel (outside, top deck)
- Flush touchscreen (~3.5 in, sealed, glove/wet-tolerant) beside the lidar puck: on-screen buttons for Clean, Dock, mode (vacuum, wash, scrub, spot), mute, plus tool, tank levels and errors.
- One physical red stop button stays (safety: must work even if the screen or software freezes).
- Status light ring around the lidar puck: battery level + mode color.
- Works without the app or Wi-Fi.

## Shell mode (Skitter's hide-in-its-shell move)
Like a crab pulling into its shell, Skitter tucks into a closed box:
- Limbs fold flat against the sides, body collapses, copper shutter closes over the eye.
- **When startled:** a loud bang, a fall, the dog lunging, or being picked up. Peeks back out after a few seconds of quiet (shutter lifts a crack first, eye glances around, then it unfolds).
- **When charging:** settles onto the dock and closes up; the light ring slowly breathes with charge level.
- **When idle at night:** optional quiet mode.
- Safety bonus: tucked-in limbs and stopped motors is also the safe state for any fault.

### Shell mode = shipping mode
- Ships folded in shell mode, limbs latched by a removable copper transport pin through the body.
- Battery switch OFF / main connector unplugged; LiPo at storage charge (~3.8 V/cell) for transport.
- First power-on: "unboxing" sequence — shutter cracks open, eye peeks, limbs unfold.

### Shell mode = protect mode (falls)
- **Prevention first:** step/cliff sensors at every corner, IMU tilt limits, never step without all four limbs planted on stairs.
- **Fall detection:** IMU free-fall (accel magnitude < ~0.3 g for > ~40 ms) or sudden tilt past ~35°.
- **Reflex (ESP32, < 20 ms to start):** stop wheels; servos switch to soft/compliant torque so gears don't strip on impact; limbs tuck as far as they can; shutter snaps closed (spring-loaded, released by a small latch — faster than a motor); pump off.
- A one-step fall takes ~0.2 s, so the tuck may only be partly done: the **shell itself must protect him passively.**
- **Passive protection:** TPU corner bumpers and rubber edge strips on the chamfers; electronics bay on rubber shock mounts; Jetson and battery strapped low and central; water tanks with check valves so they don't spill; lidar puck recessed.
- **After a fall:** stays shelled, checks every joint and sensor, sends a phone alert ("I took a tumble on step 6 — all OK / left knee servo not responding"), then peeks out and only unfolds if everything checks out.

## Spot steamer (stubborn dirt)
- **Tool head in the carousel:** a small "flash" steamer — a tiny aluminum heater block (~150 W) that turns a few drops of clean water into steam on demand, through a short nozzle with a soft brush ring. No boiler, so little hot water is ever on board.
- **Use:** only for marked stubborn spots (dried mud, sticky spills): steam bursts 10–20 s, let it soak, then scrub with the sponge/brush and vacuum up the moisture.
- **Power reality:** steam is power-hungry. ~150 W from the 4S pack ≈ 2–3% battery per spot; heat-up ~20–30 s. Not for whole-floor steaming. Optional: top up the battery at the dock afterward.
- **Floors:** sealed tile, stone, vinyl, and carpet spots only. **Never on hardwood, laminate, or unsealed floors** (steam warps them); floor type from the map/camera.
- **Safety (pets & people):**
  - Steam only when the camera/lidar see no pet or person within ~1 m; stops instantly if one approaches.
  - Nozzle points down only, shielded by the brush ring; never above floor level.
  - Thermal fuse + temperature sensor on the heater; auto-off after 30 s per burst.
  - Protect mode (fall/tip): heater cut instantly, steam valve closes.
  - Hot tool returns to the carousel only after cooling below ~45°C; carousel slot is insulated.
- Asks first: "Found a sticky spot in the kitchen. Steam it?" (optional setting).

## Belly storage (v2 notes, superseded by the internal carousel above)
- Rotating carousel under the shell holds the dry + wet tools.
- Fixed in the belly: dust bin, clean-water tank, recovery tank.
- Carousel turns to present a tool at a belly hatch; arm reaches down, twists to lock/unlock.
- Camera + ID tag on each tool confirms the right one is attached.

## All-surface cleaning
- Carpet, hardwood, tile, laminate.
- Surface detection: camera + suction/brush motor current.
- Suction modes: high on carpet, eco on hard floors.
- Tool choice per surface (e.g. turbo head on carpet, floor head on wood).

## Electronics
- Reflex brain: ESP32 — servos, wheels, cliff sensors, interlocks.
- Thinking brain: Jetson Orin Nano + depth camera — vision, planning, voice, tool selection.
- Battery: 4S Li-ion.

## Future: base station
- Charges, refills clean water, empties recovery tank and dust bin, dries scrub pads.

## Targets
- Total mass ~3.5–4 kg with full water tank
- Step time 30–60 s; floor speed ~0.3 m/s
