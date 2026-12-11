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
        d = langs.setdefault(n["name"], [0, n["color"] or "#60a5fa"])
        d[0] += e["size"]
top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:5]
tot = sum(v[0] for _, v in top) or 1

rows = [("star", "Stars", stars), ("commit", "Commits", cc["totalCommitContributions"]),
        ("pr", "Pull requests", cc["totalPullRequestContributions"]),
        ("issue", "Issues", cc["totalIssueContributions"]),
        ("repo", "Repos", u["repositories"]["totalCount"]),
        ("users", "Followers", u["followers"]["totalCount"])]

left = "".join(
    icon(ic, 24, 78 + i * 34 - 17, 20, "#38bdf8")
    + f'<text x="56" y="{78 + i * 34}" class="k">{k}</text>'
    f'<text x="406" y="{78 + i * 34}" class="v" text-anchor="end">{v}</text>'
    for i, (ic, k, v) in enumerate(rows))

right = ""
for i, (name, (size, col)) in enumerate(top):
    pct = size / tot * 100
    y = 330 + i * 42
    right += (f'<text x="24" y="{y}" class="k">{escape(name)}</text>'
              f'<text x="406" y="{y}" class="v" text-anchor="end">{pct:.0f}%</text>'
              f'<rect x="24" y="{y + 8}" width="382" height="7" rx="3.5" fill="#111a2e"/>'
              f'<rect x="24" y="{y + 8}" width="0" height="7" rx="3.5" fill="{col}">'
              f'<animate attributeName="width" from="0" to="{382 * pct / 100:.1f}" dur="1.2s" fill="freeze"/></rect>')

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="430" height="540" viewBox="0 0 430 540">
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#2563eb"/><stop offset=".55" stop-color="#1d4ed8"/><stop offset="1" stop-color="#38bdf8"/></linearGradient></defs>
<style>.k{{font:600 18px 'Segoe UI',sans-serif;fill:#dbeafe}}.v{{font:700 18px 'Segoe UI',sans-serif;fill:#fff}}
.t{{font:800 22px 'Segoe UI',sans-serif;fill:url(#b)}}</style>
<rect x="1" y="1" width="428" height="538" rx="16" fill="#0a0f1c" stroke="url(#b)" stroke-width="2"/>
{icon("sparkle", 24, 20, 24, "#38bdf8")}<text x="56" y="40" class="t">{escape(USER)} · stats</text>
{icon("code", 24, 272, 24, "#38bdf8")}<text x="56" y="292" class="t">top languages</text>
{left}{right}
</svg>"""
os.makedirs("dist", exist_ok=True)
open("dist/stats.svg", "w").write(svg)