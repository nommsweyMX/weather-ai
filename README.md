# Physics vs AI: the 2026 eastern Pacific hurricanes

A runnable demo that replays every forecast four global models made for this season's twelve
eastern Pacific hurricanes, side by side with where the storms really went:

| Model | Who | Kind | Starts from |
|---|---|---|---|
| **GFS** | NOAA | physics (dynamical NWP) | NOAA analysis |
| **AIGFS** | NOAA | AI (GraphCast architecture) | the same NOAA analysis |
| **IFS** ("the European") | ECMWF | physics (dynamical NWP) | ECMWF analysis |
| **AIFS** | ECMWF | AI (graph transformer) | the same ECMWF analysis |
| **HAFS-A** | NOAA | physics, hurricane-specific, 2 km moving nest | reference for intensity |

Each AI model is paired with the physics model that shares its starting data, so the
comparison isolates the forecast engine.

![Storm replay: Hurricane Simon, forecasts from Oct 9 00Z](docs/replay.png)

![Season scorecard](docs/scorecard.png)

## What the 2026 season shows

From 222 forecasts (00 and 12 UTC, Jul 20 to Oct 28), verified against NHC's operational fixes:

- **AI wins on track.** Mean 72-hour track error, same 145 cases for all four models:
  AIFS 89 km, IFS 114 km, AIGFS 121 km, GFS 143 km. Each AI model beat the physics model it was
  built from at every lead time from 12 hours on, and AIFS had the smallest 72-hour error for 10 of the 12 hurricanes.
- **AI loses on intensity.** At 48 hours the AI models forecast storms 30 to 41 kt weaker than
  observed, against about 20 kt for GFS and IFS and 5 kt for HAFS-A. Their 25 km grids (and
  training on smoothed ERA5 reanalysis) blur a hurricane's eyewall.
- **Hurricane Simon** (Oct 2026, 134 kt, skirted Cabo Corrientes then stalled offshore): the
  Oct 9 00Z forecasts open the demo. AIFS was 34 km off at 72 hours versus 119 km for IFS and
  206 km for GFS, while forecasting a peak of 42 kt for a storm that reached 134 kt. HAFS-A
  forecast 112 kt.

The lesson for a customer: use AI for where, physics (or AI with a physics or ML correction,
such as ECMWF's AIFS-TC) for how strong. Hybrid, not replacement.

## Run it

**Laptop, nothing to install:** open `demo/index.html` in a browser. All data is in
`demo/data/*.js` and the fonts are bundled, so it works offline.

**Laptop, container:**

```bash
podman build -t wx-demo -f Containerfile .
podman run --rm -p 8080:8080 wx-demo           # http://localhost:8080
```

**OpenShift** (any 4.x cluster, no GPU needed):

```bash
oc new-project wx-demo
oc apply -k deploy/openshift          # ImageStream, BuildConfig, PVC, Deployment, Service, Route, CronJob
oc start-build wx-demo --follow       # builds the Containerfile from this repo (BuildConfig uses the main branch)
oc get route wx-web                   # open the URL
oc create job refresh-now --from=cronjob/wx-refresh   # re-pull and re-verify now (30-60 min first time)
```

The CronJob re-runs the pipeline daily at 06:00 UTC into the shared volume; the web pod serves
whatever is there and seeds the volume from the image on first start.

**OpenShift AI:** open `notebooks/explore.ipynb` in a workbench to slice the verification
yourself (by storm, lead time, model family) with pandas.

## Presenter walkthrough (about 5 minutes)

1. **Storm replay** opens on Hurricane Simon, forecast made Oct 9 00Z, playing. Point at the white
   line (what happened) and the five coloured forecasts drawing in. Watch the distance column:
   AIFS and AIGFS (cool colours, AI) stay closest; GFS (orange) drifts west.
2. Glance at **Peak wind**: the white line climbs to 134 kt; the AI lines stay near 40 to 70 kt.
   Only HAFS-A (dashed pink) gets close. Same AI forecast, right place, wrong strength.
3. Turn **Auto tour** on and let it step through forecasts and storms, or pick Polo (strongest
   of the season, 892 hPa) from the list.
4. **Wind fields**: four panels, same storm, same moment. GFS and AIGFS share starting data, as do
   IFS and AIFS. The AI panels keep the storm in the right spot but smear the core.
5. **Season scorecard**: the two charts are the whole story. Track error, AI lower. Intensity
   bias, AI further below zero. The table shows it held storm by storm.
6. **How it runs**: the same container on a laptop and on OpenShift; open data in, a Job does the
   work, a Route serves it. Running an AI model yourself is the next step: a GPU node and
   OpenShift AI model serving.

Keyboard: space pauses, left and right arrows step six hours.

## How the data is made

```
pipeline/
  tcvitals.py        observed positions: NHC/JTWC TCVitals from the NOAA GFS bucket, every 6 h
  models.py          where each model's open data lives; HTTP range reads of MSLP + 10 m wind only
  tracker.py         one vortex tracker applied identically to GFS, AIGFS, IFS and AIFS
  build_season.py    picks the cases, fetches, tracks, verifies, writes the stats
  package_demo.py    writes demo/data/*.js
  build_basemap.py   Natural Earth coastlines clipped to the region
```

```bash
pip install -r requirements.txt
python3 pipeline/build_season.py --cache /tmp/wx-cache           # writes demo/data/
python3 pipeline/build_season.py --cache /tmp/wx-cache --storms 20E   # one storm, ~3 minutes
```

A full run reads about 10,000 forecast steps (about 2 MB each after range requests) and takes
30 to 60 minutes; reruns use the cache.

**Method and caveats**

- Cases: every 00 and 12 UTC forecast while a 2026 eastern Pacific hurricane was at least tropical
  storm strength with 24 h or more of life left; forecast hours 0 to 120 every 6 h.
- Observed track: operational TCVitals, the real-time fixes NHC sends to the models. NHC's final
  best track (released months after the season) will differ slightly.
- Tracker: lowest smoothed sea-level pressure within 300 km of a persistence first guess,
  kept only while there is a closed low (1 hPa below its 300 km ring) with cyclonic 10 m winds.
  Operational trackers use more fields, so absolute errors are a little larger than NHC's
  published model verification; the comparison between models is fair because every model
  goes through the same code.
- Intensity: strongest 10 m wind within 150 km of the centre on each model's 0.25 degree grid.
  HAFS-A positions and intensities come from NOAA's own tracker output.
- "Homogeneous" track statistics use only cases where all four global models still had the
  storm. HAFS-A is shown alongside, not in that sample.
- Not an official forecast. Follow NHC, SMN-CONAGUA and Protección Civil.

## Data and licences

- NOAA GFS, AIGFS, HAFS and TCVitals: NOAA Open Data Dissemination on AWS (public domain).
- ECMWF IFS and AIFS open data: © ECMWF, [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).
- Coastlines: [Natural Earth](https://www.naturalearthdata.com/) (public domain).
- Fonts: Red Hat Display, Text and Mono (SIL Open Font License, `demo/fonts/OFL.txt`).

## Two kinds of AI: the talk and its companion

`presentation/two-kinds-of-ai/` holds a second, shorter talk (about 26 minutes) that uses this
season's replay to explain the two kinds of AI an agency meets: the forecast models, which learn
from decades of reanalysis, start from an analysis, output physical fields and are scored against
what happened; and a chat assistant, which predicts the next token and is only forecasting when it
relays a forecast model's output through a tool. A slide on scale says why the learned models win
on where and lose on how strong, and why a tornado needs radar, a 3 km model and a forecaster
rather than a global grid; another takes the same two scales to the other FinLEJ accounts. It
lands on the data-to-judgement ladder (the forecaster still issues the warning) and on Red Hat
OpenShift AI, where a forecast model runs on
KServe with its own endpoint and a language model runs on vLLM behind the Models-as-a-Service
gateway with identity, token quotas and showback.

- `presentation/two-kinds-of-ai/index.html`: the talk (arrows, N for notes, F full screen, D dark;
  swipe on a phone).
- `presentation/two-kinds-of-ai/companion.html` and `docs/two-kinds-of-ai.md`: the same arc in
  prose, one card per section with a recap at the end of each, every figure with a full-size
  pop-out and links to its SVG and PNG, the sources read and a verify-before-quoting list.
- `presentation/two-kinds-of-ai/takeaways.html`: the recaps alone, one card per section, with a
  print layout; `docs/two-kinds-of-ai-takeaways.pdf` is the same page as a three-page PDF.
- All three pages open light; the Dark / light button (D in the talk and the demo) switches and
  is remembered in the browser. The talk's G key opens the current graphic full size.
- `presentation/two-kinds-of-ai/demo.html`: the season as a self-playing screen simulation in
  eleven scenes (terminal, chat assistant, cluster, judgement desk), every pane labelled real,
  derived, representative or scripted. Space plays, arrows move, D is dark; it fits a phone, where
  terminal tables pan sideways.
- `labs/season/run.sh`: the same scenes as a lab in the kit's format. `LAB_MODE=simulate` (the
  default) prints them anywhere. `LAB_MODE=live` runs `tools/ask.py` for real against
  `demo/data/season.js`; the pipeline rebuild is only ever shown; the cluster steps run only when
  `oc` is on the path and logged in (they post `labs/season/question.json`), and are shown
  otherwise. `LAB_PACE=step` waits for Enter between commands when a terminal is attached.
- `tools/ask.py`: the query tool the demo calls (`--season`, `--scorecard`, `--storm 20E --init
  2026-10-09T00:00Z --lead 72 --place 'Puerto Vallarta' --lat 20.65 --lon -105.23`, `--json`).
- `tools/build-season-demo.py`: regenerates `demo/season-demo.json`, the lab and the player from
  season.js; `--check` fails when a committed real line no longer matches the data.
- `presentation/two-kinds-of-ai/talk.json` and `companion.json`: the sources of truth. Edit them,
  then run `python3 tools/build-brief.py --outline presentation/two-kinds-of-ai/talk.json --out presentation/two-kinds-of-ai/index.html --font-css ../../demo/fonts/fonts.css`
  and the matching `--essay` command with `--takeaways` (see the top of `tools/build-brief.py`);
  `--svg-dir` writes the figures as standalone SVGs with the text face embedded, and
  `tools/render-graphics.js` renders the PNGs.
- Every number on the season slide comes from `demo/data/season.js`; every federal or product
  claim carries the page it was read from and the date.

## Will it rain tomorrow? Forecasting the Storm: the 20-minute talk

`presentation/right-tool-20/` holds a 20-minute cut in eight stops: the two kinds of AI, a demo of
the forecast AI (season replay), chat assistant examples (season simulation scenes 6 to 8), the chat
assistant with the data loaded, the laptop and edge footprints, how scale picks the tool and the
platform, other territories (discovery ideas) and five takeaways. Each slide has a clock mark in `deck.md` (hidden on screen; the times are in the presenter notes and talk track).

- `deck.md` (Marp, source of truth) and `slides.html` (`marp --html deck.md -o slides.html`).
- `chat.html`, **Ask the season**: a chat assistant over `demo/data/season.js` with five tools
  (`list_storms`, `season_scorecard`, `storm_scorecard`, `forecast_guidance`, `closest_approach`,
  the last two ported from `tools/ask.py`) and a tool-trace pane. The default answerer is a keyword
  router with fixed templates and no language model, so it works offline and cannot invent a number.
  **Connect a model** sends the same tools to any OpenAI-compatible endpoint with tool calling:
  Ollama (`OLLAMA_ORIGINS="*" ollama serve`) or RamaLama (`ramalama serve`) on a laptop, or vLLM
  behind Models-as-a-Service on OpenShift AI. URL options: `?mode=llm`, `?tools=off`, `?q=...`.
- `right-tool-20.pptx` and `hero-graphics.pptx` (from `heroes.md`, the fourteen hero graphics one per
  slide): `CHROME_PATH=<chromium> marp --html --allow-local-files --pptx deck.md -o right-tool-20.pptx`.
  Marp writes each slide as a picture with the presenter notes attached, so text is not editable.
- Embedded demos: slides 9, 18 and 21 of `slides.html` hold the season replay, the simulation
  (scene 6) and Ask the season in an iframe. A browser page cannot run inside PowerPoint, so the
  .pptx build swaps each iframe for a screenshot in `img/` with a red "Open live" button, and embeds
  the laptop session and walkthrough mp4s as real videos:
  `python3 tools/pptx-variant.py deck.md _pp-deck.md`, marp `--pptx` on `_pp-deck.md`, then
  `python3 tools/pptx-embed.py _pp-deck.md raw.pptx right-tool-20.pptx` (python-pptx).
- Steering and cost (stop 2, slides 12 to 14): `presentation/assets/hero-steering.svg` (animated, from
  `tools/build-steering-hero.py`) shows why every global grid sees the steering flow but not the eyewall;
  the next slide puts each AI model beside the physics model that starts from the same analysis (season
  72 h track error, 48 h peak-wind bias and Simon) to show the grid buys the eyewall but not the track; the third shows the training cost
  paid up front. Slide 23 is the open-data chain from bucket to human judgement.
- Q&A backup (slides 40 to 45, after the appendix lead, not timed): finer AI grids, ERA5, how the
  models are trained, the 6-hour step, how the demos were made and where they are hosted (with links to this repository). Sources in each footer; notes and talk track included.
- Route breadcrumbs: each stop's section title slide shows that stop's box from the route slide (`presentation/assets/stop-1.svg` to `stop-8.svg`, written by `tools/build-right-tool-heroes.py` with the route).
- `tools/retime-deck.py deck.md` rewrites every (hidden) slide clock and note time from each slide's own length.
- `right-tool-20-google.pptx` (`tools/pptx-small.py`): the deck at about 5 MB for Google Slides import,
  JPEG slides, notes and live buttons kept, small videos replaced by links and full-slide animation videos dropped (the still picture stays) (the Google Drive connector takes
  about 7 MB at most).
- `talk-track.html` / `talk-track.md`: the presenter page. Presenter directions (setup, keys, timing
  checkpoints, demos, questions) at the top, then one row per slide in three columns: the slide picture;
  what to say, how it bridges to the next and one optional light joke; and a background column (two kinds
  of AI, physics vs learned models, graph neural networks, training, and which Q&A slide answers what).
  Buttons switch to two columns or a plain script. Written by `tools/build-talk-track.py` (BACKGROUND and
  DIRECTIONS dicts; thumbnails in `img/slides/`), which also writes Say/Bridge/joke into each slide's
  presenter notes in `deck.md` (marked TALK TRACK).
- Animation videos: `presentation/media/hero-eyewall.mp4`, `hero-steering.mp4` and `hero-zoomout.mp4`
  (with `-poster.png`) are the three animated graphics recorded frame by frame from the SVGs. Spans with
  `data-pptx-box="full"` in `deck.md` make `tools/pptx-embed.py` place them full-slide in
  `right-tool-20.pptx` (slides 11, 12 and 29), so they play in PowerPoint. The Google copy gets them as
  Drive videos with a red Play animation button.
- `tools/build-animated-heroes.py` writes the two animated graphics (SMIL inside the SVG, so they play
  wherever the SVG is shown in a browser, with no script) and a still copy of each for PowerPoint:
  `hero-eyewall.svg`, the grid window (an idealized 134 kt vortex averaged over 28, 13, 9 and 2 km
  grid boxes: an illustration, not model output), and `hero-zoomout.svg`, from the two kinds of AI out
  to Red Hat at the edge, data centre and cloud. The .pptx builds swap in the `-still` files.
- `tools/build-right-tool-heroes.py` writes the two new full-slide graphics,
  `presentation/assets/hero-route20.svg` and `hero-scale.svg`.

## WeatherAI materials hub (EN and ES-MX)

`hub/index.html` (US English) and `hub/es-mx/index.html` (Mexican Spanish) are the single root for
every published page, under two headlines: 1, WeatherAI, the Demo Days talk; 2, the Comfort Index
supplement; then more pages and the reuse files. Each link carries one icon from a fixed set (slides,
demo, recording, video, talk track, guide, code, download, kit, deploy, page, folder). Edit `ITEMS` in
`tools/build-hub.py` and rerun it; `node tools/render-hub-icons.js` makes PNG icons for Google Docs
and page previews.

## Demo Days reuse pages

`demodays/reuse/README.md` fills in the Demo Days "Reuse this demo" template for the Dec 11 talk
(Will It Rain Tomorrow) and the comfort index demo: schedule fields, prerequisites, setup steps, every
link and what tripped us up, with a Red Hat style thumbnail for each (`thumb-weather-ai.png`,
`thumb-comfort-index.png`, from `thumbnails.html` via `node tools/render-demodays-thumbs.js`).

## Tech Sales kit

`techsales/index.html` is the landing page for Red Hat Tech Sales: every asset of the 20-minute talk
(slides, talk track, PowerPoint and Google Slides import copy, demos, write-ups), who each one is for,
what is real versus scripted, and how to recreate or customise it, from opening a page to rebuilding the
data, the slides and the OpenShift deployment. `presentation/right-tool-20/how-the-demos-are-built.md`
(with `.pdf` and `.docx`) is the build write-up it links to.

## Weather-aware thermostat (IoT and agents)

`comfort-index/` sets an indoor thermostat from how the weather feels (dew point, heat index), not
the outdoor thermometer. Personal weather station first (Ambient Weather or Davis WeatherLink),
Open-Meteo when the station is down or stale, the NWS NDFD grid for a day-ahead schedule, pushed
to Home Assistant or MQTT. The same engine is an MCP server with a guarded write tool, deployed
with the MCP lifecycle operator behind the Red Hat AI 3.6 MCP Gateway. Open
`comfort-index/index.html` for the offline presenter demo; see `comfort-index/README.md`.

## AI Solution Showcase: the offline folder

`showcase/ai-asa-bscalio.261210/` is the whole set as one folder that opens from disk with no
account and no connection: the Red Hat AI for Intelligent Tax Administration kit (deck, labs,
book, catalogue), this storm work (briefing site, landing page, Solution Showcase, deck, live
demo) and the Two kinds of AI talk with its companion note and takeaways, behind one landing
page (`index.html`). It is built by `showcase/build-showcase.py` in the kit repository
(nommsweyMX/redhat-ai-tax-labs, branch `all-in-one-preso`) from that repository and this one,
and copied here as built on 8 December 2026; rebuild it there and copy it again after changing
either.

- Open `showcase/ai-asa-bscalio.261210/index.html` in Chrome (on Windows, `Open-in-Chrome.cmd`
  in that folder does it with one double-click), or
- run `sh showcase/ai-asa-bscalio.261210.sh` on Linux or macOS (add `-x` to watch it work): it
  unpacks to your home folder, serves it on 127.0.0.1:8765 when python3 is present, and opens
  Chrome or the default browser, or
- double-click `showcase/ai-asa-bscalio.261210.exe` on Windows: it unpacks into
  `%USERPROFILE%\ai-asa-bscalio.261210` with its own zip reader (no cmd.exe or PowerShell is
  run) and opens Chrome or the default browser. It is not code-signed, so SmartScreen may ask you
  to confirm (More info, then Run anyway); a failure is reported in a message box and in
  `%USERPROFILE%\ai-asa-bscalio.261210.log`.

The agency marks on its landing page are typographic placeholders, not official seals. FinLEJ
(finance, law enforcement and justice) and NAPS (North America Public Sector) are the author's
readings of the account groupings, to confirm before quoting.

## Presentation site (GitHub Pages)

`landing.html` is the landing page (bite-by-bite adoption path, who/what/why/how and cost of doing nothing, and use cases for the Fed Civ, LEJ and Financials pods); `showcase.html` is the Solution Showcase, 15 takeaways for account SAs. `index.html` at the repo root is the briefing site: tabs for the slide show, the live demo, the Simon, Trudy and Vance case study, the laptop demo, the OpenShift demo, the federal value story and every related artifact. The slides are `presentation/deck.md` (Marp); `presentation/slides.html` is built from it with
`npx @marp-team/marp-cli --html presentation/deck.md -o presentation/slides.html`. Media is under `presentation/assets/` and `presentation/media/`, so videos and the demo work without any other host.
