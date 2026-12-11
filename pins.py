import os, json, textwrap, urllib.request
from html import escape
from icons import icon

USER = os.environ.get("USER_NAME", "Viablecobra")
TOKEN = os.environ["GITHUB_TOKEN"]
F = "name description stargazerCount forkCount primaryLanguage{name color}"
Q = ("query($u:String!){user(login:$u){"
     "pinnedItems(first:6,types:REPOSITORY){nodes{... on Repository{" + F + "}}}"
     "repositories(first:6,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,"
     "orderBy:{field:STARGAZERS,direction:DESC}){nodes{" + F + "}}}}")
req = urllib.request.Request(
    "https://api.github.com/graphql",
    json.dumps({"query": Q, "variables": {"u": USER}}).encode(),
    {"Authorization": "bearer " + TOKEN, "User-Agent": "pins-gen"})
u = json.load(urllib.request.urlopen(req))["data"]["user"]
repos = [n for n in u["pinnedItems"]["nodes"] if n] or u["repositories"]["nodes"]

CW, CH, GX, GY = 430, 118, 0, 14
W = CW
rows = len(repos)
H = rows * (CH + GY) - GY + 4
cards = ""
for i, r in enumerate(repos):
    x = 2
    y = i * (CH + GY) + 2
    lang = r["primaryLanguage"] or {"name": "", "color": "#60a5fa"}
    col = lang["color"] or "#60a5fa"
    lines = textwrap.wrap(r["description"] or "No description yet", 46)[:2]
    desc = "".join(
        f'<text x="22" y="{58 + k * 21}" class="d">{escape(t)}</text>' for k, t in enumerate(lines))
    cards += (
        f'<g transform="translate({x},{y})" opacity="0">'
        f'<animate attributeName="opacity" from="0" to="1" dur=".6s" begin="{i * .15:.2f}s" fill="freeze"/>'
        f'<rect width="{CW - 4}" height="{CH}" rx="12" fill="#0a0f1c" stroke="url(#b)" stroke-width="1.6"/>'
        f'<rect x="0" y="14" width="4" height="{CH - 28}" rx="2" fill="{col}"/>'
        f'<text x="22" y="30" class="n">{escape(r["name"])}</text>{desc}'
        f'<circle cx="26" cy="{CH - 16}" r="5" fill="{col}"/>'
        f'<text x="38" y="{CH - 12}" class="m">{escape(lang["name"] or "-")}</text>'
        + icon("star", 170, CH - 27, 15, "#60a5fa")
        + f'<text x="190" y="{CH - 12}" class="m">{r["stargazerCount"]}</text>'
        + icon("fork", 250, CH - 27, 15, "#60a5fa")
        + f'<text x="270" y="{CH - 12}" class="m">{r["forkCount"]}</text></g>')

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#3b82f6"/></linearGradient></defs>
<style>.n{{font:700 20px 'Segoe UI',sans-serif;fill:#dbeafe}}.d{{font:16px 'Segoe UI',sans-serif;fill:#7a8fb8}}
.m{{font:600 15px 'Segoe UI',sans-serif;fill:#93c5fd}}</style>
{cards}
</svg>"""
os.makedirs("dist", exist_ok=True)
open("dist/pins.svg", "w").write(svg)
print("pins.svg", len(repos), "repos")