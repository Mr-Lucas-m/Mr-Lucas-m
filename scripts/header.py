"""Gera o banner do topo do README: assets/header-dark.svg e assets/header-light.svg.

Rode: python3 scripts/header.py
"""
from html import escape
from pathlib import Path

NAME = "Lucas Dev"
ROLE = "Desenvolvedor Back-End"
PROMPT = "whoami"
FILENAME = "lucas.py"

# Cada linha do painel de código é uma lista de (texto, tipo do token)
CODE = [
    [("lucas", "var"), (" = {", "punct")],
    [('  "foco"', "key"), (": ", "punct"), ('"Back-End"', "str"), (",", "punct")],
    [('  "stack"', "key"), (": [", "punct"), ('"Python"', "str"), (", ", "punct"),
     ('"TypeScript"', "str"), (", ", "punct"), ('"SQL"', "str"), ("],", "punct")],
    [('  "curso"', "key"), (": ", "punct"), ('"Sistemas de Informação"', "str"), (",", "punct")],
    [('  "local"', "key"), (": ", "punct"), ('"Belém/PA"', "str"), (",", "punct")],
    [("}", "punct")],
]

THEMES = {
    "dark": {
        "bg": "#161b22", "border": "#30363d", "panel": "#0d1117", "muted": "#8b949e",
        "text": "#e6edf3", "grad": ("#3b82f6", "#22d3ee"), "prompt": "#3fb950",
        "var": "#ffa657", "key": "#79c0ff", "str": "#a5d6ff", "punct": "#c9d1d9",
    },
    "light": {
        "bg": "#f6f8fa", "border": "#d0d7de", "panel": "#ffffff", "muted": "#59636e",
        "text": "#1f2328", "grad": ("#1d4ed8", "#0891b2"), "prompt": "#1a7f37",
        "var": "#953800", "key": "#0550ae", "str": "#0a3069", "punct": "#1f2328",
    },
}

W, H = 900, 240
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def build(c):
    # Linha digitada: textLength fixa a largura para o cursor bater com o texto em qualquer fonte
    char_w, role_x, role_y = 12, 40, 172
    n = len(ROLE)
    widths = ";".join(str(i * char_w) for i in range(n + 1))
    cursor_xs = ";".join(str(role_x + i * char_w) for i in range(n + 1))

    code = []
    for i, line in enumerate(CODE):
        spans = "".join(f'<tspan fill="{c[k]}">{escape(t)}</tspan>' for t, k in line)
        code.append(f'<text x="502" y="{88 + i * 21}" xml:space="preserve">{spans}</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME}, {ROLE}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{c['grad'][0]}"/><stop offset="1" stop-color="{c['grad'][1]}"/>
    </linearGradient>
    <clipPath id="type"><rect x="{role_x}" y="{role_y - 22}" width="0" height="32">
      <animate attributeName="width" values="{widths}" calcMode="discrete" dur="1.6s" begin="0.6s" fill="freeze"/>
    </rect></clipPath>
    <clipPath id="card"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14"/></clipPath>
  </defs>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="{c['bg']}" stroke="{c['border']}"/>
  <rect x="1" y="1" width="6" height="{H - 2}" fill="url(#g)" clip-path="url(#card)"/>

  <text x="40" y="66" font-family="{MONO}" font-size="15"><tspan fill="{c['prompt']}">~ $</tspan><tspan fill="{c['muted']}"> {PROMPT}</tspan></text>
  <text x="38" y="128" font-family="{SANS}" font-size="64" font-weight="800" letter-spacing="-1.5" fill="url(#g)">{escape(NAME)}</text>
  <text x="{role_x}" y="{role_y}" font-family="{MONO}" font-size="20" fill="{c['text']}" textLength="{n * char_w}" lengthAdjust="spacingAndGlyphs" clip-path="url(#type)">{escape(ROLE)}</text>
  <rect x="{role_x}" y="{role_y - 17}" width="10" height="22" fill="{c['grad'][1]}">
    <animate attributeName="x" values="{cursor_xs}" calcMode="discrete" dur="1.6s" begin="0.6s" fill="freeze"/>
    <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
  </rect>

  <rect x="482" y="28" width="388" height="186" rx="10" fill="{c['panel']}" stroke="{c['border']}"/>
  <circle cx="502" cy="48" r="5" fill="#ff5f57"/><circle cx="520" cy="48" r="5" fill="#febc2e"/><circle cx="538" cy="48" r="5" fill="#28c840"/>
  <text x="852" y="52" text-anchor="end" font-family="{MONO}" font-size="12" fill="{c['muted']}">{FILENAME}</text>
  <g font-family="{MONO}" font-size="13">
    {chr(10).join('    ' + l for l in code).strip()}
  </g>
</svg>
'''


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for theme, colors in THEMES.items():
        (out / f"header-{theme}.svg").write_text(build(colors), encoding="utf-8")
        print(f"assets/header-{theme}.svg")
