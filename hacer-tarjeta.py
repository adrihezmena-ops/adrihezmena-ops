from html import escape
from pathlib import Path

USUARIO = "adrihezmena-ops"

DATOS = [
    ("Role", "web developer"),
    ("Focus", "web applications & cybersecurity"),
    ("Stack.Frontend", "html, css, javascript"),
    ("Stack.Backend", "node.js, express"),
    ("Stack.Scripting", "python"),
    ("Stack.Database", "postgresql, mysql"),
    ("Environment", "windows, git, github, vscode"),
    ("Interests", "cybersecurity, ui design, automation"),
    ("Location", "Mexico"),
    ("Contact.GitHub", f"github.com/{USUARIO}"),
    ("Name", "Sr_Mena"),
]

FRASES = ["Web Developer", "Cybersecurity Enthusiast", "Building with code"]

FIGURA = [
    "      .:####:.      ",
    "    .##########.    ",
    "   ##############   ",
    "   ##############   ",
    "   ##############   ",
    "    ############    ",
    "     ##########     ",
    "       ######       ",
    "   .:##########:.   ",
    " .################. ",
    "######################",
    "######################",
    "######################",
    "######################",
]

VERDE = "#39d353"
VERDE_OSCURO = "#26a641"
TEXTO = "#c9d1d9"
TENUE = "#8b949e"
COLORES = ["#30363d", "#f85149", "#3fb950", "#d29922", "#58a6ff", "#bc8cff", "#39c5cf", "#f0f6fc"]

ANCHO, ALTO = 860, 440
FUENTE = "font-family=\"'JetBrains Mono','Fira Code',Consolas,monospace\""

partes = []
partes.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO}" height="{ALTO}" viewBox="0 0 {ANCHO} {ALTO}">')
partes.append(f'<rect width="{ANCHO}" height="{ALTO}" rx="10" fill="#0d1117"/>')

y = 70
for linea in FIGURA:
    partes.append(f'<text x="40" y="{y}" {FUENTE} font-size="13" fill="{VERDE_OSCURO}" xml:space="preserve">{escape(linea)}</text>')
    y += 17

titulo = f"{USUARIO}@github"
partes.append(f'<text x="330" y="52" {FUENTE} font-size="15" font-weight="700" fill="{VERDE}">{escape(titulo)}</text>')
partes.append(f'<rect x="330" y="60" width="{len(titulo) * 9 + 10}" height="2" fill="{VERDE}"/>')

y = 88
for clave, valor in DATOS:
    partes.append(
        f'<text x="330" y="{y}" {FUENTE} font-size="12.5" xml:space="preserve">'
        f'<tspan fill="{VERDE}" font-weight="700">{escape(clave)}:</tspan>'
        f'<tspan fill="{TEXTO}"> {escape(valor)}</tspan></text>'
    )
    y += 19

y += 8
for i, color in enumerate(COLORES):
    partes.append(f'<rect x="{330 + i * 22}" y="{y}" width="16" height="16" rx="2" fill="{color}"/>')

base = ALTO - 50
partes.append(f'<text x="40" y="{base}" {FUENTE} font-size="12.5" fill="{TENUE}" xml:space="preserve">┌──(<tspan fill="{VERDE}">{escape(titulo)}</tspan>)-[~]</text>')
partes.append(f'<text x="40" y="{base + 20}" {FUENTE} font-size="12.5" fill="{TENUE}" xml:space="preserve">└─$</text>')

tramo = 3.5
total = tramo * len(FRASES)
for i, frase in enumerate(FRASES):
    ancho = len(frase) * 7.6 + 4
    ini = i * tramo / total
    escribe = (i * tramo + 1.2) / total
    borra = ((i + 1) * tramo - 0.4) / total
    fin = (i + 1) * tramo / total
    tiempos = [0, ini, escribe, borra, fin, 1]
    valores = [0, 0, ancho, ancho, 0, 0]
    limpio = []
    for t, v in zip(tiempos, valores):
        t = round(min(max(t, 0), 1), 4)
        if limpio and t <= limpio[-1][0]:
            limpio[-1] = (limpio[-1][0], v)
            continue
        limpio.append((t, v))
    kt = ";".join(str(t) for t, _ in limpio)
    vs = ";".join(str(round(v, 1)) for _, v in limpio)
    partes.append(
        f'<clipPath id="c{i}"><rect x="72" y="{base + 6}" height="20" width="0">'
        f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" keyTimes="{kt}" values="{vs}" calcMode="linear"/>'
        f'</rect></clipPath>'
    )
    partes.append(f'<text x="72" y="{base + 20}" {FUENTE} font-size="12.5" fill="{VERDE}" clip-path="url(#c{i})">{escape(frase)}</text>')

partes.append("</svg>")

salida = Path(__file__).parent / "assets" / "tarjeta.svg"
salida.write_text("\n".join(partes), encoding="utf-8")
print("listo:", salida)
