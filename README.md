# homerobot

An original, fully autonomous, 3D-printed robot that climbs and vacuums home stairs.

## Concept
- **Climbing:** four retractable lead-screw legs (~210 mm stroke) lift the body, drive it onto the next step, then retract.
- **Cleaning:** 12V blower vacuum, height-adjustable combo brush roll, printed dust bin. Works on carpet and hard floors.
- **Arms:** two telescoping side arms with crevice nozzle + edge brush for corners and wall gaps.
- **Reflex brain:** ESP32 — motors, legs, cliff/edge sensors, safety stops.
- **Thinking brain:** Jetson Orin Nano + depth camera — stair detection, dirt spotting, pet/person avoidance, voice commands, docking.
- **Software:** ROS 2 on the Jetson; firmware on the ESP32.
- **Printer:** Creality CR-6 SE (PETG chassis, TPU grip pads).

## Layout
| Folder | Contents |
|---|---|
| `cad/` | Parametric OpenSCAD models (chassis, legs, treads) |
| `stl/` | Print-ready exports |
| `firmware/` | ESP32 reflex-brain code |
| `ros2/` | Jetson vision, voice, and planning nodes |
| `docs/` | Parts list, wiring, design notes, build log |

## Status
Design phase. See `docs/design.md`.
