# homerobot

An original, fully autonomous, 3D-printed robot that vacuums, washes, scrubs and spot-steams every floor in the home, including the stairs. It also wipes counters and tables, clears plates, glasses and utensils to the sink or dishwasher, and puts the pets' toys away.

## Meet COMET
*Cleaning & Organizing Multi-floor, Extendable & Tough*

**Comet** is brave, loyal and a little sassy. He talks in chirps and dances when he hears music. See `docs/character.md`.

**How he looks now** (3D model: `app/comet3d.html`)
- **Shell:** glossy white soft-square (squircle) shell, about 13.4 in across, smooth everywhere with no sharp edges or visible screws.
- **Face:** a black glass screen with two LED dot-matrix eyes, light-bar brows and coral cheeks. Eye color shows status: amber when all is well, green when charging, orange or red for low battery, teal-green when clean water is low, brown when the dirty tank is full, gray when the bin is full.
- **Light lines:** thin LED strips around his waist, ring lips, screen edge and wheel hubs. They glow in the same color as his eyes, and a hidden strip under his base lights the floor in his mood color. A small amber light on top blinks yellow while he's moving. Four hidden headlights: two in the tower arm tips and two in slits beside his screen, so he has lights even with his arms off. If his wheels get stuck in mud or snow, they turn flat into mud shoes and he walks out.
- **Paint job:** a warm gold double pinstripe under the face (upper shell only; the bottom ring stays plain white) and a gold "COMET" nameplate on his back.
- **Height:** four telescoping rings take him from about 6.5 in tall (fits under furniture) up to about 24 in.
- **Limbs:** six identical wheel-hand limbs mounted evenly around the bottom ring, 60° apart at the same height. Each wheel flips up to reveal four fingers and a palm suction cup. The telescoping forearms double as vacuum ducts.
- **Joints:** every hip and knee (and each tower arm elbow and swivel) runs through a 5:1 rope capstan (Dyneema rope on printed drums) with a nitinol brake that locks it when the power is off. Each hip has two servos. One leg can lift his whole 27 lb (`docs/strength.md`).
- **Two tower arms:** a matched pair that fold into grooves on the left and right of the top deck and rise with the rings to reach counters and tables. One hand can hold while the other wipes or loads. Each is geared to lift 2 lb (about 4 lb together) for plates, glasses and utensils, and he carries dishes to the sink or dishwasher in a slide-out caddy. Their tools are a rotating sponge, a spray and a microfiber pad.
- **Sensor dome:** smoked-glass lidar dome on top, plus two feelers with glowing tips.
- **Shell mode:** limbs tuck under, the body drops, and the screen goes dark. He goes into shell mode for shipping, charging, when startled, and to protect himself in a fall.

## Website (served from this repo)
Everything is stored in this repo and hosted with GitHub Pages: **https://keithevin722-cell.github.io/homerobot/**

| What | Link | File |
|---|---|---|
| Home page | https://keithevin722-cell.github.io/homerobot/ | `index.html` |
| 3D model (current design) | https://keithevin722-cell.github.io/homerobot/app/comet3d.html | `app/comet3d.html` |
| Control app | https://keithevin722-cell.github.io/homerobot/app/ | `app/index.html` |
| Parts list | https://keithevin722-cell.github.io/homerobot/app/parts.html | `app/parts.html` (built from `docs/COMET_parts_list.xlsx` by `tools/build_parts_html.py`) |
| Design notes | https://keithevin722-cell.github.io/homerobot/docs/design | `docs/design.md` |
| Character sheet | https://keithevin722-cell.github.io/homerobot/docs/character | `docs/character.md` |
| Setups (one COMET, swappable parts) | https://keithevin722-cell.github.io/homerobot/setups/ | `setups/index.html` |
| Limb port (shared parts) | https://keithevin722-cell.github.io/homerobot/docs/limb-port | `docs/limb-port.md` |
| Part numbers | https://keithevin722-cell.github.io/homerobot/docs/part-numbers | `docs/part-numbers.md` |
| Build status (what's done, what's concept) | https://keithevin722-cell.github.io/homerobot/docs/build-status | `docs/build-status.md` |
| Strength (weight budget, stair loads, capstan drives, brakes, metal tubes) | https://keithevin722-cell.github.io/homerobot/docs/strength | `docs/strength.md` |
| Inventory (what's on hand) | https://keithevin722-cell.github.io/homerobot/docs/inventory | `docs/inventory.md` |
| Setups doc | https://keithevin722-cell.github.io/homerobot/docs/setups | `docs/setups.md` |
| Valve + duct test | https://keithevin722-cell.github.io/homerobot/docs/valve-test | `docs/valve-test.md` |
| Build log (photos) | https://keithevin722-cell.github.io/homerobot/docs/build-log | `docs/build-log.md` |
| Capstan test joint (rope drive + nitinol brake) | https://keithevin722-cell.github.io/homerobot/docs/capstan-test | `docs/capstan-test.md` |
| Belt test joint (toothed belt + keeper plate) | https://keithevin722-cell.github.io/homerobot/docs/belt-test | `docs/belt-test.md` |
| Arm gear test + pad cap | https://keithevin722-cell.github.io/homerobot/docs/arm-test | `docs/arm-test.md` |
| Dock (base station) | https://keithevin722-cell.github.io/homerobot/docs/dock | `docs/dock.md` |
| Fits & snap rules | https://keithevin722-cell.github.io/homerobot/docs/fits | `docs/fits.md` |

To update the parts page after editing the spreadsheet: `python3 tools/build_parts_html.py`, then commit and push.

## Inside
- **Dock:** he backs onto his base station to charge, swap his clean and dirty water, and empty his dust bin. It takes either a tank module or a plumbed module (`docs/dock.md`).
- **Build rules:** every part is sized for after it cools and snaps together wherever possible. Air and water channels are built into the structure, with TPU seal rings between segments (`docs/fits.md`).
- **Navigation:** lidar + depth camera + IMU, ROS 2 `slam_toolbox` + `Nav2`, a separate map for each floor.
- **Stairs:** cleans top-down while standing on the two steps below the one he's cleaning. A rotating sponge scrubs the risers.
- **Wet cleaning:** clean and dirty water tanks, spray and scrub tools, and a spot steamer for sealed floors only.
- **Tool carousel:** a lazy susan inside the body with side doors.
- **Brains:** ESP32 for reflexes (servos, wheels, cliff sensors, safety) and a Jetson Orin Nano for vision, planning, voice and beat detection.
- **Power:** 4S LiPo.
- **Printer:** Creality CR-6 SE (PETG parts, TPU tires and seals).

## Layout
| Folder | Contents |
|---|---|
| `index.html` | Website home page (GitHub Pages) |
| `app/` | Control app (`index.html`), 3D model (`comet3d.html`), parts list page (`parts.html`) |
| `tools/` | Site build helpers |
| `cad/` | Test-leg models (`build_stl.py`), valve + duct test (`build_valve_test.py`), dock port test (`build_dock_port.py`), arm worm-drive test + pad cap (`build_arm_test.py`), limb port (`build_limb_port.py`) and capstan test joint (`build_capstan_test.py`), all with manifold3d; shared fit rules in `fits.py` |
| `stl/` | Print-ready parts: test leg, valve + duct test, dock port test |
| `gcode/` | Sliced files for the CR-6 SE SD card (PETG/TPU) |
| `firmware/` | ESP32 reflex-brain code (to come) |
| `ros2/` | Jetson vision, voice and planning nodes (to come) |
| `docs/` | Design notes, character sheet, test-leg build, parts list (`COMET_parts_list.xlsx`; live version in the Claude Sheet) |

## Status
Building. The first wheel and tire are printed (see `docs/build-log.md`); the rest of the test leg is next; the valve + duct test (`docs/valve-test.md`) and the dock port test (`docs/dock.md`) are ready to print next. See `docs/design.md`.
