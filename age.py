import os, base64, random, struct, calendar, urllib.request, json
from datetime import datetime, timezone
from pathlib import Path

USER = os.environ.get("USER_NAME", "Viablecobra")
TOKEN = os.environ["GITHUB_TOKEN"]
ASSETS = Path(os.environ.get("ASSETS", "assets"))
ST = ' style="image-rendering:pixelated"' if os.environ.get("PIXELATED") == "1" else ""

req = urllib.request.Request(
    "https://api.github.com/graphql",
    json.dumps({"query": "query($u:String!){user(login:$u){createdAt}}",
                "variables": {"u": USER}}).encode(),
    {"Authorization": "bearer " + TOKEN, "User-Agent": "age-gen"})
c = json.load(urllib.request.urlopen(req))["data"]["user"]["createdAt"]
born = datetime.fromisoformat(c.replace("Z", "+00:00"))
now = datetime.now(timezone.utc)

def diff(a, b):
    y = b.year - a.year; mo = b.month - a.month; d = b.day - a.day
    h = b.hour - a.hour; mi = b.minute - a.minute; s = b.second - a.second
    if s < 0: s += 60; mi -= 1
    if mi < 0: mi += 60; h -= 1
    if h < 0: h += 24; d -= 1
    if d < 0:
        pm = b.month - 1 or 12
        py = b.year if b.month > 1 else b.year - 1
        d += calendar.monthrange(py, pm)[1]; mo -= 1
    if mo < 0: mo += 12; y -= 1
    return y, mo, d, h, mi, s

y, mo, dd, hh, _, _ = diff(born, now)

# ---------- sprites ----------
MIME = {"png": "image/png", "gif": "image/gif"}

def dims(buf, name):
    if buf[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", buf[16:24])
    if buf[:3] == b"GIF":
        return struct.unpack("<HH", buf[6:10])
    raise SystemExit(f"unsupported image: {name}")

def load_theme(d):
    out = []
    for n in range(10):
        for ext in ("png", "gif"):
            p = d / f"{n}.{ext}"
            if p.exists():
                b = p.read_bytes()
                w, h = dims(b, p)
                out.append((w, h, f"data:{MIME[ext]};base64," + base64.b64encode(b).decode()))
                break
        else:
            return None
    return out

themes = {}
if ASSETS.is_dir():
    for d in sorted(ASSETS.iterdir()):
        if d.is_dir():
            t = load_theme(d)
            if t:
                themes[d.name] = t
pick = [n for n in os.environ.get("THEMES", "").split(",") if n in themes]
names = pick or list(themes)
if not names:
    raise SystemExit("no themes: put 0-9.png|gif in assets/<theme>/")

# ---------- layout ----------
G = [("YEARS", f"{y:02d}"), ("MONTHS", f"{mo:02d}"), ("DAYS", f"{dd:02d}"), ("HOURS", f"{hh:02d}")]
cells = []
for gi, (_, txt) in enumerate(G):
    for ch in txt:
        cells.append((gi, names[len(cells) % len(names)], int(ch)))

W, PAD, GD, GG, TARGET = 860, 36, 8, 40, 230
ratio = sum(themes[t][dg][0] / themes[t][dg][1] for _, t, dg in cells)
fixed = GD * (len(cells) - len(G)) + GG * (len(G) - 1)
T = min(TARGET, (W - 2 * PAD - fixed) / ratio)
x = (W - (ratio * T + fixed)) / 2
SY = 130
FY = SY + T
LY = FY + 34
H = int(LY + 30)

def at(t, v, dur, begin="0s"):
    return (f'<animateTransform attributeName="transform" type="{t}" values="{v}" '
            f'dur="{dur}s" begin="{begin}" repeatCount="indefinite"/>')

defs, seen = "", set()
for _, t, dg in cells:
    if (t, dg) not in seen:
        seen.add((t, dg))
        w, h, href = themes[t][dg]
        defs += f'<image id="s{names.index(t)}_{dg}" width="{w}" height="{h}" href="{href}"{ST}/>'

body, gx = "", {}
for k, (gi, t, dg) in enumerate(cells):
    w, h, _ = themes[t][dg]
    sw = w * T / h
    gx.setdefault(gi, [x, x])
    body += (f'<g transform="translate({x:.1f},{SY:.1f})">'
             f'<ellipse cx="{sw/2:.1f}" cy="{T-2:.1f}" rx="{sw*.32:.1f}" ry="{T*.03:.1f}" fill="#000" opacity=".3"/>'
             f'<g>{at("translate", "0 0;0 -6;0 0", f"{1.5 + (k % 3) * .25:.2f}", f"{k * .18:.2f}s")}'
             f'<g transform="scale({T / h:.5f})"><use href="#s{names.index(t)}_{dg}"/></g></g></g>')
    gx[gi][1] = x + sw
    nxt = cells[k + 1][0] if k + 1 < len(cells) else None
    x += sw + (GD if nxt == gi else GG)

HP = "M0,5 C-8,-1 -5,-7 0,-3 C5,-7 8,-1 0,5Z"
labels, hearts = "", ""
for gi, (label, _) in enumerate(G):
    x0, x1 = gx[gi]
    cx = (x0 + x1) / 2
    labels += (f'<text x="{cx:.1f}" y="{LY:.0f}" text-anchor="middle" font-family="monospace" '
               f'font-weight="700" font-size="20" letter-spacing="5" fill="url(#g)">{label}</text>')
    for j, dx in enumerate((-.3, 0, .3)):
        hx = cx + dx * (x1 - x0)
        bg = f"{gi * .5 + j * .9:.1f}s"
        hearts += (f'<g transform="translate({hx:.1f},{SY + 20:.1f})"><g>{at("translate", "0 0;0 -30", 2.8, bg)}'
                   f'<path d="{HP}" transform="scale(.8)" fill="#ff6fa8" opacity="0">'
                   f'<animate attributeName="opacity" values="0;1;0" dur="2.8s" begin="{bg}" repeatCount="indefinite"/>'
                   '</path></g></g>')

random.seed(11)
petals = ""
for _ in range(16):
    px = random.randint(0, W)
    d = random.uniform(7, 13)
    b = random.uniform(0, d)
    petals += (f'<g opacity=".85"><animateMotion path="M{px},-12 C{px + 50},{H * .3:.0f} {px - 40},{H * .65:.0f} {px + 30},{H + 12}" '
               f'dur="{d:.1f}s" begin="-{b:.1f}s" repeatCount="indefinite"/>'
               f'<g>{at("rotate", "0;360", f"{d / 2:.1f}")}<path d="M0,0 C3,-5 9,-3 8,3 C6,7 1,6 0,0Z" fill="#ffb7d5"/></g></g>')

stars = "".join(
    f'<circle cx="{random.randint(10, W - 10)}" cy="{random.randint(8, H - 10)}" r="{random.choice([1, 1.4, 1.9])}" fill="#ffc2dc">'
    f'<animate attributeName="opacity" values="0;1;0" dur="{random.uniform(1.6, 3.4):.1f}s" '
    f'begin="{random.uniform(0, 2):.1f}s" repeatCount="indefinite"/></circle>' for _ in range(30))

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff5ca8"/><stop offset="1" stop-color="#8a7bff"/></linearGradient>
{defs}
</defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="#120d1a" stroke="url(#g)" stroke-width="2"/>
{stars}
<text x="{W/2}" y="46" text-anchor="middle" font-family="Segoe UI,sans-serif" font-weight="800" font-size="30" fill="url(#g)">✦ VCX · age on GitHub ✦</text>
<text x="{W/2}" y="72" text-anchor="middle" font-family="monospace" font-size="14" fill="#ffd6e8">since {born:%b %d, %Y}</text>
<line x1="26" y1="{FY:.0f}" x2="{W-26}" y2="{FY:.0f}" stroke="#ff8fc0" stroke-opacity=".3" stroke-dasharray="4 6"/>
{body}{hearts}{labels}{petals}
</svg>"""

os.makedirs("dist", exist_ok=True)
open("dist/age.svg", "w").write(svg)
print(f"age.svg {len(svg) / 1024:.0f} KB, themes: {names}")