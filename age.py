import os, json, random, calendar, urllib.request
from datetime import datetime, timezone

USER = os.environ.get("USER_NAME", "Viablecobra")
TOKEN = os.environ["GITHUB_TOKEN"]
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

y, mo, dd, hh, mi, ss = diff(born, now)
frac = now.microsecond / 1e6

SKIN, DARK, INK = "#ffe8d8", "#1b1224", "#3a2a4a"
W, CW, GAP, PADX, CY = 860, 60, 16, 30, 108

def at(t, v, dur, begin="0s", kt=""):
    k = f' keyTimes="{kt}"' if kt else ""
    return (f'<animateTransform attributeName="transform" type="{t}" values="{v}"{k} '
            f'dur="{dur}s" begin="{begin}" repeatCount="indefinite"/>')

HP = "M0,5 C-8,-1 -5,-7 0,-3 C5,-7 8,-1 0,5Z"
def heart(x, y_, s_, col, pulse=False):
    if pulse:
        return (f'<g transform="translate({x},{y_})"><path d="{HP}" fill="{col}">'
                + at("scale", f"{s_};{s_*1.35:.2f};{s_}", 0.9) + '</path></g>')
    return f'<path transform="translate({x},{y_}) scale({s_})" d="{HP}" fill="{col}"/>'

BLINK = at("scale", "1 1;1 1;1 .1;1 1", 4, kt="0;.92;.96;1")

def eyes(style, iris):
    o = ""
    for sx in (-5.5, 5.5):
        if style == "round":
            e = (f'<g>{BLINK}<ellipse rx="2.6" ry="3.7" fill="{iris}"/>'
                 f'<ellipse rx="1.3" ry="2.1" cy=".4" fill="{DARK}"/>'
                 f'<circle cx=".9" cy="-1.3" r=".95" fill="#fff"/></g>')
        elif style == "flat":
            e = (f'<g>{BLINK}<ellipse rx="2.6" ry="2.3" fill="{iris}"/>'
                 f'<circle cx=".8" cy="-.6" r=".7" fill="#fff"/></g>'
                 f'<path d="M-3.4,-1.6 H3.4" stroke="{DARK}" stroke-width="1.2" stroke-linecap="round"/>')
        elif style == "happy":
            e = (f'<path d="M-3,2 Q0,-2.5 3,2" stroke="{DARK}" stroke-width="1.5" '
                 f'fill="none" stroke-linecap="round"/>')
        elif style == "heart":
            e = heart(0, 0, .55, "#ff3d7f", True)
        else:
            e = '<ellipse rx="3" ry="4" fill="#2a0612"/>' + heart(0, .3, .32, "#ff1f5a", True)
        o += f'<g transform="translate({sx},4)">{e}</g>'
    return o

CFG = {
    "neko":  ("short", "round", "cat",   "#5cc8ff", .5),
    "elf":   ("long",  "round", "smile", "#3fd08a", .4),
    "hime":  ("short", "round", "smile", "#b78bff", .5),
    "tsun":  ("short", "round", "pout",  "#ff5a5a", .85),
    "dere":  ("short", "heart", "open",  "#ff4f93", .85),
    "yan":   ("long",  "yan",   "yan",   "#ff1f5a", .3),
    "kuu":   ("bob",   "flat",  "flat",  "#69c9ff", .15),
    "genki": ("short", "happy", "open",  "#ffb347", .6),
}
MOUTH = {
    "cat":   '<path d="M-3.2,9 Q-1.6,11.2 0,9 Q1.6,11.2 3.2,9" stroke="#b5404f" stroke-width="1" fill="none" stroke-linecap="round"/>',
    "smile": '<path d="M-3,8.5 Q0,12 3,8.5" stroke="#b5404f" stroke-width="1.1" fill="none" stroke-linecap="round"/>',
    "open":  '<path d="M-3.5,8 Q0,15 3.5,8Z" fill="#d6405a"/>',
    "pout":  '<path d="M-2.5,10.5 Q0,8 2.5,10.5" stroke="#b5404f" stroke-width="1.1" fill="none" stroke-linecap="round"/>',
    "flat":  '<path d="M-2,9.5 H2" stroke="#b5404f" stroke-width="1.1" stroke-linecap="round"/>',
    "yan":   '<path d="M-4.5,8 Q0,14 4.5,8" stroke="#8a0f2e" stroke-width="1.3" fill="none" stroke-linecap="round"/>',
}

def girl(kind, hair, dress, acc, i, cx, board):
    hs, es, ms, iris, bl = CFG[kind]
    back, front = "", ""
    for sd in (-1, 1):
        d0 = f"{(i * 0.23 + (0.4 if sd > 0 else 0)) % 3:.2f}s"
        if kind == "neko":
            v = f"0 {sd*8} -12;{-7*sd} {sd*8} -12;0 {sd*8} -12;0 {sd*8} -12"
            back += (f'<g>{at("rotate", v, 3.5, d0, "0;.07;.14;1")}'
                     f'<path d="M{sd*14},-5 L{sd*12},-27 L{sd*2},-14Z" fill="{hair}"/>'
                     f'<path d="M{sd*11.5},-9 L{sd*10.8},-21 L{sd*5},-14Z" fill="#ff9fb8"/></g>')
        elif kind == "elf":
            v = f"0 {sd*14} 4;{-6*sd} {sd*14} 4;0 {sd*14} 4"
            front += (f'<g>{at("rotate", v, 2.8, d0)}'
                      f'<path d="M{sd*13},1 L{sd*29},-6 L{sd*13},10Z" fill="{SKIN}"/>'
                      f'<path d="M{sd*15},3 L{sd*24},-2 L{sd*15},7Z" fill="#ffc0c0" opacity=".6"/></g>')
        elif kind == "hime":
            v = f"-4 {sd*14} 0;4 {sd*14} 0;-4 {sd*14} 0"
            back += (f'<g>{at("rotate", v, 2.2, d0)}'
                     f'<circle cx="{sd*19}" cy="10" r="6.5" fill="{hair}"/>'
                     f'<circle cx="{sd*21}" cy="21" r="5.5" fill="{hair}"/>'
                     f'<circle cx="{sd*20}" cy="31" r="4.5" fill="{hair}"/></g>')
        elif kind == "tsun":
            v = f"-6 {sd*14} -6;6 {sd*14} -6;-6 {sd*14} -6"
            back += (f'<g>{at("rotate", v, 1.8, d0)}'
                     f'<path d="M{sd*14},-8 Q{sd*28},4 {sd*21},36 Q{sd*14},14 {sd*12},0Z" fill="{hair}"/></g>')
            front += (f'<path d="M{sd*15},-7 L{sd*21},-11 L{sd*21},-3Z '
                      f'M{sd*15},-7 L{sd*9},-11 L{sd*9},-3Z" fill="#ff3d3d"/>')
    if kind == "neko":
        back += (f'<g>{at("rotate", "-12 12 54;16 12 54;-12 12 54", 1.5)}'
                 f'<path d="M12,56 Q38,58 31,30" stroke="{hair}" stroke-width="5.5" '
                 f'fill="none" stroke-linecap="round"/></g>')
        front += ('<circle cx="0" cy="19" r="2.4" fill="#ffd54a" stroke="#c9a000" stroke-width=".6"/>'
                  '<path d="M-10,8 L-15,7 M-10,10 L-15,11 M10,8 L15,7 M10,10 L15,11" '
                  'stroke="#c88" stroke-width=".7"/>')
    elif kind == "elf":
        front += ('<path d="M8,-14 Q14,-22 21,-15 Q14,-10 8,-14Z" fill="#5fd38d"/>'
                  '<path d="M9,-14 L19,-15.5" stroke="#2fb37a" stroke-width=".7"/>')
    elif kind == "hime":
        front += ('<path d="M-9,-14 L-7,-23 L-3.5,-16 L0,-25 L3.5,-16 L7,-23 L9,-14Z" '
                  'fill="#ffd54a" stroke="#c9a000" stroke-width=".6"/>'
                  '<circle cx="0" cy="-19" r="1.4" fill="#ff4f93"/>')
    elif kind == "tsun":
        front += ('<g transform="translate(17,-11)"><g stroke="#ff3030" stroke-width="1.3" '
                  'fill="none" stroke-linecap="round">'
                  f'{at("scale", "1;1.35;1", .7)}'
                  '<path d="M-4,-3 Q-1,-3 -1,-6 M4,-3 Q1,-3 1,-6 M-4,3 Q-1,3 -1,6 M4,3 Q1,3 1,6"/></g></g>')
    elif kind == "dere":
        for hx, dl in ((-21, 0), (22, .8), (0, 1.5)):
            front += (f'<g transform="translate({hx},-14)"><g>{at("translate", "0 0;0 -18", 2.4, f"{dl}s")}'
                      f'<path d="{HP}" transform="scale(.45)" fill="#ff4f93">'
                      f'<animate attributeName="opacity" values="1;0" dur="2.4s" begin="{dl}s" repeatCount="indefinite"/>'
                      '</path></g></g>')
        front += ('<path d="M-12,-13 L-20,-18 L-20,-8Z M-12,-13 L-4,-18 L-4,-8Z" fill="#ff4f93"/>'
                  '<circle cx="-12" cy="-13" r="2.2" fill="#ff8fc0"/>')
    elif kind == "yan":
        back += ('<circle cy="3" r="23" fill="none" stroke="#c0003a" stroke-width="2">'
                 '<animate attributeName="opacity" values=".1;.7;.1" dur="1.4s" repeatCount="indefinite"/></circle>')
        front += heart(10, -11, .4, "#ff1f5a", True)
    elif kind == "kuu":
        front += ('<path d="M-9,17 H9 L10,23 H-10Z" fill="#69c9ff"/>'
                  '<path d="M10,-12 H16 M13,-15 V-9 M11,-14 L15,-10 M15,-14 L11,-10" '
                  'stroke="#e6f6ff" stroke-width="1" stroke-linecap="round"/>')
    elif kind == "genki":
        back += (f'<g>{at("rotate", "-8 11 -12;10 11 -12;-8 11 -12", 1.1)}'
                 f'<path d="M10,-14 Q30,-10 24,16 Q22,2 12,-6Z" fill="{hair}"/></g>')
        front += ('<path d="M-11,-15 l1.6,3.4 3.6,.5 -2.7,2.5 .7,3.6 -3.2,-1.8 -3.2,1.8 '
                  '.7,-3.6 -2.7,-2.5 3.6,-.5Z" fill="#ffe14a"/>')

    hb = {
        "short": f'<ellipse cy="1" rx="17.5" ry="18" fill="{hair}"/>',
        "long": (f'<path d="M-17.5,0 Q-18,-20 0,-20 Q18,-20 17.5,0 L21,40 Q0,46 -21,40Z" fill="{hair}"/>'),
        "bob": (f'<path d="M-17.5,0 Q-18,-20 0,-20 Q18,-20 17.5,0 L17.5,17 L-17.5,17Z" fill="{hair}"/>'),
    }[hs]
    body = (f'<path d="M-13,16 L13,16 L21,64 L-21,64Z" fill="{dress}"/>'
            '<path d="M-6,16 L0,24 L6,16Z" fill="#fff" opacity=".9"/>'
            f'<rect x="-8.5" y="63" width="5" height="8" rx="2" fill="{SKIN}"/>'
            f'<rect x="3.5" y="63" width="5" height="8" rx="2" fill="{SKIN}"/>'
            f'<ellipse cx="-6" cy="73" rx="5.5" ry="3" fill="{DARK}"/>'
            f'<ellipse cx="6" cy="73" rx="5.5" ry="3" fill="{DARK}"/>')
    face = (f'<circle cy="3" r="14.5" fill="{SKIN}"/>'
            f'<ellipse cx="-9" cy="8" rx="3.2" ry="1.7" fill="#ff7a9a" opacity="{bl}"/>'
            f'<ellipse cx="9" cy="8" rx="3.2" ry="1.7" fill="#ff7a9a" opacity="{bl}"/>')
    bangs = (f'<path d="M-15,1 Q-15,-17 0,-17 Q15,-17 15,1 Q10,-8 5,-6 Q0,-12 -5,-6 Q-10,-8 -15,1Z" '
             f'fill="{hair}"/>')
    arms = (f'<path d="M-12,19 L-19,40 M12,19 L19,40" stroke="{SKIN}" stroke-width="4.5" '
            'stroke-linecap="round" fill="none"/>')
    sign = (f'<g>{at("rotate", "-3 0 40;3 0 40;-3 0 40", 2.6, f"{i*.2:.1f}s")}'
            f'<rect x="-19" y="23" width="38" height="36" rx="6" fill="#fff7fb" stroke="{acc}" stroke-width="2.5"/>'
            f'<rect x="-15" y="27" width="30" height="28" rx="4" fill="none" stroke="{acc}" '
            'stroke-width=".8" stroke-dasharray="2 2" opacity=".6"/>'
            f'{board}<circle cx="-19" cy="40" r="3" fill="{SKIN}"/><circle cx="19" cy="40" r="3" fill="{SKIN}"/></g>')
    inner = back + hb + body + face + eyes(es, iris) + MOUTH[ms] + bangs + front + arms + sign
    return (f'<g transform="translate({cx},{CY})">'
            '<ellipse cy="76" rx="20" ry="4" fill="#000" opacity=".25"/>'
            f'<g>{at("translate", "0 0;0 -3;0 0", 1.4, f"{i*.17:.2f}s")}{inner}</g></g>')

TXT = (f'x="0" y="50" text-anchor="middle" font-size="26" font-weight="800" '
       f'fill="{INK}" font-family="Segoe UI,Arial,sans-serif"')

def static_digit(v):
    return f'<text {TXT}>{v}</text>'

def cyc_digit(seq, step, pos):
    N = len(seq); dur = N * step
    kt = ";".join(f"{k/N:.5f}" for k in range(N))
    out = ""
    for dg in sorted(set(seq)):
        vals = ";".join("1" if q == dg else "0" for q in seq)
        out += (f'<text {TXT} opacity="0"><animate attributeName="opacity" calcMode="discrete" '
                f'values="{vals}" keyTimes="{kt}" dur="{dur}s" begin="-{pos:.3f}s" '
                f'repeatCount="indefinite"/>{dg}</text>')
    return out

PAL = [
    ("neko",  "#ffb6d5", "#ff8fc0", "#ff5ca8"),
    ("elf",   "#f4f0c8", "#6bcf9a", "#2fb37a"),
    ("hime",  "#ffd86b", "#ff9ecb", "#e6a800"),
    ("tsun",  "#ff7a45", "#c93c5a", "#ff3d3d"),
    ("dere",  "#ff9fc8", "#ffb3d9", "#ff4f93"),
    ("yan",   "#2b1633", "#7a1235", "#ff1f5a"),
    ("kuu",   "#9fd8ff", "#5b8def", "#69c9ff"),
    ("genki", "#ffb347", "#ffd54a", "#ff8a00"),
    ("neko",  "#bfa6ff", "#8a7bff", "#6b5bff"),
    ("elf",   "#cfeaff", "#7bc0ff", "#4aa8ff"),
    ("hime",  "#ffb6d5", "#c79bff", "#a066ff"),
    ("yan",   "#4a2a6a", "#a02050", "#ff3d7f"),
]
G = [
    ("YEARS", f"{y:02d}", None),
    ("MONTHS", f"{mo:02d}", None),
    ("DAYS", f"{dd:02d}", None),
    ("HOURS", None, (24, 3600, hh * 3600 + mi * 60 + ss + frac)),
    ("MIN", None, (60, 60, mi * 60 + ss + frac)),
    ("SEC", None, (60, 1, ss + frac)),
]

girls, labels = "", ""
x, i = PADX + CW / 2, 0
for label, digs, cyc in G:
    x0 = x
    for k in range(2):
        if cyc:
            N, step, pos = cyc
            seq = [q // 10 for q in range(N)] if k == 0 else [q % 10 for q in range(N)]
            board = cyc_digit(seq, step, pos)
        else:
            board = static_digit(digs[k])
        girls += girl(*PAL[i], i, f"{x:.1f}", board)
        x += CW; i += 1
    mid = (x0 + x - CW) / 2
    labels += (f'<text x="{mid:.1f}" y="{CY + 100}" text-anchor="middle" font-family="monospace" '
               f'font-weight="700" font-size="13" letter-spacing="3" fill="url(#g)">{label}</text>')
    if label == "SEC":
        labels += (f'<circle cx="{mid + 38:.1f}" cy="{CY + 96}" r="3" fill="#ff3d7f">'
                   '<animate attributeName="opacity" values="1;.1;1" dur="1s" repeatCount="indefinite"/></circle>')
    x += GAP

random.seed(7)
stars = "".join(
    f'<circle cx="{random.randint(10, W - 10)}" cy="{random.randint(8, 215)}" r="{random.choice([1, 1.4, 1.9])}" fill="#ffc2dc">'
    f'<animate attributeName="opacity" values="0;1;0" dur="{random.uniform(1.6, 3.4):.1f}s" '
    f'begin="{random.uniform(0, 2):.1f}s" repeatCount="indefinite"/></circle>' for _ in range(22))

H = CY + 122
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#ff5ca8"/><stop offset="1" stop-color="#8a7bff"/></linearGradient></defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="#120d1a" stroke="url(#g)" stroke-width="2"/>
{stars}
<text x="{W/2}" y="34" text-anchor="middle" font-family="Segoe UI,sans-serif" font-weight="800" font-size="20" fill="url(#g)">✦ VCX · age on GitHub ✦</text>
<text x="{W/2}" y="54" text-anchor="middle" font-family="monospace" font-size="12" fill="#ffd6e8">since {born:%b %d, %Y}</text>
<line x1="20" y1="{CY+76}" x2="{W-20}" y2="{CY+76}" stroke="#ff8fc0" stroke-opacity=".3" stroke-dasharray="4 6"/>
{girls}{labels}
</svg>"""

os.makedirs("dist", exist_ok=True)
open("dist/age.svg", "w").write(svg)