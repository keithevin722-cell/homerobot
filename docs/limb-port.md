# Limb port

**Rule:** there is one COMET, with one body, and he changes his parts for the job (see [setups.md](setups.md)). The center of that is the **limb port**: one standard socket that a leg, a wheel pod, a track pod or a tool plugs into. Any module fits any of his eight ports: six around the bottom ring and two on top.

| Module | Plugs into | Used in setup |
|---|---|---|
| Wheel-hand leg | Any port | Home, Bed day (6) |
| Wheel pod (big wheel on a short stub) | Side ports, 90° and 270° | Floors only (2) |
| Caster | Any port | Floors only (4) |
| Track pod (own bigger motor) | Side ports, 90° and 270° | Garden day, Deck and driveway, Snow day, Light snow, Wash bay (2) |
| Weed-picking hand | Front ports | Garden day |
| String trimmer | Rear ports | Garden day |
| Scrub brush, spray nozzle | Front ports | Deck and driveway |
| Outrigger stub | Any port | Extra footing on slopes |
| Tower arm | Top ports | Home, Bed day (2); Garden day, Snow day, Light snow, Wash bay (1) |
| Leaf blower nozzle | Top ports | Deck and driveway |
| Seed and fertilizer spreader | Top ports | Garden day; Snow day and Light snow (loaded with ice melt) |
| Mini snowblower (two-port module) | Both front ports, 30° and 330° | Snow day |
| Snow sweeper, 2 arms + spinning brush (two-port module) | Both front ports, 30° and 330° | Light snow |
| Scrub brush (rear) | Rear ports | Snow day, Light snow |
| Blank cap | Any unused port | All |

## Where the ports are

COMET's six ports sit evenly around the bottom ring at 30°, 90°, 150°, 210°, 270° and 330° (0° = straight ahead), all at one height. The ports at **90° and 270°** point straight out the left and right sides, so a track pod there runs front to back.

**Two-port modules:** the snowblower and the snow sweeper lock into both front ports at once, so wide tools sit centered in front of him and both ports share the load and power.

**Top ports:** two more of the same port face up at the back of the top deck, 4.4 in apart. The tower arms plug in there and fold forward into their grooves, so they pop out like any other module. Same lugs, pins and bolts as the bottom ports, so a top tool could go on a bottom port and the other way around.

## Port spec (rev A)

The port is a **twist-lock**, like a camera lens: push the module in, twist 30°, drop in the lock pin. To swap: pull the pin, twist back, pull out.

| | |
|---|---|
| Size | 2.4 × 2.4 in square face; the socket is 0.71 in deep |
| Bore | 1.57 in across, with 3 slots for the module's 3 lugs |
| One way only | The lugs are spaced unevenly (0°, 110°, 230°) and there's an index notch on the edge to line up |
| Lock | 30° twist, then a 0.12 in lock pin drops through both flanges so it can't twist loose |
| Load | The lugs take the pull on 45° faces (so both parts print with no supports). Designed for 30 lb per port |
| Power + data | 5 spring (pogo) pins in the socket floor: 2 for 12V power (up to 10A), 3 for the servo bus. They touch copper pads on the module's tip only when it's locked, so nothing is live while you twist |
| Mounting | 4 × M4 bolts on a 1.75 in square fix the socket to the body and the plug to the module |
| Water and air | Later: two through-ports with the seal rings from the segment test (C-VT313 / C-VT314) |

## Rev B: powered lock (so COMET can swap parts himself)

Same lugs, slots and contacts as rev A, but the socket gets a lock collar turned by a small servo, plus a spring latch that holds if power fails. A module just pushes in straight; the collar turns 30° to capture it. Rev A (manual twist + pin) comes first to prove the fit and the strength. See "Swappable parts" in `design.md`.

## Test print

`gcode/SK_LIMB_PORT_TEST.gcode` (PETG, about 6.3 h, 2.9 oz) prints the socket, a plug, a blank cap and the lock pin, all flat with no supports. PLA version: `gcode/pla/PLA_LIMB_PORT_TEST.gcode`.

What to check:
1. Line up the notches, push the plug in: it should slide in without forcing.
2. Twist 30°: smooth, no binding. The lock pin holes line up at the end.
3. Drop the pin in, then pull hard on the plug: it shouldn't move more than a hair.
4. Try the plug in the wrong orientation: it shouldn't go in.
5. The cap should twist in and out the same way.

Later checks, once parts arrive: press in five 3/16 in pogo pins, stick copper tape on the plug's pads, and confirm each pin only touches its pad when locked. Then bolt the socket to a board and hang weight from the plug to test the 30 lb load.

## Shared part numbers

Shared parts start with **S** instead of C, L or T: `S-LP101-A` fits all three robots. Groups: LP limb port, EL electronics, BT battery, FC face, CH charging. Bought parts keep their `C-B` numbers for now; they are the same parts on every version.

| Part # | Part |
|---|---|
| `S-LP101-A` | Limb port, body side (socket plate with heat-set inserts) |
| `S-LP102-A` | Limb port, module side (plug plate with key) |
| `S-LP103-A` | Limb port blank cap |
| `S-LP104-A` | Limb port lock pin |

