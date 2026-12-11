import os, json, urllib.request, base64

USER = os.environ.get("USER_NAME", "Viablecobra")
TOKEN = os.environ["GITHUB_TOKEN"]
SPRITE = os.environ.get("SPRITE")  # optional own png path

Q = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionLevel weekday}}}}}}"""
req = urllib.request.Request(
    "https://api.github.com/graphql",
    json.dumps({"query": Q, "variables": {"u": USER}}).encode(),
    {"Authorization": "bearer " + TOKEN, "User-Agent": "girl-gen"},
)
weeks = json.load(urllib.request.urlopen(req))["data"]["user"][
    "contributionsCollection"]["contributionCalendar"]["weeks"]
weeks = weeks[-26:]

COL = {"NONE": "#111a2e", "FIRST_QUARTILE": "#93c5fd", "SECOND_QUARTILE": "#60a5fa",
       "THIRD_QUARTILE": "#2563eb", "FOURTH_QUARTILE": "#1d4ed8"}
P, PAD, TOP, S = 16, 7, 34, 13
STEP = 0.08

cells = []  # (x, y, level) in walk order
for wi, w in enumerate(weeks):
    days = sorted(w["contributionDays"], key=lambda d: d["weekday"])
    if wi % 2:
        days.reverse()
    for d in days:
        cells.append((PAD + wi * P, TOP + d["weekday"] * P, d["contributionLevel"]))

N = len(cells)
dur = N * STEP
W = PAD * 2 + len(weeks) * P
H = TOP + 7 * P + PAD

rects = []
for i, (x, y, lv) in enumerate(cells):
    anim = ""
    if lv != "NONE":
        t = i / (N - 1)
        t2 = min(t + 0.001, 0.995)
        anim = (f'<animate attributeName="opacity" values="1;1;0;0;1" '
                f'keyTimes="0;{t:.4f};{t2:.4f};0.995;1" dur="{dur:.1f}s" repeatCount="indefinite"/>')
    rects.append(f'<rect x="{x}" y="{y}" width="{S}" height="{S}" rx="2" fill="{COL[lv]}">{anim}</rect>')

path = "M" + " L".join(f"{x + S/2:.1f},{y + S/2:.1f}" for x, y, _ in cells)

if SPRITE:
    b64 = base64.b64encode(open(SPRITE, "rb").read()).decode()
    girl = f'<image href="data:image/png;base64,{b64}" x="-16" y="-24" width="32" height="32"/>'
else:
    girl = """
    <circle cx="-13" cy="4" r="5" fill="#60a5fa"/><circle cx="13" cy="4" r="5" fill="#60a5fa"/>
    <ellipse cx="0" cy="-4" rx="12" ry="12" fill="#60a5fa"/>
    <circle cx="0" cy="-3" r="9.5" fill="#ffe4d0"/>
    <path d="M-10,-5 Q-8,-16 0,-16 Q8,-16 10,-5 Q4,-10 0,-8 Q-4,-10 -10,-5Z" fill="#60a5fa"/>
    <ellipse cx="-4" cy="-1" rx="1.8" ry="2.5" fill="#333"/><ellipse cx="4" cy="-1" rx="1.8" ry="2.5" fill="#333"/>
    <circle cx="-3.4" cy="-1.8" r=".7" fill="#fff"/><circle cx="4.6" cy="-1.8" r=".7" fill="#fff"/>
    <ellipse cx="-6.5" cy="2.5" rx="2" ry="1" fill="#ff7a90" opacity=".7"/>
    <ellipse cx="6.5" cy="2.5" rx="2" ry="1" fill="#ff7a90" opacity=".7"/>
    <path d="M-1.5,3 Q0,4.6 1.5,3" stroke="#a33" fill="none" stroke-width=".8"/>
    <path d="M-12,-12 L-6,-14 L-8,-8Z M-4,-14 L2,-12 L-4,-8Z" fill="#1d4ed8"/>
    """

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
{''.join(rects)}
<g>
<animateMotion dur="{dur:.1f}s" repeatCount="indefinite" calcMode="linear" path="{path}"/>
{girl}
</g>
</svg>"""

os.makedirs("dist", exist_ok=True)
open("dist/girl.svg", "w").write(svg)