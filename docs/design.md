# Design notes

## Stair measurements (TODO)
- Rise (height): ___ mm
- Run (depth): ___ mm
- Width: ___ mm
- Surface: carpet / hardwood / other: ___

## Climb cycle
1. Approach riser (forward ToF detects it).
2. Extend all legs above step height.
3. Drive forward until front half is over the step.
4. Retract front legs; front rests on step.
5. Drive forward; retract rear legs.
6. Clean the tread edge to edge; repeat.
Descent is the reverse, gated by corner cliff sensors.

## Targets
- Total mass < 2.4 kg (incl. Jetson + camera)
- Leg stroke ~210 mm
- 30–60 s per step
