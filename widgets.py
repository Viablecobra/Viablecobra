"""Music player + terminal widgets.
python3 widgets.py            builds dist/music.svg and dist/terminal.svg
python3 widgets.py --install  also adds them to README.md and the workflow (run once)
"""
import base64, json, sys, textwrap, urllib.request
from html import escape
from pathlib import Path

VIDEO = "HZbsLxL7GeM"
LINK = f"https://music.youtube.com/watch?v={VIDEO}"
FONT = "Segoe UI,Arial,sans-serif"


def get(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        return urllib.request.urlopen(req, timeout=20).read()
    except Exception as e:
        print("skip", url, e)
        return None


def anim(attr, values, dur, begin=0):
    return (f'<animate attributeName="{attr}" values="{values}" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/>')


def card(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563eb"/>'
            '<stop offset="1" stop-color="#38bdf8"/></linearGradient></defs>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="#000000" stroke="url(#g)" stroke-width="2"/>'
            f'{body}</svg>')


def music():
    meta = get("https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=" + VIDEO)
    meta = json.loads(meta) if meta else {}
    title = meta.get("title", "My favourite track")
    artist = meta.get("author_name", "YouTube Music").replace(" - Topic", "")
    img = get(f"https://i.ytimg.com/vi/{VIDEO}/maxresdefault.jpg") or get(f"https://i.ytimg.com/vi/{VIDEO}/mqdefault.jpg")

    cover = '<circle cx="100" cy="105" r="48" fill="url(#g)"/>'
    if img:
        uri = "data:image/jpeg;base64," + base64.b64encode(img).decode()
        cover = ('<clipPath id="c"><circle cx="100" cy="105" r="48"/></clipPath>'
                 f'<image href="{uri}" x="52" y="57" width="96" height="96" '
                 'preserveAspectRatio="xMidYMid slice" clip-path="url(#c)"/>')

    grooves = "".join(f'<circle cx="100" cy="105" r="{r}" fill="none" stroke="#1e3a8a" stroke-width=".8"/>'
                      for r in (54, 60, 66, 72))
    shine = ('<path d="M100,29 A76,76 0 0 1 166,67 L142,81 A48,48 0 0 0 100,57Z" fill="#93c5fd" opacity=".14"/>'
             '<path d="M100,181 A76,76 0 0 1 34,143 L58,129 A48,48 0 0 0 100,153Z" fill="#93c5fd" opacity=".14"/>')
    disc = ('<circle cx="100" cy="105" r="80" fill="none" stroke="url(#g)" stroke-width="3" opacity=".3">'
            + anim("r", "78;84;78", 1.2) + anim("opacity", ".15;.6;.15", 1.2) + '</circle>'
            '<g><animateTransform attributeName="transform" type="rotate" values="0 100 105;360 100 105" '
            'dur="6s" repeatCount="indefinite"/>'
            f'<circle cx="100" cy="105" r="76" fill="#0a0f1c"/>{grooves}{shine}{cover}'
            '<circle cx="100" cy="105" r="6" fill="#000" stroke="#93c5fd" stroke-width="2"/></g>')
    arm = ('<g><animateTransform attributeName="transform" type="rotate" values="0 182 34;4 182 34;0 182 34" '
           'dur="3s" repeatCount="indefinite"/>'
           '<path d="M182,34 L174,78 L152,92" fill="none" stroke="#93c5fd" stroke-width="4" stroke-linecap="round"/>'
           '<circle cx="182" cy="34" r="8" fill="#2563eb"/><circle cx="152" cy="92" r="6" fill="#38bdf8"/></g>')

    lines = textwrap.wrap(title, 19) or ["Untitled"]
    if len(lines) > 2:
        lines = [lines[0], lines[1][:17] + "…"]
    text = f'<text x="204" y="38" font-family="{FONT}" font-size="14" fill="#38bdf8">Now playing</text>'
    text += "".join(f'<text x="204" y="{64 + i*23}" font-family="{FONT}" font-weight="800" font-size="19" '
                    f'fill="#eff6ff">{escape(t)}</text>' for i, t in enumerate(lines))
    text += (f'<text x="204" y="{64 + len(lines)*23}" font-family="{FONT}" font-size="14" '
             f'fill="#7a8fb8">{escape(artist[:26])}</text>')

    bars = ""
    for i in range(22):
        a, b = 6 + (i * 7) % 20, 8 + (i * 11) % 24
        d = .6 + (i % 5) * .13
        bars += (f'<rect x="{204 + i*9.5}" y="{154-a}" width="5" height="{a}" rx="2.5" fill="url(#g)">'
                 + anim("height", f"{a};{b};4;{a}", d) + anim("y", f"{154-a};{154-b};150;{154-a}", d) + '</rect>')
    progress = ('<rect x="204" y="168" width="208" height="5" rx="2.5" fill="#111a2e"/>'
                '<rect x="204" y="168" width="0" height="5" rx="2.5" fill="url(#g)">' + anim("width", "0;208", 30) + '</rect>'
                '<circle cy="170.5" r="6" fill="#eff6ff">' + anim("cx", "204;412", 30) + '</circle>'
                f'<text x="204" y="193" font-family="{FONT}" font-size="12" fill="#7a8fb8">Tap to listen</text>')
    return card(430, 210, disc + arm + text + bars + progress)


def terminal():
    rows = [("$ whoami", "#38bdf8"), ("vcx", "#dbeafe"), ("$ uname -o", "#38bdf8"), ("Android", "#dbeafe"),
            ("$ ls projects/", "#38bdf8"), ("Zaphkiel  VeinMiner  SoundPhysicz", "#dbeafe")]
    body = "".join(f'<circle cx="{22 + i*18}" cy="20" r="5" fill="{c}"/>'
                   for i, c in enumerate(("#1d4ed8", "#3b82f6", "#93c5fd")))
    total = 12
    for i, (line, col) in enumerate(rows):
        y, start, end = 56 + i * 24, (.4 + i * 1.2) / total, (1.4 + i * 1.2) / total
        body += (f'<clipPath id="l{i}"><rect x="20" y="{y-16}" height="22" width="0">'
                 f'<animate attributeName="width" values="0;0;390;390" keyTimes="0;{start:.3f};{end:.3f};1" '
                 f'dur="{total}s" repeatCount="indefinite"/></rect></clipPath>'
                 f'<text x="20" y="{y}" font-family="monospace" font-size="15" fill="{col}" '
                 f'clip-path="url(#l{i})">{escape(line)}</text>')
    body += '<rect x="20" y="190" width="9" height="16" fill="#38bdf8">' + anim("opacity", "1;0;1", 1) + '</rect>'
    return card(430, 220, body)


def install():
    readme = Path("README.md")
    text = readme.read_text()
    mark = '<p align="center">\n  <img alt="What I do"'
    base = "https://raw.githubusercontent.com/Viablecobra/Viablecobra/output/"
    block = (f'<p align="center">\n  <a href="{LINK}"><img alt="Music player" src="{base}music.svg" /></a>\n</p>\n\n'
             f'<p align="center">\n  <img alt="Terminal" src="{base}terminal.svg" />\n</p>\n\n')
    if "music.svg" not in text:
        if mark not in text:
            raise SystemExit("README marker not found, send me README.md")
        readme.write_text(text.replace(mark, block + mark, 1))
    flow = Path(".github/workflows/girl.yml")
    text = flow.read_text()
    if "widgets.py" not in text:
        flow.write_text(text.replace("python3 sections.py", "python3 sections.py\n          python3 widgets.py", 1))
    print("installed")


Path("dist").mkdir(exist_ok=True)
Path("dist/music.svg").write_text(music())
Path("dist/terminal.svg").write_text(terminal())
print("widgets done")
if "--install" in sys.argv:
    install()
    