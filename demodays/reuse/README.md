# Demo Days: reuse pages for the weather AI and comfort index talks

Two Solution Showcase entries by Brad Michael Scalio, filled in from the Demo Days README template so
someone else can run either demo. The first is the talk given at Demo Days Pt 6 on Dec 11. The second
is its companion demo, not on that day's schedule.

| | Talk | Thumbnail |
|---|---|---|
| 1 | [Will It Rain Tomorrow - Predictive and Generative AI Democratized for Better Forward-Deployed Response](#will-it-rain-tomorrow---predictive-and-generative-ai-democratized-for-better-forward-deployed-response) | [thumb-weather-ai.png](thumb-weather-ai.png) |
| 2 | [Comfort Follows the Weather - A Weather-Aware Thermostat with AI Agents on Red Hat AI 3.6](#comfort-follows-the-weather---a-weather-aware-thermostat-with-ai-agents-on-red-hat-ai-36) | [thumb-comfort-index.png](thumb-comfort-index.png) |

The thumbnails are 1280 x 720 PNGs in the Red Hat style (Red Hat Display and Text, black ground, red
#EE0000 accent). Their source is [thumbnails.html](thumbnails.html); `node tools/render-demodays-thumbs.js`
re-renders both.

---

## Will It Rain Tomorrow - Predictive and Generative AI Democratized for Better Forward-Deployed Response

![Will It Rain Tomorrow thumbnail](thumb-weather-ai.png)

Demo Days Pt 6 - • Dec 11 - Virtual • 1:30 PM

**Presenters**
Brad Scalio

**From the Solution Showcase Schedule**
- Presenter Name: Brad Scalio
- Demo Title: Will It Rain Tomorrow - Predictive and Generative AI Democratized for Better Forward-Deployed Response
- Presentation Time: 1:30 PM
- Content Location: Remote
- Content Location (CM-Repurpose): https://github.com/nommsweyMX/weather-ai

**Recordings**
[Demo Days Pt 6 -, Recording 6](https://drive.google.com/file/d/1a6DVeyzQg8Is2qSbiOwMeubRRpCIPCDN/view) (22 min, access by request)

**Source**
[Solution Showcase Schedule, tab Dec 11 - Virtual, row 9](https://docs.google.com/spreadsheets/d/1aRTv9PugBnoN9herv3tWJGKWBHIGiFNLmCm0YqJKONc/edit#gid=444759026) (access by request)

**What it is.** A 20-minute talk ("Will it rain tomorrow? Forecasting the Storm") on the two kinds of AI an
agency meets. Forecast AI (ECMWF AIFS, NOAA AIGFS on the GraphCast architecture) is scored against physics
models (IFS, GFS, HAFS-A) on all 222 forecasts of the twelve 2026 eastern Pacific hurricanes. AI wins on
track (72 h: AIFS 89 km, IFS 114, AIGFS 121, GFS 143) and loses on intensity, so the answer is hybrid. A chat
assistant then answers questions about the season only through tools that read the scored data, so it
cannot invent a number. One Red Hat UBI 9 container image runs it on a laptop with Podman, at the edge, and
on OpenShift and OpenShift AI, which is the forward-deployed point: the same facts wherever the call is made.

### Reuse this demo

#### Prerequisites

- **To present it:** any modern browser. Every page is static on GitHub Pages, and the season replay and
  Ask the season run offline once loaded. PowerPoint or Google Slides only if you prefer them to the web slides.
- **To run it on a laptop:** Podman (or Docker), about 2 GB of disk. No account or GPU.
- **To deploy it on a cluster:** Red Hat OpenShift 4.x (OpenShift Local works), a project you can create,
  a default storage class for the PVC. No GPU. Red Hat OpenShift AI is optional, for the workbench
  notebook and for serving a model behind Models-as-a-Service.
- **To connect a real model to Ask the season (optional):** an OpenAI-compatible endpoint with tool
  calling: Ollama or RamaLama on the laptop, or vLLM behind Models-as-a-Service on OpenShift AI.
- **To rebuild the data (optional):** Python 3.12 with `numpy` and `pygrib` (`requirements.txt`), and
  outbound HTTPS to the NOAA buckets on AWS S3 and ECMWF open data on Google Cloud Storage.
- **To rebuild the slides (optional):** Node.js with a local install of `@marp-team/marp-cli`, Chromium,
  and `python-pptx` for the PowerPoint builds.
- **To run the AIFS model itself (optional):** `presentation/assets/Containerfile.aifs`, a laptop GPU
  (or a lot of patience on CPU).

#### Setup steps

1. **Fastest path, nothing to install.** Open the [web slides](https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/slides.html)
   and the [presenter page](https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/talk-track.html)
   side by side. Slides 9, 18 and 21 hold the live demos in the slide. Keys: arrows, F full screen, P presenter view.
2. **Laptop, offline.** Clone the repo and open `demo/index.html` in a browser, or run the container:
   ```bash
   git clone https://github.com/nommsweyMX/weather-ai && cd weather-ai
   podman build -t wx-demo -f Containerfile .
   podman run --rm -p 8080:8080 wx-demo        # http://localhost:8080
   ```
3. **OpenShift.**
   ```bash
   oc new-project wx-demo
   oc apply -k deploy/openshift        # ImageStream, BuildConfig, PVC, Deployment, Service, Route, CronJob
   oc start-build wx-demo --follow     # the BuildConfig builds the main branch
   oc get route wx-web
   oc create job refresh-now --from=cronjob/wx-refresh   # optional: re-pull and re-score now (30-60 min)
   ```
   The CronJob reruns the pipeline daily at 06:00 UTC. `notebooks/explore.ipynb` opens the same results in an
   OpenShift AI workbench.
4. **Ask the season with a model (optional).** `OLLAMA_ORIGINS="*" ollama serve` or `ramalama serve <model>`,
   then open `presentation/right-tool-20/chat.html`, press **Connect a model** and give the endpoint. URL
   options: `?mode=llm`, `?tools=off`, `?q=...`.
5. **Rebuild the data (optional).** `pipeline/build_season.py` pulls, tracks and scores the season (30 to 60
   minutes; one storm about 3 minutes), then `pipeline/package_demo.py` writes `demo/data/season.js`, the one
   file every demo reads. `tools/build-season-demo.py --check` fails if a line labelled real no longer matches.
6. **Rebuild the slides (optional).** Edit `presentation/right-tool-20/deck.md`, then
   `marp --html deck.md -o slides.html`. The PowerPoint and Google Slides copies and the talk track are built
   by the scripts in `tools/` listed in the [README](https://github.com/nommsweyMX/weather-ai#will-it-rain-tomorrow-forecasting-the-storm-the-20-minute-talk).

#### Links

| What | Link | Description |
|---|---|---|
| Repository | https://github.com/nommsweyMX/weather-ai | Everything: data pipeline, demos, slides, deploy manifests. Public |
| Main site | https://nommsweymx.github.io/weather-ai/ | Briefing site with tabs for slides, demo, case study, laptop and OpenShift demos |
| Web slides | https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/slides.html | The 20-minute deck with the demos live inside slides 9, 18 and 21, plus Q&A backup slides |
| Presenter page (talk track) | https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/talk-track.html | Directions, what to say, bridges, one light joke and background for every slide ([Markdown](https://github.com/nommsweyMX/weather-ai/blob/claude/project-thread-2hmehr/presentation/right-tool-20/talk-track.md)) |
| PowerPoint | [right-tool-20.pptx](https://github.com/nommsweyMX/weather-ai/raw/claude/project-thread-2hmehr/presentation/right-tool-20/right-tool-20.pptx) | Full deck with presenter notes, embedded animations and "Open live" buttons (24 MB, picture slides) |
| Google Slides | https://docs.google.com/presentation/d/1r2L4ge5FzM_cxMK18Bpki5sxVCJRhDn3aRP4oJRyDOw | Picture-slide copy with notes; animations open from red Play buttons |
| Hero graphics | [hero-graphics.pptx](https://github.com/nommsweyMX/weather-ai/raw/claude/project-thread-2hmehr/presentation/right-tool-20/hero-graphics.pptx) | The full-slide graphics, one per slide, for reuse in your own deck |
| Season replay (demo 1) | https://nommsweymx.github.io/weather-ai/demo/index.html | Every 2026 hurricane forecast from four models against the real track, opening on Hurricane Simon, plus the season scorecard |
| Season simulation (demo 2) | https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html | Self-playing scenes of a chat assistant, a terminal and a cluster working the season; every pane labelled real, derived or scripted |
| Ask the season (demo 3) | https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html | Chat assistant with five tools over the season data and a visible tool trace; offline by default |
| Narrated talk video | https://nommsweymx.github.io/weather-ai/presentation/voiceover/ | The talk as a 13-minute narrated video in the presenter's AI-cloned voice (made with the presenter's consent) |
| Silent demo walkthrough | [ai-weather-demo-walkthrough.mp4](https://github.com/nommsweyMX/weather-ai/raw/claude/project-thread-2hmehr/presentation/media/ai-weather-demo-walkthrough.mp4) | Two-minute screen recording of the replay, for when there's no network |
| How the demos are built | [PDF](https://github.com/nommsweyMX/weather-ai/raw/claude/project-thread-2hmehr/presentation/right-tool-20/how-the-demos-are-built.pdf) · [Markdown](https://github.com/nommsweyMX/weather-ai/blob/claude/project-thread-2hmehr/presentation/right-tool-20/how-the-demos-are-built.md) | Build sequence, where each piece shows in the talk, what is real versus scripted |
| Tech Sales kit | https://nommsweymx.github.io/weather-ai/techsales/ | Every asset tagged by audience, with recreate levels 1 to 5 and how to customise |
| Demo Days landing page | https://nommsweymx.github.io/weather-ai/demodays/ | The 15-minute "right tool, right time" route on Hurricane Simon with its demo locker |
| Solution Showcase entry | https://nommsweymx.github.io/weather-ai/solutions-showcase.html | The Dec 11 showcase stations, from forecasting to the platform |
| Presenter script | https://nommsweymx.github.io/weather-ai/script.html | Step-by-step run of show and an index of every published page |
| OpenShift manifests | [deploy/openshift](https://github.com/nommsweyMX/weather-ai/tree/claude/project-thread-2hmehr/deploy/openshift) | Kustomize set for the demo and the daily refresh |
| Shared Drive folder | https://drive.google.com/drive/folders/1d8I1zAb4X0MvETBuji4EMsKBILEgBIeT | All deliverables in one place, including the large videos and PowerPoint. Access by request |
| Start here doc | https://docs.google.com/document/d/13X7WWPGVUxLJT1yd7NkTM3Me2tmjozD_PeTnQxwfG8Q | Index of the Drive folder with links to the site and demos. Access by request |

#### What tripped you up

- **Blocked weather sites.** The build environment could not reach nhc.noaa.gov, NCEI, IBTrACS or
  Open-Meteo. Everything comes from public cloud buckets instead: NOAA on AWS S3 (GFS, AIGFS, HAFS-A, and
  TCVitals for the observed track) and ECMWF open data on Google Cloud Storage. The AWS mirror of ECMWF
  answered SlowDown, so use the GCS one.
- **Download size.** Whole GRIB files are large. The pipeline uses HTTP range requests for only sea-level
  pressure and 10 m wind, about 2 MB a step.
- **Unverified figures.** A source briefing quoted numbers we couldn't reproduce. The talk uses only numbers
  the pipeline computed, and Simon's figures stay marked preliminary until NHC's Tropical Cyclone Report.
- **Pages versus the cluster build.** GitHub Pages publishes from the default branch
  (`claude/project-thread-2hmehr`), but the OpenShift BuildConfig builds `main`. Merge to both before a
  cluster demo.
- **Marp.** `npx @marp-team/marp-cli@latest` can hang; install it locally. In `deck.md`, every CSS line
  under the front matter's `style: |` must be indented two spaces, or the whole theme silently breaks.
- **Live pages in PowerPoint and Google Slides.** A browser page can't run inside a slide. The PowerPoint
  build swaps each live demo for a screenshot and a red "Open live" button and embeds the animations as mp4.
  Google Slides wouldn't take videos through the API, so its copy has Play buttons to the Drive videos;
  use Insert > Video by hand if you want them inline. Google's import also caps at about 7 MB, so
  `tools/pptx-small.py` makes a JPEG copy.
- **Live model in Ask the season.** Only tested against a stand-in server. Rehearse with your own model
  before the room, or stay on the built-in offline answerer.
- **Narration voice.** The AI voice misread digits, so the script spells numbers out.

---

## Comfort Follows the Weather - A Weather-Aware Thermostat with AI Agents on Red Hat AI 3.6

![Comfort Follows the Weather thumbnail](thumb-comfort-index.png)

Companion demo to "Will It Rain Tomorrow" • not on the Dec 11 schedule

**Presenters**
Brad Scalio

**From the Solution Showcase Schedule**
- Presenter Name: Brad Scalio
- Demo Title: Comfort Follows the Weather - A Weather-Aware Thermostat with AI Agents on Red Hat AI 3.6
- Presentation Time: not scheduled yet
- Content Location: Remote
- Content Location (CM-Repurpose): https://github.com/nommsweyMX/weather-ai/tree/claude/project-thread-2hmehr/comfort-index

**Recordings**
Narrated walkthrough, 4:44 (see Links). No live Demo Days recording yet.

**Source**
Not on the Solution Showcase Schedule yet.

**What it is.** The same "right tool, right time" idea brought home. A thermostat sets itself from how the
weather feels (dew point and heat index), not the outdoor thermometer: hot and dry lets the house run warmer,
hot and sticky calls for dehumidifying rather than colder air. Data comes from a personal weather station
(Ambient Weather or Davis WeatherLink), falls back to Open-Meteo when the station is down, and uses the NWS
NDFD grid for tomorrow's schedule, pushed to an open thermostat through Home Assistant or MQTT. Then the same
engine is handed to an AI agent as MCP tools on Red Hat AI 3.6, kept on a short leash by the MCP Gateway,
the MCP lifecycle operator and guardrails in code.

### Reuse this demo

#### Prerequisites

- **To present it:** a browser. The [live page](https://nommsweymx.github.io/weather-ai/comfort-index/)
  and `comfort-index/index.html` run offline with four simulated summer days (Houston, Phoenix, Puerto
  Vallarta, Atlanta), a station-outage switch and an agent replay.
- **To run the engine:** Python 3.10 or later; the core is standard library only. `pip install -r
  comfort-index/requirements.txt` adds `mcp` (MCP server) and `paho-mqtt` (MQTT thermostats).
- **For live data (optional):** an Ambient Weather API and application key, or a Davis WeatherLink v2 key,
  secret and station id. Open-Meteo and api.weather.gov need no key. NDFD covers only the US.
- **For a real thermostat (optional):** Home Assistant with a `climate.*` entity and a long-lived access
  token, or an MQTT broker with an ESPHome, Tasmota or Home Assistant MQTT climate device.
- **For the agent on a cluster (optional):** OpenShift with Red Hat AI 3.6 (announced 8 Dec 2026; GA
  expected late December), the MCP lifecycle operator for the `MCPServer` resource, and the MCP Gateway for
  per-tool policy.

#### Setup steps

1. **Presenter demo.** Open https://nommsweymx.github.io/weather-ai/comfort-index/ (or `comfort-index/index.html`
   from a clone). Switch cities, flip the station outage, show the payload tabs, play the agent replay.
2. **Engine on a laptop, no network.**
   ```bash
   cd comfort-index
   python -m wxstat --offline now
   python -m wxstat --offline plan
   python -m wxstat comfort 33 70
   python -m pytest -q tests
   ```
3. **Live chain.**
   ```bash
   cp .env.example .env              # station keys, Home Assistant token
   set -a; . ./.env; set +a
   python -m wxstat now
   python -m wxstat apply            # dry run; WXSTAT_ALLOW_WRITE=1 or --write to really set it
   python -m wxstat publish --write  # push the day's schedule
   ```
4. **The agent.** `python -m wxstat mcp` (stdio) or `--http` for `:8080/mcp`. Five tools: `get_conditions`,
   `explain_comfort`, `plan_day`, `get_guardrails` and `set_thermostat` (dry run by default). Give any agent
   `skill/weather-aware-thermostat/SKILL.md`.
5. **OpenShift.**
   ```bash
   oc new-project wxstat
   oc create secret generic wxstat-secrets --from-env-file=.env
   oc apply -k deploy/openshift      # ImageStream, BuildConfig, ConfigMap, CronJobs, egress policy, MCPServer
   oc start-build wxstat --follow
   ```
   Uncomment `mcp-gateway.yaml` in the kustomization once the MCP Gateway is installed.

#### Links

| What | Link | Description |
|---|---|---|
| Live demo | https://nommsweymx.github.io/weather-ai/comfort-index/ | Offline presenter demo: four simulated days, outage fallback, day-ahead schedule, thermostat payloads, agent replay |
| Code and README | https://github.com/nommsweyMX/weather-ai/tree/claude/project-thread-2hmehr/comfort-index | Engine (`wxstat`), MCP server, agent Skill, OpenShift manifests, tests |
| Narrated video | https://nommsweymx.github.io/weather-ai/presentation/voiceover/comfort-index/ | 4:44 walkthrough of the live page in the presenter's AI-cloned voice (made with the presenter's consent). Goes live when [PR 31](https://github.com/nommsweyMX/weather-ai/pull/31) merges |
| Narrated video (private preview) | https://claude.ai/artifact/GJvDtMtiSxCDrZe7mA5qsm | Same video; opens only for the presenter until shared |
| Agent Skill | [SKILL.md](https://github.com/nommsweyMX/weather-ai/blob/claude/project-thread-2hmehr/comfort-index/skill/weather-aware-thermostat/SKILL.md) | Tells any agent how to use the five tools |
| OpenShift manifests | [comfort-index/deploy/openshift](https://github.com/nommsweyMX/weather-ai/tree/claude/project-thread-2hmehr/comfort-index/deploy/openshift) | `MCPServer`, MCP Gateway policy, CronJobs, egress policy |
| Red Hat AI 3.6 | [press release](https://redhat.com/en/about/press-releases/red-hat-brings-autonomous-ai-agents-under-enterprise-control-red-hat-ai-36) · [MCP trust badges](https://developers.redhat.com/articles/2026/12/10/mcp-server-trust-badges-red-hat-openshift-ai) · [MCP catalog](https://www.redhat.com/en/blog/mcp-catalog-here-discover-deploy-and-connect-red-hat-openshift-ai) | The public 3.6 facts the agent slide uses |
| Upstream | [mcp-lifecycle-operator](https://github.com/kubernetes-sigs/mcp-lifecycle-operator) · [Kuadrant mcp-gateway](https://github.com/Kuadrant/mcp-gateway) · [Home Assistant MCP Server](https://www.home-assistant.io/integrations/mcp_server) | Operator, gateway and the vendor MCP server it sits beside |
| Shared Drive folder | https://drive.google.com/drive/folders/1d8I1zAb4X0MvETBuji4EMsKBILEgBIeT | The narrated video and script under `presentation/voiceover/comfort-index/`. Access by request |
| Start here doc | https://docs.google.com/document/d/13X7WWPGVUxLJT1yd7NkTM3Me2tmjozD_PeTnQxwfG8Q | Index of the Drive folder. Access by request |
| Main weather AI talk | [above](#will-it-rain-tomorrow---predictive-and-generative-ai-democratized-for-better-forward-deployed-response) | The talk this demo follows |

#### What tripped you up

- **No live weather APIs from the build environment.** Open-Meteo, api.weather.gov and WeatherLink were
  unreachable, so the parsers are tested on fixtures copied from each API's documented response. Check field
  names against your own station on the first live call; Davis sensor types differ a little.
- **NDFD is US only.** Puerto Vallarta and other non-US sites take tomorrow's schedule from Open-Meteo hourly.
- **Not every system has a dry mode.** Many heat pumps and mini-splits honour `dry` with a setpoint; some
  central systems don't. Map `dry` to `cool` with a low fan in Home Assistant.
- **Cluster pieces arrive separately.** The `MCPServer` needs the MCP lifecycle operator and the gateway
  policy needs the MCP Gateway, so the gateway manifest stays commented out until it's installed, and the
  MCP server runs with writes off until the policy is in place. The manifests were checked for shape, not
  applied to a live cluster.
- **Red Hat AI 3.6 is new.** Some pieces are GA (MCP Gateway, Gen AI studio, evaluation hub red-teaming),
  OpenShell is a tech preview. Check status on the day.
- **The cooling-load figure is a proxy.** Degree-hours plus a moisture term against a fixed 72 F. Quote it as
  a ratio, not kWh.
