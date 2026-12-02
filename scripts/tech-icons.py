"""Gera assets/tech-dark.svg e assets/tech-light.svg no estilo do skillicons.dev.

Ícones que existem no skillicons são baixados de lá; os que não existem são
desenhados aqui com logos do Simple Icons (CC0). Para mudar a lista, edite ICONS
e rode: python3 scripts/tech-icons.py
"""
import re
import urllib.request
from pathlib import Path

# SQL Server saiu do Simple Icons depois da v12, por isso cada logo fixa sua versão
SIMPLE_ICONS = "https://cdn.jsdelivr.net/npm/simple-icons@{}/icons/{}.svg"
SKILLICONS = "https://skillicons.dev/icons?i={}&theme={}"
BG = {"dark": "#242938", "light": "#F4F2ED"}

# (nome no skillicons) ou (slug no Simple Icons, versão, cor no tema escuro, cor no tema claro)
ICONS = [
    "py", "ts", "js", "html", "css", "mysql", "postgres",
    ("microsoftsqlserver", "12", "#F0524C", "#CC2927"),
    "vscode",
    ("dbeaver", "16.39.0", "#FFFFFF", "#382923"),
    ("claude", "16.39.0", "#D97757", "#D97757"),
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "tech-icons-script"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def skillicon(name, theme):
    svg = get(SKILLICONS.format(name, theme))
    inner = re.search(r'<g transform="translate\(0, 0\)">\s*(<svg.*</svg>)\s*</g>', svg, re.S)
    if not inner:
        raise SystemExit(f"skillicons não tem o ícone '{name}'")
    return inner.group(1)


def custom(slug, version, color, theme):
    path = re.search(r' d="([^"]+)"', get(SIMPLE_ICONS.format(version, slug))).group(1)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" fill="none" viewBox="0 0 256 256">'
        f'<rect width="256" height="256" fill="{BG[theme]}" rx="60"/>'
        f'<g transform="translate(50 50) scale(6.5)"><path fill="{color}" d="{path}"/></g></svg>'
    )


def build(theme):
    parts = []
    for i, icon in enumerate(ICONS):
        if isinstance(icon, str):
            body = skillicon(icon, theme)
        else:
            slug, version, dark, light = icon
            body = custom(slug, version, dark if theme == "dark" else light, theme)
        parts.append(f'<g transform="translate({i * 300}, 0)">{body}</g>')
    width = len(ICONS) * 300 - 44
    return (
        f'<svg width="{width * 48 / 256}" height="48" viewBox="0 0 {width} 256" fill="none" '
        'xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" version="1.1">'
        + "".join(parts) + "</svg>\n"
    )


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for theme in BG:
        (out / f"tech-{theme}.svg").write_text(build(theme), encoding="utf-8")
        print(f"assets/tech-{theme}.svg")
