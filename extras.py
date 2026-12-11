"""Mod showcase + ARM64 hex banner.
python3 extras.py            builds dist/showcase.svg and dist/hex.svg
python3 extras.py --install  also adds them to README.md and the workflow (run once)

Screenshots go in shots/ and are named like:  1 SameItemHL - matching slot highlight.jpg
"""
import base64, re, sys
from html import escape
from pathlib import Path

FONT = "Segoe UI,Arial,sans-serif"


def card(h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="430" height="{h}" viewBox="0 0 430 {h}">'
            '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563eb"/>'
            '<stop offset="1" stop-color="#38bdf8"/></linearGradient></defs>'
            f'<rect x="1" y="1" width="428" height="{h-2}" rx="18" fill="#000000" stroke="url(#g)" stroke-width="2"/>'
            f'{body}</svg>')


def showcase():
    mime = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp"}
    shots = sorted(p for p in Path("shots").glob("*") if p.suffix.lower() in mime)
    body = f'<text x="22" y="36" font-family="{FONT}" font-weight="800" font-size="22" fill="url(#g)">Mod showcase</text>'
    if not shots:
        body += f'<text x="22" y="72" font-family="{FONT}" font-size="16" fill="#7a8fb8">Screenshots coming soon</text>'
        return card(96, body)
    n, f = len(shots), .04
    for i, p in enumerate(shots):
        title, _, sub = re.sub(r"^\d+\s*", "", p.stem).partition(" - ")
        uri = f"data:image/{mime[p.suffix.lower()]};base64," + base64.b64encode(p.read_bytes()).decode()
        anim = ""
        if n > 1:
            a, b = i / n, (i + 1) / n
            if i == 0:
                vals, keys = "1;1;0;0;1", [0, b - f, b, 1 - f, 1]
            else:
                vals, keys = "0;0;1;1;0;0", [0, a - f, a, b - f, b, 1]
            anim = (f'<animate attributeName="opacity" values="{vals}" keyTimes="{";".join(f"{k:.4f}" for k in keys)}" '
                    f'dur="{n * 4}s" repeatCount="indefinite"/>')
        dots = "".join(f'<circle cx="{408 - (n - 1 - d) * 14}" cy="30" r="4" fill="{"#38bdf8" if d == i else "#111a2e"}"/>'
                       for d in range(n))
        body += (f'<g opacity="{1 if i == 0 else 0}">{anim}{dots}'
                 f'<image href="{uri}" x="12" y="52" width="406" height="228" preserveAspectRatio="xMidYMid meet"/>'
                 f'<text x="22" y="308" font-family="{FONT}" font-weight="800" font-size="19" fill="#eff6ff">{escape(title)}</text>'
                 f'<text x="22" y="330" font-family="{FONT}" font-size="15" fill="#7a8fb8">{escape(sub)}</text></g>')
    return card(346, body)


def hexbanner():
    code = [("FD 7B BF A9", "stp x29, x30, [sp, #-16]!"), ("FD 03 00 91", "mov x29, sp"),
            ("20 00 80 52", "mov w0, #1"), ("1F 20 03 D5", "nop"),
            ("FD 7B C1 A8", "ldp x29, x30, [sp], #16"), ("C0 03 5F D6", "ret")]
    stream = " ".join(c for c, _ in code).split()
    v = ["10001", "10001", "10001", "01010", "00100"]
    c = ["0111", "1000", "1000", "1000", "0111"]
    x = ["10001", "01010", "00100", "01010", "10001"]
    mask = ["0" * 16] + [v[r] + "0" + c[r] + "0" + x[r] for r in range(5)] + ["0" * 16]
    body = ""
    for r, row in enumerate(mask):
        for col, bit in enumerate(row):
            byte = stream[(r * 16 + col) % len(stream)]
            at = f'x="{18 + col * 25}" y="{30 + r * 21}" font-family="monospace" font-size="14"'
            if bit == "1":
                body += (f'<text {at} font-weight="800" fill="#38bdf8">{byte}'
                         f'<animate attributeName="fill" values="#38bdf8;#eff6ff;#2563eb;#38bdf8" dur="3s" '
                         f'begin="{col * .12:.2f}s" repeatCount="indefinite"/></text>')
            else:
                body += f'<text {at} fill="#1e3a5f">{byte}</text>'
    n = len(code)
    for i, (raw, asm) in enumerate(code):
        vals = ";".join("1" if k == i else "0" for k in range(n))
        body += (f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" values="{vals}" calcMode="discrete" '
                 f'dur="{n * 1.2:.1f}s" repeatCount="indefinite"/>'
                 f'<text x="22" y="190" font-family="monospace" font-size="14" fill="#60a5fa">{raw}</text>'
                 f'<text x="140" y="190" font-family="monospace" font-size="14" fill="#dbeafe">{asm}</text></g>')
    return card(208, body)


def install():
    readme = Path("README.md")
    text = readme.read_text()
    base = "https://raw.githubusercontent.com/Viablecobra/Viablecobra/output/"
    for name, alt, mark in (("hex", "VCX in ARM64 bytes", '<p align="center">\n  <img src="https://readme-typing-svg'),
                            ("showcase", "Mod showcase", '<p align="center">\n  <img alt="Projects"')):
        if f"{name}.svg" in text:
            continue
        if mark not in text:
            raise SystemExit(f"README marker for {name} not found, send me README.md")
        block = f'<p align="center">\n  <img alt="{alt}" src="{base}{name}.svg" />\n</p>\n\n'
        text = text.replace(mark, block + mark, 1)
    readme.write_text(text)
    flow = Path(".github/workflows/girl.yml")
    text = flow.read_text()
    if "extras.py" not in text:
        flow.write_text(text.replace("python3 feed.py", "python3 feed.py\n          python3 extras.py", 1))
    print("installed")


if "--install" in sys.argv:
    install()
Path("shots").mkdir(exist_ok=True)
Path("dist").mkdir(exist_ok=True)
Path("dist/showcase.svg").write_text(showcase())
Path("dist/hex.svg").write_text(hexbanner())
print("extras done")
