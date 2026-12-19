"""Build app/parts.html (served by GitHub Pages) from docs/COMET_parts_list.xlsx.
Run from the repo root: python3 tools/build_parts_html.py"""
import html
from openpyxl import load_workbook
ws = load_workbook("docs/COMET_parts_list.xlsx")["Parts"]
rows, buy, full = [], 0.0, 0.0
for r in range(5, ws.max_row + 1):
    name = ws.cell(r, 1).value
    if not name or ws.cell(r, 4).value is None or str(name).startswith("Retired"):
        continue
    b, q, p = ws.cell(r, 2).value or 0, ws.cell(r, 3).value or 0, float(ws.cell(r, 4).value)
    link = ws.cell(r, 7).hyperlink.target if ws.cell(r, 7).hyperlink else None
    where = ws.cell(r, 7).value or ""
    note = ws.cell(r, 8).value or ""
    pn = ws.cell(r, 9).value or ""
    buy += b * p; full += q * p
    w = f'<a href="{html.escape(link)}" target="_blank" rel="noopener">{html.escape(where)}</a>' if link else "—"
    rows.append(f"<tr><td class=pn>{html.escape(pn)}</td><td>{html.escape(name)}</td><td class=n>{b:g}</td><td class=n>{q:g}</td><td class=n>${p:,.2f}</td>"
                f"<td class=n>${q*p:,.2f}</td><td class=n>${b*p:,.2f}</td><td>{w}</td><td class=note>{html.escape(note)}</td></tr>")
wa = load_workbook("docs/COMET_parts_list.xlsx")["Attachments"]
arows, att, grp = [], 0.0, None
for r in range(4, wa.max_row + 1):
    g, name, q, p = wa.cell(r, 1).value, wa.cell(r, 2).value, wa.cell(r, 3).value, wa.cell(r, 4).value
    if not name:
        continue
    if p is None:  # subtotal row
        sub = sum((wa.cell(k, 3).value or 0) * float(wa.cell(k, 4).value) for k in range(4, r) if wa.cell(k, 1).value == grp and wa.cell(k, 4).value is not None)
        arows.append(f"<tr class=sub><td></td><td>{html.escape(name)}</td><td></td><td></td><td class=n>${sub:,.2f}</td><td></td><td></td></tr>")
        continue
    if g != grp:
        grp = g
        arows.append(f"<tr class=grp><td colspan=7>{html.escape(g)}</td></tr>")
    p = float(p); att += q * p
    link = wa.cell(r, 6).hyperlink.target if wa.cell(r, 6).hyperlink else None
    where = wa.cell(r, 6).value or ""
    w = f'<a href="{html.escape(link)}" target="_blank" rel="noopener">{html.escape(where)}</a>' if link else "—"
    arows.append(f"<tr><td class=pn>{html.escape(wa.cell(r, 8).value or '')}</td><td>{html.escape(name)}</td><td class=n>{q:g}</td><td class=n>${p:,.2f}</td><td class=n>${q*p:,.2f}</td><td>{w}</td><td class=note>{html.escape(wa.cell(r, 7).value or '')}</td></tr>")
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Comet parts list</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Sora:wght@600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f7f7f5,#141416);--ink:light-dark(#1b1c1f,#ececea);--mute:light-dark(#66676b,#a3a4a8);--line:light-dark(#e3e3df,#2c2d31);--gold:#c8964f;--card:light-dark(#fff,#1c1d20)}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 Inter,system-ui,sans-serif}}
main{{max-width:1200px;margin:auto;padding:24px 16px 60px}}
h1{{font:600 28px Sora,sans-serif;margin:0 0 4px}} a{{color:var(--gold)}}
.top{{display:flex;gap:16px;flex-wrap:wrap;margin:16px 0}}
.tot{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 18px}} .tot b{{display:block;font:600 24px Sora,sans-serif}}
.wrap{{overflow-x:auto;background:var(--card);border:1px solid var(--line);border-radius:14px}}
table{{border-collapse:collapse;width:100%;min-width:980px}} th,td{{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
th{{position:sticky;top:0;background:var(--card);font-weight:600}} .n{{text-align:right;white-space:nowrap}} .note{{color:var(--mute);font-size:13px;min-width:280px}}
.pn{{font-family:ui-monospace,monospace;font-size:13px;white-space:nowrap;color:var(--mute)}}
tr.grp td{{font:600 15px Sora,sans-serif;background:light-dark(#f3efe7,#24252a)}} tr.sub td{{font-weight:600}}
.stripe{{height:4px;border-top:3px solid var(--gold);border-bottom:1px solid var(--gold);width:120px;margin:10px 0 0}}
</style></head><body><main>
<p><a href="../">← Comet home</a></p>
<h1>Comet parts list</h1><div class="stripe"></div>
<p style="color:var(--mute)">Every row with a store link was checked Dec 16, 2026 (prices before tax and shipping, and they change). Rows marked — are estimates with no single product to point to yet. Source: <a href="../docs/COMET_parts_list.xlsx">COMET_parts_list.xlsx</a> (download to edit). The full-robot total includes the dock with the tank module; the plumbed-module rows are set to 0, so change them to 1 if you go plumbed (about $52 more). Bought parts are numbered C-B0001 and up; printed parts have their own numbers (<a href="../docs/part-numbers">part numbers</a>).</p>
<div class="top"><div class="tot">Buy now (test leg)<b>${buy:,.2f}</b></div><div class="tot">Full robot (Home setup)<b>${full:,.2f}</b></div><div class="tot">All attachments<b>${att:,.2f}</b></div><div class="tot">Everything<b>${full+att:,.2f}</b></div></div>
<div class="wrap"><table><thead><tr><th>Part #</th><th>Item</th><th class=n>Buy now</th><th class=n>Full qty</th><th class=n>Unit</th><th class=n>Full cost</th><th class=n>Buy-now cost</th><th>Where to buy</th><th>Note</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<h2 style="font:600 22px Sora,sans-serif;margin:32px 0 6px">Attachments</h2>
<p style="color:var(--mute)">One COMET, swappable parts: these are the bought parts for each setup's attachments (see <a href="../setups/">setups</a>). Linked rows checked Dec 17, 2026; rows marked — are estimates. The printed parts (pods, tools, belly shroud, housings) come from the PETG and TPU rows. Buy them a setup at a time: start with the swap system, then whichever setup you want first.</p>
<div class="wrap"><table><thead><tr><th>Part #</th><th>Item</th><th class=n>Qty</th><th class=n>Unit</th><th class=n>Cost</th><th>Where to buy</th><th>Note</th></tr></thead>
<tbody>{''.join(arows)}</tbody></table></div>
</main></body></html>"""
open("app/parts.html", "w").write(page)
print(f"app/parts.html: {len(rows)} parts, buy now ${buy:,.2f}, full ${full:,.2f}, attachments ${att:,.2f}")
