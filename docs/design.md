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

## All-surface cleaning
- Works on carpet, hardwood, tile, laminate.
- Brush roll height set by servo: lowered for carpet, raised for hard floors.
- Combo roller: bristles for carpet, rubber flaps for hard floors.
- Surface detection: camera classification + brush motor current (carpet drags more).
- Suction modes: high on carpet, eco on hard floors.
- Treads: TPU base with silicone grip pads (grip on wood, no carpet snagging).

## Retractable arms
- Two side arms (left/right), telescoping 2–3 stages, ~150 mm reach.
- Drive: N20 gear motor + printed rack per arm; wrist servo to angle the tool.
- Tool head: crevice nozzle + small spinning edge brush, fed by flexible hose from the main vacuum.
- Targets: riser/tread corners, wall gaps, under balusters/railing.
- Camera finds the corners; arms sweep the edge after the main pass.
- Arms MUST be fully retracted before any leg movement (firmware interlock).

## Targets
- Total mass < 2.7 kg (incl. Jetson, camera, arms)
- Leg stroke ~210 mm
- 30–60 s per step
