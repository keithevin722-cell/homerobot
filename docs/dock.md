# COMET's dock (base station)

COMET's home base. When he parks here, he charges, gets fresh water, has his dirty water and dust bin emptied, and his scrub pads rinsed and dried. Then he goes back to work without you.

The dock is **modular**. The rear of the dock has one **water module bay**, and you choose what goes in it:
- **Tank module:** two slide-out 1-gallon tanks. Works anywhere there's an outlet.
- **Plumbed module:** hooks to a water line and a drain. Fully hands-off.

Both modules slide into the same bay and connect through the same ring-sealed ports and a 4-pin plug. The dock reads which module is fitted, so you can start with tanks and switch to plumbed later without changing anything else.

## Layout (about 16 × 18 × 12 in)
- **Ramp + floor:** a low ramp that COMET backs up onto. V-shaped guide rails steer his base into place.
- **Floor ports:** three nozzles rise slightly from the floor where his base lands: clean water in, dirty water out, dust out. Two spring contacts charge him, and two magnets pull him into exact alignment.
- **Rear tower:**
  - top: the dry electronics bay (ESP32, charger, power supply input), with the dock's own touch button and status light
  - middle: the dust bin and dock fan, with a washable filter
  - bottom: the water module bay
- **Rinse tray:** a shallow tray at the front edge where he can dip and spin his scrub pads before drying.
- **Pad dryer:** a small fan blows warm air (≤ 40 °C) over the pads.
- **Leak tray:** the whole water side sits in a sealed tray with a leak sensor. The electronics sit above it and apart.

## How docking works
1. When his battery is low, a tank needs service, or a job is done, COMET drives home.
2. His camera finds a printed marker on the dock's tower, and he turns and backs up the ramp.
3. The guide rails center him, the magnets pull the last few millimeters, and his base settles onto the floor nozzles. The TPU face rings seal as his weight presses down.
4. The dock checks the charge contacts first, then runs its service steps in order:
   1. **Dust out:** the dock fan pulls his bin empty (10–15 s).
   2. **Dirty water out:** pump 1 draws his recovery tank empty into the dirty tank or the drain.
   3. **Rinse:** a splash of clean water flushes his recovery tank, then that's drawn out too.
   4. **Clean water in:** pump 2 fills his clean tank until his float sensor says full.
   5. **Pads:** rinse in the tray, then warm-air dry.
   6. **Charge:** a balance charger brings the 4S pack up. His eyes and light lines breathe green.
5. When he drives off, his port valves snap shut, so nothing drips.

## Ports: no drips by design
The ports reuse the parts from the valve test:
- **On COMET:** each port is a cone-shaped receptacle in his base with a **TPU duckbill check valve** inside. The duckbill only lets flow one way: in for clean water, out for dirty water and dust. It's closed whenever the dock isn't pumping, so nothing spills when he leaves or falls.
- **On the dock:** each port is a short nozzle with a **TPU face ring** around it. The cone centers the nozzle, and his weight squeezes the ring shut.
- **Charging:** two spring-loaded contacts (pogo pins) on the dock touch two copper pads on his base. Charging only starts once the dock sees the contacts are firmly made.
Printable test: see "Dock port test" below.

## Tank module
- Two food-safe 1-gallon (3.8 L) jugs ride in printed caddies that slide out the back: **clean** (blue cap) and **dirty** (brown cap).
- Each caddy cap has a printed quick-connect with a TPU seal and a duckbill, so a jug doesn't spill when you pull it out.
- Level sensors (non-contact, mounted on the outside of the jugs) tell the app when clean water is low or dirty water is full.
- One gallon covers many cleaning runs, so you'd refill and dump every week or two.

## Plumbed module
- **Clean in:** connects to a cold-water line (a tee under a sink, or a fridge or washer line) through a shut-off, a sediment filter, a **normally-closed solenoid valve** and a check valve. It fills a small buffer tank (~0.5 L) inside the module, with a float switch and an overflow safety switch.
- **Dirty out:** the dirty pump sends waste through a check valve into a drain hose with an air gap: a standpipe, laundry drain or sink tailpiece.
- **Safety:** the solenoid is closed whenever power is off. A leak sensor shuts everything off and alerts the app. Only cold water is used.

## Printable vs. bought
- **Printed (PETG, plus TPU seals):** the ramp and floor in snap-together sections, guide rails, the tower shell, the dust bin, the jug caddies and caps, the buffer tank (sealed, 100% infill + epoxy), the port nozzles and receptacles, the rinse tray and the leak tray. All channels are inside the parts, with TPU seal rings between sections (`docs/fits.md`).
- **Bought:** 2 small 12 V pumps, a dock blower, a 24 V power supply, a 4S balance-charger module, an ESP32, level sensors, pogo pins, magnets, a leak sensor, a filter, and the jugs. The plumbed module adds a solenoid valve, a filter, fittings and a drain hose. Prices are on the parts page: about $307 for the dock with the tank module, plus about $57 for the plumbed add-on.

## Safety
- Plug the dock into a GFCI outlet.
- Water parts sit low in the leak tray; electronics sit high and apart.
- The LiPo charger has its own temperature sensor and stops if the pack gets warm, or if the contacts aren't solid.
- The pad dryer never goes above 40 °C.

## Dock port test (print first)
This test checks that COMET's ports seal on the dock and stay dry when they separate. Files: `gcode/SK_DOCK_PORT_PETG.gcode` + `gcode/SK_DOCK_PORT_TPU.gcode` (or `gcode/pla/PLA_DOCK_PORT.gcode` for a PLA fit check). CAD: `cad/build_dock_port.py`.
- **Parts:**
  - **COMET plate:** two cone receptacles, one marked IN (duckbill tip up) and one marked OUT (duckbill tip down), with hose barbs on top
  - **Dock plate:** two nozzles with face-ring grooves, side hose barbs, magnet pockets and pogo-pin pockets
  - **TPU:** 2 duckbills and 2 face rings
- **You'll also need:**
  - 4 disc magnets, 5/16 × 1/8 in (sold as 8 × 3 mm) (press them in, opposite poles facing)
  - 20 in of 5/16 in ID silicone tubing (sold as 8 mm ID)
  - a syringe or the hand pump
- **Test steps:**
  1. Fit the face rings and duckbills (slit the duckbill tips first).
  2. Set the COMET plate onto the dock plate. The magnets and cones should snap it into place.
  3. Push water into the dock-side IN barb. It should flow up and out of the COMET plate's IN barb.
  4. Suck on the dock-side OUT barb. Water poured into the COMET OUT barb should be pulled through.
  5. Lift the COMET plate off. Neither port should drip, and the face rings should leave no puddle.
- **Pass:** it seals with the plate's weight plus the magnets, there are no drips on separation, and the cones self-center from 1/8 in off.
