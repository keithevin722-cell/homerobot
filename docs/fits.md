# Fits, shrinkage and snap-together rules

Every COMET part follows these rules. The shared numbers live in `cad/fits.py`, so every CAD script uses the same ones.

## 1. Sized for after it cools
Plastic shrinks a little as it cools, so parts are modelled at their **final, cooled size** and scaled up slightly when exported:
| Material | XY | Z |
|---|---|---|
| PETG | +0.3% | +0.2% |
| TPU 95A | +0.4% | +0.2% |

The slicer also pulls the first layer in by 0.006 in (0.15 mm, `xy_offset_layer_0`), so "elephant's foot" doesn't make the bottom edge too big for its mating part.

## 2. Allowances
| Fit | Allowance | Used for |
|---|---|---|
| Round holes | +0.008 in on diameter | printed holes come out small |
| Sliding / turning | 0.016 in total gap | duct stages, cam on its pin, servo in its cradle |
| Press fit | −0.004 in (interference) | wheel on the motor's D-shaft |
| Snap hook catch | 0.04 in (0.02 in on thin fingers) | servo cradles, motor tongue, segment joints |

## 3. Snap together wherever possible
- **Snap arms** are straight cantilevers freed by 0.04 in slots, with a lead-in ramp to snap on and a square catch to hold.
- **Strain kept under ~2%** for PETG (`snap_strain()` in `cad/fits.py`), so a snap can be opened and closed many times without cracking.
- **Screws only where they carry real load:** the servo horn screws carry the joint torque, so they stay. Everything else snaps: servos into cradles, the motor into the tibia, the duct cap, the cam's axle pin, and body segments.
- The big shell sections, rings and panels join with **hidden snap clips plus alignment pins** instead of glue, so COMET can be taken apart for repairs.

## 4. Air and water live inside the structure
- Suction ducts and water lines are **channels printed inside the parts themselves**: limb segments, rings and body sections. There are no loose hoses.
- **Where two segments meet, a TPU seal ring sits in a groove** around each channel. The ring stands 0.016 in proud, so snapping the segments together squeezes it and seals the joint.
- Air channels are allowed a small leak. Water channels must seal fully: 100% infill around water channels, 4+ walls, plus a thin epoxy coat inside if a test shows weeping.
- Moving joints (wrist, hip yaw) use printed rotary seals, and telescoping stages use the TPU wiper ring.
- This is proved first by the **segment joint test** in `docs/valve-test.md`: two snap-together blocks with an air channel and a water channel sealed by TPU rings.

## Changing a fit
Edit the number in `cad/fits.py` (the CAD itself works in millimeters, so 1 mm = 0.039 in), re-run the CAD script, re-slice, and test-print. If a test part is tight or loose, measure it (calipers) and note it in the test doc so the allowance can be tuned for this printer.
