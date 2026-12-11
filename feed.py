"""Latest commits + skill meter.
python3 feed.py            builds dist/commits.svg and dist/skills.svg
python3 feed.py --install  also adds them to README.md and the workflow (run once)
"""
import json, os, sys, urllib.request
from datetime import datetime
from html import escape
from pathlib import Path

USER = os.environ.get("USER_NAME", "Viablecobra")
TOKEN = os.environ.get("GITHUB_TOKEN")
FONT = "Segoe UI,Arial,sans-serif"

# Your own ratings out of 100: change these
SKILLS = [("C++", 80), ("Reverse engineering", 85), ("Rust", 65), ("CMake / Clang", 75), ("Python", 60)]


def card(h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="430" height="{h}" viewBox="0 0 430 {h}">'
            '<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="430" y2="0">'
            '<stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#38bdf8"/></linearGradient></defs>'
            f'<rect x="1" y="1" width="428" height="{h-2}" rx="18" fill="#000000" stroke="url(#g)" stroke-width="2"/>'
            f'<text x="22" y="38" font-family="{FONT}" font-weight="800" font-size="22" fill="url(#g)">{title}</text>'
            f'{body}</svg>')


def fade(i):
    return (f'<animate attributeName="opacity" from="0" to="1" dur=".5s" '
            f'begin="{i * .2:.1f}s" fill="freeze"/>')


def fetch_commits():
    q = """query($u:String!){user(login:$u){repositories(first:10,ownerAffiliations:OWNER,privacy:PUBLIC,
isFork:false,orderBy:{field:PUSHED_AT,direction:DESC}){nodes{name defaultBranchRef{target{... on Commit{
history(first:5){nodes{messageHeadline committedDate author{user{login}}}}}}}}}}}"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": q, "variables": {"u": USER}}).encode(),
        {"Authorization": "bearer " + TOKEN, "User-Agent": "feed-gen"})
    data = json.load(urllib.request.urlopen(req))["data"]["user"]["repositories"]["nodes"]
    found = []
    for r in data:
        if r["name"].lower() == USER.lower() or not r["defaultBranchRef"]:
            continue  # skip the profile repo and empty repos
        for c in r["defaultBranchRef"]["target"]["history"]["nodes"]:
            who = (c["author"] or {}).get("user") or {}
            if who.get("login", "").lower() == USER.lower():
                found.append((c["committedDate"], r["name"], c["messageHeadline"]))
    return sorted(found, reverse=True)[:5]


def cut(s, n):
    return s if len(s) <= n else s[:n - 1] + "…"


def commits():
    items = fetch_commits() if TOKEN else []
    body = '<path d="M30,64 V{}" stroke="#1d4ed8" stroke-width="2"/>'.format(64 + max(len(items) - 1, 0) * 52)
    for i, (date, repo, msg) in enumerate(items):
        y = 64 + i * 52
        day = datetime.fromisoformat(date.replace("Z", "+00:00")).strftime("%b %d")
        body += (f'<g opacity="0">{fade(i)}<circle cx="30" cy="{y}" r="6" fill="#000" stroke="#38bdf8" stroke-width="2.5"/>'
                 f'<text x="48" y="{y+3}" font-family="{FONT}" font-size="17" fill="#eff6ff">{escape(cut(msg, 42))}</text>'
                 f'<text x="48" y="{y+23}" font-family="{FONT}" font-size="14" fill="#7a8fb8">'
                 f'<tspan fill="#60a5fa">{escape(cut(repo, 28))}</tspan>, {day}</text></g>')
    if not items:
        body = f'<text x="22" y="72" font-family="{FONT}" font-size="16" fill="#7a8fb8">No public commits yet</text>'
    return card(70 + max(len(items), 1) * 52, "Latest commits", body)


def skills():
    body = ""
    for i, (name, val) in enumerate(SKILLS):
        y = 70 + i * 46
        body += (f'<text x="22" y="{y}" font-family="{FONT}" font-size="17" fill="#dbeafe">{escape(name)}</text>'
                 f'<text x="408" y="{y}" text-anchor="end" font-family="monospace" font-size="15" fill="#60a5fa">{val}%</text>'
                 f'<rect x="22" y="{y+9}" width="386" height="10" rx="5" fill="#111a2e"/>'
                 f'<rect x="22" y="{y+9}" width="{386 * val / 100:.1f}" height="10" rx="5" fill="url(#g)">'
                 f'<animate attributeName="width" from="0" to="{386 * val / 100:.1f}" dur="1.4s" fill="freeze"/></rect>'
                 f'<circle cy="{y+14}" r="3" fill="#eff6ff"><animate attributeName="cx" values="26;{18 + 386 * val / 100:.1f}" '
                 f'dur="2.4s" begin="{1.4 + i * .3:.1f}s" repeatCount="indefinite"/>'
                 f'<set attributeName="opacity" to="0" begin="0s" end="{1.4 + i * .3:.1f}s"/></circle>')
    return card(50 + len(SKILLS) * 46, "Skill meter", body)


def install():
    readme = Path("README.md")
    text = readme.read_text()
    mark = '<p align="center">\n  <img alt="Stack"'
    base = "https://raw.githubusercontent.com/Viablecobra/Viablecobra/output/"
    block = "".join(f'<p align="center">\n  <img alt="{alt}" src="{base}{f}.svg" />\n</p>\n\n'
                    for alt, f in (("Latest commits", "commits"), ("Skill meter", "skills")))
    if "commits.svg" not in text:
        if mark not in text:
            raise SystemExit("README marker not found, send me README.md")
        readme.write_text(text.replace(mark, block + mark, 1))
    flow = Path(".github/workflows/girl.yml")
    text = flow.read_text()
    if "feed.py" not in text:
        flow.write_text(text.replace("python3 widgets.py", "python3 widgets.py\n          python3 feed.py", 1))
    print("installed")


if "--install" in sys.argv:
    install()
Path("dist").mkdir(exist_ok=True)
Path("dist/commits.svg").write_text(commits())
Path("dist/skills.svg").write_text(skills())
print("feed done")
