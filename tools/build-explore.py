#!/usr/bin/env python3
"""Build explore/index.html: one landing page for everything published.

Top: quick links to every landing and main page. Below: paths that open
progressively (path -> group -> items), plus a graphics gallery and the
downloads. Edit TOP, PATHS and GALLERY, then run:

    python3 tools/build-explore.py

Links are relative to explore/, so the page works on GitHub Pages and from a
local checkout. External items carry a badge (artifact, Google, Drive) and
"access" marks the ones that need a sign-in or a share.
"""
from __future__ import annotations

import html
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "explore" / "index.html"
GH = "https://github.com/nommsweyMX/weather-ai"
TREE = GH + "/tree/HEAD/"
BLOB = GH + "/blob/HEAD/"
VW = "https://nommsweymx.github.io/vallarta-weather/"
ART = "https://claude.ai/artifact/"

# --------------------------------------------------------------------- top bar
# (label, href, one-liner)
TOP = [
    ("Forecasting the storm", "../", "The briefing site: overview, deck, demos, case study, AI meets physics"),
    ("Materials hub", "../hub/", "Talks, demos and materials, en-US"),
    ("Hub en español", "../hub/es-mx/", "Pláticas, demos y materiales, es-MX"),
    ("Comfort index", "../comfort-index/", "Weather-aware thermostat with an agent on Red Hat AI 3.6"),
    ("Hazard warnings", "../hazards/", "Real-time hazard warnings with AI"),
    ("Demo Days", "../demodays/", "The 15-minute route on Hurricane Simon"),
    ("Tech Sales kit", "../techsales/", "Every asset by audience, and how to recreate it"),
    ("20-minute talk", "../presentation/right-tool-20/slides.html", "Will it rain tomorrow? Web slides with live demos"),
    ("Two kinds of AI", "../presentation/two-kinds-of-ai/", "Companion talk, about 26 minutes"),
    ("Solutions Showcase", "../solutions-showcase.html", "The 11 Dec stations"),
    ("Start here", "../landing.html", "Adoption path for Fed Civ, LEJ and Financials"),
    ("Presenter script", "../script.html", "Run of show and page index"),
    ("Offline showcase", "../showcase/ai-asa-bscalio.261210/", "Everything as one folder that opens from disk"),
]

# --------------------------------------------------------------------- paths
# item: (kind, title, href, note, thumb, flags)  flags: "ext", "access", "big"
def I(kind, title, href, note="", thumb="", flags=""):
    return dict(kind=kind, title=title, href=href, note=note, thumb=thumb, flags=flags)


PATHS = [
    dict(id="talk", icon="mic", title="Give the 20-minute talk",
         lead="Will it rain tomorrow? Forecasting the Storm: two kinds of AI, the 2026 eastern Pacific season, and the platform.",
         groups=[
             ("Present it", [
                 I("Slides", "Web slides with live demos", "../presentation/right-tool-20/slides.html", "Demos run inside slides 9, 18 and 21", "../presentation/thumbs/deck.jpg"),
                 I("Script", "Talk track", "../presentation/right-tool-20/talk-track.html", "What to say on every slide, with bridges"),
                 I("Script", "Talk track (Markdown)", "../presentation/right-tool-20/talk-track.md", "Same, as plain text"),
                 I("Demo", "Ask the season", "../presentation/right-tool-20/chat.html", "Chat assistant with the 2026 hurricane data loaded", "../presentation/right-tool-20/img/demo-ask.png"),
             ]),
             ("Take it with you", [
                 I("PowerPoint", "Full deck with notes and animations", "../presentation/right-tool-20/right-tool-20.pptx", "24 MB", "", "big"),
                 I("PowerPoint", "Smaller deck for Google Slides import", "../presentation/right-tool-20/right-tool-20-google.pptx", "6 MB, no embedded video"),
                 I("PowerPoint", "Hero graphics only", "../presentation/right-tool-20/hero-graphics.pptx", "Every full-slide graphic, 4 MB"),
                 I("Google Slides", "Google Slides copy", "https://docs.google.com/presentation/d/1r2L4ge5FzM_cxMK18Bpki5sxVCJRhDn3aRP4oJRyDOw", "Picture slides with notes", "", "ext access"),
                 I("Source", "deck.md (Marp)", "../presentation/right-tool-20/deck.md", "The slide source"),
                 I("Source", "heroes.md", "../presentation/right-tool-20/heroes.md", "What each hero graphic says"),
             ]),
             ("Watch it", [
                 I("Video", "Narrated talk, 13 minutes", "../presentation/voiceover/", "AI clone of the presenter's voice, made with permission", "../presentation/thumbs/narrated.jpg"),
                 I("Video", "Demo Days recording", "https://drive.google.com/file/d/1a6DVeyzQg8Is2qSbiOwMeubRRpCIPCDN/view", "Part 6, 11 Dec, 22 minutes", "", "ext access"),
             ]),
             ("How it was built", [
                 I("PDF", "How the demos are built", "../presentation/right-tool-20/how-the-demos-are-built.pdf", "Build steps and what is real"),
                 I("Word", "Same, as .docx", "../presentation/right-tool-20/how-the-demos-are-built.docx"),
                 I("Markdown", "Same, as .md", "../presentation/right-tool-20/how-the-demos-are-built.md"),
             ]),
         ]),
    dict(id="demos", icon="play", title="Show a live demo",
         lead="Everything here runs in a browser, most of it with no network.",
         groups=[
             ("Hurricanes: physics versus AI", [
                 I("Demo", "Season replay and scorecard", "../demo/index.html", "GFS, AIGFS, IFS, AIFS and HAFS-A against every 2026 track", "../presentation/thumbs/physics-ai.jpg"),
                 I("Demo", "Season simulation, scene by scene", "../presentation/two-kinds-of-ai/demo.html", "Query tool, chat assistant, cluster and the desk where a person decides", "../presentation/thumbs/season-demo.jpg"),
                 I("Demo", "Ask the season", "../presentation/right-tool-20/chat.html", "Offline answerer by default, real model optional", "../presentation/right-tool-20/img/demo-ask.png"),
                 I("Video", "Demo walkthrough, 2 minutes", "../presentation/media/ai-weather-demo-walkthrough.mp4", "Silent screen recording, 8 MB", "../presentation/right-tool-20/img/poster-walkthrough.png"),
             ]),
             ("Comfort and hazards", [
                 I("Demo", "Comfort index thermostat", "../comfort-index/", "Four simulated days, outage fallback, schedule, agent replay", "../presentation/thumbs/comfort-narrated.jpg"),
                 I("Demo", "Real-time hazard warnings", "../hazards/", "Tropical, seismic, space weather and more, with status labels"),
                 I("Demo", "Banderas hazard atlas", "../demodays/demos/hazard-atlas.html", "Hazard atlas for Bahía de Banderas"),
             ]),
             ("Run it yourself", [
                 I("Page", "Laptop demo", "../#laptop", "Terminal recording and real steps to run AIFS on RHEL or Podman Desktop", "../presentation/right-tool-20/img/poster-laptop.png"),
                 I("Page", "OpenShift demo", "../#openshift", "Six commands from repo to URL, hardware tiers, remote sites"),
                 I("Video", "Laptop session (mp4)", "../presentation/assets/laptop-session.mp4", "Mock terminal recording"),
                 I("Recording", "Laptop session (asciinema)", "../presentation/assets/laptop-session.cast", "Replay with asciinema play"),
                 I("Code", "OpenShift manifests", TREE + "deploy/openshift", "Kustomize set plus daily refresh CronJob", "", "ext"),
             ]),
         ]),
    dict(id="storm", icon="storm", title="Forecasting the storm: the briefing",
         lead="The original briefing site for account SAs, tab by tab, and the pages around it.",
         groups=[
             ("The site, tab by tab", [
                 I("Page", "Overview", "../#overview"),
                 I("Deck", "Deck (rendered)", "../#deck"),
                 I("Demo", "Live demo (embedded)", "../#demo"),
                 I("Page", "Simon, Trudy, Vance", "../#cases", "Maps, per-model errors, what NHC said, what a day of warning is worth", "../presentation/assets/case-simon.svg"),
                 I("Page", "AI meets physics", "../#science", "2023 to 2026: weather, climate, space weather and flooding, with a scorecard"),
                 I("Page", "Federal value", "../#federal", "DHS, IRS, DoD and the account SA playbook"),
                 I("Page", "Artifacts", "../#artifacts", "Gallery of every related page"),
             ]),
             ("The original deck", [
                 I("Slides", "Full briefing deck", "../presentation/slides.html", "48 slides with presenter notes", "../presentation/thumbs/deck.jpg"),
                 I("Source", "deck.md (Marp)", "../presentation/deck.md"),
                 I("Page", "Offline single file", "../demodays/offline/forecasting-the-storm.html", "One HTML file, opens with no network", "", "big"),
             ]),
             ("Routes and scripts", [
                 I("Page", "Start here: adoption path", "../landing.html"),
                 I("Page", "Solution Showcase", "../showcase.html"),
                 I("Page", "Solutions Showcase route, 11 Dec", "../solutions-showcase.html"),
                 I("Script", "Presenter script and page index", "../script.html"),
             ]),
         ]),
    dict(id="comfort", icon="home", title="Comfort index: thermostat and agents",
         lead="Comfort follows how the weather feels, not the thermometer. Then an agent runs it on Red Hat AI 3.6, inside guardrails.",
         groups=[
             ("The page, section by section", [
                 I("Demo", "The live thermostat", "../comfort-index/", "Pick a city, break the station, watch the schedule"),
                 I("Page", "Data is the strategy", "../comfort-index/#thesis", "Data first, MCP and Skills, safe execution, the Linux to agents parallel"),
                 I("Page", "What it prevents, and why Red Hat", "../comfort-index/#matters", "Including Red Hat AI versus a hosted Claude or GPT"),
                 I("Demo", "Agent replay with defense in depth", "../comfort-index/#agent", "OpenShell, MCP Gateway, MCP catalog, guardrail in code"),
                 I("Page", "Scale to Jalisco, Nayarit and Colima", "../comfort-index/#scale", "Just-in-time inventory, the grid, mesoscale models, landfall"),
             ]),
             ("Watch and reuse", [
                 I("Video", "Narrated walkthrough, 4:44", "../presentation/voiceover/comfort-index/", "AI clone of the presenter's voice, made with permission", "../presentation/thumbs/comfort-narrated.jpg"),
                 I("Guide", "README", BLOB + "comfort-index/README.md", "Data chain, setpoint logic, Red Hat AI 3.6", "", "ext"),
                 I("Code", "Engine, MCP server and tests", TREE + "comfort-index", "", "", "ext"),
                 I("Skill", "Agent Skill", BLOB + "comfort-index/skill/weather-aware-thermostat/SKILL.md", "How an agent uses the five tools", "", "ext"),
                 I("Code", "OpenShift deploy", TREE + "comfort-index/deploy/openshift", "MCPServer, MCP Gateway, CronJobs, egress policy", "", "ext"),
             ]),
         ]),
    dict(id="hazards", icon="alert", title="Real-time hazard warnings",
         lead="Tropical weather, space weather, seismic alerts and more. Status on each: live, prototype, under development or idea.",
         groups=[
             ("Open it", [
                 I("Page", "Real Time Hazard Warnings with AI", "../hazards/", "Live demo, prototypes, under-development and ideation cards", "../hazards/img/under-development.svg"),
                 I("Demo", "Banderas hazard atlas", "../demodays/demos/hazard-atlas.html"),
             ]),
         ]),
    dict(id="two", icon="layers", title="Two kinds of AI",
         lead="Forecast AI versus chat assistants, and one OpenShift AI cluster that serves both.",
         groups=[
             ("Talk and notes", [
                 I("Slides", "Two kinds of AI, the talk", "../presentation/two-kinds-of-ai/", "About 26 minutes, fits a phone", "../presentation/thumbs/two-kinds.jpg"),
                 I("Page", "Companion note", "../presentation/two-kinds-of-ai/companion.html", "The talk in prose with full-size figures"),
                 I("Page", "Takeaways", "../presentation/two-kinds-of-ai/takeaways.html", "One card per section; prints to PDF"),
                 I("PDF", "Takeaways PDF", "../docs/two-kinds-of-ai-takeaways.pdf"),
                 I("Markdown", "The talk as Markdown", "../docs/two-kinds-of-ai.md"),
                 I("Demo", "Season simulation", "../presentation/two-kinds-of-ai/demo.html", "", "../presentation/thumbs/season-demo.jpg"),
             ]),
         ]),
    dict(id="demodays", icon="calendar", title="Demo Days",
         lead="The 11 December event: the route, the source briefing, and how to reuse it.",
         groups=[
             ("Pages", [
                 I("Page", "Demo Days landing page", "../demodays/", "15-minute route in five acts"),
                 I("Page", "Right tool, right time briefing", "../demodays/demos/right-tool-right-time.html", "The source briefing, kept as uploaded (needs internet)"),
                 I("Page", "Thumbnails", "../demodays/reuse/thumbnails.html", "", "../demodays/reuse/thumb-weather-ai.png"),
             ]),
             ("Reuse", [
                 I("Guide", "Reuse this demo", BLOB + "demodays/reuse/README.md", "Prerequisites, setup, links, what tripped us up", "", "ext"),
                 I("Google Doc", "Demo Days README", "https://docs.google.com/document/d/1ja1b-9-OCv81qtGAhF7IYK-Q3Iv-7fuHE-yFOmjMsLY", "One tab per talk", "", "ext access"),
             ]),
         ]),
    dict(id="simon", icon="pin", title="Hurricane Simon and Puerto Vallarta",
         lead="October 2026: Simon skirted Cabo Corrientes and stalled offshore. What the models said and what the city saw.",
         groups=[
             ("Public pages", [
                 I("Page", "Simon hour by hour", VW + "hurricane-simon/", "Rain and wind for three Vallarta addresses", "../presentation/thumbs/hour-by-hour.jpg", "ext"),
                 I("Page", "Simon over Vallarta, street map", VW + "hurricane-simon/map/", "GOES-18 eye fixes, NHC track, street-level threats", "../presentation/thumbs/simon-vallarta.jpg", "ext"),
                 I("Code", "vallarta-weather repo", "https://github.com/nommsweyMX/vallarta-weather", "", "", "ext"),
             ]),
             ("Claude artifacts", [
                 I("Artifact", "Simon: NHC track evolution", ART + "TFUqMm18wvsrzZTNvKCNgs", "7 to 10 October", "../presentation/thumbs/nhc-track.jpg", "ext access"),
                 I("Artifact", "Simon Hour by Hour", ART + "WAUVzfERh1R4M9mawwRoKt", "12 models and NHC", "../presentation/thumbs/hour-by-hour.jpg", "ext access"),
                 I("Artifact", "Simon and Vallarta, street by street", ART + "8nN9cLcj6DWw4FGycv9xyj", "English and Spanish", "../presentation/thumbs/simon-vallarta.jpg", "ext access"),
                 I("Artifact", "Simon, Puerto Vallarta", ART + "Xw3VMEvngPTbxLXkRDNvYd", "", "", "ext access"),
                 I("Artifact", "Huracán Simon, PV hora por hora", ART + "VBL1zQgBCt3MNyBCYcCkNX", "En español", "../presentation/thumbs/pv-hora.jpg", "ext access"),
                 I("Artifact", "Bahía de Banderas: GFS scenario vs Kenna", ART + "6EYqBobBK2k4A2P6wskoJ5", "", "../presentation/thumbs/kenna.jpg", "ext access"),
                 I("Artifact", "Vallarta Weather", ART + "2K7aBZ3sTXZhvkvtWxXjhT", "Tides, marine and 16-day forecast", "../presentation/thumbs/vallarta-weather.jpg", "ext access"),
                 I("Artifact", "Pronóstico del oleaje", ART + "2LEZLx8wJERaLaWssBaKmv", "Wave forecast", "", "ext access"),
             ]),
         ]),
    dict(id="federal", icon="building", title="Federal, tax and the offline showcase",
         lead="The same story for federal accounts, the tax administration kit, and the whole set as one offline folder.",
         groups=[
             ("Federal", [
                 I("Page", "Federal value", "../#federal", "DHS, IRS, DoD and the account SA playbook"),
                 I("Artifact", "Red Hat AI for Intelligent Tax Administration", ART + "LxnNdpKx3o2KbSvaPu41UL", "", "", "ext access"),
                 I("Artifact", "AWIPS to CIRRUS/HIVE", ART + "SCEDF95Ny89hMdj9ym77wU", "The NOAA forecaster-platform story", "", "ext access"),
             ]),
             ("Tax administration kit", [
                 I("Page", "Kit home", "../showcase/ai-asa-bscalio.261210/kit/"),
                 I("Slides", "Kit slides", "../showcase/ai-asa-bscalio.261210/kit/slides.html"),
                 I("Page", "Presenter console", "../showcase/ai-asa-bscalio.261210/kit/presenter-notes.html"),
                 I("Page", "Choose your own adventure", "../showcase/ai-asa-bscalio.261210/kit/adventure.html"),
                 I("Page", "How it was built", "../showcase/ai-asa-bscalio.261210/kit/how-it-was-built.html"),
                 I("Page", "Docs", "../showcase/ai-asa-bscalio.261210/kit/docs/"),
                 I("PDF", "Kit book (PDF)", "../showcase/ai-asa-bscalio.261210/kit/redhat-ai-tax-administration.pdf", "4 MB"),
                 I("PowerPoint", "Kit deck (pptx)", "../showcase/ai-asa-bscalio.261210/kit/exports/redhat-ai-tax-administration.pptx"),
             ]),
             ("Offline folder", [
                 I("Page", "AI Solution Showcase (offline)", "../showcase/ai-asa-bscalio.261210/", "Opens from disk, no account, no connection"),
                 I("Download", "Self-extracting folder, Linux and macOS", "../showcase/ai-asa-bscalio.261210.sh", "40 MB", "", "big"),
                 I("Download", "Self-extracting folder, Windows", "../showcase/ai-asa-bscalio.261210.exe", "40 MB", "", "big"),
             ]),
         ]),
    dict(id="source", icon="folder", title="Source, files and shared folders",
         lead="Where everything lives, for rebuilding or sharing.",
         groups=[
             ("Code", [
                 I("Code", "weather-ai repo", GH, "Pipeline, demos, slides, this page", "", "ext"),
                 I("Code", "vallarta-weather repo", "https://github.com/nommsweyMX/vallarta-weather", "Simon pages and data", "", "ext"),
                 I("Notebook", "Explore the verification (OpenShift AI)", BLOB + "notebooks/explore.ipynb", "", "", "ext"),
             ]),
             ("Shared", [
                 I("Drive", "Shared Drive folder", "https://drive.google.com/drive/folders/1d8I1zAb4X0MvETBuji4EMsKBILEgBIeT", "All files, large videos included", "", "ext access"),
                 I("Google Doc", "Demo Days README", "https://docs.google.com/document/d/1ja1b-9-OCv81qtGAhF7IYK-Q3Iv-7fuHE-yFOmjMsLY", "", "", "ext access"),
             ]),
         ]),
]

# --------------------------------------------------------------------- gallery
def svgs(folder, names):
    return [(n.replace("-", " ").replace("_", " "), f"../{folder}/{n}") for n in names]


GALLERY = [
    ("Logo", [
        ("Weather, Water & Climate AI, lockup", "../comfort-index/assets/logo/b2-rainband-tornado-lockup.svg"),
        ("Lockup, dark", "../comfort-index/assets/logo/b2-rainband-tornado-lockup-dark.svg"),
        ("Mark", "../comfort-index/assets/logo/b2-rainband-tornado-mark.svg"),
        ("Mark, dark", "../comfort-index/assets/logo/b2-rainband-tornado-mark-dark.svg"),
    ]),
    ("Full-slide hero graphics", [(t, f"../presentation/assets/{f}") for t, f in [
        ("Social contract", "hero-social-contract.svg"), ("The talk", "hero-talk.svg"), ("Two kinds of AI", "hero-two-ai.svg"),
        ("Route, 20 minutes", "hero-route20.svg"), ("Eyewall grid window (animated)", "hero-eyewall.svg"),
        ("Steering (animated)", "hero-steering.svg"), ("Scale", "hero-scale.svg"), ("Edge to cloud (animated)", "hero-zoomout.svg"),
        ("Connect", "hero-connect.svg"), ("Value", "hero-value.svg"), ("System", "hero-system.svg"), ("Demo", "hero-demo.svg"),
        ("Accounts", "hero-accounts.svg"), ("Bites", "hero-bites.svg"), ("Showcase", "hero-showcase.svg")]]),
    ("Animated heroes as video", [
        ("Eyewall grid window (mp4)", "../presentation/media/hero-eyewall.mp4", "../presentation/media/hero-eyewall-poster.png"),
        ("Steering (mp4)", "../presentation/media/hero-steering.mp4", "../presentation/media/hero-steering-poster.png"),
        ("Edge to cloud (mp4)", "../presentation/media/hero-zoomout.mp4", "../presentation/media/hero-zoomout-poster.png"),
    ]),
    ("Storm maps and loops", [
        ("Simon case map", "../presentation/assets/case-simon.svg"), ("Trudy case map", "../presentation/assets/case-trudy.svg"),
        ("Vance case map", "../presentation/assets/case-vance.svg"), ("Simon and Puerto Vallarta", "../presentation/assets/simon-pv.svg"),
        ("Simon infrared loop", "../presentation/assets/simon_ir_loop.webp"), ("Season loop", "../presentation/assets/season_loop.webp"),
        ("GraphCast mesh loop", "../presentation/assets/mesh_loop2.webp"), ("Rachel loop", "../presentation/assets/rachel_loop.webp"),
        ("Replay screenshot", "../docs/replay.png"), ("Scorecard screenshot", "../docs/scorecard.png"), ("Wind fields", "../docs/wind.png"),
    ]),
    ("Two kinds of AI figures", [(n, f"../presentation/two-kinds-of-ai/graphics/{f}.svg") for n, f in [
        ("Two engines", "twoengines"), ("Pyramid", "pyramid"), ("Data-to-judgement ladder", "wxladder"), ("Data chain", "wxchain"),
        ("Model families", "wxmodels"), ("Scales", "wxscales"), ("Hurricanes", "hurricanes"), ("Ask bot", "askbot"),
        ("Models-as-a-Service", "maas"), ("Accounts", "wxaccounts")]]),
    ("Route stop badges", [(f"Stop {i}", f"../presentation/assets/stop-{i}.svg") for i in range(1, 9)]),
    ("Thumbnails and previews", [
        ("Weather AI thumbnail", "../demodays/reuse/thumb-weather-ai.png"), ("Comfort index thumbnail", "../demodays/reuse/thumb-comfort-index.png"),
        ("Hub preview, en-US", "../hub/preview-en.png"), ("Hub preview, es-MX", "../hub/preview-es-mx.png"),
        ("Under development stamp", "../hazards/img/under-development.svg"),
    ] + [(f"Hero {n} (png)", f"../demodays/img/hero-{n}.png") for n in ("talk", "two-ai", "value", "system", "demo", "accounts", "bites", "showcase")]),
]

ICONS = {
    "mic": '<path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3z"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "play": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M10 9l5 3-5 3z"/>',
    "storm": '<path d="M17 7a6 6 0 1 0-1.5 8.5"/><path d="M7 17a6 6 0 1 0 1.5-8.5"/><circle cx="12" cy="12" r="1.6"/>',
    "home": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M12 13v4M10 15h4"/>',
    "alert": '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "building": '<path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-6h6v6M4 21h16"/>',
    "folder": '<path d="M3 6h6l2 2h10v11H3z"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-8 9"/>',
}


def icon(name):
    return (f'<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def e(s):
    return html.escape(s, quote=True)


def check_local(href):
    if href.startswith(("http", "#")):
        return
    p = (OUT.parent / href.split("#")[0]).resolve()
    if href.split("#")[0].endswith("/"):
        p = p / "index.html"
    if not p.exists():
        raise SystemExit(f"missing local target: {href}")


SHOT_DIR = OUT.parent / "thumbs"
PAGE_EXT = (".html", "/")


def shot_name(href):
    """Thumbnail file for a local page without its own picture (see render-explore-thumbs.js)."""
    base = href.replace("../", "").replace("#", "--").strip("/") or "home"
    return "".join(c if c.isalnum() or c in "-." else "-" for c in base).replace(".html", "") + ".jpg"


def wants_shot(it):
    path = it["href"].split("#")[0]
    return not it["thumb"] and not it["href"].startswith("http") and (path.endswith(PAGE_EXT) or path == "..")


# Short label shown on the tile when an item has no picture.
TILE = {"PowerPoint": "PPTX", "PDF": "PDF", "Word": "DOCX", "Markdown": "MD", "Source": "SRC",
        "Google Slides": "SLIDES", "Google Doc": "DOC", "Drive": "DRIVE", "Video": "VIDEO", "Audio": "AUDIO",
        "Repo": "GIT", "Script": "TXT", "Artifact": "LIVE", "Data": "DATA", "Code": "CODE"}


def item_html(it):
    check_local(it["href"])
    if not it["thumb"] and wants_shot(it) and (SHOT_DIR / shot_name(it["href"])).exists():
        it = dict(it, thumb="thumbs/" + shot_name(it["href"]))
    if it["thumb"]:
        check_local(it["thumb"])
    flags = it["flags"].split()
    badges = ""
    if "access" in flags:
        badges += '<span class="b acc" title="Needs sign-in or a share">access</span>'
    elif "ext" in flags:
        badges += '<span class="b ext">external</span>'
    if "big" in flags:
        badges += '<span class="b big">large</span>'
    th = (f'<span class="th"><img src="{e(it["thumb"])}" alt="" loading="lazy"></span>' if it["thumb"]
          else f'<span class="th none" aria-hidden="true">{e(TILE.get(it["kind"], it["kind"][:6].upper()))}</span>')
    tgt = ' target="_blank" rel="noopener"' if "ext" in flags else ""
    search = " ".join([it["kind"], it["title"], it["note"]]).lower()
    return (f'<a class="it" href="{e(it["href"])}"{tgt} data-s="{e(search)}">{th}<span class="tx">'
            f'<small>{e(it["kind"])}{badges}</small><b>{e(it["title"])}</b>'
            f'{f"<span>{e(it["note"])}</span>" if it["note"] else ""}</span></a>')


def build():
    total = 0
    top = "".join(f'<a href="{e(h)}" title="{e(n)}">{e(t)}</a>' for t, h, n in TOP)
    for _, h, _ in TOP:
        check_local(h)
    paths = []
    for i, p in enumerate(PATHS, 1):
        groups = []
        count = 0
        for gname, items in p["groups"]:
            count += len(items)
            groups.append(f'<details class="grp"><summary><span>{e(gname)}</span><i>{len(items)}</i></summary>'
                          f'<div class="body"><div class="items">{"".join(item_html(x) for x in items)}</div></div></details>')
        total += count
        paths.append(
            f'<details class="path" id="{p["id"]}"><summary><span class="n">{i:02d}</span>{icon(p["icon"])}'
            f'<span class="pt"><b>{e(p["title"])}</b><span>{e(p["lead"])}</span></span><i>{count}</i></summary>'
            f'<div class="body"><div class="groups">{"".join(groups)}</div></div></details>')
    gal = []
    gcount = 0
    for gname, items in GALLERY:
        cards = []
        for x in items:
            title, href = x[0], x[1]
            poster = x[2] if len(x) > 2 else href
            check_local(href)
            check_local(poster)
            gcount += 1
            cards.append(f'<a class="gi" href="{e(href)}" data-s="{e((gname + " " + title).lower())}">'
                         f'<span class="gth"><img src="{e(poster)}" alt="" loading="lazy"></span><span>{e(title)}</span></a>')
        gal.append(f'<details class="grp"><summary><span>{e(gname)}</span><i>{len(items)}</i></summary>'
                   f'<div class="body"><div class="gal">{"".join(cards)}</div></div></details>')
    n = len(PATHS) + 1
    paths.append(
        f'<details class="path" id="graphics"><summary><span class="n">{n:02d}</span>{icon("image")}'
        f'<span class="pt"><b>Graphics gallery</b><span>Logos, hero graphics, storm maps, loops and figures. Click any one for full size.</span></span>'
        f'<i>{gcount}</i></summary><div class="body"><div class="groups">{"".join(gal)}</div></div></details>')
    tpl = (ROOT / "tools" / "explore.tpl.html").read_text()
    out = (tpl.replace("{{TOP}}", top).replace("{{PATHS}}", "".join(paths))
           .replace("{{COUNT}}", str(total + gcount + len(TOP))))
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(out)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(TOP)} top links, {total} items in {len(PATHS)} paths, {gcount} graphics")


def shot_list():
    """Pages that need a screenshot thumbnail, as JSON for tools/render-explore-thumbs.js."""
    seen = {}
    for p in PATHS:
        for _, items in p["groups"]:
            for it in items:
                if wants_shot(it):
                    seen[shot_name(it["href"])] = it["href"]
    print(json.dumps([{"href": h, "file": f} for f, h in seen.items()], indent=1))


if __name__ == "__main__":
    import sys
    shot_list() if "--shots" in sys.argv else build()
