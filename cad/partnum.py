"""COMET part numbers, and stamping them into printed parts.

Format: <version>-<group><number>-<revision>, e.g. C-LG101-A
  version: C = COMET body and built-in parts, S = swappable module or shared part
  group:   LG leg, AR arm, VT valve test, DK dock (more as the design grows)
  bought parts: C-B0001 ... (parts list only, never stamped)
The number is sunk 0.016 in (0.4 mm) into the face that sits on the bed, mirrored so it reads
correctly when you turn the part over. Parts with no flat spot big enough keep their number in
the list but aren't stamped. The list lives in docs/part-numbers.md (built from PARTS below)."""
from manifold3d import Manifold, CrossSection, FillRule, JoinType
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

# key: (part number, name, material). Keys match the CAD scripts.
PARTS = {
    "leg/hip_bracket":   ("C-LG101-B", "Test leg: hip bracket", "PETG"),
    "leg/femur":         ("C-LG102-B", "Test leg: femur (snap-in knee servo cradle)", "PETG"),
    "leg/tibia":         ("C-LG103-B", "Test leg: tibia (snap-in motor tongue)", "PETG"),
    "leg/wheel":         ("C-LG104-A", "Wheel-hand wheel", "PETG"),
    "leg/tire_TPU":      ("C-LG105-A", "Wheel-hand tire", "TPU"),
    "leg/pad_cap_TPU":   ("C-LG106-A", "Wheel pad cap (pad mode)", "TPU"),
    "arm/arm_base":      ("C-AR201-B", "Arm gear test: base, bearing blocks, axle walls", "PETG"),
    "arm/arm_worm_top":  ("C-AR202-A", "Arm gear test: worm, top half", "PETG"),
    "arm/arm_worm_bottom": ("C-AR203-A", "Arm gear test: worm, bottom half", "PETG"),
    "arm/arm_wheel":     ("C-AR204-B", "Arm gear test: 20-tooth wheel with lever", "PETG"),
    "arm/arm_spacer":    ("C-AR205-A", "Arm gear test: spacer ring", "PETG"),
    "arm/arm_pin":       ("C-AR206-B", "Arm gear test: snap pin (wheel axle)", "PETG"),
    "valve/duct_outer":  ("C-VT301-A", "Valve test: duct, outer", "PETG"),
    "valve/duct_inner":  ("C-VT302-A", "Valve test: duct, inner", "PETG"),
    "valve/duct_cap":    ("C-VT303-A", "Valve test: duct cap (snap)", "PETG"),
    "valve/wiper_TPU":   ("C-VT304-A", "Valve test: wiper", "TPU"),
    "valve/pinch_body":  ("C-VT305-A", "Valve test: pinch valve body", "PETG"),
    "valve/pinch_plunger": ("C-VT306-A", "Valve test: pinch plunger", "PETG"),
    "valve/pinch_cam":   ("C-VT307-A", "Valve test: pinch cam", "PETG"),
    "valve/pinch_tube_TPU": ("C-VT308-A", "Valve test: pinch tube", "TPU"),
    "valve/duckbill_TPU": ("C-VT309-A", "Duckbill check valve (also used in the dock ports)", "TPU"),
    "valve/axle_pin":    ("C-VT310-A", "Valve test: axle pin", "PETG"),
    "valve/seg_a":       ("C-VT311-A", "Segment joint test: segment A", "PETG"),
    "valve/seg_b":       ("C-VT312-A", "Segment joint test: segment B", "PETG"),
    "valve/seal_air_TPU": ("C-VT313-A", "Segment seal ring, air", "TPU"),
    "valve/seal_water_TPU": ("C-VT314-A", "Segment seal ring, water", "TPU"),
    "dock/port_comet":   ("C-DK401-A", "Dock port test: COMET side", "PETG"),
    "dock/port_dock":    ("C-DK402-A", "Dock port test: dock side (nozzles)", "PETG"),
    "shared/port_socket": ("S-LP101-A", "Limb port, body side (socket plate)", "PETG"),
    "shared/port_plug":   ("S-LP102-A", "Limb port, module side (plug plate)", "PETG"),
    "shared/port_cap":    ("S-LP103-A", "Limb port blank cap", "PETG"),
    "shared/port_lockpin": ("S-LP104-A", "Limb port lock pin", "PETG"),
    "dock/face_ring_TPU": ("C-DK403-A", "Dock nozzle face ring", "TPU"),
    "capstan/frame":     ("C-CP101-A", "Capstan test: frame (base + cheeks)", "PETG"),
    "capstan/out_drum":  ("C-CP102-A", "Capstan test: output drum, 5:1 (608ZZ hub, rope anchors)", "PETG"),
    "capstan/lever":     ("C-CP103-A", "Capstan test: 6 in lever", "PETG"),
    "capstan/in_drum":   ("C-CP104-A", "Capstan test: input drum + lock disc", "PETG"),
    "capstan/carrier":   ("C-CP105-A", "Capstan test: sliding bearing carrier (print 2)", "PETG"),
    "capstan/crank":     ("C-CP106-A", "Capstan test: crank / servo horn coupler", "PETG"),
    "capstan/brake_bar": ("C-CP107-A", "Capstan test: brake tower + nitinol wire bar", "PETG"),
    "capstan/slider":    ("C-CP108-A", "Capstan test: brake pin slider", "PETG"),
    "capstan/axle_cap":  ("C-CP109-A", "Capstan test: output axle cap (print 2)", "PETG"),
    "belt/frame":        ("C-BT101-A", "Belt test: frame (base + cheeks, 4.1 in axle spacing)", "PETG"),
    "belt/out_pulley":   ("C-BT102-A", "Belt test: 80-tooth GT 3 mm pulley (608ZZ hub, lever bolts on)", "PETG"),
    "belt/in_cog":       ("C-BT104-A", "Belt test: printed 16-tooth cog + lock disc", "PETG"),
    "belt/lock_collar":  ("C-BT105-A", "Belt test: lock disc collar (for a store-bought 16T cog)", "PETG"),
    "belt/keeper":       ("C-BT110-A", "Belt test: belt keeper plate (screws to carrier A)", "PETG"),
}
STAMPED = {}   # key -> text size in mm, or None if no room (filled in as parts are stamped)
import json, os
LOG = os.path.join(os.path.dirname(__file__), "stamped.json")   # kept so docs/part-numbers.md can say which parts carry a stamp

def _note(key, h):
    STAMPED[key] = h
    d = json.load(open(LOG)) if os.path.exists(LOG) else {}
    d[key] = h; json.dump(d, open(LOG, "w"), indent=1, sort_keys=True)

_FONT = FontProperties(family="DejaVu Sans", weight="bold")

def _text(s, h, mirror=False):
    """Text as a CrossSection, cap height about h mm (mirrored left-right only if read from below)."""
    tp = TextPath((0, 0), s, size=h * 1.37, prop=_FONT)
    polys = [p for p in tp.to_polygons(closed_only=True) if len(p) > 2]
    cs = CrossSection([[((-x if mirror else x), y) for x, y in p] for p in polys], fillrule=FillRule.EvenOdd)
    b = cs.bounds()
    return cs.translate((-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2))

def stamp(key, m, depth=0.4):
    """Drop m onto z=0 and sink its part number into the TOP face, if a flat spot fits it.
    (Dec 22: moved off the bed face. Letters cut into the first layer left tiny islands that
    printed messy and weakened bed grip; on the top face they print as clean shallow pockets.)"""
    b = m.bounding_box()
    m = m.translate((0, 0, -b[2]))
    top = b[5] - b[2]
    pn = PARTS[key][0]
    face = m.slice(top - 0.05)                    # the part's flat top face
    if face.area() < 20:
        _note(key, None); return m
    fb = face.bounds()
    cx, cy = (fb[0] + fb[2]) / 2, (fb[1] + fb[3]) / 2
    for h in (5.0, 4.0, 3.0):
        safe = face.offset(-1.2, JoinType.Round)   # keep 0.05 in of wall around the letters
        if safe.area() <= 0: continue
        best = None
        for rot in (0, 90):
            t = _text(pn, h).rotate(rot)
            tb = t.bounds(); hw, hh = (tb[2] - tb[0]) / 2, (tb[3] - tb[1]) / 2
            sb = safe.bounds()
            if sb[2] - sb[0] < 2 * hw or sb[3] - sb[1] < 2 * hh: continue
            step = 1.0
            xs = [sb[0] + hw + i * step for i in range(int((sb[2] - sb[0] - 2 * hw) / step) + 1)]
            ys = [sb[1] + hh + j * step for j in range(int((sb[3] - sb[1] - 2 * hh) / step) + 1)]
            for x in xs:
                for y in ys:
                    d = (x - cx) ** 2 + (y - cy) ** 2
                    if best and d >= best[0]: continue
                    box = CrossSection.square((2 * hw, 2 * hh)).translate((x - hw, y - hh))
                    if (box - safe).area() < 1e-3:
                        best = (d, t.translate((x, y)))
        if best:
            cut = Manifold.extrude(best[1], depth + 0.1).translate((0, 0, top - depth))
            _note(key, h)
            return m - cut
    _note(key, None)
    return m
