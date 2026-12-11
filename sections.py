import os, math, html
from icons import icon

W = 430
CARD, TXT, SKY = "#0a0f1c", "#dbeafe", "#38bdf8"
FONT = "Segoe UI,Arial,sans-serif"
DEFS = ('<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#2563eb"/><stop offset=".55" stop-color="#1d4ed8"/>'
        '<stop offset="1" stop-color="#38bdf8"/></linearGradient></defs>')

def hexpts(cx, cy, r):
    return " ".join(
        f"{cx + r * math.cos(math.radians(-90 + 60 * k)):.1f},{cy + r * math.sin(math.radians(-90 + 60 * k)):.1f}"
        for k in range(6))

def head(title, ic, y=0):
    x_end = 72 + len(title) * 16 + 18
    return (f'<polygon points="{hexpts(34, y + 32, 24)}" fill="{CARD}" stroke="url(#g)" stroke-width="2" stroke-linejoin="round"/>'
            + icon(ic, 22, y + 20, 24, "#38bdf8")
            + f'<text x="72" y="{y + 41}" font-family="{FONT}" font-weight="800" font-size="26" fill="url(#g)">{html.escape(title)}</text>'
            f'<rect x="{x_end}" y="{y + 31}" width="{W - 24 - x_end}" height="2" rx="1" fill="url(#g)" opacity=".5"/>'
            f'<circle r="4" cy="{y + 32}" fill="{SKY}" opacity="0">'
            f'<animate attributeName="cx" values="{x_end};{W - 24}" dur="3s" repeatCount="indefinite"/>'
            '<animate attributeName="opacity" values="0;1;0" dur="3s" repeatCount="indefinite"/></circle>')

def save(name, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" '
           f'viewBox="0 0 {W} {h}">{DEFS}{body}</svg>')
    os.makedirs("dist", exist_ok=True)
    open(f"dist/{name}.svg", "w").write(svg)

def heading(name, title, ic):
    save(name, 64, head(title, ic))

def panel(name, title, ic, rows):
    RH = 56
    h = 84 + len(rows) * RH + 8
    body = (f'<rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="16" fill="{CARD}" '
            'stroke="url(#g)" stroke-width="1.8"/>') + head(title, ic, 6)
    for k, (ri, key, rest) in enumerate(rows):
        y0 = 100 + k * RH
        body += (f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".5s" '
                 f'begin="{k * .15:.2f}s" fill="freeze"/>'
                 + icon(ri, 34, y0 - 19, 22, "#60a5fa")
                 + f'<text x="72" y="{y0}" font-family="{FONT}" font-size="18">'
                 f'<tspan font-weight="800" fill="{SKY}">{html.escape(key)}</tspan>'
                 f'<tspan x="72" dy="22" font-size="16" fill="{TXT}">{html.escape(rest)}</tspan></text></g>')
    save(name, h, body)

panel("p_about", "What I do", "code", [
    ("cube", "Native C++ mods", "for Minecraft Bedrock Edition on Android"),
    ("search", "Reverse engineering", "with my own Rust-based tooling"),
    ("phone", "100% on-device", "Termux only. No PC."),
])
panel("p_projects", "Projects", "layers", [
    ("bolt", "Zaphkiel", "own Rust reverse-engineering framework"),
    ("cube", "VeinMiner / Tree Capitator", "native MCBE mod"),
    ("fly", "SmoothFly", "smooth inventory item fly animation"),
    ("hammer", "StoneHammer", "3x3 hammers, wooden to diamond"),
    ("eye", "WAILA-style mod", "block info on screen"),
    ("wave", "SoundPhysicz", "SoundPhysics-style audio mod"),
])
panel("p_current", "Currently", "target", [
    ("code", "Hooking and patching", "MCBE natively"),
    ("layers", "Porting", "more features to Bedrock"),
    ("sparkle", "Polishing", "this profile"),
])
panel("p_contact", "Contact", "mail", [
    ("chat", "Email", "viablecobra.studio@gmail.com"),
])
heading("h_stack", "Stack", "layers")
heading("h_pinned", "Pinned", "pin")
heading("h_stats", "Stats", "chart")
heading("h_visitors", "Visitors", "eye")
save("footer", 56,
     icon("heart", W / 2 - 10, 2, 20, "#38bdf8")
     + f'<text x="{W / 2}" y="46" text-anchor="middle" font-family="monospace" font-size="13" '
       f'fill="#7a8fb8">built from a phone, drawn by Actions</text>')
print("sections done")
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
