# PLA fit-check prints (until PETG and TPU arrive)

These are the same v2 parts sliced for PLA, so you can check fits and snaps now:
| File | Time | Weight |
|---|---|---|
| PLA_HIP.gcode | ~2.5 h | ~30 g |
| PLA_FEMUR.gcode | ~3.6 h | ~45 g |
| PLA_TIBIA.gcode | ~1.7 h | ~21 g |
| PLA_WHEEL.gcode | ~2.1 h | ~28 g |
| PLA_VALVE_TEST.gcode | ~8.0 h | ~101 g |
| PLA_DOCK_PORT.gcode | ~7.7 h | ~100 g |
| PLA_LIMB_PORT_TEST.gcode | ~6.3 h | ~79 g |

PLA: 205 °C (210 °C first layer) / bed 60 °C, 0.008 in (0.2 mm) layers, 4 walls, 25% gyroid, 2 in/s (50 mm/s).

**What PLA is good for:** checking that the servos, motor, cam pin, duct cap and segments snap together and slide right, and dry-testing the leg motion.
**What it isn't good for:**
- PLA is stiffer and more brittle than PETG. Snap gently, and don't open and close the snaps over and over.
- PLA softens around 55–60 °C. Keep it away from warm servos under long loads.
- The seal tests (wiper ring, pinch tube, duckbill, seal rings) need **TPU**, so leave the leak tests until it arrives. The tire also needs TPU.
Reprint the final parts in PETG once it arrives.
