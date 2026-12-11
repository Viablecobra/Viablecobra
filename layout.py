"""Folds README.md into tap-to-open sections and adds an ARM64 crackme. Run once: python3 layout.py"""
import re
from pathlib import Path

SECTIONS = [  # (title, images that move inside it, in order)
    ("Projects and mods", ["showcase.svg", "p_projects.svg", "h_pinned.svg", "pins.svg"]),
    ("Skills and stack", ["skills.svg", "h_stack.svg", "stack.svg"]),
    ("Stats and activity", ["commits.svg", "h_stats.svg", "stats.svg", "h_visitors.svg", "komarev.com", "terminal.svg"]),
]

CRACKME = """<details>
<summary><b>Crackme: can you make it return 1?</b></summary>
<br>

```asm
// uint32_t check(uint32_t w0)
check:
    eor   w1, w0, #0x55555555
    ror   w1, w1, #8
    add   w1, w1, #0x337
    mov   w2, #0xBEEF
    movk  w2, #0xDEAD, lsl #16
    cmp   w1, w2
    cset  w0, eq
    ret
```

Found the input? [Tell me in an issue](https://github.com/Viablecobra/Viablecobra/issues/new?title=Crackme+solved).

</details>
"""


def main():
    readme = Path("README.md")
    text = readme.read_text()
    if "<details>" in text:
        raise SystemExit("Already folded, nothing changed")
    blocks = re.findall(r'<p align="center">.*?</p>', text, flags=re.S)

    folded = []
    for title, names in SECTIONS:
        inside = []
        for name in names:
            for b in blocks:
                key = name if name == "komarev.com" else "/" + name
                if key in b and b in text:
                    inside.append(b)
                    text = text.replace(b, "", 1)
        if inside:
            folded.append(f"<details>\n<summary><b>{title}</b></summary>\n<br>\n\n"
                          + "\n\n".join(inside) + "\n\n</details>\n")
    folded.append(CRACKME)

    extra = "\n".join(folded) + "\n"
    contact = next((b for b in blocks if "/p_contact.svg" in b), None)
    if contact and contact in text:
        text = text.replace(contact, extra + contact, 1)
    else:
        text += "\n" + extra
    readme.write_text(re.sub(r"\n{3,}", "\n\n", text))
    print("folded", len(folded), "sections")


main()
