import os, math, re, urllib.request
from icons import ICON

ICONS = [
    (["cplusplus"], "#4aa3ff"),
    (["c"], "#a8b9cc"),
    (["rust"], "#ff9a5a"),
    (["python"], "#ffd43b"),
    (["kotlin"], "#b07cff"),
    (["openjdk", "java"], "#f89820"),
    (["javascript"], "#f7df1e"),
    (["cmake"], "#5aa9e6"),
    (["android"], "#3ddc84"),
    (["@term"], "#60a5fa"),
]
CDN = "https://cdn.jsdelivr.net/npm/simple-icons@13/icons/{}.svg"
R, GX, GY, PADX, PADY, COLS = 44, 84, 70, 20, 14, 5
HW = R * math.sqrt(3)
W = int(PADX * 2 + HW + (COLS - 1) * GX + GX / 2)
H = int(PADY * 2 + 2 * R + GY)

def hexpts(cx, cy, r):
    return " ".join(
        f"{cx + r * math.cos(math.radians(-90 + 60 * k)):.1f},{cy + r * math.sin(math.radians(-90 + 60 * k)):.1f}"
        for k in range(6))

def fetch(slugs):
    for s in slugs:
        try:
            req = urllib.request.Request(CDN.format(s), headers={"User-Agent": "stack-gen"})
            raw = urllib.request.urlopen(req, timeout=20).read().decode()
            m = re.search(r'<path[^>]* d="([^"]+)"', raw)
            if m:
                return m.group(1)
        except Exception as e:
            print("icon fail", s, e)
    return None

defs, out = "", ""
for i, (slugs, col) in enumerate(ICONS):
    r_, c_ = divmod(i, COLS)
    cx = PADX + HW / 2 + c_ * GX + (GX / 2 if r_ else 0)
    cy = PADY + R + r_ * GY
    if slugs[0].startswith("@"):
        icon = (f'<g transform="translate({cx - 18:.1f},{cy - 18:.1f}) scale(1.5)" fill="none" stroke="{col}" '
                f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[slugs[0][1:]]}</g>')
    else:
        d = fetch(slugs)
        if d:
            icon = f'<g transform="translate({cx - 18:.1f},{cy - 18:.1f}) scale(1.5)"><path d="{d}" fill="{col}"/></g>'
        else:
            icon = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7" fill="{col}"/>'
    defs += (f'<radialGradient id="h{i}"><stop offset="0" stop-color="{col}" stop-opacity=".28"/>'
             f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
    b = f"{i * .3:.1f}s"
    out += (f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" '
            f'dur="3.2s" begin="{b}" repeatCount="indefinite"/>'
            f'<polygon points="{hexpts(cx, cy, R)}" fill="#0a0f1c" stroke="{col}" stroke-width="2.5" stroke-linejoin="round">'
            f'<animate attributeName="stroke-opacity" values=".5;1;.5" dur="3.2s" begin="{b}" repeatCount="indefinite"/></polygon>'
            f'<polygon points="{hexpts(cx, cy, R)}" fill="url(#h{i})"/>'
            f'<polygon points="{hexpts(cx, cy, R - 7)}" fill="none" stroke="{col}" stroke-opacity=".25" stroke-linejoin="round"/>'
            f'{icon}</g>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<defs>{defs}</defs>{out}</svg>')
os.makedirs("dist", exist_ok=True)
open("dist/stack.svg", "w").write(svg)
print("stack.svg", len(svg) // 1024, "KB")