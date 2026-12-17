#!/usr/bin/env python3
"""Build the WeatherAI materials hub: one root page in US English and Mexican Spanish.

Writes hub/index.html (en-US), hub/es-mx/index.html (es-MX) and hub/icons/*.svg.
Every published page of the two talks is listed under two headlines:
  1. WeatherAI: Will It Rain Tomorrow (the Demo Days talk)
  2. Comfort Index (supplemental)
Each link carries one icon from a fixed set (slides, demo, recording, video, ...).
`python3 tools/build-hub.py --standalone DIR` also writes self-contained copies (fonts and
thumbnails embedded, absolute links) for Google Drive or email.
Edit ITEMS or the strings below, then run: python3 tools/build-hub.py
`node tools/render-hub-icons.js` renders the icons to PNG for Google Docs.
"""
import html
import sys
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "hub")
PAGES = "https://nommsweymx.github.io/weather-ai/"
GH = "https://github.com/nommsweyMX/weather-ai"
BLOB = GH + "/blob/claude/project-thread-2hmehr/"
TREE = GH + "/tree/claude/project-thread-2hmehr/"
RAW = GH + "/raw/claude/project-thread-2hmehr/"

# 24x24 line icons, 2px stroke, one visual family. Drawn in currentColor.
ICONS = {
    "slides": '<rect x="3" y="4" width="18" height="12" rx="1"/><path d="M12 16v4M8 20h8M7 8h6M7 11h10"/>',
    "demo": '<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 8h18"/><path d="M10 11.5v5l4.5-2.5z" fill="currentColor"/>',
    "recording": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="3.5" fill="currentColor"/>',
    "video": '<rect x="3" y="6" width="13" height="12" rx="1"/><path d="M16 10.5l5-3v9l-5-3z"/>',
    "script": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 11h7M9 14h7M9 17h4"/>',
    "guide": '<path d="M4 5c3-1.5 5.5-1.5 8 0v15c-2.5-1.5-5-1.5-8 0zM12 5c2.5-1.5 5-1.5 8 0v15c-3-1.5-5.5-1.5-8 0z"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    "download": '<path d="M12 3v12M7 10l5 5 5-5M4 20h16"/>',
    "kit": '<rect x="3" y="7" width="18" height="13" rx="1"/><path d="M9 7V4h6v3M3 12h18"/>',
    "deploy": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>',
    "page": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c3 3 3 14 0 17M12 3.5c-3 3-3 14 0 17"/>',
    "folder": '<path d="M3 6h6l2 2h10v11H3z"/>',
}

L = {
    "en": {
        "lang": "en-US", "title": "WeatherAI: talks, demos and materials",
        "lead": "Every published page for Brad Michael Scalio's weather AI talk and its Comfort Index supplement, in one place. Pick a talk, then pick by icon.",
        "switch": ("Español (México)", "es-mx/"),
        "all": "Everything in one place",
        "h1": "WeatherAI · Will It Rain Tomorrow?",
        "h1sub": "Predictive and generative AI democratized for better forward-deployed response. Demo Days Pt 6, Dec 11, virtual.",
        "h2": "Comfort Index · supplemental",
        "h2sub": "A thermostat that sets itself from how the weather feels, then hands the same engine to an AI agent as MCP tools on Red Hat AI 3.6.",
        "more": "More from the weather AI work",
        "reuse": "Reuse and shared files",
        "legend": "Icons",
        "access": "access by request",
        "soon": "publishes with the next update",
        "en_note": "",
        "foot": "Static pages on GitHub Pages from the public repository. Demos run offline once loaded.",
        "kinds": {"slides": "Slides", "demo": "Demo", "recording": "Recording", "video": "Video", "script": "Talk track",
                  "guide": "Guide", "code": "Code", "download": "Download", "kit": "Kit", "deploy": "Deploy",
                  "page": "Page", "folder": "Folder"},
    },
    "es": {
        "lang": "es-MX", "title": "WeatherAI: pláticas, demos y materiales",
        "lead": "Todas las páginas publicadas de la plática de IA para el clima de Brad Michael Scalio y su complemento Comfort Index, en un solo lugar. Elige una plática y luego busca por ícono.",
        "switch": ("English (US)", "../"),
        "all": "Todo en un lugar",
        "h1": "WeatherAI · ¿Va a llover mañana?",
        "h1sub": "IA predictiva y generativa al alcance de todos para una mejor respuesta en campo. Demo Days parte 6, 11 de diciembre, virtual.",
        "h2": "Comfort Index · complemento",
        "h2sub": "Un termostato que se ajusta según cómo se siente el clima y luego entrega el mismo motor a un agente de IA como herramientas MCP en Red Hat AI 3.6.",
        "more": "Más del trabajo de IA para el clima",
        "reuse": "Reutilizar y archivos compartidos",
        "legend": "Íconos",
        "access": "acceso bajo solicitud",
        "soon": "se publica en la próxima actualización",
        "en_note": "Los materiales están en inglés.",
        "foot": "Páginas estáticas en GitHub Pages desde el repositorio público. Las demos funcionan sin conexión una vez cargadas.",
        "kinds": {"slides": "Diapositivas", "demo": "Demo", "recording": "Grabación", "video": "Video", "script": "Guion",
                  "guide": "Guía", "code": "Código", "download": "Descarga", "kit": "Kit", "deploy": "Despliegue",
                  "page": "Página", "folder": "Carpeta"},
    },
}

# (section, kind, url, en label, es label, en note, es note, flag) ; flag: "" | "access" | "soon"
ITEMS = [
    ("w", "slides", PAGES + "presentation/right-tool-20/slides.html", "Web slides", "Diapositivas web",
     "Live demos inside slides 9, 18 and 21", "Demos en vivo en las diapositivas 9, 18 y 21", ""),
    ("w", "download", RAW + "presentation/right-tool-20/right-tool-20.pptx", "PowerPoint", "PowerPoint",
     "Notes and embedded animations, 24 MB", "Con notas y animaciones, 24 MB", ""),
    ("w", "slides", "https://docs.google.com/presentation/d/1r2L4ge5FzM_cxMK18Bpki5sxVCJRhDn3aRP4oJRyDOw", "Google Slides", "Google Slides",
     "Picture-slide copy with notes", "Copia en imágenes con notas", "access"),
    ("w", "script", PAGES + "presentation/right-tool-20/talk-track.html", "Talk track", "Guion del presentador",
     "What to say, per slide", "Qué decir en cada diapositiva", ""),
    ("w", "demo", PAGES + "demo/index.html", "Season replay", "Repetición de la temporada",
     "Four models against every 2026 hurricane track", "Cuatro modelos contra cada trayectoria de 2026", ""),
    ("w", "demo", PAGES + "presentation/two-kinds-of-ai/demo.html", "Season simulation", "Simulación de la temporada",
     "Chat assistant, terminal and cluster, scene by scene", "Asistente, terminal y clúster, escena por escena", ""),
    ("w", "demo", PAGES + "presentation/right-tool-20/chat.html", "Ask the season", "Pregúntale a la temporada",
     "Chat assistant with tools over the data", "Asistente con herramientas sobre los datos", ""),
    ("w", "recording", "https://drive.google.com/file/d/1a6DVeyzQg8Is2qSbiOwMeubRRpCIPCDN/view", "Demo Days recording", "Grabación de Demo Days",
     "Pt 6, Dec 11, 22 min", "Parte 6, 11 dic, 22 min", "access"),
    ("w", "video", PAGES + "presentation/voiceover/", "Narrated talk", "Plática narrada",
     "13 min, AI-cloned presenter voice", "13 min, voz del presentador clonada con IA", ""),
    ("w", "video", RAW + "presentation/media/ai-weather-demo-walkthrough.mp4", "Demo walkthrough", "Recorrido de la demo",
     "2 min, silent", "2 min, sin audio", ""),
    ("w", "guide", RAW + "presentation/right-tool-20/how-the-demos-are-built.pdf", "How the demos are built", "Cómo se hicieron las demos",
     "PDF, build steps and what is real", "PDF, pasos y qué es real", ""),
    ("w", "kit", PAGES + "techsales/", "Tech Sales kit", "Kit de Tech Sales",
     "Every asset by audience, recreate levels 1 to 5", "Cada recurso por audiencia, niveles 1 a 5", ""),
    ("w", "code", GH, "Repository", "Repositorio", "Pipeline, demos, slides", "Pipeline, demos, diapositivas", ""),
    ("w", "deploy", TREE + "deploy/openshift", "OpenShift deploy", "Despliegue en OpenShift",
     "Kustomize set plus daily refresh", "Kustomize más actualización diaria", ""),

    ("c", "demo", PAGES + "comfort-index/", "Comfort Index demo", "Demo de Comfort Index",
     "Four simulated days, outage fallback, agent replay", "Cuatro días simulados, respaldo y agente", ""),
    ("c", "video", PAGES + "presentation/voiceover/comfort-index/", "Narrated walkthrough", "Recorrido narrado",
     "4:44, AI-cloned presenter voice", "4:44, voz del presentador clonada con IA", ""),
    ("c", "guide", BLOB + "comfort-index/README.md", "README", "README",
     "Data chain, setpoint logic, Red Hat AI 3.6", "Cadena de datos, lógica y Red Hat AI 3.6", ""),
    ("c", "code", TREE + "comfort-index", "Code", "Código", "Engine, MCP server, tests", "Motor, servidor MCP, pruebas", ""),
    ("c", "script", BLOB + "comfort-index/skill/weather-aware-thermostat/SKILL.md", "Agent Skill", "Skill del agente",
     "How an agent uses the five tools", "Cómo usa el agente las cinco herramientas", ""),
    ("c", "deploy", TREE + "comfort-index/deploy/openshift", "OpenShift deploy", "Despliegue en OpenShift",
     "MCPServer, MCP Gateway, CronJobs", "MCPServer, MCP Gateway, CronJobs", ""),

    ("m", "page", PAGES, "Briefing site", "Sitio informativo", "Case study, laptop and OpenShift demos", "Caso de estudio y demos", ""),
    ("m", "page", PAGES + "demodays/", "Demo Days landing page", "Página de Demo Days", "15-min route on Hurricane Simon", "Ruta de 15 min con el huracán Simon", ""),
    ("m", "page", PAGES + "solutions-showcase.html", "Solution Showcase route", "Ruta del Solution Showcase", "Dec 11 stations", "Estaciones del 11 dic", ""),
    ("m", "slides", PAGES + "presentation/two-kinds-of-ai/", "Two kinds of AI", "Dos tipos de IA", "Companion talk, about 26 min", "Plática complementaria, unos 26 min", ""),
    ("m", "slides", PAGES + "presentation/slides.html", "Full briefing deck", "Presentación completa", "The original 60-slide deck", "La presentación original de 60 diapositivas", ""),
    ("m", "script", PAGES + "script.html", "Presenter script", "Guion general", "Run of show and page index", "Orden del evento e índice", ""),
    ("m", "page", PAGES + "landing.html", "Adoption path", "Ruta de adopción", "Fed Civ, LEJ and Financials use cases", "Casos para Fed Civ, LEJ y Financieros", ""),

    ("r", "guide", BLOB + "demodays/reuse/README.md", "Reuse this demo", "Reutiliza esta demo",
     "Prerequisites, setup, links, what tripped us up", "Requisitos, pasos, enlaces y tropiezos", ""),
    ("r", "guide", "https://docs.google.com/document/d/1ja1b-9-OCv81qtGAhF7IYK-Q3Iv-7fuHE-yFOmjMsLY", "Demo Days README", "README de Demo Days",
     "Google Doc, one tab per talk", "Google Doc, una pestaña por plática", "access"),
    ("r", "folder", "https://drive.google.com/drive/folders/1d8I1zAb4X0MvETBuji4EMsKBILEgBIeT", "Shared Drive folder", "Carpeta compartida",
     "All files, large videos included", "Todos los archivos, con videos", "access"),
]


def icon(kind, size=20):
    return (f'<svg class="i" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[kind]}</svg>')


def cards(sec, t, es):
    out = []
    for s, kind, url, en, esl, ne, nes, flag in ITEMS:
        if s != sec:
            continue
        label, note = (esl, nes) if es else (en, ne)
        badge = f'<em>{t[flag]}</em>' if flag else ""
        out.append(
            f'<a class="card" href="{html.escape(url)}"><span class="k">{icon(kind)}<b>{t["kinds"][kind]}</b></span>'
            f'<strong>{html.escape(label)}</strong><small>{html.escape(note)}</small>{badge}</a>')
    return "\n".join(out)


CSS = """
:root{--red:#ee0000;--ink:#151515;--mut:#4d4d4d;--line:#d2d2d2;--bg:#fff;--soft:#f2f2f2}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Red Hat Text",system-ui,sans-serif}
.w{max-width:1180px;margin:0 auto;padding:0 20px}
header{background:#151515;color:#fff;border-bottom:4px solid var(--red);padding:26px 0 30px}
header .top{display:flex;justify-content:space-between;gap:16px;align-items:center;font:500 14px "Red Hat Display",sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#a3a3a3}
header .top .tl{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
header .top a{color:#fff;text-transform:none;letter-spacing:0;border:1px solid #4d4d4d;padding:4px 10px;border-radius:3px;text-decoration:none}
h1{font:700 clamp(30px,5vw,46px)/1.05 "Red Hat Display",sans-serif;margin:14px 0 8px}
header p{margin:0;color:#c8c8c8;max-width:72ch}
section{padding:34px 0 6px}
.head{display:flex;gap:18px;align-items:center;margin-bottom:16px}
.head img{width:144px;height:81px;border-radius:3px;flex:none;object-fit:cover}
.num{font:700 15px "Red Hat Display",sans-serif;color:#fff;background:var(--red);width:30px;height:30px;border-radius:50%;display:grid;place-items:center;flex:none}
h2{font:700 26px/1.15 "Red Hat Display",sans-serif;margin:0}
.head p{margin:4px 0 0;color:var(--mut);max-width:70ch}
h3{font:700 18px "Red Hat Display",sans-serif;margin:0 0 12px;padding-top:8px;border-top:1px solid var(--line)}
.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}
.card{display:flex;flex-direction:column;gap:4px;padding:12px 14px;border:1px solid var(--line);border-radius:4px;color:inherit;text-decoration:none;background:#fff;position:relative}
.card:hover,.card:focus-visible{border-color:var(--red);outline:none;box-shadow:0 2px 8px rgba(0,0,0,.08)}
.k{display:flex;align-items:center;gap:6px;color:var(--red);font:700 12px "Red Hat Display",sans-serif;letter-spacing:.08em;text-transform:uppercase}
.card strong{font:700 16px/1.25 "Red Hat Display",sans-serif}
.card small{color:var(--mut);font-size:13.5px}
.card em{font-style:normal;font-size:12px;color:var(--mut);background:var(--soft);border-radius:3px;padding:1px 6px;align-self:flex-start}
.legend{display:flex;flex-wrap:wrap;gap:8px 18px;padding:18px 0 0;color:#c8c8c8;font-size:14px}
.legend span{display:flex;gap:6px;align-items:center}.legend .i{color:var(--red)}
footer{margin-top:36px;padding:20px 0 40px;border-top:1px solid var(--line);color:var(--mut);font-size:14px}
footer a{color:var(--red)}
"""


def page(lang):
    t = L[lang]
    es = lang == "es"
    pre = "../" if es else ""
    legend = "".join(f'<span>{icon(k, 16)}{t["kinds"][k]}</span>' for k in ICONS)
    note = f' {t["en_note"]}' if t["en_note"] else ""
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{html.escape(t['lead'])}">
<link rel="alternate" hreflang="en-US" href="{PAGES}hub/"><link rel="alternate" hreflang="es-MX" href="{PAGES}hub/es-mx/">
<link rel="stylesheet" href="{pre}../demo/fonts/fonts.css">
<style>{CSS}</style></head><body>
<header><div class="w"><div class="top"><span>Red Hat · WeatherAI</span><span class="tl"><a href="{pre}../explore/">{t['all']}</a><a href="{t['switch'][1]}" hreflang="{'en-US' if es else 'es-MX'}">{t['switch'][0]}</a></span></div>
<h1>{t['title']}</h1><p>{t['lead']}{note}</p>
<div class="legend" aria-label="{t['legend']}">{legend}</div></div></header>
<main class="w">
<section id="weatherai"><div class="head"><span class="num">1</span><img src="{pre}../demodays/reuse/thumb-weather-ai.png" alt=""><div><h2>{t['h1']}</h2><p>{t['h1sub']}</p></div></div>
<div class="grid">{cards('w', t, es)}</div></section>
<section id="comfort-index"><div class="head"><span class="num">2</span><img src="{pre}../demodays/reuse/thumb-comfort-index.png" alt=""><div><h2>{t['h2']}</h2><p>{t['h2sub']}</p></div></div>
<div class="grid">{cards('c', t, es)}</div></section>
<section id="more"><h3>{t['more']}</h3><div class="grid">{cards('m', t, es)}</div></section>
<section id="reuse"><h3>{t['reuse']}</h3><div class="grid">{cards('r', t, es)}</div></section>
</main>
<footer><div class="w">Brad Michael Scalio · Red Hat · {t['foot']} <a href="{GH}">{GH.replace('https://', '')}</a></div></footer>
</body></html>
"""


def main():
    os.makedirs(os.path.join(OUT, "es-mx"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "icons"), exist_ok=True)
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(page("en"))
    with open(os.path.join(OUT, "es-mx", "index.html"), "w") as f:
        f.write(page("es"))
    for k, body in ICONS.items():
        with open(os.path.join(OUT, "icons", k + ".svg"), "w") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" '
                    f'stroke="#ee0000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
                    f'{body.replace("currentColor", "#ee0000")}</svg>\n')


if __name__ == "__main__":
    main()


def standalone(lang, out_path):
    """One self-contained file for Drive or email: fonts and thumbnails embedded, every link absolute."""
    import base64
    import re
    doc = page(lang)
    pre = "../" if lang == "es" else ""
    fonts_dir = os.path.join(ROOT, "demo", "fonts")
    css = open(os.path.join(fonts_dir, "fonts.css")).read()
    css = re.sub(r"url\(([^)]+\.woff2)\)", lambda m: "url(data:font/woff2;base64,%s)" % base64.b64encode(
        open(os.path.join(fonts_dir, m.group(1)), "rb").read()).decode(), css)
    doc = doc.replace(f'<link rel="stylesheet" href="{pre}../demo/fonts/fonts.css">', f"<style>{css}</style>")
    for name in ("thumb-weather-ai.png", "thumb-comfort-index.png"):
        data = base64.b64encode(open(os.path.join(ROOT, "demodays", "reuse", name), "rb").read()).decode()
        doc = doc.replace(f'src="{pre}../demodays/reuse/{name}"', f'src="data:image/png;base64,{data}"')
    other = "hub/" if lang == "es" else "hub/es-mx/"
    doc = doc.replace(f'href="{L[lang]["switch"][1]}"', f'href="{PAGES}{other}"')
    doc = doc.replace(f'href="{pre}../explore/"', f'href="{PAGES}explore/"')
    left = re.findall(r'(?:href|src)="(?!https?:|data:|#)([^"]+)"', doc)
    if left:
        raise SystemExit(f"relative links left in {out_path}: {left}")
    with open(out_path, "w") as f:
        f.write(doc)


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "--standalone":
    standalone("en", os.path.join(sys.argv[2], "WeatherAI-hub-en-US.html"))
    standalone("es", os.path.join(sys.argv[2], "WeatherAI-hub-es-MX.html"))
