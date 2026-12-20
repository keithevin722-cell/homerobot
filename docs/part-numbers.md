# COMET part numbers

Every COMET part has its own number, like a UPC for the robot.

**Format:** `C-LG101-A` = version · group + number · revision.
- **Version:** C = COMET body and built-in parts, S = swappable module or shared part (see [limb port](limb-port.md))
- **Group:** LP limb port, LG legs and wheels, AR arms, VT valve and segment tests, DK dock, CP capstan test joint, BT belt test joint (more groups as the design grows)
- **Revision:** A is the first version; the letter goes up each time the part's shape changes
- **Bought parts:** C-B0001 and up, in the parts list order (never stamped)

**Stamp:** printed parts have the number sunk 0.016 in (0.4 mm) into the face that sits on the bed, mirrored so it reads right when you turn the part over. Parts with no flat spot big enough (pins, rings, TPU seals) keep their number here but aren't stamped. Parts printed before Dec 17, 2026 have no stamp.

## Shared: limb port

| Part # | Part | Material | Stamped |
|---|---|---|---|
| `S-LP101-A` | Limb port, body side (socket plate) | PETG | Yes, 0.20 in letters |
| `S-LP102-A` | Limb port, module side (plug plate) | PETG | Yes, 0.20 in letters |
| `S-LP103-A` | Limb port blank cap | PETG | Yes, 0.20 in letters |
| `S-LP104-A` | Limb port lock pin | PETG | No (too small or no flat face) |

## Legs and wheels

| Part # | Part | Material | Stamped |
|---|---|---|---|
| `C-LG101-B` | Test leg: hip bracket | PETG | Yes, 0.20 in letters |
| `C-LG102-B` | Test leg: femur (snap-in knee servo cradle) | PETG | Yes, 0.20 in letters |
| `C-LG103-B` | Test leg: tibia (snap-in motor tongue) | PETG | Yes, 0.20 in letters |
| `C-LG104-A` | Wheel-hand wheel | PETG | Yes, 0.12 in letters |
| `C-LG105-A` | Wheel-hand tire | TPU | No (too small or no flat face) |
| `C-LG106-A` | Wheel pad cap (pad mode) | TPU | No (too small or no flat face) |

## Arms

| Part # | Part | Material | Stamped |
|---|---|---|---|
| `C-AR201-B` | Arm gear test: base, bearing blocks, axle walls | PETG | Yes, 0.20 in letters |
| `C-AR202-A` | Arm gear test: worm, top half | PETG | No (too small or no flat face) |
| `C-AR203-A` | Arm gear test: worm, bottom half | PETG | No (too small or no flat face) |
| `C-AR204-B` | Arm gear test: 20-tooth wheel with lever | PETG | Yes, 0.16 in letters |
| `C-AR205-A` | Arm gear test: spacer ring | PETG | No (too small or no flat face) |
| `C-AR206-B` | Arm gear test: snap pin (wheel axle) | PETG | No (too small or no flat face) |

## Valve and segment tests

| Part # | Part | Material | Stamped |
|---|---|---|---|
| `C-VT301-A` | Valve test: duct, outer | PETG | No (too small or no flat face) |
| `C-VT302-A` | Valve test: duct, inner | PETG | No (too small or no flat face) |
| `C-VT303-A` | Valve test: duct cap (snap) | PETG | No (too small or no flat face) |
| `C-VT304-A` | Valve test: wiper | TPU | No (too small or no flat face) |
| `C-VT305-A` | Valve test: pinch valve body | PETG | Yes, 0.16 in letters |
| `C-VT306-A` | Valve test: pinch plunger | PETG | No (too small or no flat face) |
| `C-VT307-A` | Valve test: pinch cam | PETG | No (too small or no flat face) |
| `C-VT308-A` | Valve test: pinch tube | TPU | No (too small or no flat face) |
| `C-VT309-A` | Duckbill check valve (also used in the dock ports) | TPU | No (too small or no flat face) |
| `C-VT310-A` | Valve test: axle pin | PETG | No (too small or no flat face) |
| `C-VT311-A` | Segment joint test: segment A | PETG | Yes, 0.12 in letters |
| `C-VT312-A` | Segment joint test: segment B | PETG | Yes, 0.12 in letters |
| `C-VT313-A` | Segment seal ring, air | TPU | No (too small or no flat face) |
| `C-VT314-A` | Segment seal ring, water | TPU | No (too small or no flat face) |

## Dock

| Part # | Part | Material | Stamped |
|---|---|---|---|
| `C-DK401-A` | Dock port test: COMET side | PETG | Yes, 0.20 in letters |
| `C-DK402-A` | Dock port test: dock side (nozzles) | PETG | Yes, 0.20 in letters |
| `C-DK403-A` | Dock nozzle face ring | TPU | No (too small or no flat face) |

## Capstan test joint

| Part # | Part | Material | Stamped |
|---|---|---|---|
| `C-CP101-A` | Capstan test: frame (base + cheeks) | PETG | Yes, 0.20 in letters |
| `C-CP102-A` | Capstan test: output drum, 5:1 (608ZZ hub, rope anchors) | PETG | Yes, 0.20 in letters |
| `C-CP103-A` | Capstan test: 6 in lever | PETG | Yes, 0.20 in letters |
| `C-CP104-A` | Capstan test: input drum + lock disc | PETG | Yes, 0.20 in letters |
| `C-CP105-A` | Capstan test: sliding bearing carrier (print 2) | PETG | Yes, 0.16 in letters |
| `C-CP106-A` | Capstan test: crank / servo horn coupler | PETG | Yes, 0.16 in letters |
| `C-CP107-A` | Capstan test: brake tower + nitinol wire bar | PETG | Yes, 0.20 in letters |
| `C-CP108-A` | Capstan test: brake pin slider | PETG | No (too small or no flat face) |
| `C-CP109-A` | Capstan test: output axle cap (print 2) | PETG | No (too small or no flat face) |

## Belt test joint

| Part # | Part | Material | Stamped |
|---|---|---|---|
| `C-BT101-A` | Belt test: frame (base + cheeks, 4.1 in axle spacing) | PETG | Yes, 0.20 in letters |
| `C-BT102-A` | Belt test: 80-tooth GT 3 mm pulley (608ZZ hub, lever bolts on) | PETG | Yes, 0.20 in letters |
| `C-BT104-A` | Belt test: printed 16-tooth cog + lock disc | PETG | Yes, 0.20 in letters |
| `C-BT105-A` | Belt test: lock disc collar (for a store-bought 16T cog) | PETG | Yes, 0.20 in letters |
| `C-BT110-A` | Belt test: belt keeper plate (screws to carrier A) | PETG | No (too small or no flat face) |

## Bought parts

Same numbers as the Part # column in the [parts list](../app/parts.html).

| Part # | Part |
|---|---|
| `C-B0001` | Feetech STS3215 12V 30 kg·cm (417 oz·in) serial servo (ST3215-C047) |
| `C-B0002` | Waveshare Bus Servo Driver HAT (A), ESP32 onboard |
| `C-B0003` | Pololu 150:1 micro metal gearmotor, 12V (wheel motor) |
| `C-B0004` | Adafruit DRV8833 dual motor driver |
| `C-B0005` | Adafruit 12V 5A switching power supply (#352) |
| `C-B0006` | PETG filament, 1 kg (white) |
| `C-B0007` | Overture TPU 95A filament, 1 kg (black) |
| `C-B0008` | Amass XT60H connectors, 5 pairs |
| `C-B0009` | M3 screw assortment + silicone wire |
| `C-B0010` | NVIDIA Jetson Orin Nano Super dev kit |
| `C-B0011` | Luxonis OAK-D Lite depth camera |
| `C-B0012` | LD19 (D500) 360° lidar kit |
| `C-B0013` | Adafruit BNO085 9-DOF IMU |
| `C-B0014` | Adafruit VL53L1X time-of-flight sensor |
| `C-B0015` | 4S 14.8V 5500 mAh LiPo, XT60 |
| `C-B0016` | ToolkitRC M6 V2 balance charger, 150W 1-6S |
| `C-B0017` | 12V buck converter, 20A (battery → servo rail) |
| `C-B0018` | 12V mini diaphragm water pump |
| `C-B0019` | Sunon PF97331BX 9733 blower, 12V 42W |
| `C-B0020` | Adafruit mini USB microphone (#3367) |
| `C-B0021` | Silicone tubing 5/16 in ID × 7/16 in OD, 10 ft |
| `C-B0022` | MG90S metal-gear micro servo |
| `C-B0023` | Adafruit PCA9685 16-channel servo driver |
| `C-B0024` | Pololu 100:1 micro metal gearmotor HPCB 12V (#3041) |
| `C-B0025` | Pololu 50:1 37D gearmotor 12V, 64 CPR encoder (#4753) |
| `C-B0026` | Pololu DRV8874 motor driver carrier (#4035) |
| `C-B0027` | Adafruit NeoPixel NeoMatrix 8×8 RGB |
| `C-B0028` | WS2812B LED strip, 16.4 ft, 60 LEDs per 3.3 ft (300 LEDs) |
| `C-B0029` | MatterHackers clear translucent PETG, 1 kg |
| `C-B0030` | Waveshare ESP32-S3-Touch-LCD-3.5 (320×480 touch) |
| `C-B0031` | Flush emergency stop button |
| `C-B0032` | Adafruit MAX98357A I2S 3W amplifier |
| `C-B0033` | Adafruit mono enclosed speaker 3W 4Ω (#3351) |
| `C-B0034` | Spot steamer parts (heater block, thermal fuse, thermistor, solenoid valve) |
| `C-B0035` | Acrylic camera dome, 5 in (lidar cover) |
| `C-B0036` | Trimbrite gold pinstripe tape 1/4 in (T1222) |
| `C-B0037` | Prusament PETG Yellow Gold, 1 kg |
| `C-B0038` | SprayMax 2K Glamour high-gloss clear, 11.8 oz |
| `C-B0039` | Filler primer + gloss white enamel spray |
| `C-B0040` | Dock: 12V mini diaphragm water pump |
| `C-B0041` | Dock: Delta BFB1012EH 9733 blower, 12V 2.94A |
| `C-B0042` | Dock: Mean Well LRS-150-24 (24V 6.5A) |
| `C-B0043` | Dock: ToolkitRC M6 V2 balance charger |
| `C-B0044` | Dock: Adafruit ESP32-S3 Feather (#5323) |
| `C-B0045` | Dock: DFRobot non-contact liquid level sensor (SEN0204) |
| `C-B0046` | Dock: spring contact pogo pins, 3/16 in (5 mm), 10A |
| `C-B0047` | Dock: K&J D52 disc magnet 5/16 × 1/8 in |
| `C-B0048` | Dock: 1-gallon HDPE utility jugs, case of 12 (S-10746) |
| `C-B0049` | Dock: Adafruit water detection sensor (#4965) |
| `C-B0050` | Dock: washable HEPA filter + dust bag |
| `C-B0051` | Dock: silicone tubing 5/16 in ID, 10 ft |
| `C-B0052` | Dock: PETG filament, 1 kg |
| `C-B0053` | Plumbed module: Adafruit 12V solenoid valve (#997) |
| `C-B0054` | Plumbed module: ice-maker line kit, 25 ft + shut-off |
| `C-B0055` | Plumbed module: GE GXRTDR inline filter |
| `C-B0056` | Plumbed module: John Guest 5/16 in check valve |
| `C-B0057` | Plumbed module: float overflow switch |
| `C-B0058` | Tower arms: steel worm set 20:1, module 1.5, 20T |
| `C-B0060` | Tower arms: carbon-fiber tube set (upper arm + 3 telescoping stages) |
| `C-B0061` | Tower arms: DSSERVO DS3218MG 20 kg·cm servo |
| `C-B0095` | Adafruit round force-sensitive resistor, 1/2 in (#166): fingertip touch |
| `C-B0096` | Seeed XIAO RP2040 (hand sensor board) |
| `C-B0097` | SparkFun load cell, 5 kg straight bar (TAL220B, SEN-14729): tower arm wrist |
| `C-B0098` | SparkFun HX711 load cell amplifier (SEN-13879) |
| `C-B0099` | 6061-T6 aluminum tube, 1/2 in OD × 0.049 in wall, 24 in |
| `C-B0108` | Dyneema SK99 rope, 1.5 mm (Marlow Kiteline Race), 98 ft |
| `C-B0109` | SparkFun Muscle Wire (nitinol), 0.012 in, 1 ft (COM-11900) |
| `C-B0110` | Adafruit MOSFET driver, STEMMA JST PH (#5648) |
| `C-B0111` | Adafruit 16-channel PWM driver, I2C (PCA9685, #815) |
| `C-B0105` | Uxcell 608ZZ ball bearings, 8 × 22 × 7 mm, 10 pack |
| `C-B0106` | AndyMark F608ZZ flanged bearing, 8 mm bore (am-4457) |
| `C-B0107` | 8 mm steel rod (mild steel, not hardened), 3 ft |
| `C-B0113` | Steel compression springs, small assortment (brake pins) |
| `C-B0114` | 3 mm × 16 mm steel dowel pins, pack |
| `C-B0115` | Gates PowerGrip GT3 belt, 3 mm pitch, 15 mm wide, 360 mm loop (360-3MGT-15) |
| `C-B0116` | Gates PowerGrip GT2 sprocket, 16 teeth, 3 mm pitch, 15 mm (3MR-16S-15) |
| `C-B0117` | Waveshare WS2812B LED strip, IP65, 60 LEDs, 3.3 ft (RGB-5050-5V-IP65-60D-1M) |
| `C-B0118` | SparkFun FemtoBuck constant-current LED driver (COM-13716): face headlights |
| `C-B0119` | Adafruit NeoPixel Jewel, 7 × 5050 RGB LEDs (#2226): caution beacon |
| `C-B0120` | 304 stainless tube, 8 mm OD × 1 mm wall (6 mm bore), 300 mm (Uxcell) |

## Retired numbers

Dropped parts keep their numbers, which are never reused.

| Part # | Was | Why |
|---|---|---|
| `C-B0059` | Tower arms: GT2 20T/60T pulley + belt kit (3:1) | Dec 18, 2026: belts can't carry the joint torque; replaced by capstan drives (see strength.md) |
| `C-B0100` | Phidgets GT2 pulley, 16 teeth | Dec 18, 2026: belts can't carry the joint torque; replaced by capstan drives (see strength.md) |
| `C-B0101` | Phidgets GT2 pulley, 80 teeth | Dec 18, 2026: belts can't carry the joint torque; replaced by capstan drives (see strength.md) |
| `C-B0102` | Phidgets GT2 pulley, 22 teeth | Dec 18, 2026: belts can't carry the joint torque; replaced by capstan drives (see strength.md) |
| `C-B0103` | Phidgets GT2 pulley, 44 teeth | Dec 18, 2026: belts can't carry the joint torque; replaced by capstan drives (see strength.md) |
| `C-B0104` | Phidgets GT2 closed belt, 6 mm | Dec 18, 2026: belts can't carry the joint torque; replaced by capstan drives (see strength.md) |
| `C-B0112` | VXB 688ZZ ball bearings, 10 pack | Dec 19, 2026: 608 bearings used everywhere instead (cheaper, one size) |

## Bought parts for attachments

Same numbers as the Attachments tab of the parts list.

| Part # | Setup / group | Part |
|---|---|---|
| `C-B0062` | Swap system (any setup change) | Adafruit MG90D metal-gear micro servo (#1143): limb port rev B lock collar |
| `C-B0063` | Swap system (any setup change) | Adafruit 5-pin pogo connector, straight (#5413): port power + servo bus |
| `C-B0064` | Swap system (any setup change) | Parts rack: aluminum extrusion, brackets, screws |
| `C-B0065` | Swap system (any setup change) | PETG filament, 1 kg (modules, cradles, inner shells) |
| `C-B0066` | Headlights (in the tower arm tips) | SparkFun 3W LED, aluminum PCB, cool white, 5 pack (COM-13105) |
| `C-B0067` | Headlights (in the tower arm tips) | SparkFun FemtoBuck constant-current LED driver (COM-13716) |
| `C-B0068` | Floors only: wheel pods + casters | Pololu 50:1 37D gearmotor 12V (#4743): wheel pod drive |
| `C-B0069` | Floors only: wheel pods + casters | Pololu DRV8874 motor driver carrier (#4035) |
| `C-B0070` | Floors only: wheel pods + casters | Pololu ball caster, 1 in plastic ball with ball bearings (#2692) |
| `C-B0071` | Track pods (Garden, Deck, Snow, Light snow, Wash bay) | Pololu 50:1 37D gearmotor 12V, 64 CPR encoder (#4753): track drive |
| `C-B0072` | Track pods (Garden, Deck, Snow, Light snow, Wash bay) | Pololu DRV8874 motor driver carrier (#4035) |
| `C-B0073` | Track pods (Garden, Deck, Snow, Light snow, Wash bay) | TPU 95A filament, 1 kg (printed track belts and lugs) |
| `C-B0074` | Garden day: mower, trimmer, weed hand, spreader | 775 DC motor, 12-36V, ball bearing (mower blade) |
| `C-B0075` | Garden day: mower, trimmer, weed hand, spreader | BTS7960 43A motor driver (mower blade, with brake) |
| `C-B0076` | Garden day: mower, trimmer, weed hand, spreader | Robot mower pivot blades, 9 pack (fits Worx Landroid) |
| `C-B0077` | Garden day: mower, trimmer, weed hand, spreader | 775 DC motor, 12-36V, ball bearing (string trimmer) |
| `C-B0078` | Garden day: mower, trimmer, weed hand, spreader | Trimmer line, 0.065 in, small spool |
| `C-B0079` | Garden day: mower, trimmer, weed hand, spreader | Feetech STS3215 servo (weed hand: wrist, claw, twist) |
| `C-B0080` | Garden day: mower, trimmer, weed hand, spreader | Pololu 100:1 micro metal gearmotor HPCB 12V (#3041): spreader disc |
| `C-B0081` | Deck and driveway: scrub brush, sprayer, leaf blower | 775 geared motor, 12V, 416 RPM (scrub brush; also the rear brush on snow days) |
| `C-B0082` | Deck and driveway: scrub brush, sprayer, leaf blower | Pololu DRV8874 motor driver carrier (#4035) |
| `C-B0083` | Deck and driveway: scrub brush, sprayer, leaf blower | Brass spray nozzle + 1/4 in fittings |
| `C-B0084` | Deck and driveway: scrub brush, sprayer, leaf blower | Sunon 9733 blower, 12V (leaf blower nozzle) |
| `C-B0085` | Snow day + Light snow: snowblower, sweeper | 775 geared motor, 12V, 416 RPM (snowblower auger) |
| `C-B0086` | Snow day + Light snow: snowblower, sweeper | BTS7960 43A motor driver (auger, with brake) |
| `C-B0087` | Snow day + Light snow: snowblower, sweeper | Feetech STS3215 servo (turns the snow chute) |
| `C-B0088` | Snow day + Light snow: snowblower, sweeper | Pololu 50:1 37D gearmotor 12V (#4743): sweeper brush |
| `C-B0089` | Snow day + Light snow: snowblower, sweeper | Pololu DRV8874 motor driver carrier (#4035) |
| `C-B0090` | Snow day + Light snow: snowblower, sweeper | Nylon brush strip or bristle tufts for the sweeper |
| `C-B0091` | Cold weather + washing | Adafruit electric heating pad, 10 x 5 cm (#1481) |
| `C-B0092` | Cold weather + washing | Lumenier 4S 10000 mAh LiPo, XT60 (cold-weather battery) |
| `C-B0093` | Cold weather + washing | Wash tray, about 34 in square, with drain |
| `C-B0094` | Bed day: long-reach wand | Telescoping carbon-fiber pole, 30-72 in |
