"""Animated ARM64 register viewer.
python3 regs.py            builds dist/regs.svg
python3 regs.py --install  also adds it to README.md and the workflow (run once)
"""
import sys
from pathlib import Path

# instruction, register it writes, value after it runs
STEPS = [("mov  w0, #7", 0, 7), ("mov  w1, #5", 1, 5), ("add  w2, w0, w1", 2, 12),
         ("lsl  w3, w2, #2", 3, 48), ("eor  w0, w3, w1", 0, 53), ("ret", None, None)]
SEC = 1.4


def steps_anim(attr, values):
    return (f'<animate attributeName="{attr}" values="{";".join(values)}" calcMode="discrete" '
            f'dur="{len(STEPS) * SEC:.1f}s" repeatCount="indefinite"/>')


def text(x, y, s, fill, size=16, extra="", inner=""):
    return f'<text x="{x}" y="{y}" font-family="monospace" font-size="{size}" fill="{fill}" {extra}>{s}{inner}</text>'


def svg():
    n = len(STEPS)
    body = ('<rect x="1" y="1" width="428" height="318" rx="18" fill="#000" stroke="#2563eb" stroke-width="2"/>'
            + text(22, 36, "Register viewer", "#38bdf8", 20, 'font-weight="800"'))
    # highlight bar moves down one line per step
    body += (f'<rect x="14" y="52" width="402" height="24" rx="6" fill="#1d4ed8" opacity=".45">'
             + steps_anim("y", [str(52 + i * 26) for i in range(n)]) + '</rect>')
    for i, (asm, _, _) in enumerate(STEPS):
        body += text(24, 69 + i * 26, asm, "#dbeafe", 16, 'xml:space="preserve"')

    state = [0, 0, 0, 0]
    history, written = [], []
    for _, reg, val in STEPS:
        if reg is not None:
            state[reg] = val
        history.append(list(state))
        written.append(reg)
    for r in range(4):
        x, y = 22 + (r % 2) * 198, 216 + (r // 2) * 46
        body += (f'<rect x="{x}" y="{y}" width="188" height="38" rx="8" fill="#0a0f1c" stroke="#111a2e" stroke-width="2">'
                 + steps_anim("stroke", ["#38bdf8" if w == r else "#111a2e" for w in written]) + '</rect>'
                 + text(x + 12, y + 25, f"w{r}", "#60a5fa"))
        for i in range(n):
            shown = steps_anim("opacity", ["1" if k == i else "0" for k in range(n)])
            body += text(x + 176, y + 25, f"0x{history[i][r]:08X}", "#eff6ff", 16,
                         f'text-anchor="end" opacity="{1 if i == 0 else 0}"', shown)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="430" height="320" viewBox="0 0 430 320">{body}</svg>'


def install():
    readme = Path("README.md")
    page = readme.read_text()
    mark = '<p align="center">\n  <img alt="Currently"'
    if "regs.svg" not in page:
        if mark not in page:
            raise SystemExit("README marker not found, send me README.md")
        block = ('<p align="center">\n  <img alt="ARM64 register viewer" '
                 'src="https://raw.githubusercontent.com/Viablecobra/Viablecobra/output/regs.svg" />\n</p>\n\n')
        readme.write_text(page.replace(mark, block + mark, 1))
    flow = Path(".github/workflows/girl.yml")
    yml = flow.read_text()
    if "regs.py" not in yml:
        flow.write_text(yml.replace("python3 extras.py", "python3 extras.py\n          python3 regs.py", 1))
    print("installed")


if "--install" in sys.argv:
    install()
Path("dist").mkdir(exist_ok=True)
Path("dist/regs.svg").write_text(svg())
print("regs done")
