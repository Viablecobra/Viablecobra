import os, json, urllib.request
from html import escape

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
        d = langs.setdefault(n["name"], [0, n["color"] or "#ff8fc0"])
        d[0] += e["size"]
top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:5]
tot = sum(v[0] for _, v in top) or 1

rows = [("⭐ Stars", stars), ("🔥 Commits", cc["totalCommitContributions"]),
        ("🔀 PRs", cc["totalPullRequestContributions"]),
        ("🐞 Issues", cc["totalIssueContributions"]),
        ("📦 Repos", u["repositories"]["totalCount"]),
        ("👥 Followers", u["followers"]["totalCount"])]

left = "".join(
    f'<text x="25" y="{62 + i*24}" class="k">{k}</text>'
    f'<text x="185" y="{62 + i*24}" class="v" text-anchor="end">{v}</text>'
    for i, (k, v) in enumerate(rows))

right = ""
for i, (name, (size, col)) in enumerate(top):
    pct = size / tot * 100
    y = 62 + i * 28
    right += (f'<text x="240" y="{y}" class="k">{escape(name)}</text>'
              f'<text x="470" y="{y}" class="v" text-anchor="end">{pct:.0f}%</text>'
              f'<rect x="240" y="{y+6}" width="230" height="6" rx="3" fill="#2a2233"/>'
              f'<rect x="240" y="{y+6}" width="0" height="6" rx="3" fill="{col}">'
              f'<animate attributeName="width" from="0" to="{230*pct/100:.1f}" dur="1.2s" fill="freeze"/></rect>')

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="495" height="215" viewBox="0 0 495 215">
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#ff5ca8"/><stop offset="1" stop-color="#8a7bff"/></linearGradient></defs>
<style>.k{{font:600 13px 'Segoe UI',sans-serif;fill:#ffd6e8}}.v{{font:700 13px 'Segoe UI',sans-serif;fill:#fff}}
.t{{font:700 16px 'Segoe UI',sans-serif;fill:url(#b)}}</style>
<rect x=".5" y=".5" width="494" height="214" rx="12" fill="#1a1423" stroke="url(#b)" stroke-width="2"/>
<text x="25" y="32" class="t">✦ {escape(USER)} · stats</text>
<text x="240" y="32" class="t">✦ top languages</text>
{left}{right}
</svg>"""

os.makedirs("dist", exist_ok=True)
open("dist/stats.svg", "w").write(svg)