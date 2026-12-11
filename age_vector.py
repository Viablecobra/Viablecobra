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

DARK, INK = "#1b1224", "#3a2a4a"
S, CW, GAP, PADX = 1.6, 118, 28, 48
W = 6 * CW + 2 * GAP + 2 * PADX
CYS = [132, 375]
H = 590
BOT = 93

def mix(h, f):
    h = h.lstrip("#")
    r, g_, b = (int(h[k:k + 2], 16) for k in (0, 2, 4))
    t = 255 if f > 0 else 0
    f = abs(f)
    return "#%02x%02x%02x" % tuple(int(c_ + (t - c_) * f) for c_ in (r, g_, b))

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

def eyes(style, brow, bcol, i):
    eo, bo = "", ""
    for sd in (-1, 1):
        wing = (f'<path d="M{sd*4.4},-2.2 L{sd*6.4},-3.8" stroke="{DARK}" '
                f'stroke-width="1.2" stroke-linecap="round"/>')
        lash = (f'<path d="M-4.7,-1.4 Q0,-6.6 4.7,-1.2" stroke="{DARK}" stroke-width="1.8" '
                f'fill="none" stroke-linecap="round"/>')
        base = ('<ellipse rx="4.3" ry="5.3" fill="#fff"/>'
                f'<ellipse cy=".4" rx="3.5" ry="4.7" fill="url(#ir{i})"/>')
        hl = ('<ellipse cx="-1.2" cy="-1.9" rx="1.3" ry="1.5" fill="#fff"/>'
              '<circle cx="1.5" cy="2.3" r=".7" fill="#fff" opacity=".9"/>')
        if style == "round":
            e = (f'<g>{BLINK}{base}<ellipse cy=".6" rx="1.7" ry="2.7" fill="{DARK}"/>'
                 f'{hl}{lash}{wing}</g>')
        elif style == "flat":
            e = (f'<g>{BLINK}{base}<ellipse cy=".6" rx="1.7" ry="2.5" fill="{DARK}"/>{hl}'
                 '<path d="M-4.6,-6 H4.6 V-.6 Q0,-2.4 -4.6,-.6Z" fill="#ffe3d2"/>'
                 f'<path d="M-4.7,-.6 Q0,-2.4 4.7,-.6" stroke="{DARK}" stroke-width="1.6" '
                 f'fill="none" stroke-linecap="round"/>{wing}</g>')
        elif style == "happy":
            e = (f'<path d="M-4.4,2.4 Q0,-4 4.4,2.4" stroke="{DARK}" stroke-width="2" '
                 'fill="none" stroke-linecap="round"/>')
        elif style == "heart":
            e = f'<g>{BLINK}{base}{heart(0, .6, .62, "#ff2f6f", True)}{hl}{lash}{wing}</g>'
        else:
            e = f'<g>{BLINK}{base}{heart(0, .6, .55, "#ff1f5a", True)}{lash}{wing}</g>'
        eo += f'<g transform="translate({sd*6.3},5)">{e}</g>'
        if brow == "angry":
            bp = f"M{sd*4},-9.6 L{-sd*3.6},-6.2"
        else:
            bp = f"M{sd*4},-8 Q0,-10.4 {-sd*3.6},-8.4"
        bo += (f'<g transform="translate({sd*6.3},5)"><path d="{bp}" stroke="{bcol}" '
               'stroke-width="1.2" fill="none" stroke-linecap="round" opacity=".85"/></g>')
    return eo, bo

CFG = {
    "neko":  ("short", "round", "cat",   "#5cc8ff", .55, "n"),
    "elf":   ("long",  "round", "smile", "#3fd08a", .45, "n"),
    "hime":  ("short", "round", "smile", "#b78bff", .55, "n"),
    "tsun":  ("short", "round", "pout",  "#ff5a5a", .9,  "angry"),
    "dere":  ("short", "heart", "open",  "#ff4f93", .9,  "n"),
    "yan":   ("long",  "yan",   "yan",   "#c0003a", .35, "n"),
    "kuu":   ("bob",   "flat",  "flat",  "#69c9ff", .2,  "n"),
    "genki": ("short", "happy", "open",  "#ffb347", .65, "n"),
}
MOUTH = {
    "cat":   '<path d="M-3.2,9 Q-1.6,11.2 0,9 Q1.6,11.2 3.2,9" stroke="#b5404f" stroke-width="1" fill="none" stroke-linecap="round"/>',
    "smile": '<path d="M-3,8.5 Q0,12 3,8.5" stroke="#b5404f" stroke-width="1.1" fill="none" stroke-linecap="round"/>',
    "open":  '<path d="M-3,8 Q0,13.5 3,8Z" fill="#d6405a"/><path d="M-1.4,10.6 Q0,9.8 1.4,10.6 Q0,12.4 -1.4,10.6Z" fill="#ff8aa0"/>',
    "pout":  '<path d="M-2.5,10.5 Q0,8 2.5,10.5" stroke="#b5404f" stroke-width="1.1" fill="none" stroke-linecap="round"/>',
    "flat":  '<path d="M-2,9.5 H2" stroke="#b5404f" stroke-width="1.1" stroke-linecap="round"/>',
    "yan":   '<path d="M-4.5,8 Q0,14 4.5,8" stroke="#8a0f2e" stroke-width="1.3" fill="none" stroke-linecap="round"/>',
}
FACE = ("M-14.5,0 C-14.5,-10 -8,-15 0,-15 C8,-15 14.5,-10 14.5,0 "
        "C14.5,9 8,17 3,19 Q0,20 -3,19 C-8,17 -14.5,9 -14.5,0Z")
BANGS = ("M-15.5,3 Q-17,-18 0,-18 Q17,-18 15.5,3 Q14.5,-2 11.5,2 Q10.5,-3 8.5,-6 "
         "Q7.5,0 5.5,3 Q3.5,-3 2,-8 Q1.5,-2 -1,1.5 Q-3,-3 -4.5,-8 Q-6,-1 -7,3 "
         "Q-9,-3 -10.5,-7 Q-11.5,-2 -12.5,1 Q-14,2 -15.5,3Z")

def girl(kind, hair, dress, acc, i, cx, cy, board):
    hs, es, ms, iris, bl, brow = CFG[kind]
    HF = f"url(#hr{i})"
    back, mid, front = "", "", ""
    for sd in (-1, 1):
        d0 = f"{(i * 0.23 + (0.4 if sd > 0 else 0)) % 3:.2f}s"
        if kind == "neko":
            v = f"0 {sd*8} -14;{-7*sd} {sd*8} -14;0 {sd*8} -14;0 {sd*8} -14"
            back += (f'<g>{at("rotate", v, 3.5, d0, "0;.07;.14;1")}'
                     f'<path d="M{sd*14},-8 L{sd*12.5},-31 L{sd*2},-16Z" fill="{HF}"/>'
                     f'<path d="M{sd*11.5},-12 L{sd*11},-24 L{sd*5},-16Z" fill="#ff9fb8"/></g>')
        elif kind == "elf":
            v = f"0 {sd*14} 4;{-6*sd} {sd*14} 4;0 {sd*14} 4"
            mid += (f'<g>{at("rotate", v, 2.8, d0)}'
                    f'<path d="M{sd*13},-1 L{sd*31},-9 L{sd*14},10Z" fill="url(#sk)"/>'
                    f'<path d="M{sd*15},1 L{sd*25},-4 L{sd*15.5},6Z" fill="#ffb8b8" opacity=".6"/></g>')
        elif kind == "hime":
            v = f"-4 {sd*14} 0;4 {sd*14} 0;-4 {sd*14} 0"
            back += (f'<g>{at("rotate", v, 2.2, d0)}'
                     f'<circle cx="{sd*19}" cy="10" r="6.5" fill="{HF}"/>'
                     f'<circle cx="{sd*21}" cy="21" r="5.5" fill="{HF}"/>'
                     f'<circle cx="{sd*20}" cy="31" r="4.5" fill="{HF}"/></g>')
        elif kind == "tsun":
            v = f"-6 {sd*14} -6;6 {sd*14} -6;-6 {sd*14} -6"
            back += (f'<g>{at("rotate", v, 1.8, d0)}'
                     f'<path d="M{sd*14},-8 Q{sd*30},4 {sd*22},38 Q{sd*14},14 {sd*12},0Z" fill="{HF}"/></g>')
            front += (f'<path d="M{sd*15},-8 L{sd*21},-12 L{sd*21},-4Z '
                      f'M{sd*15},-8 L{sd*9},-12 L{sd*9},-4Z" fill="#ff3d3d"/>')
    if kind == "neko":
        back += (f'<g>{at("rotate", "-12 13 66;16 13 66;-12 13 66", 1.5)}'
                 f'<path d="M13,66 Q42,70 33,38" stroke="{HF}" stroke-width="6" '
                 'fill="none" stroke-linecap="round"/></g>')
        front += ('<circle cx="0" cy="22" r="2.4" fill="#ffd54a" stroke="#c9a000" stroke-width=".6"/>'
                  '<path d="M-11,11 L-16,10 M-11,13 L-16,14 M11,11 L16,10 M11,13 L16,14" '
                  'stroke="#d99" stroke-width=".7"/>')
    elif kind == "elf":
        front += ('<path d="M8,-16 Q14,-24 21,-17 Q14,-12 8,-16Z" fill="#5fd38d"/>'
                  '<path d="M9,-16 L19,-17.5" stroke="#2fb37a" stroke-width=".7"/>')
    elif kind == "hime":
        front += ('<path d="M-9,-17 L-7,-26 L-3.5,-19 L0,-28 L3.5,-19 L7,-26 L9,-17Z" '
                  'fill="#ffd54a" stroke="#c9a000" stroke-width=".6"/>'
                  '<circle cx="0" cy="-22" r="1.5" fill="#ff4f93"/>')
    elif kind == "tsun":
        front += ('<g transform="translate(19,-13)"><g stroke="#ff3030" stroke-width="1.4" '
                  f'fill="none" stroke-linecap="round">{at("scale", "1;1.35;1", .7)}'
                  '<path d="M-4,-3 Q-1,-3 -1,-6 M4,-3 Q1,-3 1,-6 M-4,3 Q-1,3 -1,6 M4,3 Q1,3 1,6"/></g></g>')
    elif kind == "dere":
        for hx, dl in ((-22, 0), (23, .8), (0, 1.5)):
            front += (f'<g transform="translate({hx},-18)"><g>{at("translate", "0 0;0 -18", 2.4, f"{dl}s")}'
                      f'<path d="{HP}" transform="scale(.5)" fill="#ff4f93">'
                      f'<animate attributeName="opacity" values="1;0" dur="2.4s" begin="{dl}s" repeatCount="indefinite"/>'
                      '</path></g></g>')
        front += ('<path d="M-12,-15 L-21,-20 L-21,-10Z M-12,-15 L-3,-20 L-3,-10Z" fill="#ff4f93"/>'
                  '<circle cx="-12" cy="-15" r="2.3" fill="#ff8fc0"/>')
    elif kind == "yan":
        back += ('<circle cy="1" r="26" fill="none" stroke="#c0003a" stroke-width="2">'
                 '<animate attributeName="opacity" values=".1;.7;.1" dur="1.4s" repeatCount="indefinite"/></circle>')
        front += heart(11, -14, .42, "#ff1f5a", True)
    elif kind == "kuu":
        front += ('<path d="M-10,17 Q0,21 10,17 L11,24 Q0,28 -11,24Z" fill="#69c9ff"/>'
                  '<path d="M10,-14 H16 M13,-17 V-11 M11,-16 L15,-12 M15,-16 L11,-12" '
                  'stroke="#e6f6ff" stroke-width="1" stroke-linecap="round"/>')
    elif kind == "genki":
        back += (f'<g>{at("rotate", "-8 11 -14;10 11 -14;-8 11 -14", 1.1)}'
                 f'<path d="M10,-15 Q32,-10 25,18 Q23,3 12,-6Z" fill="{HF}"/></g>')
        front += ('<path d="M-11,-17 l1.6,3.4 3.6,.5 -2.7,2.5 .7,3.6 -3.2,-1.8 -3.2,1.8 '
                  '.7,-3.6 -2.7,-2.5 3.6,-.5Z" fill="#ffe14a"/>')

    defs = (f'<defs><linearGradient id="ir{i}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{mix(iris, -.5)}"/><stop offset="1" stop-color="{mix(iris, .4)}"/></linearGradient>'
            f'<linearGradient id="hr{i}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{mix(hair, .28)}"/><stop offset=".5" stop-color="{hair}"/>'
            f'<stop offset="1" stop-color="{mix(hair, -.3)}"/></linearGradient></defs>')
    hb = {
        "short": f'<ellipse cy="0" rx="18" ry="19" fill="{HF}"/>',
        "long": (f'<path d="M-18,0 Q-19,-21 0,-21 Q19,-21 18,0 L22,44 Q0,52 -22,44Z" fill="{HF}"/>'
                 f'<path d="M-12,-10 Q-17,15 -17,40 M12,-10 Q17,15 17,40" stroke="{mix(hair, .4)}" '
                 'stroke-width="1" fill="none" opacity=".35"/>'),
        "bob": f'<path d="M-18,0 Q-19,-21 0,-21 Q19,-21 18,0 L18,18 L-18,18Z" fill="{HF}"/>',
    }[hs]
    sl = ""
    for sd in (-1, 1):
        sl += (f'<path d="M{sd*14.8},-6 Q{sd*18.5},8 {sd*14},22 Q{sd*12.4},11 {sd*11.8},1Z" fill="{HF}"/>')
    dd_ = mix(dress, -.2)
    body = ('<path d="M-3.6,16 H3.6 V23 H-3.6Z" fill="#f2c5ad"/>'
            f'<path d="M-11,22 Q0,18.5 11,22 L14,42 L-14,42Z" fill="{dress}"/>'
            f'<path d="M-12,40 L12,40 L25,71 Q0,77 -25,71Z" fill="{dress}"/>'
            f'<path d="M-25,71 Q0,77 25,71" stroke="{acc}" stroke-width="1.6" fill="none"/>'
            f'<path d="M-6,41 L-10,74 M0,41 V75 M6,41 L10,74" stroke="{dd_}" stroke-width=".8" opacity=".6"/>'
            '<path d="M-11,22 Q0,19 11,22 L9,28 L0,34 L-9,28Z" fill="#fff"/>'
            f'<path d="M-9,28 L0,34 L9,28" stroke="{acc}" stroke-width="1.2" fill="none"/>'
            f'<path d="M0,26 L-7,22 L-7,30Z M0,26 L7,22 L7,30Z" fill="{acc}"/>'
            f'<circle cx="0" cy="26" r="2" fill="{mix(acc, .35)}"/>')
    legs = ""
    for lx in (-9, 2.6):
        legs += (f'<rect x="{lx}" y="72" width="6.4" height="5" fill="#f7d3bf"/>'
                 f'<rect x="{lx}" y="77" width="6.4" height="11" rx="1" fill="#2b2233"/>'
                 f'<rect x="{lx}" y="77" width="6.4" height="1.8" fill="{acc}"/>'
                 f'<ellipse cx="{lx+3.2}" cy="89.8" rx="6.2" ry="3.2" fill="{INK}"/>'
                 f'<ellipse cx="{lx+2}" cy="88.8" rx="2.2" ry=".9" fill="#fff" opacity=".35"/>')
    face = (f'<path d="{FACE}" fill="url(#sk)"/>'
            f'<ellipse cx="-8.5" cy="10.5" rx="4" ry="2.2" fill="url(#bl)" opacity="{bl}"/>'
            f'<ellipse cx="8.5" cy="10.5" rx="4" ry="2.2" fill="url(#bl)" opacity="{bl}"/>'
            '<path d="M-.5,10.8 Q0,11.5 .7,10.8" stroke="#e3a08f" stroke-width=".7" fill="none" stroke-linecap="round"/>')
    eo, bo = eyes(es, brow, mix(hair, -.45), i)
    mouth = f'<g transform="translate(0,3)">{MOUTH[ms]}</g>'
    bangs = (f'<path d="{BANGS}" transform="translate(0,2)" fill="#000" opacity=".13"/>'
             f'<path d="{BANGS}" fill="{HF}"/>')
    shine = ('<path d="M-10,-13 Q0,-19 10,-13" stroke="#fff" stroke-width="2.2" fill="none" '
             'stroke-linecap="round" opacity=".35"/>')
    arms = (f'<circle cx="-12" cy="24" r="4.2" fill="{dress}"/><circle cx="12" cy="24" r="4.2" fill="{dress}"/>'
            '<path d="M-12,25 L-19,45 M12,25 L19,45" stroke="#ffe0cc" stroke-width="4.2" '
            'stroke-linecap="round" fill="none"/>')
    sign = (f'<g>{at("rotate", "-3 0 45;3 0 45;-3 0 45", 2.6, f"{i*.2:.1f}s")}'
            f'<rect x="-19" y="28" width="38" height="34" rx="6" fill="#fff7fb" stroke="{acc}" stroke-width="2.5"/>'
            f'<rect x="-15" y="32" width="30" height="26" rx="4" fill="none" stroke="{acc}" '
            'stroke-width=".8" stroke-dasharray="2 2" opacity=".6"/>'
            f'{board}<circle cx="-19" cy="45" r="3.2" fill="#ffe0cc"/><circle cx="19" cy="45" r="3.2" fill="#ffe0cc"/></g>')
    inner = (defs + back + hb + legs + body + face + mid + eo + mouth + bangs + sl + shine
             + bo + front + arms + sign)
    return (f'<g transform="translate({cx},{cy}) scale({S})">'
            f'<ellipse cy="{BOT-1}" rx="24" ry="4.5" fill="#000" opacity=".28"/>'
            f'<g>{at("translate", "0 0;0 -3;0 0", 1.4, f"{i*.17:.2f}s")}{inner}</g></g>')

TXT = (f'x="0" y="54.5" text-anchor="middle" font-size="26" font-weight="800" '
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

girls, labels, floors = "", "", ""
i = 0
for r, row in enumerate([G[:3], G[3:]]):
    cy = CYS[r]
    x = PADX + CW / 2
    fy = cy + BOT * S
    floors += (f'<line x1="26" y1="{fy:.0f}" x2="{W-26}" y2="{fy:.0f}" stroke="#ff8fc0" '
               'stroke-opacity=".3" stroke-dasharray="4 6"/>')
    for label, digs, cyc in row:
        x0 = x
        for k in range(2):
            if cyc:
                N, step, pos = cyc
                seq = [q // 10 for q in range(N)] if k == 0 else [q % 10 for q in range(N)]
                board = cyc_digit(seq, step, pos)
            else:
                board = static_digit(digs[k])
            girls += girl(*PAL[i], i, f"{x:.1f}", cy, board)
            x += CW; i += 1
        mid = (x0 + x - CW) / 2
        ly = fy + 30
        labels += (f'<text x="{mid:.1f}" y="{ly:.0f}" text-anchor="middle" font-family="monospace" '
                   f'font-weight="700" font-size="18" letter-spacing="4" fill="url(#g)">{label}</text>')
        if label == "SEC":
            labels += (f'<circle cx="{mid + 48:.1f}" cy="{ly - 6:.0f}" r="4" fill="#ff3d7f">'
                       '<animate attributeName="opacity" values="1;.1;1" dur="1s" repeatCount="indefinite"/></circle>')
        x += GAP

random.seed(7)
stars = "".join(
    f'<circle cx="{random.randint(10, W - 10)}" cy="{random.randint(8, H - 10)}" r="{random.choice([1, 1.4, 1.9])}" fill="#ffc2dc">'
    f'<animate attributeName="opacity" values="0;1;0" dur="{random.uniform(1.6, 3.4):.1f}s" '
    f'begin="{random.uniform(0, 2):.1f}s" repeatCount="indefinite"/></circle>' for _ in range(34))

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff5ca8"/><stop offset="1" stop-color="#8a7bff"/></linearGradient>
<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2e8"/><stop offset="1" stop-color="#ffd9c4"/></linearGradient>
<radialGradient id="bl"><stop offset="0" stop-color="#ff6f9a"/><stop offset="1" stop-color="#ff6f9a" stop-opacity="0"/></radialGradient>
</defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="#120d1a" stroke="url(#g)" stroke-width="2"/>
{stars}
<text x="{W/2}" y="40" text-anchor="middle" font-family="Segoe UI,sans-serif" font-weight="800" font-size="28" fill="url(#g)">✦ VCX · age on GitHub ✦</text>
<text x="{W/2}" y="64" text-anchor="middle" font-family="monospace" font-size="14" fill="#ffd6e8">since {born:%b %d, %Y}</text>
{floors}{girls}{labels}
</svg>"""

os.makedirs("dist", exist_ok=True)
open("dist/age.svg", "w").write(svg)