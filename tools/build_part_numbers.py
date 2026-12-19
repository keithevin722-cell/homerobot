"""Write docs/part-numbers.md: every COMET part number, printed and bought.
Run from the repo root after the CAD scripts: PYTHONPATH=cad python3 tools/build_part_numbers.py"""
import sys; sys.path.insert(0, "cad")
from partnum import PARTS, _text
from openpyxl import load_workbook
import trimesh, numpy as np

FILES = {"leg": "stl/comet_{}.stl", "arm": "stl/test3_{}.stl", "valve": "stl/valve_{}.stl", "dock": "stl/dock_{}.stl", "capstan": "stl/capstan_{}.stl", "belt": "stl/belt_{}.stl"}
GROUPS = {"LP": "Shared: limb port", "LG": "Legs and wheels", "AR": "Arms", "VT": "Valve and segment tests", "DK": "Dock", "CP": "Capstan test joint", "BT": "Belt test joint"}
STAMP_ON = {"leg/pad_cap_TPU": "stl/test3_pad_cap_TPU.stl"}

import json
LOG = json.load(open("cad/stamped.json"))
def stamped(key):
    return bool(LOG.get(key))
def _old(key):
    """True if the part's STL has the number cut into its bed face (checks the CAD output)."""
    g, k = key.split("/")
    path = STAMP_ON.get(key, FILES[g].format(k))
    m = trimesh.load(path)
    z = m.triangles_center[:, 2] - m.bounds[0][2]
    return bool(((z > 0.2) & (z < 0.6) & (np.abs(m.face_normals[:, 2]) < 0.2)).sum() > 200 and
                any(abs(zz - 0.4) < 0.05 for zz in np.unique(np.round(m.vertices[:, 2] - m.bounds[0][2], 2))))

out = ["# COMET part numbers", "",
       "Every COMET part has its own number, like a UPC for the robot.", "",
       "**Format:** `C-LG101-A` = version · group + number · revision.",
       "- **Version:** C = COMET body and built-in parts, S = swappable module or shared part (see [limb port](limb-port.md))",
       "- **Group:** LP limb port, LG legs and wheels, AR arms, VT valve and segment tests, DK dock, CP capstan test joint, BT belt test joint (more groups as the design grows)",
       "- **Revision:** A is the first version; the letter goes up each time the part's shape changes",
       "- **Bought parts:** C-B0001 and up, in the parts list order (never stamped)", "",
       "**Stamp:** printed parts have the number sunk 0.016 in (0.4 mm) into the face that sits on the bed, mirrored so it reads right when you turn the part over. Parts with no flat spot big enough (pins, rings, TPU seals) keep their number here but aren't stamped. Parts printed before Dec 17, 2026 have no stamp.", ""]
for code, title in GROUPS.items():
    out += [f"## {title}", "", "| Part # | Part | Material | Stamped |", "|---|---|---|---|"]
    for key, (pn, name, mat) in PARTS.items():
        if pn.split("-")[1].startswith(code):
            out.append(f"| `{pn}` | {name} | {mat} | {('Yes, ' + format(LOG[key] / 25.4, '.2f') + ' in letters') if stamped(key) else ('Not designed yet' if key not in LOG else 'No (too small or no flat face)')} |")
    out.append("")
ws = load_workbook("docs/COMET_parts_list.xlsx")["Parts"]
out += ["## Bought parts", "", "Same numbers as the Part # column in the [parts list](../app/parts.html).", "", "| Part # | Part |", "|---|---|"]
for r in range(5, ws.max_row + 1):
    if ws.cell(r, 9).value and not str(ws.cell(r, 1).value).startswith("Retired"):
        out.append(f"| `{ws.cell(r, 9).value}` | {ws.cell(r, 1).value} |")
out += ["", "## Retired numbers", "", "Dropped parts keep their numbers, which are never reused.", "", "| Part # | Was | Why |", "|---|---|---|"]
for pn, was in (("C-B0059", "Tower arms: GT2 20T/60T pulley + belt kit (3:1)"), ("C-B0100", "Phidgets GT2 pulley, 16 teeth"), ("C-B0101", "Phidgets GT2 pulley, 80 teeth"),
                ("C-B0102", "Phidgets GT2 pulley, 22 teeth"), ("C-B0103", "Phidgets GT2 pulley, 44 teeth"), ("C-B0104", "Phidgets GT2 closed belt, 6 mm"), ("C-B0112", "VXB 688ZZ ball bearings, 10 pack")):
    out.append(f"| `{pn}` | {was} | " + ("Dec 19, 2026: 608 bearings used everywhere instead (cheaper, one size)" if pn == "C-B0112" else "Dec 18, 2026: belts can't carry the joint torque; replaced by capstan drives (see strength.md)") + " |")
wa = load_workbook("docs/COMET_parts_list.xlsx")["Attachments"]
out += ["", "## Bought parts for attachments", "", "Same numbers as the Attachments tab of the parts list.", "", "| Part # | Setup / group | Part |", "|---|---|---|"]
for r in range(4, wa.max_row + 1):
    if wa.cell(r, 8).value:
        out.append(f"| `{wa.cell(r, 8).value}` | {wa.cell(r, 1).value} | {wa.cell(r, 2).value} |")
open("docs/part-numbers.md", "w").write("\n".join(out) + "\n")
print("docs/part-numbers.md written")
