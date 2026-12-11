"""Styles the crackme text and edits the Currently panel. Run once: python3 style.py"""
import re
from pathlib import Path

CARDS = r'''
# ---------- crackme cards ----------
save("h_crackme", 92,
     f'<rect x="1" y="1" width="{W - 2}" height="90" rx="18" fill="{CARD}" stroke="url(#g)" stroke-width="2"/>'
     f'<polygon points="{hexpts(44, 46, 26)}" fill="#000" stroke="url(#g)" stroke-width="2"/>'
     + icon("target", 31, 33, 26, "#38bdf8")
     + f'<text x="86" y="42" font-family="{FONT}" font-weight="800" font-size="28" fill="url(#g)">Crackme</text>'
     f'<text x="86" y="68" font-family="{FONT}" font-size="17" fill="{TXT}">Can you make it return 1?</text>')
save("b_crackme", 64,
     f'<rect x="45" y="6" width="340" height="52" rx="26" fill="{CARD}" stroke="url(#g)" stroke-width="2">'
     '<animate attributeName="stroke-width" values="2;4;2" dur="2s" repeatCount="indefinite"/></rect>'
     + icon("chat", 70, 20, 24, "#38bdf8")
     + f'<text x="228" y="38" text-anchor="middle" font-family="{FONT}" font-size="17" fill="{TXT}">'
     f'Found the input? <tspan font-weight="800" fill="{SKY}">Tell me</tspan></text>')
'''

BASE = "https://raw.githubusercontent.com/Viablecobra/Viablecobra/output/"
ISSUE = "https://github.com/Viablecobra/Viablecobra/issues/new?title=Crackme+solved"
HEAD = f'<p align="center">\n  <img alt="Crackme: can you make it return 1?" src="{BASE}h_crackme.svg" />\n</p>'
BUTTON = (f'<p align="center">\n  <a href="{ISSUE}"><img alt="Found the input? Tell me in an issue" '
          f'src="{BASE}b_crackme.svg" /></a>\n</p>')


def main():
    readme, sections = Path("README.md"), Path("sections.py")
    page, code = readme.read_text(), sections.read_text()

    page, a = re.subn(r"^### Crackme.*$", lambda m: HEAD, page, flags=re.M)
    page, b = re.subn(r"^Found the input\?.*$", lambda m: BUTTON, page, flags=re.M)
    c = code.count(", girls and all")
    if not (a and b and c):
        raise SystemExit(f"Nothing changed. heading={a} link={b} currently={c}. Send me README.md")

    code = code.replace(", girls and all", "")
    if "h_crackme" not in code:
        code += CARDS
    readme.write_text(page)
    sections.write_text(code)
    print("styled")


main()
