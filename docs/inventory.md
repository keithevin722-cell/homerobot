# COMET inventory

Everything on hand for COMET: filament, electronics, tools and printed parts. The same list is the Inventory tab of the [parts list](COMET_parts_list.xlsx). Tell Claude what you buy, print, use up or scrap, and it gets updated here.

**Summary:** 2 sealed, 3 in use, 1 unknown, 6 on hand, 7 assembled, 3 scrap, 1 printing, 8 printed.

## Filament

| Item | Part # | Qty | Status | Notes | Added |
|---|---|---|---|---|---|
| Inland PETG+ white, 1 kg spool | `C-B0006` | 2 spools | Sealed | Micro Center, $13.99 each. Label: 230–250°C, bed 75–90°C, so our PETG settings fit. A third spool was opened Dec 20 for the frame. | 2026-12-20 |
| Inland PETG+ white, 1 kg spool (on the printer) | `C-B0006` | 1 spool | In use | Opened Dec 20 for SK_CAP_8_FRAME (209 g). | 2026-12-20 |
| Inland TPU black, 1 kg spool | `C-B0007` | 1 spool | Sealed | Micro Center, $24.99. Our TPU G-code prints at 225°C. | 2026-12-18 |
| Creality CR-PETG white, 1 kg spool (almost empty) | `C-B0006` | 1 spool | In use | Nearly used up after the capstan parts; not enough left for the frame (Dec 20). Keep the rest for small prints. | 2026-12-20 |
| Black TPU spool (used for the tire) | `C-B0007` | 1 spool | Unknown | The only TPU part left from it is the tire. How much is left on the spool: confirm. |  |

## Hardware

| Item | Part # | Qty | Status | Notes | Added |
|---|---|---|---|---|---|
| 608-2RS ball bearings, 8 x 22 x 7 mm, rubber sealed (SHKI 20-pack) | `C-B0105` | 20 pcss | On hand | 2 pressed into the capstan carriers and 2 into the output drum (16 left). Sealed, so dust and water stay out. | 2026-12-20 |

## Electronics

| Item | Part # | Qty | Status | Notes | Added |
|---|---|---|---|---|---|
| Adafruit DRV8833 motor driver | `C-B0004` | 1 | On hand | Micro Center, $5.99. Header pins not soldered yet. For the test leg wheel motor. | 2026-12-18 |

## Tools

| Item | Part # | Qty | Status | Notes | Added |
|---|---|---|---|---|---|
| Creality CR-6 SE 3D printer |  | 1 | In use | Bed 235 × 235 mm (9.25 in). Hotend re-secured Dec 13. |  |

## Printed: test leg

| Item | Part # | Qty | Status | Notes | Added |
|---|---|---|---|---|---|
| Wheel-hand wheel (PETG) | `C-LG104` | 1 | Assembled | Tire fitted. | 2026-12-11 |
| Wheel-hand tire (TPU) | `C-LG105` | 1 | Assembled | On the wheel; snug and even. | 2026-12-11 |
| Hip bracket (PETG) | `C-LG101` | 1 | On hand | Printed before part-number stamps. Capstan redesign will replace it. | 2026-12-13 |
| Femur with knee-servo cradle (PETG) | `C-LG102` | 1 | On hand | Snap hooks printed clean. Tube-clamp femur will replace it. | 2026-12-13 |

## Printed: dock

| Item | Part # | Qty | Status | Notes | Added |
|---|---|---|---|---|---|
| Dock port test, COMET side (PETG) | `C-DK401` | 1 | On hand |  | 2026-12-13 |
| Dock port test, dock side (PETG) | `C-DK402` | 1 | On hand |  | 2026-12-13 |

## Printed: valve test

| Item | Part # | Qty | Status | Notes | Added |
|---|---|---|---|---|---|
| Valve test TPU parts: wiper, pinch tube, duckbill, 2 seal rings | `C-VT304, 308, 309, 313, 314` | 0 set | Scrap | Printed too close together and fused; thrown out Dec 18. Reprint with SK_VALVE_TEST_TPU v2 + SK_PINCH_TUBE_TPU. | 2026-12-18 |

## Printed: arm test

| Item | Part # | Qty | Status | Notes | Added |
|---|---|---|---|---|---|
| Arm test base with axle walls (PETG) | `C-AR201` | 1 | Assembled | Assembled dry Dec 18. | 2026-12-18 |
| Worm halves, v2 (PETG) | `C-AR202 / C-AR203` | 1 set | Assembled | Pin holes too small (needed drilling). Assembled dry, not glued. | 2026-12-18 |
| Worm halves, v2.1 quick print (PETG) | `C-AR202 / C-AR203` | 1 set | Printing | Bigger 2.2 mm pin holes. Started Dec 18; confirm it finished. | 2026-12-18 |
| Worm wheel with lever (PETG) | `C-AR204` | 1 | Assembled | Mesh good, self-locks under a hard push. | 2026-12-18 |
| Spacer ring (PETG) | `C-AR205` | 1 | Assembled |  | 2026-12-18 |
| Snap pin (PETG) | `C-AR206` | 1 | Assembled |  | 2026-12-18 |
| Arm test v1 (failed print) |  | 1 set | Scrap | Worm printed on its side; spaghetti. | 2026-12-17 |

## Printed: capstan test

| Item | Part # | Qty | Status | Notes | Added |
|---|---|---|---|---|---|
| Input drum + lock disc (PETG) | `C-CP104` | 1 pc | Printed | SK_CAP_1_IN_DRUM. Clean print (photo 2026-12-19-capstan-in-drum.jpg). | 2026-12-19 |
| Bearing carriers (PETG) | `C-CP105` | 2 pcss | Scrap | SK_CAP_2_CARRIERS v1 had 688 pockets; reprint v2 for 608 bearings. Good first layer after lowering Z offset 0.50 -> 0.40 mm (photo 2026-12-19-capstan-carriers.jpg). | 2026-12-19 |
| Brake slider + 2 output axle caps (PETG) | `C-CP108 / C-CP109` | 3 pcss | Printed | SK_CAP_3_SLIDER_CAPS (photo 2026-12-19-capstan-slider-caps.jpg). | 2026-12-19 |
| Bearing carriers v2 for 608 bearings (PETG) | `C-CP105` | 2 pcss | Printed | SK_CAP_2_CARRIERS v2. Clean, flat first layer after re-leveling on clean glass (Z offset 0.35 mm). Photos 2026-12-19-capstan-carriers-608*.jpg. | 2026-12-19 |
| Output drum, 5:1 (PETG) | `C-CP102` | 1 pc | Printed | SK_CAP_5_OUT_DRUM, 6.4 h. Some PETG stringing in the windows (pulled out); two 608-2RS pressed into the hub (photos 2026-12-20-capstan-out-drum*.jpg). | 2026-12-20 |
| 6 in lever (PETG) | `C-CP103` | 1 pc | Printed | SK_CAP_6_LEVER (resliced at 235°C). Clean; light stringing in the slots only (photos 2026-12-20-capstan-lever*.jpg). | 2026-12-20 |
| Brake bar / tower (PETG) | `C-CP107` | 1 pc | Printed | SK_CAP_7_BRAKE_BAR, 6.2 h. Clean (photo 2026-12-20-capstan-brake-bar.jpg). | 2026-12-20 |
| Frame: base + two cheeks (PETG) | `C-CP101` | 1 pc | Printed | SK_CAP_8_FRAME reprint with brim, 85°C bed, 40% fan, printer covered; flat, about 20 h. First try warped 1/4 in at 55°F room and was scrapped (photo 2026-12-21-capstan-frame.jpg). | 2026-12-21 |
| Crank / servo horn coupler (PETG) | `C-CP106` | 1 pc | Printed | SK_CAP_4_CRANK. | 2026-12-19 |

## To confirm

- Black TPU spool (used for the tire)
- Worm halves, v2.1 quick print (PETG)
