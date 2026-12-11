import os, json, urllib.request
from html import escape
from icons import icon

USER = os.environ.get("USER_NAME", "Viablecobra")
TOKEN = os.environ["GITHUB_TOKEN"]
Q = """query($u:String!){user(login:$u){followers{totalCount}
contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions}
repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{stargazerCount
languages(first:5,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}}}"""
req = urllib.request.Request(
    "https://api.github.com/graphql",
    json.dumps({"query": Q, "variables": {"u": USER}}).encode(),
    {"Authorization": "bearer " + TOKEN, "User-Agent": "stats-gen"})
u = json.load(urllib.request.urlopen(req))["data"]["user"]
cc = u["contributionsCollection"]
repos = u["repositories"]["nodes"]

stars = sum(r["stargazerCount"] for r in repos)
langs = {}
for r in repos:
    for e in r["languages"]["edges"]:
        n = e["node"]
        d = langs.setdefault(n["name"], [0, n["color"] or "#7c8cff"])
        d[0] += e["size"]
top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:5]
tot = sum(v[0] for _, v in top) or 1

rows = [("star", "Stars", stars), ("commit", "Commits", cc["totalCommitContributions"]),
        ("pr", "Pull requests", cc["totalPullRequestContributions"]),
        ("issue", "Issues", cc["totalIssueContributions"]),
        ("repo", "Repos", u["repositories"]["totalCount"]),
        ("users", "Followers", u["followers"]["totalCount"])]

left = "".join(
    icon(ic, 40, 78 + i * 30 - 15, 18, "#d946ef")
    + f'<text x="68" y="{78 + i * 30}" class="k">{k}</text>'
    f'<text x="380" y="{78 + i * 30}" class="v" text-anchor="end">{v}</text>'
    for i, (ic, k, v) in enumerate(rows))

right = ""
for i, (name, (size, col)) in enumerate(top):
    pct = size / tot * 100
    y = 78 + i * 36
    right += (f'<text x="480" y="{y}" class="k">{escape(name)}</text>'
              f'<text x="820" y="{y}" class="v" text-anchor="end">{pct:.0f}%</text>'
              f'<rect x="480" y="{y + 8}" width="340" height="7" rx="3.5" fill="#1b1d3a"/>'
              f'<rect x="480" y="{y + 8}" width="0" height="7" rx="3.5" fill="{col}">'
              f'<animate attributeName="width" from="0" to="{340 * pct / 100:.1f}" dur="1.2s" fill="freeze"/></rect>')

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="270" viewBox="0 0 860 270">
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#c026d3"/><stop offset=".55" stop-color="#7c3aed"/><stop offset="1" stop-color="#38bdf8"/></linearGradient></defs>
<style>.k{{font:600 16px 'Segoe UI',sans-serif;fill:#c9d6ff}}.v{{font:700 16px 'Segoe UI',sans-serif;fill:#fff}}
.t{{font:800 20px 'Segoe UI',sans-serif;fill:url(#b)}}</style>
<rect x="1" y="1" width="858" height="268" rx="16" fill="#11122b" stroke="url(#b)" stroke-width="2"/>
{icon("sparkle", 40, 20, 24, "#d946ef")}<text x="72" y="40" class="t">{escape(USER)} · stats</text>
{icon("code", 480, 20, 24, "#d946ef")}<text x="512" y="40" class="t">top languages</text>
{left}{right}
</svg>"""
os.makedirs("dist", exist_ok=True)
open("dist/stats.svg", "w").write(svg)