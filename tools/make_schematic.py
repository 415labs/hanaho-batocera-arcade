#!/usr/bin/env python3
"""Generate the Hanaho Mega Cocktail control-map schematic (SVG -> PNG)."""
import subprocess
from xml.sax.saxutils import escape

W, H = 1800, 2710
FONT = "Inter, DejaVu Sans, sans-serif"

COL = {
    "ML": "#3b82f6",   # main left  -> Pad 1
    "MR": "#ef4444",   # main right -> Pad 2
    "E1": "#22c55e",   # end 1      -> Pad 1
    "E2": "#f59e0b",   # end 2      -> Pad 2
    "ST": "#94a3b8",
    "TB": "#e7e0c9",
}
PANEL = "#4c2f78"
PANEL_EDGE = "#2a1846"
BG = "#0f1117"
INK = "#e5e7eb"
MUTED = "#9ca3af"

out = []

SEQ_ORDER = (
    [f"ML-{d}" for d in ("UP","DN","LT","RT")] + [f"ML-B{i}" for i in range(1,7)] + ["ML-X1","ML-X2","ML-X3"] +
    [f"E1-{d}" for d in ("UP","DN","LT","RT")] + ["E1-B1","E1-B2"] +
    [f"MR-{d}" for d in ("UP","DN","LT","RT")] + [f"MR-B{i}" for i in range(1,7)] + ["MR-X1"] +
    ["START-1","START-2"] +
    [f"E2-{d}" for d in ("UP","DN","LT","RT")] + ["E2-B1","E2-B2"] +
    ["E1-ST", "E2-ST"]            # extra end-panel buttons, wired in parallel with START-1 / START-2
)
SEQ = {cid: i + 1 for i, cid in enumerate(SEQ_ORDER)}

_k1 = ["kp8","kp2","kp4","kp6","leftctrl","leftalt"]
_k2 = ["r","f","d","g","a","s"]
KEYS = {"ML-UP": "kp8", "ML-DN": "kp2", "ML-LT": "kp4", "ML-RT": "kp6",
        "ML-B1": "leftctrl", "ML-B2": "leftalt", "ML-B3": "space",
        "ML-B4": "leftshift", "ML-B5": "z", "ML-B6": "x", "ML-X1": "c",
        "ML-X2": "mouse btn:left", "ML-X3": "mouse btn:right",
        "MR-UP": "r", "MR-DN": "f", "MR-LT": "d", "MR-RT": "g",
        "MR-B1": "a", "MR-B2": "s", "MR-B3": "q", "MR-B4": "w", "MR-B5": "e",
        "MR-B6": "leftbrace", "MR-X1": "rightbrace", "START-1": "1", "START-2": "2"}
for _i, _d in enumerate(["UP","DN","LT","RT","B1","B2"]):
    KEYS[f"E1-{_d}"] = _k1[_i] + "  = ML"
    KEYS[f"E2-{_d}"] = _k2[_i] + "  = MR"
KEYS["E1-ST"] = "1  = START-1"
KEYS["E2-ST"] = "2  = START-2"

def badge(x, y, n, color):
    add(f'<circle cx="{x}" cy="{y}" r="19" fill="#fde047" stroke="#0b0b0b" stroke-width="3"/>')
    add(f'<text x="{x}" y="{y+7}" font-family="{FONT}" font-size="19" font-weight="900" fill="#0b0b0b" text-anchor="middle">{n}</text>')
def add(s): out.append(s)

def text(x, y, s, size=22, weight=500, fill=INK, anchor="start", extra=""):
    add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')

def button(x, y, label, color, r=34, fill="#111", txt="#fff", cid=None):
    add(f'<circle cx="{x}" cy="{y}" r="{r+6}" fill="#000" opacity="0.35"/>')
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="5"/>')
    text(x, y + 8, label, size=22, weight=700, fill=txt, anchor="middle")
    if cid:
        if cid == "ML-X1":   # avoid colliding with the stick's DN badge
            badge(x + r * 1.05, y + r * 0.45, SEQ[cid], color)
        else:
            badge(x + r * 0.78, y - r * 0.78, SEQ[cid], color)

def stick(x, y, prefix, color, scale=1.0):
    R = 46 * scale
    add(f'<circle cx="{x}" cy="{y}" r="{R+26*scale}" fill="#1b1b1b" stroke="{color}" stroke-width="4" stroke-dasharray="6 6"/>')
    add(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#0a0a0a" stroke="{color}" stroke-width="5"/>')
    # arrows + direction labels
    d = R + 26 * scale + 26
    for dx, dy, lab in [(0, -1, "UP"), (0, 1, "DN"), (-1, 0, "LT"), (1, 0, "RT")]:
        ax, ay = x + dx * (R + 8), y + dy * (R + 8)
        bx, by = x + dx * (R + 24 * scale), y + dy * (R + 24 * scale)
        add(f'<line x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="{color}" stroke-width="4" marker-end="url(#arr)"/>')
        lx, ly = x + dx * d, y + dy * d + 7
        if dx:
            lx += dx * 10
        text(lx, ly + (6 if dy > 0 else 0), lab, size=17, weight=700, fill=color, anchor="middle")
        n = SEQ[f"{prefix}-{lab}"]
        if dy:   # badge beside UP / DN label
            badge(lx + 42, ly - 1 + (6 if dy > 0 else 0) - 6, n, color)
        else:    # badge above LT / RT label
            badge(lx, ly - 36, n, color)
    text(x, y + 7, prefix, size=18, weight=800, fill="#fff", anchor="middle")

def tag_w(label, sub):
    return 18 + 17 * len(label) + 10 + 10.5 * len(sub) + 20

def tag(x, y, label, sub, color):
    w = tag_w(label, sub)
    add(f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="20" fill="{color}"/>')
    text(x + 18, y + 28, label, size=22, weight=800, fill="#0b0b0b")
    text(x + 18 + 17 * len(label) + 10, y + 27, sub, size=18, weight=600, fill="#0b0b0b")

# ---------------------------------------------------------------- canvas
add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add('<defs><marker id="arr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">'
    '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')
add(f'<rect width="{W}" height="{H}" fill="{BG}"/>')

text(60, 80, "Hanaho ArcadePC Mega Cocktail — Control Map", size=46, weight=800)
text(60, 122, "Physical control IDs for Batocera keyboardToPads mapping  ·  encoder: PS2toUSB Adapter (event4, 0e8f:0020)",
     size=22, fill=MUTED)

# ---------------------------------------------------------------- overview
oy = 170
text(60, oy + 10, "1 · OVERVIEW (top view, not to scale)", size=24, weight=800, fill=MUTED)
tx, ty, tw, th = 560, oy + 40, 680, 300
add(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="18" fill="#1f2430" stroke="#4b5563" stroke-width="3"/>')
add(f'<rect x="{tx+150}" y="{ty+50}" width="{tw-300}" height="{th-110}" rx="8" fill="#0b1220" stroke="#334155" stroke-width="2"/>')
text(tx + tw / 2, ty + th / 2 - 2, "SCREEN (under glass)", size=20, weight=700, fill="#64748b", anchor="middle")
# main panel bottom
add(f'<rect x="{tx+90}" y="{ty+th-48}" width="{tw-180}" height="40" rx="8" fill="{PANEL}" stroke="{PANEL_EDGE}" stroke-width="2"/>')
add(f'<rect x="{tx+100}" y="{ty+th-42}" width="200" height="28" rx="6" fill="{COL["ML"]}"/>')
add(f'<rect x="{tx+tw-300}" y="{ty+th-42}" width="200" height="28" rx="6" fill="{COL["MR"]}"/>')
add(f'<circle cx="{tx+tw/2}" cy="{ty+th-28}" r="14" fill="{COL["TB"]}"/>')
text(tx + 200, ty + th - 21, "ML", size=18, weight=800, fill="#0b0b0b", anchor="middle")
text(tx + tw - 200, ty + th - 21, "MR", size=18, weight=800, fill="#0b0b0b", anchor="middle")
text(tx + tw / 2, ty + th + 34, "MAIN PANEL  ·  START-1 / START-2 on cabinet front below it", size=19, weight=700, fill=INK, anchor="middle")
# ends
add(f'<rect x="{tx+14}" y="{ty+70}" width="44" height="160" rx="8" fill="{COL["E1"]}"/>')
add(f'<rect x="{tx+tw-58}" y="{ty+70}" width="44" height="160" rx="8" fill="{COL["E2"]}"/>')
text(tx - 20, ty + 140, "E1", size=30, weight=800, fill=COL["E1"], anchor="end")
text(tx - 20, ty + 172, "END-1", size=18, weight=600, fill=MUTED, anchor="end")
text(tx + tw + 20, ty + 140, "E2", size=30, weight=800, fill=COL["E2"], anchor="start")
text(tx + tw + 20, ty + 172, "END-2", size=18, weight=600, fill=MUTED, anchor="start")
text(60, ty + 60, "Convention:", size=19, weight=800, fill=INK)
for i, ln in enumerate(["E1 = end panel on your LEFT", "when facing the main panel.", "E2 = end panel on your RIGHT.",
                        "Left/right on every panel is", "as seen by the player there."]):
    text(60, ty + 92 + i * 28, ln, size=18, fill=MUTED)
text(1330, ty + 60, "Planned pads:", size=19, weight=800, fill=INK)
for i, (c, ln) in enumerate([(COL["ML"], "Pad 1 = ML + E1 + START-1"), (COL["MR"], "Pad 2 = MR + E2 + START-2"),
                             (COL["TB"], "Trackball = USB mouse"), (MUTED, "(no key mapping needed)")]):
    if i < 3:
        add(f'<rect x="1330" y="{ty+78+i*30}" width="16" height="16" rx="3" fill="{c}"/>')
    text(1356, ty + 92 + i * 30, ln, size=18, fill=MUTED if i == 3 else INK)

# ---------------------------------------------------------------- main panel
my = 600
text(60, my, "2 · MAIN PANEL (as seen standing in front of it)", size=24, weight=800, fill=MUTED)
px0, py0, pw, ph = 60, my + 30, 1680, 420
add(f'<rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="20" fill="{PANEL}" stroke="{PANEL_EDGE}" stroke-width="6"/>')

def P(x, y):
    """photo coords (front photo) -> diagram coords"""
    return px0 + 10 + (x - 120) * 0.83, py0 + 30 + (y - 290) * 1.25

# ML cluster
sx, sy = P(265, 400)
stick(sx, sy, "ML", COL["ML"])
for (x, y, lab) in [(550, 315, "X2"), (668, 315, "X3"),
                    (465, 385, "B1"), (585, 385, "B2"), (705, 385, "B3"),
                    (440, 465, "B4"), (565, 465, "B5"), (690, 465, "B6"),
                    (305, 530, "X1")]:
    bx, by = P(x, y)
    button(bx, by, lab, COL["ML"], cid=f"ML-{lab}")
tag(px0 + 20, py0 + ph - 56, "ML", "Main Left", COL["ML"])

# trackball
tbx, tby = P(1045, 415)
add(f'<circle cx="{tbx}" cy="{tby}" r="86" fill="#000" opacity="0.4"/>')
add(f'<circle cx="{tbx}" cy="{tby}" r="78" fill="{COL["TB"]}" stroke="#111" stroke-width="10"/>')
text(tbx, tby + 2, "TB", size=30, weight=800, fill="#3f3a2a", anchor="middle")
text(tbx, tby + 30, "trackball", size=17, weight=600, fill="#3f3a2a", anchor="middle")

# MR cluster
sx, sy = P(1460, 400)
stick(sx, sy, "MR", COL["MR"])
for (x, y, lab) in [(1665, 360, "B1"), (1785, 360, "B2"), (1905, 360, "B3"),
                    (1700, 440, "B4"), (1820, 440, "B5"), (1940, 440, "B6"),
                    (1630, 520, "X1")]:
    bx, by = P(x, y)
    button(bx, by, lab, COL["MR"], cid=f"MR-{lab}")
tag(px0 + pw - 20 - tag_w("MR", "Main Right"), py0 + ph - 56, "MR", "Main Right", COL["MR"])

# cabinet front + start buttons
cy0 = py0 + ph + 16
add(f'<rect x="{px0+120}" y="{cy0}" width="{pw-240}" height="150" rx="14" fill="#16161a" stroke="#2d2d33" stroke-width="3"/>')
text(px0 + 150, cy0 + 36, "CABINET FRONT", size=17, weight=700, fill="#6b7280")
for x, lab, icon in [(px0 + 520, "START-1", "1P"), (px0 + pw - 520, "START-2", "2P")]:
    add(f'<circle cx="{x}" cy="{cy0+72}" r="34" fill="#f3f4f6" stroke="{COL["ST"]}" stroke-width="5"/>')
    text(x, cy0 + 80, icon, size=22, weight=800, fill="#111", anchor="middle")
    badge(x + 30, cy0 + 44, SEQ[lab], COL["ST"])
    text(x, cy0 + 136, lab, size=21, weight=800, fill=INK, anchor="middle")

# ---------------------------------------------------------------- end panels
ey = cy0 + 210
text(60, ey, "3 · END PANELS (as seen by the player at that end)", size=24, weight=800, fill=MUTED)
for i, (code, name) in enumerate([("E1", "End 1"), ("E2", "End 2")]):
    ex = 60 + i * 860
    add(f'<rect x="{ex}" y="{ey+30}" width="820" height="300" rx="20" fill="{PANEL}" stroke="{PANEL_EDGE}" stroke-width="6"/>')
    c = COL[code]
    button(ex + 130, ey + 180, "B1", c, r=40, cid=f"{code}-B1")
    stick(ex + 360, ey + 170, code, c, scale=1.0)
    button(ex + 590, ey + 180, "B2", c, r=40, cid=f"{code}-B2")
    button(ex + 735, ey + 180, "ST", c, r=36, fill="#f3f4f6", txt="#111", cid=f"{code}-ST")
    text(ex + 735, ey + 250, "START", size=15, weight=800, fill="#e5e7eb", anchor="middle")
    tag(ex + 20, ey + 46, code, name, c)
text(60, ey + 360, "ST position drawn approximately. ST is wired in parallel with the 1P / 2P start button on the cabinet front.",
     size=17, fill=MUTED)

# ---------------------------------------------------------------- mapping sheet
ty0 = ey + 410
text(60, ty0, "4 · MAPPING SHEET  —  final (implemented in /userdata/system/custom.sh)",
     size=24, weight=800, fill=MUTED)

dirs = [("UP", "Stick up"), ("DN", "Stick down"), ("LT", "Stick left"), ("RT", "Stick right")]
def station_rows(code, pad, kind):
    rows = []
    hat = {"UP": "hat Y -1", "DN": "hat Y +1", "LT": "hat X -1", "RT": "hat X +1"}
    for d, desc in dirs:
        rows.append((f"{code}-{d}", desc, f"{pad} {hat[d]}"))
    if kind == "main":
        tgt = [("B1", "south (B) · MAME B1"), ("B2", "east (A) · MAME B2"), ("B3", "west (Y) · MAME B3"),
               ("B4", "north (X) · MAME B4"), ("B5", "L1 · MAME B5"), ("B6", "R1 · MAME B6")]
        for b, t in tgt:
            rows.append((f"{code}-{b}", f"Button {b[1]}", f"{pad} {t}"))
        rows.append((f"{code}-X1", "Lone lower-left", f"{pad} select (coin)"))
    else:
        rows.append((f"{code}-B1", "Left button", f"{pad} south (B) · MAME B1"))
        rows.append((f"{code}-B2", "Right button", f"{pad} east (A) · MAME B2"))
        rows.append((f"{code}-ST", "Extra button", f"{pad} start"))
    return rows

left = station_rows("ML", "P1", "main") + [
    ("ML-X2", "Top pair, left", "P1 select · HOTKEY"),
    ("ML-X3", "Top pair, right", "P1 start"),
] + station_rows("E1", "P1", "end")
right = station_rows("MR", "P2", "main") + [
    ("START-1", "Front 1P button", "P1 start"),
    ("START-2", "Front 2P button", "P2 start"),
] + station_rows("E2", "P2", "end")

def color_for(i):
    for k in ("ML", "MR", "E1", "E2"):
        if i.startswith(k):
            return COL[k]
    return COL["ST"]

rh = 37
cols = [(0, 60, "#"), (60, 140, "ID"), (200, 175, "CONTROL"), (375, 255, "BATOCERA TARGET"), (630, 190, "KEY")]
for t_i, rows in enumerate([left, right]):
    x0 = 60 + t_i * 860
    y0 = ty0 + 30
    add(f'<rect x="{x0}" y="{y0}" width="820" height="{rh+4}" rx="8" fill="#1f2430"/>')
    for cx, cw, ch in cols:
        text(x0 + cx + 14, y0 + 27, ch, size=16, weight=800, fill=MUTED)
    for r_i, (rid, desc, tgt) in enumerate(rows):
        yy = y0 + rh + 4 + r_i * rh
        if r_i % 2 == 0:
            add(f'<rect x="{x0}" y="{yy}" width="820" height="{rh}" fill="#151922"/>')
        c = color_for(rid)
        add(f'<rect x="{x0}" y="{yy}" width="6" height="{rh}" fill="{c}"/>')
        add(f'<circle cx="{x0+34}" cy="{yy+rh/2}" r="15" fill="#fde047"/>')
        text(x0 + 34, yy + 25, str(SEQ[rid]), size=17, weight=900, fill="#0b0b0b", anchor="middle")
        text(x0 + 74, yy + 26, rid, size=19, weight=800, fill=c)
        text(x0 + 214, yy + 26, desc, size=16, fill=INK)
        text(x0 + 389, yy + 26, tgt, size=16, fill=INK)
        pass
        if rid in KEYS:
            k = KEYS[rid]
            text(x0 + 644, yy + 25, k, size=17, weight=800,
                 fill="#f87171" if k.startswith("?") else "#86efac",
                 extra='font-style="normal"')
    last_y = y0 + rh + 4 + len(rows) * rh

ny = max(ty0 + 30 + rh + 4 + len(left) * rh, ty0 + 30 + rh + 4 + len(right) * rh) + 46
notes = [
    "End panels are wired in parallel: E1 sends the same keys as ML, E2 the same as MR. They are automatically part of Pad 1 / Pad 2.",
    "Button N = MAME Button N (encoder uses MAME default keys). In Batocera set the MAME controller layout to 'Default Only' to keep it that way.",
    "Hotkey combos (Pad 1): #12 + #13 = exit game  ·  #12 + B1 = in-game menu.  X1 (#11, #30) = extra select/coin.",
    "#12/#13 arrive as mouse clicks (event5); custom.sh merges them into Pad 1. Trackball movement is disabled while custom.sh runs.",
]
for i, n in enumerate(notes):
    text(60, ny + i * 32, "•  " + n, size=18, fill=MUTED)

add("</svg>")

svg_path = "hanaho_control_map.svg"
png_path = "../images/hanaho_control_map.png"
with open(svg_path, "w") as f:
    f.write("\n".join(out))
subprocess.run(["rsvg-convert", "-o", png_path, svg_path], check=True)
print(png_path, "rows:", len(left), len(right), "notes_y:", ny)
