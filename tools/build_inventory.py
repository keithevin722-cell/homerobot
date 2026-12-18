"""Writes the Inventory tab of docs/COMET_parts_list.xlsx and docs/inventory.md from tools/inventory_data.py."""
import sys, collections
sys.path.insert(0, "tools")
from inventory_data import INVENTORY
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
P = "docs/COMET_parts_list.xlsx"
wb = load_workbook(P)
if "Inventory" in wb.sheetnames: del wb["Inventory"]
ws = wb.create_sheet("Inventory")
F, B = Font(name="Arial"), Font(name="Arial", bold=True)
ws.append(["COMET inventory: what's on hand. Statuses: Sealed, In use, On hand, Assembled, Printing, Unknown (confirm), Scrap."])
ws.append([])
ws.append(["Category", "Item", "Part #", "Qty", "Unit", "Status", "Notes", "Date added"])
for r in INVENTORY: ws.append(list(r))
for row in ws.iter_rows():
    for c in row: c.font = F
ws["A1"].font = B
for c in ws[3]: c.font = B; c.fill = PatternFill("solid", fgColor="F3F3F3")
for col, w in zip("ABCDEFGH", (18, 52, 22, 6, 8, 11, 70, 12)): ws.column_dimensions[col].width = w
ws.freeze_panes = "A4"
wb.save(P)
out = ["# COMET inventory", "", "Everything on hand for COMET: filament, electronics, tools and printed parts. "
       "The same list is the Inventory tab of the [parts list](COMET_parts_list.xlsx). Tell Claude what you buy, print, use up or scrap, and it gets updated here.", ""]
cnt = collections.Counter(r[5] for r in INVENTORY)
out.append("**Summary:** " + ", ".join(f"{v} {k.lower()}" for k, v in cnt.items()) + ".")
cats = collections.OrderedDict()
for r in INVENTORY: cats.setdefault(r[0], []).append(r)
for cat, rows in cats.items():
    out += ["", f"## {cat}", "", "| Item | Part # | Qty | Status | Notes | Added |", "|---|---|---|---|---|---|"]
    for _, item, pn, q, unit, st, note, d in rows:
        out.append(f"| {item} | {('`'+pn+'`') if pn else ''} | {q if unit == 'each' else f"{q} {unit}{'s' if q > 1 else ''}"} | {st} | {note} | {d} |")
unk = [r[1] for r in INVENTORY if r[5] == "Unknown" or r[5] == "Printing"]
if unk: out += ["", "## To confirm", ""] + [f"- {u}" for u in unk]
open("docs/inventory.md", "w").write("\n".join(out) + "\n")
print(len(INVENTORY), "items;", dict(cnt))
