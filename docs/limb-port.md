# Limb port (shared by all 3 COMETs)

**Rule:** COMET, COMET Lite and COMET Trail share parts wherever they can. The center of that is the **limb port**: one standard socket that a leg, a wheel pod or a track pod plugs into. Any module fits any robot's port.

| Module | Plugs into | Used on |
|---|---|---|
| Wheel-hand leg | Any port | COMET (6 ports) |
| Wheel pod (COMET's wheel + tire on a short stub) | Side ports | COMET Lite (2) |
| Track pod (own bigger motor) | Side ports, 90° and 270° | COMET Trail (2); COMET too, for sand or mud |
| Outrigger stub | Any port | Trail on slopes; COMET for extra footing |
| Blank cap | Any unused port | All |

## Where the ports are

COMET's six ports sit evenly around the bottom ring at 30°, 90°, 150°, 210°, 270° and 330° (0° = straight ahead), all at one height. The ports at **90° and 270°** point straight out the left and right sides, so a track pod there runs front to back. Lite and Trail use the same two side positions.

## Port spec (rev A, concept)

| | |
|---|---|
| Face | 2.4 × 2.4 in square plate, 0.3 in thick |
| Bolts | 4 × M4, on a 1.75 in square; brass heat-set inserts in the body side |
| Locating key | 0.4 in tab on top, so a module only goes in one way |
| Load | Designed for 30 lb per port (Trail rides on 2 ports) |
| Power | XT60 in the center: 12V, up to 10A for a track pod motor |
| Data | 3-pin servo bus (power, ground, signal), same as the STS3215 servos |
| Module ID | Each module answers on the servo bus with its own ID range, so the robot knows a leg from a track pod |
| Water and air | Two optional through-ports with the seal rings from the segment test (C-VT313 / C-VT314), capped when not used |

## Shared part numbers

Shared parts start with **S** instead of C, L or T: `S-LP101-A` fits all three robots. Groups: LP limb port, EL electronics, BT battery, FC face, CH charging. Bought parts keep their `C-B` numbers for now; they are the same parts on every version.

| Part # | Part |
|---|---|
| `S-LP101-A` | Limb port, body side (socket plate with heat-set inserts) |
| `S-LP102-A` | Limb port, module side (plug plate with key) |
| `S-LP103-A` | Limb port blank cap |

Next: a printable limb-port test (socket + plug + cap) to check the fit and bolt strength before it goes into any body.
