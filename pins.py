import os, json, textwrap, urllib.request
from html import escape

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

CW, CH, GX, GY = 410, 104, 20, 16
W = CW * 2 + GX
rows = (len(repos) + 1) // 2
H = rows * (CH + GY) - GY + 4
cards = ""
for i, r in enumerate(repos):
    x = (i % 2) * (CW + GX) + 2
    y = (i // 2) * (CH + GY) + 2
    lang = r["primaryLanguage"] or {"name": "", "color": "#ff8fc0"}
    col = lang["color"] or "#ff8fc0"
    lines = textwrap.wrap(r["description"] or "No description yet", 54)[:2]
    desc = "".join(
        f'<text x="22" y="{52 + k * 17}" class="d">{escape(t)}</text>' for k, t in enumerate(lines))
    cards += (
        f'<g transform="translate({x},{y})" opacity="0">'
        f'<animate attributeName="opacity" from="0" to="1" dur=".6s" begin="{i * .15:.2f}s" fill="freeze"/>'
        f'<rect width="{CW - 4}" height="{CH}" rx="12" fill="#1a1423" stroke="url(#b)" stroke-width="1.6"/>'
        f'<rect x="0" y="14" width="4" height="{CH - 28}" rx="2" fill="{col}"/>'
        f'<text x="22" y="30" class="n">{escape(r["name"])}</text>{desc}'
        f'<circle cx="26" cy="{CH - 16}" r="5" fill="{col}"/>'
        f'<text x="38" y="{CH - 12}" class="m">{escape(lang["name"] or "-")}</text>'
        f'<text x="150" y="{CH - 12}" class="m">★ {r["stargazerCount"]}</text>'
        f'<text x="210" y="{CH - 12}" class="m">fork {r["forkCount"]}</text></g>')

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#ff5ca8"/><stop offset="1" stop-color="#8a7bff"/></linearGradient></defs>
<style>.n{{font:700 16px 'Segoe UI',sans-serif;fill:#ffd6e8}}.d{{font:13px 'Segoe UI',sans-serif;fill:#b9a7c9}}
.m{{font:600 12px 'Segoe UI',sans-serif;fill:#ffc2dc}}</style>
{cards}
</svg>"""
os.makedirs("dist", exist_ok=True)
open("dist/pins.svg", "w").write(svg)
print("pins.svg", len(repos), "repos")