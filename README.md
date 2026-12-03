# homerobot

An original, fully autonomous, 3D-printed robot that vacuums, washes, and scrubs every floor in the home — including the stairs.

## Concept
**Skitter** — an original crab-inspired home robot (see `docs/character.md`).
- **Whole-home navigation:** lidar + depth camera SLAM (ROS 2), multi-floor maps, room-by-room cleaning.
- **Wheel-legs:** four 2-DOF legs with a motorized wheel on each foot. Drives on floors, walks up stairs.
- **Arm:** one 4-DOF arm with a telescoping stage and vacuum through the arm.
- **Wash & scrub:** clean + dirty water tanks, spray through the arm, scrub tools, wet pickup.
- **Tool changer:** swaps crevice, brush, floor head, edge brush, turbo head, stored in a belly carousel.
- **Reflex brain:** ESP32 — servos, wheels, cliff sensors, safety interlocks.
- **Thinking brain:** Jetson Orin Nano + depth camera — vision, planning, voice, tool selection.
- **Printer:** Creality CR-6 SE (PETG body, TPU tires).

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
