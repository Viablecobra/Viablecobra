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
W, TMAX, GD = 430, 100, 6
SY, ROW = 96, TMAX + 52
H = SY + 2 * ROW + 8

def at(t, v, dur, begin="0s"):
    return (f'<animateTransform attributeName="transform" type="{t}" values="{v}" '
            f'dur="{dur}s" begin="{begin}" repeatCount="indefinite"/>')

HP = "M0,5 C-8,-1 -5,-7 0,-3 C5,-7 8,-1 0,5Z"
defs, body, labels, hearts, seen, k = "", "", "", "", set(), 0
for gi, (label, txt) in enumerate(G):
    cx, top = 112 + (gi % 2) * 206, SY + (gi // 2) * ROW
    digs = [(names[(k + n) % len(names)], int(ch)) for n, ch in enumerate(txt)]
    ratio = sum(themes[t][d][0] / themes[t][d][1] for t, d in digs)
    T = min(TMAX, (180 - GD) / ratio)
    x = cx - (ratio * T + GD) / 2
    for t, dg in digs:
        w, h, href = themes[t][dg]
        sid = f"s{names.index(t)}_{dg}"
        if sid not in seen:
            seen.add(sid)
            defs += f'<image id="{sid}" width="{w}" height="{h}" href="{href}"{ST}/>'
        sw = w * T / h
        body += (f'<g transform="translate({x:.1f},{top:.1f})">'
                 f'<ellipse cx="{sw/2:.1f}" cy="{T-2:.1f}" rx="{sw*.32:.1f}" ry="{T*.03:.1f}" fill="#000" opacity=".3"/>'
                 f'<g>{at("translate", "0 0;0 -5;0 0", f"{1.5 + (k % 3) * .25:.2f}", f"{k * .18:.2f}s")}'
                 f'<g transform="scale({T / h:.5f})"><use href="#{sid}"/></g></g></g>')
        x += sw + GD
        k += 1
    labels += (f'<text x="{cx}" y="{top + TMAX + 30}" text-anchor="middle" font-family="monospace" '
               f'font-weight="700" font-size="18" letter-spacing="4" fill="url(#g)">{label}</text>')
    for j, dx in enumerate((-88, 88)):
        bg = f"{gi * .5 + j * .9:.1f}s"
        hearts += (f'<g transform="translate({cx + dx},{top + 40})"><g>{at("translate", "0 0;0 -30", 2.8, bg)}'
                   f'<path d="{HP}" transform="scale(.8)" fill="#38bdf8" opacity="0">'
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
               f'<g>{at("rotate", "0;360", f"{d / 2:.1f}")}<path d="M0,0 C3,-5 9,-3 8,3 C6,7 1,6 0,0Z" fill="#93c5fd"/></g></g>')

stars = "".join(
    f'<circle cx="{random.randint(10, W - 10)}" cy="{random.randint(8, H - 10)}" r="{random.choice([1, 1.4, 1.9])}" fill="#93c5fd">'
    f'<animate attributeName="opacity" values="0;1;0" dur="{random.uniform(1.6, 3.4):.1f}s" '
    f'begin="{random.uniform(0, 2):.1f}s" repeatCount="indefinite"/></circle>' for _ in range(30))

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#3b82f6"/></linearGradient>
{defs}
</defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="#000000" stroke="url(#g)" stroke-width="2"/>
{stars}
<text x="{W/2}" y="46" text-anchor="middle" font-family="Segoe UI,sans-serif" font-weight="800" font-size="26" fill="url(#g)">✦ VCX · age on GitHub ✦</text>
<text x="{W/2}" y="72" text-anchor="middle" font-family="monospace" font-size="14" fill="#dbeafe">since {born:%b %d, %Y}</text>
{body}{hearts}{labels}{petals}
</svg>"""

os.makedirs("dist", exist_ok=True)
open("dist/age.svg", "w").write(svg)
print(f"age.svg {len(svg) / 1024:.0f} KB, themes: {names}")