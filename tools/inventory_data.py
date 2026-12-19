# COMET inventory: what Keith has on hand. Edit this list, then run: python3 tools/build_inventory.py
# status: Sealed, In use, On hand, Assembled, Printing, Unknown (confirm with Keith), Scrap
INVENTORY = [
 # (category, item, part #, qty, unit, status, notes, date)
 ("Filament", "Inland PETG+ white, 1 kg spool", "C-B0006", 3, "spool", "Sealed", "Micro Center, $13.99 each. Prints with our PETG settings (240°C, 80°C bed).", "2026-12-18"),
 ("Filament", "Inland TPU black, 1 kg spool", "C-B0007", 1, "spool", "Sealed", "Micro Center, $24.99. Our TPU G-code prints at 225°C.", "2026-12-18"),
 ("Filament", "Creality CR-PETG white, 1 kg spool (on the printer)", "C-B0006", 1, "spool", "In use", "Box says 230–250°C. About a third to half left judging by the spool window (roughly 300–500 g); weigh it for an exact number.", ""),
 ("Filament", "Black TPU spool (used for the tire)", "C-B0007", 1, "spool", "Unknown", "The only TPU part left from it is the tire. How much is left on the spool: confirm.", ""),
 ("Hardware", "608-2RS ball bearings, 8 x 22 x 7 mm, rubber sealed (SHKI 20-pack)", "C-B0105", 20, "pcs", "On hand", "Output drum/pulley bearings: 2 per test joint. Sealed, so dust and water stay out.", "2026-12-19"),
    ("Electronics", "Adafruit DRV8833 motor driver", "C-B0004", 1, "each", "On hand", "Micro Center, $5.99. Header pins not soldered yet. For the test leg wheel motor.", "2026-12-18"),
 ("Tools", "Creality CR-6 SE 3D printer", "", 1, "each", "In use", "Bed 235 × 235 mm (9.25 in). Hotend re-secured Dec 13.", ""),
 ("Printed: test leg", "Wheel-hand wheel (PETG)", "C-LG104", 1, "each", "Assembled", "Tire fitted.", "2026-12-11"),
 ("Printed: test leg", "Wheel-hand tire (TPU)", "C-LG105", 1, "each", "Assembled", "On the wheel; snug and even.", "2026-12-11"),
 ("Printed: test leg", "Hip bracket (PETG)", "C-LG101", 1, "each", "On hand", "Printed before part-number stamps. Capstan redesign will replace it.", "2026-12-13"),
 ("Printed: test leg", "Femur with knee-servo cradle (PETG)", "C-LG102", 1, "each", "On hand", "Snap hooks printed clean. Tube-clamp femur will replace it.", "2026-12-13"),
 ("Printed: dock", "Dock port test, COMET side (PETG)", "C-DK401", 1, "each", "On hand", "", "2026-12-13"),
 ("Printed: dock", "Dock port test, dock side (PETG)", "C-DK402", 1, "each", "On hand", "", "2026-12-13"),
 ("Printed: valve test", "Valve test TPU parts: wiper, pinch tube, duckbill, 2 seal rings", "C-VT304, 308, 309, 313, 314", 0, "set", "Scrap", "Printed too close together and fused; thrown out Dec 18. Reprint with SK_VALVE_TEST_TPU v2 + SK_PINCH_TUBE_TPU.", "2026-12-18"),
 ("Printed: arm test", "Arm test base with axle walls (PETG)", "C-AR201", 1, "each", "Assembled", "Assembled dry Dec 18.", "2026-12-18"),
 ("Printed: arm test", "Worm halves, v2 (PETG)", "C-AR202 / C-AR203", 1, "set", "Assembled", "Pin holes too small (needed drilling). Assembled dry, not glued.", "2026-12-18"),
 ("Printed: arm test", "Worm halves, v2.1 quick print (PETG)", "C-AR202 / C-AR203", 1, "set", "Printing", "Bigger 2.2 mm pin holes. Started Dec 18; confirm it finished.", "2026-12-18"),
    ("Printed: capstan test", "Input drum + lock disc (PETG)", "C-CP104", 1, "pc", "Printed", "SK_CAP_1_IN_DRUM. Clean print (photo 2026-12-19-capstan-in-drum.jpg).", "2026-12-19"),
    ("Printed: capstan test", "Bearing carriers (PETG)", "C-CP105", 2, "pcs", "Scrap", "SK_CAP_2_CARRIERS v1 had 688 pockets; reprint v2 for 608 bearings. Good first layer after lowering Z offset 0.50 -> 0.40 mm (photo 2026-12-19-capstan-carriers.jpg).", "2026-12-19"),
    ("Printed: capstan test", "Brake slider + 2 output axle caps (PETG)", "C-CP108 / C-CP109", 3, "pcs", "Printed", "SK_CAP_3_SLIDER_CAPS (photo 2026-12-19-capstan-slider-caps.jpg).", "2026-12-19"),
 ("Printed: arm test", "Worm wheel with lever (PETG)", "C-AR204", 1, "each", "Assembled", "Mesh good, self-locks under a hard push.", "2026-12-18"),
 ("Printed: arm test", "Spacer ring (PETG)", "C-AR205", 1, "each", "Assembled", "", "2026-12-18"),
 ("Printed: arm test", "Snap pin (PETG)", "C-AR206", 1, "each", "Assembled", "", "2026-12-18"),
 ("Printed: arm test", "Arm test v1 (failed print)", "", 1, "set", "Scrap", "Worm printed on its side; spaghetti.", "2026-12-17"),
]
